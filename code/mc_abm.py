"""
Agent-based family model, version 3 (revision after the Stage 3 review).

One vectorised engine runs many (policy configuration x replication) units at
once with common random numbers: every policy sees the same elder moods,
observation noise and setbacks for a given replication index, so policy
comparisons are paired.

Scenarios
  single  : warm or balanced elder (moody or steady) + friend (focal agent)
  multi   : parent and elder sibling (both adaptive correctors) + friend

Run:  .venv/bin/python mc_abm.py      (writes results/abm_*.json, figures/abm_*.pdf)
"""
from __future__ import annotations

import json
import math
import time
from itertools import product
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"; RES.mkdir(exist_ok=True)
FIG = ROOT / "figures"; FIG.mkdir(exist_ok=True)
SEED = 20261221
plt.rcParams.update({"font.size": 8, "figure.dpi": 150, "savefig.bbox": "tight"})

# ----------------------------------------------------------------------------
# parameters
# ----------------------------------------------------------------------------
BASE = dict(
    T=600,
    elder_base=(0.9, 0.1), stern_stance=(0.2, 0.9), p_stern=0.15, elder_sd=0.1,
    tau=0.15, bias=(0.0, 0.0),
    trust_model="responsive", trust0=0.5,
    eta_w=0.03, eta_r=0.03, eta_c=0.03, pen=0.05, pen_form="linear", decay=0.0, resp_form="helpful",
    dev="full", zeta=1.0, gamma_s=1.0, width=0.08, over=0.5,
    voice=0.0, w_fs=1.0,
    cmin=0.0, strain_k=0.0, tri=0.0,
    smax=1.5, cmax=1.5,
)
TRUST_PRESETS = {
    "contingent": dict(trust_model="on", eta_w=0.03, eta_r=0.03, eta_c=0.03, pen=0.05, pen_form="linear",
                       resp_form="contingent"),
    "none": dict(trust_model="none"),
    "onesided": dict(trust_model="on", eta_w=0.03, eta_r=0.0, eta_c=0.0, pen=0.05, pen_form="linear"),
    "responsive": dict(trust_model="on", eta_w=0.03, eta_r=0.03, eta_c=0.03, pen=0.05, pen_form="linear"),
}
DEV_PRESETS = {"challenge_only": dict(dev="challenge_only"), "full": dict(dev="full")}
ELDERS = {
    "warm_moody": dict(elder_base=(0.9, 0.1), p_stern=0.15),
    "warm_steady": dict(elder_base=(0.9, 0.1), p_stern=0.0),
    "balanced_moody": dict(elder_base=(0.55, 0.55), p_stern=0.15),
    "balanced_steady": dict(elder_base=(0.55, 0.55), p_stern=0.0),
}
KIND = {"fixed": 0, "rule": 1, "random": 2, "matched": 3, "plain": 4, "absent": 5}


def make_params(**over):
    P = dict(BASE)
    for k, v in over.items():
        if k in TRUST_PRESETS:
            continue
        P[k] = v
    return P


def preset(trust="responsive", dev="full", elder="warm_moody", **over):
    P = dict(BASE)
    P.update(TRUST_PRESETS[trust]); P.update(DEV_PRESETS[dev]); P.update(ELDERS[elder]); P.update(over)
    P["_trust"], P["_dev"], P["_elder"] = trust, dev, elder
    return P


def make_noise(R, T, seed):
    rng = np.random.default_rng(seed)
    return dict(u_stern=rng.random((R, T)), e=rng.standard_normal((R, T, 2)),
                o=rng.standard_normal((R, T, 2)), setback=rng.random((R, T)) < 0.05,
                coin=rng.random((R, T)) < 0.5)


# ----------------------------------------------------------------------------
# engine
# ----------------------------------------------------------------------------
def simulate(P, U, noise, record=False):
    """U: dict of arrays (length N): kind, fs, fc, gk, u, wf, aim, rep."""
    N = len(U["kind"]); T = P["T"]; rep = U["rep"]
    kind = U["kind"]
    z = np.full(N, 0.5); q = np.full(N, 0.2); trust = np.full(N, float(P["trust0"]))
    strain = np.zeros(N)
    xp = np.where(kind[:, None] == KIND["fixed"], np.stack([U["fs"], U["fc"]], 1), 0.4)
    mh = np.tile([0.0, 0.5], (N, 1)); s2h = np.full((N, 2), 0.1)
    obs_prev = np.zeros((N, 2))
    lo = np.array([0.0, P["cmin"]]); hi = np.array([P["smax"], P["cmax"]])
    tau2 = P["tau"] ** 2
    bias = np.asarray(P["bias"]); base = np.asarray(P["elder_base"]); stern_st = np.asarray(P["stern_stance"])
    trust_on = P["trust_model"] == "on"
    full_dev = P["dev"] == "full"
    acc = {k: np.zeros(N) for k in ["loss", "loss_asym", "auc", "stress", "switch", "pen", "resp_gain",
                                    "cold_loss", "negc", "sf", "cf", "l_s_under", "l_s_over", "l_c_under", "l_c_over"]}
    r_prev = np.zeros((N, 2))
    t60 = np.full(N, float(T))
    q_hist = [] if record else None
    for t in range(T):
        s_star = 0.4 + z; c_star = 0.3 + 0.9 * q
        stern = noise["u_stern"][rep, t] < P["p_stern"]
        en = noise["e"][rep, t] * P["elder_sd"]
        se = np.where(stern, stern_st[0], base[0]) + en[:, 0]
        ce = np.where(stern, stern_st[1], base[1]) + en[:, 1]
        se = np.clip(se, 0, None); ce = np.clip(ce, 0, None)
        ce_eff = ce * (1 - strain)
        obs = np.stack([s_star - se, c_star - ce_eff], 1) + P["tau"] * noise["o"][rep, t] + bias
        # --- policies
        x = np.empty((N, 2))
        m_fixed = kind == KIND["fixed"]; x[m_fixed, 0] = U["fs"][m_fixed]; x[m_fixed, 1] = U["fc"][m_fixed]
        m = kind == KIND["random"]
        coin = noise["coin"][rep, t]
        x[m, 0] = np.where(coin[m], 0.8, 0.0); x[m, 1] = np.where(coin[m], 0.0, 0.8)
        m = kind == KIND["plain"]; x[m] = np.clip(obs[m], lo, hi)
        m = kind == KIND["matched"]
        mag = np.clip(obs[m], lo, hi).sum(1); x[m, 0] = mag / 2; x[m, 1] = mag / 2
        m = kind == KIND["absent"]; x[m] = 0.0
        m = kind == KIND["rule"]
        if m.any():
            k = np.clip(U["gk"][m, None] * s2h[m] / (s2h[m] + tau2), 0, 1)
            tgt = mh[m] + k * (obs[m] - mh[m])
            aim = U["aim"][m] > 0
            if trust_on:
                tgt[aim, 1] = tgt[aim, 1] / np.maximum(trust[m][aim], 0.5)
            tgt[:, 0] = np.maximum(tgt[:, 0], U["wf"][m])
            tgt = np.clip(tgt, lo, hi)
            move = np.abs(tgt - xp[m]) > U["u"][m, None]
            x[m] = np.where(move, tgt, xp[m])
        # running estimates (used by rules)
        dev = obs - mh
        mh = 0.95 * mh + 0.05 * obs
        s2h = np.maximum(0.95 * s2h + 0.05 * (dev ** 2 - tau2), 1e-3)
        # --- contributions
        tm = trust if trust_on else 1.0
        S = se + P["w_fs"] * x[:, 0]
        C = ce_eff + tm * x[:, 1]
        S_eff = S + P["voice"] * np.maximum(s_star - S, 0)
        S_wo = se + P["voice"] * np.maximum(s_star - se, 0)
        gap = (S_eff - s_star) ** 2 + (C - c_star) ** 2
        gap_wo = (S_wo - s_star) ** 2 + (ce_eff - c_star) ** 2
        acc["loss"] += gap
        under_s = np.maximum(s_star - S_eff, 0); over_s = np.maximum(S_eff - s_star, 0)
        acc["loss_asym"] += under_s ** 2 + 0.25 * over_s ** 2 + (C - c_star) ** 2
        acc["l_s_under"] += under_s ** 2; acc["l_s_over"] += over_s ** 2
        acc["l_c_under"] += np.maximum(c_star - C, 0) ** 2; acc["l_c_over"] += np.maximum(C - c_star, 0) ** 2
        # --- development
        wq = np.exp(-((C - c_star) ** 2) / P["width"])
        if full_dev:
            # support helps growth up to the need; over-support (smothering) slows it
            fs_ = np.minimum(S_eff / s_star, 1.0) ** P["gamma_s"] * np.exp(-P["over"] * np.maximum(S_eff - s_star, 0))
            fz = 1.0 / (1.0 + P["zeta"] * z)
        else:
            fs_ = 1.0; fz = 1.0
        dq = 0.02 * wq * (1 - q) * fs_ * fz - 0.004 * q
        q = np.clip(q + dq, 0, 1)
        acc["auc"] += q
        t60 = np.where((q >= 0.6) & (t60 == T), t, t60)
        z = 0.85 * z + 0.15 * (under_s + np.maximum(C - c_star, 0)) + 0.3 * noise["setback"][rep, t] \
            + P["tri"] * np.maximum(-x[:, 1], 0)
        z = np.clip(z, 0, 2)
        acc["stress"] += z
        # --- trust
        ch = x - xp; dl1 = np.abs(ch).sum(1)
        if trust_on:
            f = P["pen_form"]
            if f == "linear":
                pen = dl1
            elif f == "quadratic":
                pen = 4 * (ch ** 2).sum(1)
            elif f == "threshold":
                pen = dl1 * (dl1 > 0.3)
            elif f == "reversal":
                pen = ((x[:, 1] > x[:, 0]) != (xp[:, 1] > xp[:, 0])).astype(float)
            elif f == "unexplained":
                pen = np.maximum(dl1 - np.abs(obs - obs_prev).sum(1), 0)
            else:
                raise ValueError(f)
            if P["resp_form"] == "contingent":
                r_true = np.stack([s_star - se, c_star - ce_eff], 1)
                dr = r_true - r_prev
                resp = np.clip((ch * dr).sum(1) / ((dr ** 2).sum(1) + 0.01), 0, 1)   # moved with the need
            else:
                resp = np.clip((gap_wo - gap) / (gap_wo + 0.05), 0, 1)               # helped today
            cold = under_s * np.exp(-np.maximum(x[:, 0], 0) / 0.1)
            dtr = (P["eta_w"] * np.maximum(x[:, 0], 0) * (1 - trust) + P["eta_r"] * resp * (1 - trust)
                   - P["eta_c"] * cold * trust - P["pen"] * pen * trust - P["decay"] * (trust - 0.5))
            acc["pen"] += P["pen"] * pen * trust
            acc["resp_gain"] += P["eta_r"] * resp * (1 - trust)
            acc["cold_loss"] += P["eta_c"] * cold * trust
            trust = np.clip(trust + dtr, 0, 1)
        acc["switch"] += dl1 > 0.3
        if P["strain_k"] > 0:
            strain = np.clip(0.9 * strain + P["strain_k"] * np.maximum(-x[:, 1], 0), 0, 0.9)
        acc["negc"] += x[:, 1] < -0.02
        acc["sf"] += x[:, 0]; acc["cf"] += x[:, 1]
        xp = x; obs_prev = obs
        r_prev = np.stack([s_star - se, c_star - ce_eff], 1)
        if record:
            q_hist.append(q.copy())
    out = {k: v / T for k, v in acc.items()}
    out["welfare"] = out["auc"] - 0.5 * out["stress"]       # composite fixed in revision round 2
    out.update(final_q=q, trust=trust, t60=t60, stress_final=z)
    if record:
        out["q_hist"] = np.array(q_hist)
    return out


# ----------------------------------------------------------------------------
# policy families, tuning and paired evaluation
# ----------------------------------------------------------------------------
FIX_GRID = np.round(np.linspace(0, 1.5, 13), 3)                 # 13 x 13 = 169 fixed stances
RULE_GRID = list(product([0.25, 0.5, 1.0, 1.5],                 # gain scale
                         [0.0, 0.1, 0.2, 0.3, 0.45],            # band of inaction
                         [0.0, 0.3, 0.6, 0.9],                  # warmth floor (personal default)
                         [0, 1]))                               # aim at effective challenge
FIX_GRID_S = np.round(np.linspace(0, 1.5, 9), 3)                # reduced grids for maps
RULE_GRID_S = list(product([0.5, 1.0, 1.5], [0.0, 0.15, 0.3, 0.45], [0.0, 0.3, 0.6, 0.9], [0, 1]))
PRESPEC = {"bad": ("fixed", (0.0, 0.8)), "good": ("fixed", (0.8, 0.0)), "blend": ("fixed", (0.4, 0.4)),
           "corrected": ("rule", (1.0, 0.1, 0.2, 1)), "plain": ("plain", None),
           "random": ("random", None), "matched": ("matched", None), "absent": ("absent", None)}


def units_from(specs, R):
    """specs: list of (kind, params). Each spec repeated over R replications."""
    n = len(specs) * R
    U = {k: np.zeros(n) for k in ["fs", "fc", "gk", "u", "wf", "aim"]}
    U["kind"] = np.zeros(n, int); U["rep"] = np.tile(np.arange(R), len(specs))
    for i, (kd, p) in enumerate(specs):
        sl = slice(i * R, (i + 1) * R)
        U["kind"][sl] = KIND[kd]
        if kd == "fixed":
            U["fs"][sl], U["fc"][sl] = p
        elif kd == "rule":
            U["gk"][sl], U["u"][sl], U["wf"][sl], U["aim"][sl] = p
    return U


def reshape(out, nspec, R):
    return {k: v.reshape(nspec, R) for k, v in out.items() if isinstance(v, np.ndarray) and v.ndim == 1}


def tune(P, seed, R=40, small=False, criterion="auc"):
    fg = FIX_GRID_S if small else FIX_GRID
    rg = RULE_GRID_S if small else RULE_GRID
    fspecs = [("fixed", (a, b)) for a in fg for b in fg]
    rspecs = [("rule", p) for p in rg]
    specs = fspecs + rspecs
    noise = make_noise(R, P["T"], seed)
    o = reshape(simulate(P, units_from(specs, R), noise), len(specs), R)
    score = o[criterion].mean(1) if criterion != "loss" else -o["loss"].mean(1)
    nf = len(fspecs)
    bf = int(np.argmax(score[:nf])); br = nf + int(np.argmax(score[nf:]))
    front = {"fixed": {"loss": o["loss"].mean(1)[:nf].tolist(), "auc": o["auc"].mean(1)[:nf].tolist()},
             "rule": {"loss": o["loss"].mean(1)[nf:].tolist(), "auc": o["auc"].mean(1)[nf:].tolist()}}
    return specs[bf], specs[br], front


def evaluate(P, specs, names, seed, R=200):
    noise = make_noise(R, P["T"], seed)
    o = reshape(simulate(P, units_from(specs, R), noise), len(specs), R)
    res = {}
    for i, nm in enumerate(names):
        res[nm] = {k: ci(o[k][i]) for k in ["loss", "loss_asym", "auc", "final_q", "stress", "trust", "switch",
                                             "t60", "pen", "resp_gain", "cold_loss", "negc", "sf", "cf", "welfare",
                                             "l_s_under", "l_s_over", "l_c_under", "l_c_over"]}
    res["_raw"] = o
    return res


def ci(a):
    a = np.asarray(a, float); m = a.mean(); h = 1.96 * a.std(ddof=1) / math.sqrt(len(a))
    return [float(m), float(m - h), float(m + h)]


def paired(o, i, j, key="auc"):
    d = o[key][i] - o[key][j]
    return ci(d)


def spec_str(s):
    kd, p = s
    return {"kind": kd, "params": list(map(float, p)) if p is not None else None}


def run_condition(P, seed, R_eval=200, small=False, extra=()):
    """Tune both families on the primary outcome, then evaluate tuned + pre-specified policies paired."""
    bf, br, front = tune(P, seed, small=small)
    names = ["tuned_fixed", "tuned_rule"] + list(PRESPEC) + [e[0] for e in extra]
    specs = [bf, br] + [PRESPEC[k] for k in PRESPEC] + [e[1] for e in extra]
    ev = evaluate(P, specs, names, seed + 10_000, R=R_eval)
    o = ev.pop("_raw")
    idx = {n: i for i, n in enumerate(names)}
    ev["_paired"] = {
        "rule_minus_fixed_auc": paired(o, idx["tuned_rule"], idx["tuned_fixed"], "auc"),
        "rule_minus_fixed_loss": paired(o, idx["tuned_rule"], idx["tuned_fixed"], "loss"),
        "rule_minus_fixed_stress": paired(o, idx["tuned_rule"], idx["tuned_fixed"], "stress"),
        "rule_minus_fixed_welfare": paired(o, idx["tuned_rule"], idx["tuned_fixed"], "welfare"),
        "corrected_minus_bad_auc": paired(o, idx["corrected"], idx["bad"], "auc"),
        "corrected_minus_bad_loss": paired(o, idx["corrected"], idx["bad"], "loss"),
    }
    ev["_tuned"] = {"fixed": spec_str(bf), "rule": spec_str(br)}
    ev["_front"] = front
    return ev


def strip(ev):
    return {k: v for k, v in ev.items() if k != "_front"}


# ----------------------------------------------------------------------------
# experiments
# ----------------------------------------------------------------------------
def exp_main():
    """Elder 2x2 x trust model x development: tuned families + pre-specified policies."""
    out = {}
    fronts = {}
    s = SEED
    for trust, dev in [("none", "full"), ("onesided", "challenge_only"), ("onesided", "full"),
                       ("responsive", "challenge_only"), ("responsive", "full"), ("contingent", "full")]:
        for elder in ELDERS:
            s += 1
            P = preset(trust, dev, elder)
            ev = run_condition(P, s)
            key = f"{trust}|{dev}|{elder}"
            fronts[key] = ev["_front"]
            out[key] = strip(ev)
            print("  main", key, "rule-fixed auc", [round(v, 4) for v in ev["_paired"]["rule_minus_fixed_auc"]], flush=True)
    json.dump(out, open(RES / "abm_main.json", "w"), indent=1)
    json.dump(fronts, open(RES / "abm_fronts.json", "w"))
    return out, fronts


def exp_maps():
    """Who wins (tuned rule vs tuned fixed, on AUC) across penalty x responsiveness reward,
    and across observation noise x frequency of stern days. Reduced grids, paired evaluation."""
    out = {"pen_resp": [], "tau_stern": []}
    s = SEED + 500
    for pen, er in product([0.0, 0.02, 0.05, 0.1, 0.2], [0.0, 0.015, 0.03, 0.06]):
        s += 1
        P = preset("responsive", "full", "warm_moody", pen=pen, eta_r=er)
        bf, br, _ = tune(P, s, R=12, small=True)
        ev = evaluate(P, [bf, br], ["f", "r"], s + 10_000, R=100); o = ev.pop("_raw")
        out["pen_resp"].append({"pen": pen, "eta_r": er, "diff_auc": paired(o, 1, 0, "auc"),
                                "diff_loss": paired(o, 1, 0, "loss")})
    for tau, ps in product([0.05, 0.15, 0.3, 0.45, 0.6], [0.05, 0.15, 0.3]):
        s += 1
        P = preset("responsive", "full", "warm_moody", tau=tau, p_stern=ps)
        bf, br, _ = tune(P, s, R=12, small=True)
        ev = evaluate(P, [bf, br], ["f", "r"], s + 10_000, R=100); o = ev.pop("_raw")
        out["tau_stern"].append({"tau": tau, "p_stern": ps, "diff_auc": paired(o, 1, 0, "auc"),
                                 "diff_loss": paired(o, 1, 0, "loss")})
    out["pen_resp_contingent"] = []
    for pen, er in product([0.0, 0.02, 0.05, 0.1, 0.2], [0.0, 0.015, 0.03, 0.06]):
        s += 1
        P = preset("contingent", "full", "warm_moody", pen=pen, eta_r=er)
        bf, br, _ = tune(P, s, R=12, small=True)
        ev = evaluate(P, [bf, br], ["f", "r"], s + 10_000, R=100); o = ev.pop("_raw")
        out["pen_resp_contingent"].append({"pen": pen, "eta_r": er, "diff_auc": paired(o, 1, 0, "auc")})
    json.dump(out, open(RES / "abm_maps.json", "w"), indent=1)
    return out


def exp_variants():
    """Penalty forms, decay, target voice, signed stances, relationship weights, bias, asymmetric loss."""
    out = {}
    s = SEED + 900
    cases = {
        "pen_quadratic": dict(pen_form="quadratic"), "pen_threshold": dict(pen_form="threshold"),
        "pen_reversal": dict(pen_form="reversal"), "pen_unexplained": dict(pen_form="unexplained"),
        "decay": dict(decay=0.01),
        "voice_25": dict(voice=0.25), "voice_50": dict(voice=0.5), "voice_75": dict(voice=0.75),
        "signed": dict(cmin=-0.4, strain_k=0.1, tri=0.1),
        "signed_nocost": dict(cmin=-0.4),
        "friend_weight_60": dict(w_fs=0.6),
        "bias_support": dict(bias=(0.15, 0.0)), "bias_challenge": dict(bias=(0.0, 0.15)),
        "noise_zero": dict(tau=1e-6),
        "over_zero": dict(over=0.0), "over_high": dict(over=1.0),
    }
    for nm, over in cases.items():
        s += 1
        P = preset("responsive", "full", "warm_moody", **over)
        ev = run_condition(P, s, R_eval=200)
        out[nm] = strip(ev)
        print("  variant", nm, "rule-fixed auc", [round(v, 4) for v in ev["_paired"]["rule_minus_fixed_auc"]], flush=True)
    json.dump(out, open(RES / "abm_variants.json", "w"), indent=1)
    return out


def exp_global():
    """Global sensitivity: Latin hypercube over 10 parameters; tuned policies from the main
    condition are applied unchanged; standardised rank-regression coefficients of the
    AUC difference (tuned rule - tuned fixed)."""
    main = json.load(open(RES / "abm_main.json"))["responsive|full|warm_moody"]["_tuned"]
    bf = ("fixed", tuple(main["fixed"]["params"])); br = ("rule", tuple(main["rule"]["params"]))
    ranges = {"pen": (0, 0.2), "eta_r": (0, 0.06), "eta_w": (0, 0.06), "eta_c": (0, 0.06), "tau": (0.02, 0.3),
              "p_stern": (0, 0.3), "zeta": (0, 2), "width": (0.04, 0.16), "trust0": (0.2, 1.0),
              "elder_s": (0.6, 1.0), "over": (0.0, 1.0)}
    rng = np.random.default_rng(SEED + 77)
    n = 150
    lhs = {}
    for k, (a, b) in ranges.items():
        perm = rng.permutation(n)
        lhs[k] = a + (b - a) * (perm + rng.random(n)) / n
    diffs = []
    for i in range(n):
        over = {k: float(lhs[k][i]) for k in ranges if k != "elder_s"}
        over["elder_base"] = (float(lhs["elder_s"][i]), 0.1)
        P = preset("responsive", "full", "warm_moody", **over)
        ev = evaluate(P, [bf, br], ["f", "r"], SEED + 3000 + i, R=60); o = ev.pop("_raw")
        diffs.append(float((o["auc"][1] - o["auc"][0]).mean()))
    X = np.column_stack([np.argsort(np.argsort(lhs[k])) for k in ranges]).astype(float)
    y = np.argsort(np.argsort(diffs)).astype(float)
    X = (X - X.mean(0)) / X.std(0); y = (y - y.mean()) / y.std()
    beta, *_ = np.linalg.lstsq(np.column_stack([np.ones(n), X]), y, rcond=None)
    r2 = 1 - ((y - np.column_stack([np.ones(n), X]) @ beta) ** 2).sum() / (y ** 2).sum()
    out = {"srrc": dict(zip(ranges, map(float, beta[1:]))), "r2": float(r2),
           "share_rule_wins": float(np.mean(np.array(diffs) > 0)), "n": n,
           "tuned_fixed": list(bf[1]), "tuned_rule": list(br[1])}
    json.dump(out, open(RES / "abm_global.json", "w"), indent=1)
    return out


def exp_pattern():
    """Independent empirical pattern (Martin et al., 2010): a second adult's support matters
    most when the primary caregiver's support is low. Steady elder with varying support;
    friend offers fixed moderate support (0.5, 0.2) or is absent."""
    out = []
    s = SEED + 1500
    for es in [0.3, 0.5, 0.7, 0.9]:
        s += 1
        P = preset("none", "full", "warm_steady", elder_base=(es, 0.4))
        ev = evaluate(P, [("fixed", (0.5, 0.2)), ("absent", None)], ["friend", "absent"], s, R=200)
        o = ev.pop("_raw")
        out.append({"elder_support": es, "auc_gain": paired(o, 0, 1, "auc"),
                    "stress_reduction": paired(o, 1, 0, "stress")})
    json.dump(out, open(RES / "abm_pattern.json", "w"), indent=1)
    return out


def exp_trust_decomposition():
    """How much of the rules' trust loss comes from misreading noise and how much from genuine
    role reversals on stern days: run the corrected and tuned rules with and without noise,
    and with and without stern days (one-sided trust model, as in the earlier version)."""
    main = json.load(open(RES / "abm_main.json"))
    out = {}
    s = SEED + 1700
    for trust, dev in [("onesided", "challenge_only"), ("responsive", "full")]:
        tuned = main[f"{trust}|{dev}|warm_moody"]["_tuned"]["rule"]["params"]
        specs = [("rule", (1.0, 0.1, 0.2, 1)), ("rule", tuple(tuned)), ("plain", None)]
        for tau, ps in [(0.15, 0.15), (1e-6, 0.15), (0.15, 0.0), (1e-6, 0.0)]:
            s += 1
            P = preset(trust, dev, "warm_moody", tau=tau, p_stern=ps)
            ev = evaluate(P, specs, ["corrected", "tuned_rule", "plain"], s, R=200); ev.pop("_raw")
            out[f"{trust}|tau={tau:g}|stern={ps:g}"] = ev
    json.dump(out, open(RES / "abm_trustdecomp.json", "w"), indent=1)
    return out


def exp_finegrid():
    """Sensitivity to the fixed family's grid resolution: 61 x 61 stances (step 0.025)."""
    out = {}
    s = SEED + 2600
    fg = np.round(np.linspace(0, 1.5, 61), 4)
    for trust in ["responsive", "contingent"]:
        s += 1
        P = preset(trust, "full", "warm_moody")
        R = 20
        noise = make_noise(R, P["T"], s)
        fspecs = [("fixed", (a, b)) for a in fg for b in fg]
        o = reshape(simulate(P, units_from(fspecs, R), noise), len(fspecs), R)
        bf = fspecs[int(np.argmax(o["auc"].mean(1)))]
        _, br, _ = tune(P, s)
        ev = evaluate(P, [bf, br], ["f", "r"], s + 10_000, R=200); oo = ev.pop("_raw")
        out[trust] = {"fine_fixed": list(map(float, bf[1])), "rule": list(map(float, br[1])),
                      "diff_auc": paired(oo, 1, 0, "auc"), "n_fixed": len(fspecs)}
    json.dump(out, open(RES / "abm_finegrid.json", "w"), indent=1)
    return out


def exp_global_retuned():
    """Global sensitivity with both families re-tuned in every draw (reduced grids)."""
    ranges = {"pen": (0, 0.2), "eta_r": (0, 0.06), "eta_w": (0, 0.06), "eta_c": (0, 0.06), "tau": (0.02, 0.6),
              "p_stern": (0, 0.3), "zeta": (0, 2), "width": (0.04, 0.16), "trust0": (0.2, 1.0),
              "elder_s": (0.6, 1.0), "over": (0.0, 2.0)}
    out = {}
    for form in ["helpful", "contingent"]:
        rng = np.random.default_rng(SEED + (88 if form == "helpful" else 89))
        n = 300
        lhs = {k: a + (b - a) * (rng.permutation(n) + rng.random(n)) / n for k, (a, b) in ranges.items()}
        diffs, lo, hi = [], [], []
        for i in range(n):
            over = {k: float(lhs[k][i]) for k in ranges if k != "elder_s"}
            over["elder_base"] = (float(lhs["elder_s"][i]), 0.1)
            P = preset("responsive", "full", "warm_moody", resp_form=form, **over)
            bf, br, _ = tune(P, SEED + 4000 + i + (0 if form == "helpful" else 1000), R=12, small=True)
            ev = evaluate(P, [bf, br], ["f", "r"], SEED + 6000 + i + (0 if form == "helpful" else 1000), R=60)
            o = ev.pop("_raw")
            d = paired(o, 1, 0, "auc"); diffs.append(d[0]); lo.append(d[1]); hi.append(d[2])
        X = np.column_stack([np.argsort(np.argsort(lhs[k])) for k in ranges]).astype(float)
        y = np.argsort(np.argsort(diffs)).astype(float)
        X = (X - X.mean(0)) / X.std(0); y = (y - y.mean()) / y.std()
        A = np.column_stack([np.ones(n), X]); beta, *_ = np.linalg.lstsq(A, y, rcond=None)
        r2 = 1 - ((y - A @ beta) ** 2).sum() / (y ** 2).sum()
        d = np.array(diffs)
        out[form] = {"srrc": dict(zip(ranges, map(float, beta[1:]))), "r2": float(r2), "n": n,
                     "mean_diff": float(d.mean()), "median_diff": float(np.median(d)),
                     "share_rule_sig": float(np.mean(np.array(lo) > 0)), "share_fixed_sig": float(np.mean(np.array(hi) < 0)),
                     "share_rule_wins": float(np.mean(d > 0))}
    json.dump(out, open(RES / "abm_global_retuned.json", "w"), indent=1)
    return out


def exp_crowd_abm():
    """Proposition 6 in the agent-based setting: n helpers read the residual left by a moody elder and a
    steady parent with private noise and apply the level rule, either as if alone (each supplies the mean
    and the full calibrated gain) or aware (each supplies 1/n of the mean and the shared-optimal gain).
    No trust dynamics; common random numbers across all cells."""
    out = []
    R, T = 200, 600
    rng = np.random.default_rng(SEED + 2900)
    stern_u = rng.random((R, T)); en = rng.standard_normal((R, T, 2)); setb = rng.random((R, T)) < 0.05
    obs_noise = rng.standard_normal((R, T, 4, 2))
    parent = np.array([0.25, 0.35])
    for tau in [0.15, 0.4]:
        for n in [0, 1, 2, 3, 4]:
            for aware in [False, True]:
                if n <= 1 and aware:
                    continue
                z = np.full(R, 0.5); q = np.full(R, 0.2)
                mh = np.tile([0.3, 0.5], (R, 1)); s2 = np.full((R, 2), 0.1)
                loss = np.zeros(R); auc = np.zeros(R); stress = np.zeros(R)
                for t in range(T):
                    s_star = 0.4 + z; c_star = 0.3 + 0.9 * q
                    stern = stern_u[:, t] < 0.15
                    se = np.where(stern, 0.2, 0.55) + 0.1 * en[:, t, 0] + parent[0]
                    ce = np.where(stern, 0.9, 0.05) + 0.1 * en[:, t, 1] + parent[1]
                    r = np.stack([s_star - se, c_star - ce], 1)
                    Y = r[:, None, :] + tau * obs_noise[:, t, :max(n, 1), :]
                    if n == 0:
                        k = np.zeros_like(s2); base = np.zeros_like(mh)
                    elif aware:
                        k = s2 / (n * s2 + tau ** 2); base = mh / n
                    else:
                        k = s2 / (s2 + tau ** 2); base = mh
                    X = np.clip(base[:, None, :] + k[:, None, :] * (Y - mh[:, None, :]), 0, 1.5)
                    tot = X.sum(1) if n > 0 else np.zeros((R, 2))
                    S = se + tot[:, 0]; C = ce + tot[:, 1]
                    loss += (S - s_star) ** 2 + (C - c_star) ** 2
                    ybar = Y.mean(1); dev = ybar - mh
                    mh = 0.95 * mh + 0.05 * ybar
                    s2 = np.maximum(0.95 * s2 + 0.05 * (dev ** 2 - tau ** 2 / max(n, 1)), 1e-3)
                    wq = np.exp(-((C - c_star) ** 2) / 0.08)
                    fs_ = np.minimum(S / s_star, 1.0) * np.exp(-0.5 * np.maximum(S - s_star, 0)); fz = 1 / (1 + z)
                    q = np.clip(q + 0.02 * wq * (1 - q) * fs_ * fz - 0.004 * q, 0, 1); auc += q
                    z = np.clip(0.85 * z + 0.15 * (np.maximum(s_star - S, 0) + np.maximum(C - c_star, 0))
                                + 0.3 * setb[:, t], 0, 2); stress += z
                out.append({"tau": tau, "n": n, "aware": aware, "loss": ci(loss / T), "auc": ci(auc / T),
                            "stress": ci(stress / T)})
    json.dump(out, open(RES / "abm_crowd.json", "w"), indent=1)
    return out


# ----------------------------------------------------------------------------
# multi-agent scenario: parent + elder sibling (adaptive correctors) + friend
# ----------------------------------------------------------------------------
def simulate_multi(P, n_adapt, aware, k0, lam, R, T, seed, bounds=(0.0, 1.2), record_split=False,
                   anchors=((0.25, 0.35), (0.55, 0.05))):
    """Caregivers start at personal styles (parent firm, elder warm) and, when adaptive, follow
    x <- clip(x + k (e + eps) - lam (x - a)) on their own noisy reading of the unmet need e.
    n_adapt: 1 = friend only adapts; 2 = both caregivers adapt, friend fixed at (0.3,0.3);
             3 = both caregivers and the friend adapt. aware: gains divided by n_adapt."""
    rng = np.random.default_rng(seed)
    a = np.array(anchors, float)                          # parent (busy), elder (warm) default styles
    x = np.tile(a, (R, 1, 1)).astype(float)               # (R, 2 caregivers, 2 axes)
    xf = np.full((R, 2), 0.3)
    z = np.full(R, 0.5); q = np.full(R, 0.2); trust = np.full(R, 0.5)
    k = k0 / n_adapt if aware else k0
    loss = np.zeros(R); auc = np.zeros(R); stress = np.zeros(R); osc = np.zeros(R)
    e_prev = np.zeros((R, 2))
    splits = []
    for t in range(T):
        s_star = 0.4 + z; c_star = 0.3 + 0.9 * q
        need = np.stack([s_star, c_star], 1)
        supply_cg = x.sum(1)
        S = supply_cg[:, 0] + xf[:, 0]; C = supply_cg[:, 1] + trust * xf[:, 1]
        e = need - np.stack([S, C], 1)
        loss += (e ** 2).sum(1)
        osc += ((np.sign(e[:, 1]) != np.sign(e_prev[:, 1])) & (np.abs(e[:, 1]) > 0.05))
        e_prev = e
        wq = np.exp(-((C - c_star) ** 2) / 0.08)
        fs_ = np.minimum(S / s_star, 1.0) * np.exp(-P["over"] * np.maximum(S - s_star, 0)); fz = 1 / (1 + z)
        q = np.clip(q + 0.02 * wq * (1 - q) * fs_ * fz - 0.004 * q, 0, 1); auc += q
        z = np.clip(0.85 * z + 0.15 * (np.maximum(e[:, 0], 0) + np.maximum(-e[:, 1], 0))
                    + 0.3 * (rng.random(R) < 0.05), 0, 2); stress += z
        # adaptation
        if n_adapt >= 2:
            eps = P["tau"] * rng.standard_normal((R, 2, 2))
            x = np.clip(x + k * (e[:, None, :] + eps) - lam * (x - a[None]), bounds[0], bounds[1])
        if n_adapt in (1, 3):
            epsf = P["tau"] * rng.standard_normal((R, 2))
            xf_new = np.clip(xf + k * (e + epsf), bounds[0], bounds[1])
            dl1 = np.abs(xf_new - xf).sum(1)
            resp = np.clip(1 - (e ** 2).sum(1) / ((e ** 2).sum(1) + 0.05), 0, 1)
            trust = np.clip(trust + 0.03 * xf_new[:, 0] * (1 - trust) + 0.03 * resp * (1 - trust)
                            - 0.05 * dl1 * trust, 0, 1)
            xf = xf_new
        if record_split and t % 50 == 49:
            splits.append((x[:, 0, :] - x[:, 1, :]).sum(1).copy())
    res = {"loss": ci(loss / T), "auc": ci(auc / T), "stress": ci(stress / T), "osc": ci(osc / T)}
    if record_split:
        tot = x.sum(1); share = np.where(tot > 1e-6, x[:, 0, :] / np.maximum(tot, 1e-6), 0.5)  # parent's share per axis
        res["share_extreme"] = float(np.mean((share < 0.1) | (share > 0.9)))
        res["share_central"] = float(np.mean((share > 0.4) & (share < 0.6)))
        res["share_hist"] = np.histogram(share.ravel(), bins=10, range=(0, 1))[0].tolist()
    if record_split:
        res["split_path_absmean"] = [float(np.abs(sp).mean()) for sp in splits]
    return res


def exp_multi():
    P = dict(BASE)
    out = {"crowding": [], "drift": {}}
    s = SEED + 2000
    for n_adapt, aware, k0 in product([1, 2, 3], [False, True], [0.3, 0.6, 1.0]):
        if n_adapt == 1 and aware:
            continue
        r = simulate_multi(P, n_adapt, aware, k0, lam=0.0, R=200, T=600, seed=SEED + 2000)   # same draws in every cell
        out["crowding"].append({"n_adapt": n_adapt, "aware": aware, "k0": k0, **r})
    for lam in [0.0, 0.02]:
        s += 1
        # both caregivers start from the same default style, so any divergence is drift
        r = simulate_multi(P, 2, True, 0.3, lam=lam, R=400, T=3000, seed=s, record_split=True,
                           anchors=((0.4, 0.4), (0.4, 0.4)))
        out["drift"][str(lam)] = r
    json.dump(out, open(RES / "abm_multi.json", "w"), indent=1)
    return out


# ----------------------------------------------------------------------------
# figures
# ----------------------------------------------------------------------------
def figures():
    main = json.load(open(RES / "abm_main.json")); fronts = json.load(open(RES / "abm_fronts.json"))
    maps = json.load(open(RES / "abm_maps.json")); multi = json.load(open(RES / "abm_multi.json"))
    # Fig 1: trade-off fronts (loss vs competence AUC) for the two families, three trust models
    fig, axs = plt.subplots(1, 3, figsize=(8.4, 2.7), sharey=True)
    for ax, key, ttl in zip(axs, ["none|full|warm_moody", "onesided|challenge_only|warm_moody", "responsive|full|warm_moody"],
                            ["additive (no trust)", "earlier model: one-sided trust,\nchallenge-only growth", "main model: responsive trust,\nsupport and stress matter"]):
        f = fronts[key]
        ax.scatter(f["fixed"]["loss"], f["fixed"]["auc"], s=4, alpha=.5, label="fixed stances")
        ax.scatter(f["rule"]["loss"], f["rule"]["auc"], s=6, alpha=.7, marker="^", label="middle-cop rules")
        ax.set_title(ttl, fontsize=7); ax.set_xlabel("mean unmet-need loss"); ax.set_xlim(0, 1.6)
    axs[0].set_ylabel("competence (mean over run)"); axs[0].legend(frameon=False, fontsize=6)
    fig.savefig(FIG / "abm_fronts.pdf"); plt.close(fig)
    # Fig 2: winner map penalty x responsiveness reward
    pr = maps["pen_resp"]; pens = sorted({d["pen"] for d in pr}); ers = sorted({d["eta_r"] for d in pr})
    M = np.array([[next(d for d in pr if d["pen"] == p and d["eta_r"] == e)["diff_auc"][0] for e in ers] for p in pens])
    fig, ax = plt.subplots(figsize=(3.6, 2.8))
    lim = np.abs(M).max()
    im = ax.imshow(M, cmap="RdBu", vmin=-lim, vmax=lim, origin="lower", aspect="auto")
    ax.set_xticks(range(len(ers)), [f"{e:g}" for e in ers]); ax.set_yticks(range(len(pens)), [f"{p:g}" for p in pens])
    ax.set_xlabel("trust reward for responsiveness"); ax.set_ylabel("trust penalty for stance change")
    for i in range(len(pens)):
        for j in range(len(ers)):
            d = next(dd for dd in pr if dd["pen"] == pens[i] and dd["eta_r"] == ers[j])["diff_auc"]
            sig = "*" if (d[1] > 0 or d[2] < 0) else ""
            ax.text(j, i, f"{d[0]:+.3f}{sig}", ha="center", va="center", fontsize=6)
    fig.colorbar(im, ax=ax, label="competence: tuned rule − tuned fixed")
    fig.savefig(FIG / "abm_map.pdf"); plt.close(fig)
    # Fig 3: multi-agent crowding and drift
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.7))
    ax = axs[0]
    for aware, st in [(False, "-o"), (True, "--s")]:
        for k0, col in zip([0.3, 0.6, 1.0], ["C0", "C1", "C2"]):
            pts = [c for c in multi["crowding"] if c["k0"] == k0 and (c["aware"] == aware or c["n_adapt"] == 1)]
            pts = sorted(pts, key=lambda c: c["n_adapt"])
            ax.plot([c["n_adapt"] for c in pts], [c["loss"][0] for c in pts], st, color=col, ms=3,
                    label=f"k={k0}, {'aware' if aware else 'as if alone'}")
    ax.set_xticks([1, 2, 3]); ax.set_xlabel("number of adaptive agents"); ax.set_ylabel("mean unmet-need loss")
    ax.legend(frameon=False, fontsize=5.5)
    ax = axs[1]
    for lam, col in [("0.0", "C3"), ("0.02", "C0")]:
        y = multi["drift"][lam]["split_path_absmean"]
        ax.plot(np.arange(1, len(y) + 1) * 50, y, color=col, label=f"personal default λ={lam}")
    ax.set_xlabel("period"); ax.set_ylabel("mean |role split|"); ax.legend(frameon=False, fontsize=6)
    fig.savefig(FIG / "abm_multi.pdf"); plt.close(fig)
    # Fig 4: elder 2x2 under main model (tuned families)
    fig, ax = plt.subplots(figsize=(4.4, 2.6))
    els = list(ELDERS); w = 0.38
    for j, pol in enumerate(["tuned_fixed", "tuned_rule"]):
        vals = [main[f"responsive|full|{e}"][pol]["auc"] for e in els]
        ax.bar(np.arange(4) + (j - .5) * w, [v[0] for v in vals], w, yerr=[v[0] - v[1] for v in vals], capsize=2,
               label=pol.replace("_", " "))
    ax.set_xticks(range(4), [e.replace("_", "\n") for e in els]); ax.set_ylabel("competence (mean over run)")
    ax.set_ylim(0.3, None); ax.legend(frameon=False, fontsize=6)
    fig.savefig(FIG / "abm_elders.pdf"); plt.close(fig)


if __name__ == "__main__":
    t0 = time.time()
    for nm, fn in [("main", exp_main), ("maps", exp_maps), ("variants", exp_variants), ("global", exp_global),
                   ("pattern", exp_pattern), ("trustdecomp", exp_trust_decomposition), ("multi", exp_multi),
                   ("finegrid", exp_finegrid), ("global_retuned", exp_global_retuned), ("crowd", exp_crowd_abm)]:
        print("running", nm, flush=True)
        fn()
        print(f"  done {nm} at {time.time() - t0:.0f}s", flush=True)
    figures()
    print("all done", f"{time.time() - t0:.0f}s")

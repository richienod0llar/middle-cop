"""
Middle Cop simulation suite.

Each experiment checks one formal proposition numerically (A-F, H, I) or probes
a richer agent-based scenario that relaxes the model's assumptions (G).

Notation (matches the paper):
  theta_t : target's need, a point in stance space (support, challenge)
  b_t     : total stance supplied by co-actors (e.g., the elder sibling)
  x_t     : stance supplied by the focal agent (the friend)
  r_t     : residual = theta_t - b_t (what is missing)
  loss    : ||theta_t - b_t - x_t||^2

Run:  .venv/bin/python mc_sim.py         (writes results/ and figures/)
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
FIG = ROOT / "figures"
RES.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

SEED = 20261220
REPS = 200          # replications per cell
T = 2000            # periods per replication

plt.rcParams.update({"font.size": 9, "figure.dpi": 150, "savefig.bbox": "tight"})


def ci95(a: np.ndarray) -> tuple[float, float, float]:
    a = np.asarray(a, float)
    m = a.mean()
    h = 1.96 * a.std(ddof=1) / math.sqrt(len(a))
    return float(m), float(m - h), float(m + h)


# ---------------------------------------------------------------------------
# A. Value of the middle cop = tr Cov(r); dependence on co-actor correlation
# ---------------------------------------------------------------------------
def exp_A(rng):
    """theta ~ N(mu, s^2 I); co-actor b = m_b + gamma (theta - mu) + eta."""
    mu = np.array([1.0, 1.0])
    sigma, sig_eta = 1.0, 0.5
    m_b = np.array([1.2, 0.2])          # warm elder sibling: lots of support, little challenge
    gammas = np.linspace(-1.0, 2.0, 13)
    out = []
    for g in gammas:
        losses = {k: [] for k in ["good", "bad", "best_fixed", "random_switch", "middle"]}
        for _ in range(REPS):
            th = mu + sigma * rng.standard_normal((T, 2))
            b = m_b + g * (th - mu) + sig_eta * rng.standard_normal((T, 2))
            r = th - b
            pol = {
                "good": np.array([0.8, 0.0]),
                "bad": np.array([0.0, 0.8]),
                "best_fixed": mu - m_b,      # E[r]
            }
            for k, x in pol.items():
                losses[k].append(np.mean(np.sum((r - x) ** 2, axis=1)))
            coin = rng.random(T) < 0.5                       # switches without reading the room
            xr = np.where(coin[:, None], pol["good"], pol["bad"])
            losses["random_switch"].append(np.mean(np.sum((r - xr) ** 2, axis=1)))
            losses["middle"].append(0.0)
        analytic = 2 * ((1 - g) ** 2 * sigma**2 + sig_eta**2)
        out.append({"gamma": float(g), "analytic_best_fixed": analytic,
                    **{k: ci95(v) for k, v in losses.items()}})
    json.dump(out, open(RES / "A_value_vs_correlation.json", "w"), indent=1)

    fig, ax = plt.subplots(figsize=(4.2, 3))
    gs = [o["gamma"] for o in out]
    for k, lab, st in [("good", "fixed good cop", "-o"), ("bad", "fixed bad cop", "-s"),
                       ("best_fixed", "best fixed blend", "-^"), ("random_switch", "random switcher", ":x")]:
        ax.plot(gs, [o[k][0] for o in out], st, ms=3, label=lab)
    ax.plot(gs, [o["analytic_best_fixed"] for o in out], "k--", lw=1, label=r"theory: tr Cov$(r)$")
    ax.axhline(0, color="C3", lw=1.5, label="middle cop")
    ax.set_xlabel(r"co-actor tracking of need, $\gamma$")
    ax.set_ylabel("mean loss")
    ax.legend(frameon=False, fontsize=7)
    fig.savefig(FIG / "A_value_vs_correlation.pdf")
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# B. Noisy diagnosis: optimal shrinkage vs naive full reaction vs fixed
# ---------------------------------------------------------------------------
def exp_B(rng):
    sigma = 1.0
    ratios = np.array([0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0])  # tau / sigma
    out = []
    for q in ratios:
        tau = q * sigma
        kstar = sigma**2 / (sigma**2 + tau**2)
        L = {k: [] for k in ["fixed", "naive", "shrink"]}
        for _ in range(REPS):
            r = sigma * rng.standard_normal(T)            # residual, mean 0 wlog
            y = r + tau * rng.standard_normal(T)          # noisy reading
            L["fixed"].append(np.mean(r**2))
            L["naive"].append(np.mean((r - y) ** 2))
            L["shrink"].append(np.mean((r - kstar * y) ** 2))
        out.append({"tau_over_sigma": float(q), "kstar": kstar,
                    "analytic": {"fixed": sigma**2, "naive": tau**2,
                                 "shrink": sigma**2 * tau**2 / (sigma**2 + tau**2)},
                    **{k: ci95(v) for k, v in L.items()}})
    json.dump(out, open(RES / "B_noisy_diagnosis.json", "w"), indent=1)

    fig, ax = plt.subplots(figsize=(4.2, 3))
    xs = [o["tau_over_sigma"] for o in out]
    ax.plot(xs, [o["fixed"][0] for o in out], "-^", ms=3, label="best fixed cop")
    ax.plot(xs, [o["naive"][0] for o in out], "-o", ms=3, label="naive middle cop ($k=1$)")
    ax.plot(xs, [o["shrink"][0] for o in out], "-s", ms=3, label="calibrated middle cop ($k^*$)")
    ax.plot(xs, [o["analytic"]["shrink"] for o in out], "k--", lw=1, label="theory")
    ax.set_ylim(0, 2.2)
    ax.set_xlabel(r"diagnostic noise / situational variability, $\tau/\sigma$")
    ax.set_ylabel("mean loss")
    ax.legend(frameon=False, fontsize=7)
    fig.savefig(FIG / "B_noisy_diagnosis.pdf")
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# C. Too many middle cops: n simultaneous adaptive agents with gain k
# ---------------------------------------------------------------------------
def run_C(rng, n, k, q=0.1, T_=T, mode="simultaneous", theta0=1.0):
    """Need follows a random walk with step sd sqrt(q). Each adaptive agent
    updates x_i <- x_i + k * e_t (simultaneous) or in turn (sequential)."""
    theta = theta0
    x = np.zeros(n)
    e_hist = np.empty(T_)
    for t in range(T_):
        e = theta - x.sum()
        e_hist[t] = e
        if mode == "simultaneous":
            x += k * e
        elif mode == "sequential":          # Gauss-Seidel: each sees the latest residual
            for i in range(n):
                x[i] += k * (theta - x.sum())
        theta += math.sqrt(q) * rng.standard_normal()
    return e_hist


def exp_C(rng):
    q = 0.1
    res = {"traj": {}, "sweep": []}
    # trajectories, static need (q=0), full best response k=1
    for n in [1, 2, 3]:
        res["traj"][f"n{n}"] = run_C(rng, n, 1.0, q=0.0, T_=12).tolist()
    res["traj"]["n2_seq"] = run_C(rng, 2, 1.0, q=0.0, T_=12, mode="sequential").tolist()
    # steady-state MSE vs n*k
    for n in [1, 2, 3, 4]:
        for nk in np.round(np.arange(0.1, 2.0, 0.1), 2):
            k = nk / n
            mses = [np.mean(run_C(rng, n, k, q=q, T_=600)[100:] ** 2) for _ in range(60)]
            a = 1 - nk
            res["sweep"].append({"n": n, "nk": float(nk), "k": k, "mse": ci95(mses),
                                 "analytic": q / (1 - a * a)})
    # each agent best-responds fully (k=1) -> unstable for n>=2; fixes
    fixes = {}
    for n in [1, 2, 3, 4]:
        sims = {"naive_k1": [], "share_k1n": [], "sequential_k1": []}
        for _ in range(60):
            for lab, kk, md in [("naive_k1", 1.0, "simultaneous"), ("share_k1n", 1.0 / n, "simultaneous"),
                                ("sequential_k1", 1.0, "sequential")]:
                e = run_C(rng, n, kk, q=q, T_=200, mode=md)
                m = float(np.mean(e[50:] ** 2))
                sims[lab].append(min(m, 1e12))
        fixes[n] = {lab: [float(np.median(v)), float(np.percentile(v, 90))] for lab, v in sims.items()}
    res["fixes_median_p90"] = fixes
    json.dump(res, open(RES / "C_too_many_middle_cops.json", "w"), indent=1)

    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.9))
    ax = axs[0]
    for key, lab, st in [("n1", "1 middle cop", "-o"), ("n2", "2 middle cops", "-s"),
                         ("n3", "3 middle cops", "-^"), ("n2_seq", "2, taking turns", "--d")]:
        ax.plot(res["traj"][key], st, ms=3, label=lab)
    ax.set_ylim(-9, 9)
    ax.axhline(0, color="grey", lw=.6)
    ax.set_xlabel("period")
    ax.set_ylabel(r"unmet need $e_t$")
    ax.legend(frameon=False, fontsize=7)
    ax.set_title("full best response ($k=1$), fixed need", fontsize=8)
    ax = axs[1]
    for n in [1, 2, 3, 4]:
        pts = [s for s in res["sweep"] if s["n"] == n]
        ax.plot([p["nk"] for p in pts], [p["mse"][0] for p in pts], "o", ms=3, label=f"n={n}")
    grid = np.linspace(0.05, 1.95, 200)
    ax.plot(grid, q / (1 - (1 - grid) ** 2), "k--", lw=1, label="theory")
    ax.set_yscale("log")
    ax.set_xlabel(r"total gain $nk$")
    ax.set_ylabel("steady-state loss")
    ax.legend(frameon=False, fontsize=7)
    ax.set_title("drifting need: loss depends only on $nk$", fontsize=8)
    fig.savefig(FIG / "C_too_many_middle_cops.pdf")
    plt.close(fig)
    return res


# ---------------------------------------------------------------------------
# D. Requisite variety: K-mode middle cop (quantised stance) vs Lloyd-Max bound
# ---------------------------------------------------------------------------
def lloyd_max(samples, K, iters=200):
    lv = np.quantile(samples, (np.arange(K) + 0.5) / K)
    for _ in range(iters):
        edges = (lv[:-1] + lv[1:]) / 2
        idx = np.searchsorted(edges, samples)
        lv = np.array([samples[idx == j].mean() for j in range(K)])
    edges = (lv[:-1] + lv[1:]) / 2
    idx = np.searchsorted(edges, samples)
    return lv, float(np.mean((samples - lv[idx]) ** 2))


def exp_D(rng):
    s = rng.standard_normal(400_000)
    known = {1: 1.0, 2: 1 - 2 / math.pi, 3: 0.19017, 4: 0.11748}   # Max (1960), unit-variance Gaussian
    out = []
    for K in [1, 2, 3, 4, 6, 8]:
        lv, d = lloyd_max(s, K)
        out.append({"K": K, "levels": lv.tolist(), "distortion": d, "known": known.get(K)})
    json.dump(out, open(RES / "D_requisite_variety.json", "w"), indent=1)
    return out


# ---------------------------------------------------------------------------
# E. Switching cost -> band of inaction (hysteresis)
# ---------------------------------------------------------------------------
def run_E(rng, u, c, rho, a=1.0, T_=T):
    """Binary stance x in {-a,+a}; scalar residual AR(1) with persistence rho,
    stationary variance 1. Switch only when the residual crosses +/- u."""
    r = 0.0
    x = a
    cost = 0.0
    sd = math.sqrt(1 - rho**2)
    for _ in range(T_):
        r = rho * r + sd * rng.standard_normal()
        if x < 0 and r > u:
            x = a; cost += c
        elif x > 0 and r < -u:
            x = -a; cost += c
        cost += (r - x) ** 2
    return cost / T_


def exp_E(rng):
    out = []
    us = np.round(np.arange(0.0, 2.51, 0.1), 2)
    for rho in [0.5, 0.9]:
        for c in [0.0, 0.5, 2.0, 5.0]:
            vals = [np.mean([run_E(rng, u, c, rho, T_=1500) for _ in range(40)]) for u in us]
            fixed = 1 + 1.0  # E(r - a)^2 with E r = 0, Var r = 1, a = 1
            j = int(np.argmin(vals))
            out.append({"rho": rho, "c": c, "u_grid": us.tolist(), "cost": [float(v) for v in vals],
                        "u_star": float(us[j]), "min_cost": float(vals[j]), "fixed_cost": fixed,
                        "heuristic_threshold": c * (1 - rho) / 4})
    json.dump(out, open(RES / "E_switching_cost.json", "w"), indent=1)

    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=True)
    for ax, rho in zip(axs, [0.5, 0.9]):
        for o in [o for o in out if o["rho"] == rho]:
            ax.plot(o["u_grid"], o["cost"], label=f"c={o['c']}")
            ax.plot(o["u_star"], o["min_cost"], "k.", ms=5)
        ax.axhline(2.0, color="grey", ls=":", lw=1, label="fixed cop")
        ax.set_title(rf"persistence $\rho={rho}$", fontsize=8)
        ax.set_xlabel("switching threshold $u$")
    axs[0].set_ylabel("mean loss + switching cost")
    axs[1].legend(frameon=False, fontsize=7)
    fig.savefig(FIG / "E_switching_cost.pdf")
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# F. Learning: online gradient middle cop; static regret
# ---------------------------------------------------------------------------
def exp_F(rng):
    """Agent does not see r_t before acting; afterwards it sees the realised
    shortfall (gradient). OGD with eta_t = 1/t (strongly convex quadratic)."""
    Ts = [100, 300, 1000, 3000, 10000]
    out = {"static": []}
    for TT in Ts:
        regs = []
        for _ in range(60):
            mu = rng.uniform(-2, 2, size=2)
            r = mu + rng.standard_normal((TT, 2))
            x = np.zeros(2)
            loss = 0.0
            for t in range(TT):
                loss += np.sum((r[t] - x) ** 2)
                x = x + (1.0 / (t + 1)) * (r[t] - x)      # = running mean; grad step with eta=1/(2(t+1))*2
            best_fixed = np.sum((r - r.mean(0)) ** 2)
            regs.append(loss - best_fixed)
        out["static"].append({"T": TT, "regret": ci95(regs), "log_T": math.log(TT)})
    json.dump(out, open(RES / "F_learning.json", "w"), indent=1)
    return out

# ---------------------------------------------------------------------------
# G. Agent-based sibling scenario (relaxes additivity, adds trust/standing)
# ---------------------------------------------------------------------------
# Policies for the friend:
#   good / bad / blend : fixed stances; best_fixed: lowest-loss fixed stance by grid search
#   random    : switches between good and bad cop at random (variability without diagnosis)
#   matched_input : same total amount as naive_mc, split evenly (input without complementing)
#   naive_mc  : supplies the observed residual (gain 1, no smoothing, no floor)
#   wise_mc   : naive_mc + three corrections suggested by the propositions, with
#               illustrative parameters set a priori (not derived): a calibrated gain
#               around a running estimate (P4), a band of inaction (P8), and with trust
#               a warmth floor and an aim at effective challenge. The rule was revised
#               once during development after an earlier version performed poorly.
G_TAU = 0.15            # friend's observation noise (sd)


def run_G(rng, policy, T_=600, standing=True, switch_pen=0.05, eta_s=0.03, band=0.1, elder="warm",
          trust0=0.5, fixed_x=None):
    """Younger sibling (target) with stress z and competence q.
    Need: support s* = 0.4 + z ; challenge c* = 0.3 + 0.9 q (more able -> more stretch).
    Elder sibling: warm, occasionally stern (mood). Friend chooses (s_f, c_f).
    With standing, the friend's challenge lands in proportion to trust; trust grows
    with warmth given and shrinks with abrupt stance changes."""
    z, q, trust = 0.5, 0.2, trust0
    FIXED = {"good": np.array([0.8, 0.0]), "bad": np.array([0.0, 0.8]), "blend": np.array([0.4, 0.4])}
    if policy == "best_fixed":
        FIXED["best_fixed"] = np.asarray(fixed_x, float)
    # fixed policies start at their own stance (no spurious switch in period 0)
    x_prev = FIXED[policy].copy() if policy in FIXED else np.array([0.4, 0.4])
    m_hat = np.array([0.0, 0.5])           # running estimate of the residual
    s2_hat = np.array([0.1, 0.1])          # running estimate of residual variance
    tot_gap = 0.0
    n_switch = 0
    stance = []
    for t in range(T_):
        s_star = 0.4 + z
        c_star = 0.3 + 0.9 * q
        if elder == "warm":                  # warm, occasionally stern
            stern = rng.random() < 0.15
            s_e = (0.2 if stern else 0.9) + 0.1 * rng.standard_normal()
            c_e = (0.9 if stern else 0.1) + 0.1 * rng.standard_normal()
        else:                                # "balanced": authoritative, steady
            s_e = 0.55 + 0.1 * rng.standard_normal()
            c_e = 0.55 + 0.1 * rng.standard_normal()
        obs = np.array([s_star - s_e, c_star - c_e]) + G_TAU * rng.standard_normal(2)
        if policy in FIXED:
            x = FIXED[policy]
        elif policy == "random":                 # variability without diagnosis
            x = np.array([0.8, 0.0]) if rng.random() < 0.5 else np.array([0.0, 0.8])
        elif policy == "matched_input":          # same amount as naive_mc, not complementary
            mag = np.clip(obs, 0, 1.2).sum()
            x = np.array([mag / 2, mag / 2])
        elif policy == "naive_mc":
            x = np.clip(obs, 0, 1.2)
        elif policy == "wise_mc":
            k = s2_hat / (s2_hat + G_TAU**2)                 # P4 calibrated gain
            target = m_hat + k * (obs - m_hat)
            if standing:
                target[1] = target[1] / max(trust, 0.5)      # aim at effective challenge
                target[0] = max(target[0], 0.2)              # warmth floor (banked standing)
            target = np.clip(target, 0, 1.2)
            u = band                                         # P7 band of inaction
            x = np.where(np.abs(target - x_prev) > u, target, x_prev)
        else:
            raise ValueError(policy)
        # learning the residual's moments (used by wise_mc only)
        dev = obs - m_hat                                 # deviation from the previous estimate
        m_hat = 0.95 * m_hat + 0.05 * obs
        s2_hat = np.maximum(0.95 * s2_hat + 0.05 * (dev ** 2 - G_TAU**2), 1e-3)
        eff_c = trust * x[1] if standing else x[1]
        S, C = s_e + x[0], c_e + eff_c
        tot_gap += (S - s_star) ** 2 + (C - c_star) ** 2
        dq = 0.02 * math.exp(-((C - c_star) ** 2) / 0.08) * (1 - q) - 0.004 * q   # ZPD-style growth
        q = min(max(q + dq, 0), 1)
        z = 0.85 * z + 0.15 * (max(s_star - S, 0) + max(C - c_star, 0)) \
            + 0.3 * (rng.random() < 0.05)                                     # occasional setbacks
        z = min(max(z, 0), 2)
        dx = np.abs(x - x_prev).sum()
        n_switch += dx > 0.3
        if standing:
            trust += eta_s * x[0] * (1 - trust) - switch_pen * dx * trust
            trust = min(max(trust, 0), 1)
        x_prev = x
        stance.append(x)
    stance = np.array(stance)
    return {"gap": tot_gap / T_, "final_q": q, "trust": trust,
            "mean_stance": stance.mean(0).tolist(), "switch_rate": n_switch / T_}


def best_fixed_stance(rng, standing, elder="warm", reps=30, trust0=0.5):
    """Oracle benchmark: the fixed stance with the lowest mean loss, by grid search."""
    grid = np.round(np.arange(0.0, 1.21, 0.1), 2)
    best, best_loss = None, np.inf
    for s_ in grid:
        for c_ in grid:
            L = np.mean([run_G(rng, "best_fixed", standing=standing, elder=elder, trust0=trust0,
                               fixed_x=(s_, c_), T_=300)["gap"] for _ in range(reps)])
            if L < best_loss:
                best, best_loss = (float(s_), float(c_)), L
    return best


def exp_G(rng):
    pols = ["good", "bad", "blend", "best_fixed", "random", "naive_mc", "wise_mc"]
    out = {"main": {}, "sensitivity": [], "best_fixed_stance": {}}
    for st in [False, True]:
        out["best_fixed_stance"]["standing" if st else "nostanding"] = best_fixed_stance(rng, st)
    for standing in [False, True]:
        for pol in pols:
            bf = out["best_fixed_stance"]["standing" if standing else "nostanding"]
            runs = [run_G(rng, pol, standing=standing, fixed_x=bf) for _ in range(REPS)]
            out["main"][f"{'standing' if standing else 'nostanding'}_{pol}"] = {
                "gap": ci95([r["gap"] for r in runs]),
                "final_competence": ci95([r["final_q"] for r in runs]),
                "final_trust": ci95([r["trust"] for r in runs]),
                "switch_rate": ci95([r["switch_rate"] for r in runs]),
                "mean_stance": np.mean([r["mean_stance"] for r in runs], axis=0).tolist(),
            }
    for sp in [0.0, 0.02, 0.05, 0.1, 0.2]:
        for pol in pols:
            runs = [run_G(rng, pol, standing=True, switch_pen=sp,
                          fixed_x=out["best_fixed_stance"]["standing"]) for _ in range(80)]
            out["sensitivity"].append({"switch_pen": sp, "policy": pol,
                                       "gap": ci95([r["gap"] for r in runs]),
                                       "final_competence": ci95([r["final_q"] for r in runs]),
                                       "final_trust": ci95([r["trust"] for r in runs])})
    out["controls"] = {}
    for st in [False, True]:
        for elder, pol in [("warm", "matched_input"), ("balanced", "blend"), ("balanced", "wise_mc"),
                           ("balanced", "naive_mc")]:
            runs = [run_G(rng, pol, standing=st, elder=elder) for _ in range(REPS)]
            out["controls"][f"{'standing' if st else 'nostanding'}_{elder}_{pol}"] = {
                "gap": ci95([r["gap"] for r in runs]),
                "final_competence": ci95([r["final_q"] for r in runs]),
                "final_trust": ci95([r["trust"] for r in runs])}
    out["trust0"] = []
    for t0 in [0.3, 0.5, 0.8, 1.0]:
        bf = best_fixed_stance(rng, True, trust0=t0, reps=20)
        for pol in ["bad", "blend", "best_fixed", "naive_mc", "wise_mc"]:
            runs = [run_G(rng, pol, standing=True, trust0=t0, fixed_x=bf) for _ in range(100)]
            out["trust0"].append({"trust0": t0, "policy": pol, "best_fixed": bf,
                                  "gap": ci95([r["gap"] for r in runs]),
                                  "final_competence": ci95([r["final_q"] for r in runs]),
                                  "final_trust": ci95([r["trust"] for r in runs])})
    out["band_grid"] = []
    for sp in [0.0, 0.05, 0.2]:
        for band in [0.1, 0.3, 0.5, 0.8]:
            runs = [run_G(rng, "wise_mc", standing=True, switch_pen=sp, band=band) for _ in range(80)]
            out["band_grid"].append({"switch_pen": sp, "band": band,
                                     "gap": ci95([r["gap"] for r in runs]),
                                     "final_competence": ci95([r["final_q"] for r in runs]),
                                     "final_trust": ci95([r["trust"] for r in runs]),
                                     "switch_rate": ci95([r["switch_rate"] for r in runs])})
    json.dump(out, open(RES / "G_sibling_abm.json", "w"), indent=1)

    M = out["main"]
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.8))
    labs = ["good", "bad", "blend", "best\nfixed", "random\nswitch", "naive\nmiddle", "wise\nmiddle"]
    for ax, metric, ttl in [(axs[0], "gap", "mean unmet-need loss (lower is better)"),
                            (axs[1], "final_competence", "younger sibling's final competence")]:
        w = 0.38
        for j, st in enumerate(["nostanding", "standing"]):
            m = [M[f"{st}_{p}"][metric][0] for p in pols]
            err = [M[f"{st}_{p}"][metric][0] - M[f"{st}_{p}"][metric][1] for p in pols]
            ax.bar(np.arange(len(pols)) + (j - .5) * w, m, w, yerr=err, capsize=2,
                   label="additive (no trust)" if j == 0 else "challenge needs trust")
        ax.set_xticks(np.arange(len(pols)), labs, fontsize=7)
        ax.set_title(ttl, fontsize=8)
    axs[0].legend(frameon=False, fontsize=7)
    fig.savefig(FIG / "G_sibling_abm.pdf")
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# H. Crowding x misdiagnosis: n middle cops, each with private noisy reading
# ---------------------------------------------------------------------------
def exp_H(rng):
    """r ~ N(0, s2) iid; agent i sees y_i = r + eps_i, eps_i ~ N(0, tau2) indep.
    'solo' calibration: k = s2/(s2+tau2) (each acts as if alone);
    'coordinated': k = s2/(n s2 + tau2) (optimal symmetric gain)."""
    s2 = 1.0
    out = []
    for tau2 in [0.25, 1.0, 2.0, 4.0]:
        for n in range(1, 9):
            ks = s2 / (s2 + tau2)
            kc = s2 / (n * s2 + tau2)
            L = {"none": [], "solo": [], "coord": []}
            for _ in range(REPS):
                r = math.sqrt(s2) * rng.standard_normal(T)
                Y = r[:, None] + math.sqrt(tau2) * rng.standard_normal((T, n))
                L["none"].append(np.mean(r**2))
                L["solo"].append(np.mean((r - ks * Y.sum(1)) ** 2))
                L["coord"].append(np.mean((r - kc * Y.sum(1)) ** 2))
            out.append({"tau2": tau2, "n": n,
                        "analytic": {"none": s2,
                                     "solo": (1 - n * ks) ** 2 * s2 + n * ks**2 * tau2,
                                     "coord": s2 * tau2 / (n * s2 + tau2)},
                        "crowd_threshold": 2 + tau2 / s2,
                        **{k: ci95(v) for k, v in L.items()}})
    json.dump(out, open(RES / "H_crowding_noise.json", "w"), indent=1)

    fig, ax = plt.subplots(figsize=(4.2, 3))
    for j, tau2 in enumerate([0.25, 1.0, 4.0]):
        pts = [o for o in out if o["tau2"] == tau2]
        ax.plot([p["n"] for p in pts], [p["solo"][0] for p in pts], "-o", ms=3, color=f"C{j}",
                label=rf"each acts alone, $\tau^2/\sigma^2={tau2}$")
        ax.plot([p["n"] for p in pts], [p["coord"][0] for p in pts], "--", color=f"C{j}", lw=1)
        ax.axvline(2 + tau2, color=f"C{j}", ls=":", lw=.8)
    ax.axhline(1.0, color="k", lw=.8, label="no middle cop")
    ax.set_yscale("log")
    ax.set_xlabel("number of middle cops $n$")
    ax.set_ylabel("mean loss")
    ax.legend(frameon=False, fontsize=6.5)
    fig.savefig(FIG / "H_crowding_noise.pdf")
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# I. Co-adaptation and role polarisation: two adaptive caregivers
# ---------------------------------------------------------------------------
def run_I(rng, k, tau, lam, T_, a=(0.0, 0.0), theta=1.0):
    """Two agents both close the residual with gain k from private noisy
    readings; optional anchoring lam pulls each toward its own set point a_i.
    Returns the paths of the total gap e_t and the role split d_t = x1 - x2."""
    x = np.array([0.5, 0.5])
    A = np.array(a)
    e_path = np.empty(T_); d_path = np.empty(T_)
    for t in range(T_):
        e = theta - x.sum()
        e_path[t] = e; d_path[t] = x[0] - x[1]
        y = e + tau * rng.standard_normal(2)
        x = x + k * y - lam * (x - A)
    return e_path, d_path


def exp_I(rng):
    k, tau, T_ = 0.3, 0.3, 2000
    out = {"no_anchor": [], "anchor": []}
    for lam, key in [(0.0, "no_anchor"), (0.02, "anchor")]:
        D = []; E = []
        for _ in range(REPS):
            e, d = run_I(rng, k, tau, lam, T_)
            D.append(d); E.append(e)
        D = np.array(D); E = np.array(E)
        for t in [10, 100, 500, 1000, 1999]:
            out[key].append({"t": t, "var_split": float(D[:, t].var()),
                             "mean_abs_split": float(np.abs(D[:, t]).mean()),
                             "mse_gap": float((E[:, max(t - 50, 0):t + 1] ** 2).mean()),
                             "theory_var_split_no_anchor": 2 * k**2 * tau**2 * t})
        if key == "no_anchor":
            sample = D[:5].tolist()
    lam = 0.02
    out["anchor_theory_stationary_var"] = 2 * k**2 * tau**2 / (1 - (1 - lam) ** 2)
    json.dump(out, open(RES / "I_polarisation.json", "w"), indent=1)

    fig, ax = plt.subplots(figsize=(4.2, 3))
    for j, path in enumerate(sample):
        ax.plot(np.array(path) / 2, lw=.8, color=f"C{j}")
        ax.plot(-np.array(path) / 2, lw=.8, color=f"C{j}", ls="--")
    ax.axhline(0, color="grey", lw=.5)
    ax.set_xlabel("period")
    ax.set_ylabel(r"each caregiver's deviation from an even split")
    ax.set_title("both compensate: total stays right, roles drift apart", fontsize=8)
    fig.savefig(FIG / "I_polarisation.pdf")
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# H2. Crowd threshold: correlated misreadings, aware helpers, noise that helps
# ---------------------------------------------------------------------------
def exp_H2(rng):
    s2 = 1.0
    out = {"correlated": [], "aware": [], "noise_helps": []}
    for rho in [0.0, 0.25, 0.5, 1.0]:
        tau2 = 2.0
        thr = (2 * s2 + (1 + rho) * tau2) / (s2 + rho * tau2)
        for n in range(1, 7):
            ks = s2 / (s2 + tau2)
            L = []
            for _ in range(100):
                r = rng.standard_normal(T)
                common = rng.standard_normal(T)
                eps = math.sqrt(tau2) * (math.sqrt(rho) * common[:, None] + math.sqrt(1 - rho) * rng.standard_normal((T, n)))
                L.append(np.mean((r - ks * (r[:, None] + eps).sum(1)) ** 2))
            th = (1 - n * ks) ** 2 * s2 + ks ** 2 * tau2 * (n + n * (n - 1) * rho)
            out["correlated"].append({"rho": rho, "n": n, "loss": ci95(L), "analytic": th, "threshold": thr})
    # aware helpers: each best-responds to the others' gain; iterate to the fixed point
    for n in [2, 3, 5]:
        tau2 = 1.0
        # symmetric equilibrium of best responses: k (s2 + tau2) = s2 - (n - 1) k s2
        k_eq = s2 / (n * s2 + tau2)
        # does repeated best-responding (each sets its gain to the best reply to last round's gains) converge?
        k = s2 / (s2 + tau2)
        for _ in range(200):
            k = (s2 - (n - 1) * k * s2) / (s2 + tau2)
        slope = (n - 1) * s2 / (s2 + tau2)
        out["aware"].append({"n": n, "equilibrium_gain": k_eq, "team_optimum": s2 / (n * s2 + tau2),
                             "iteration_converges": bool(abs(k - k_eq) < 1e-6), "iteration_slope": slope,
                             "converges_iff_n_below": 2 + tau2 / s2})
    # extra noise can lower the group's loss when helpers act as if alone
    for n in [2, 3, 4]:
        ts = np.linspace(0.0, 8.0, 81)
        Ls = [(1 - n / (1 + t)) ** 2 + n * t / (1 + t) ** 2 for t in ts]
        out["noise_helps"].append({"n": n, "argmin_t": float(ts[int(np.argmin(Ls))]), "predicted": 2 * n - 3})
    json.dump(out, open(RES / "H2_crowd_extensions.json", "w"), indent=1)
    return out


# ---------------------------------------------------------------------------
# J. Band of inaction: value iteration for the optimal switching threshold
# ---------------------------------------------------------------------------
def exp_J(rng):
    """Binary stance {-a,+a}, switching cost c, AR(1) residual with unit stationary variance,
    discount beta. Value iteration on a grid; report the smallest residual at which switching
    from -a to +a is optimal, against the bounds of Proposition 8."""
    a = 1.0
    grid = np.linspace(-5, 5, 801)
    out = []
    for beta in [0.95, 0.99]:
        for rho in [0.0, 0.5, 0.9]:
            sd = math.sqrt(1 - rho ** 2)
            # transition matrix on the grid (Gaussian innovations), rows normalised
            Pm = np.exp(-0.5 * ((grid[None, :] - rho * grid[:, None]) / max(sd, 1e-9)) ** 2)
            Pm /= Pm.sum(1, keepdims=True)
            for c in [0.5, 2.0, 5.0]:
                Vm = np.zeros_like(grid); Vp = np.zeros_like(grid)      # previous stance -a / +a
                for _ in range(3000):
                    Qm = (grid + a) ** 2 + beta * Pm @ Vm
                    Qp = (grid - a) ** 2 + beta * Pm @ Vp
                    Vm_new = np.minimum(Qm, Qp + c); Vp_new = np.minimum(Qp, Qm + c)
                    if max(np.abs(Vm_new - Vm).max(), np.abs(Vp_new - Vp).max()) < 1e-9:
                        Vm, Vp = Vm_new, Vp_new; break
                    Vm, Vp = Vm_new, Vp_new
                Qm = (grid + a) ** 2 + beta * Pm @ Vm; Qp = (grid - a) ** 2 + beta * Pm @ Vp
                switch = Qp + c < Qm
                thr = float(grid[np.argmax(switch)]) if switch.any() else float("nan")
                out.append({"beta": beta, "rho": rho, "c": c, "optimal_threshold": thr,
                            "bound_a": c * (1 - beta) / (4 * a), "bound_b": c * (1 - rho) / (4 * a),
                            "bound_beta_rho": c * (1 - beta * rho) / (4 * a)})
    json.dump(out, open(RES / "J_band_dp.json", "w"), indent=1)
    return out


if __name__ == "__main__":
    summary = {}
    # each experiment has its own seed, so changing one cannot change another
    for i, (name, fn) in enumerate([("A", exp_A), ("B", exp_B), ("C", exp_C), ("D", exp_D),
                                    ("E", exp_E), ("F", exp_F), ("G", exp_G), ("H", exp_H), ("I", exp_I),
                                    ("H2", exp_H2), ("J", exp_J)]):
        print(f"running {name} ...", flush=True)
        summary[name] = fn(np.random.default_rng(SEED + i))
    print("done")

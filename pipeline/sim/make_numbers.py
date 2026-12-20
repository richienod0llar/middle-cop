"""Write paper/numbers.tex: every simulation number quoted in the paper, as LaTeX
macros generated from results/*.json, so the text cannot drift from the code.

Run after mc_sim.py and mc_abm.py:
    .venv/bin/python make_numbers.py ../../paper/numbers.tex
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parent / "results"
out = []


def load(name):
    return json.load(open(R / name))


def m(name, value, fmt="{:.3f}"):
    v = fmt.format(value) if not isinstance(value, str) else value
    out.append(f"\\newcommand{{\\{name}}}{{{v}}}")


def sgn(v, d=3):
    return f"{v:+.{d}f}"


# ---------------------------------------------------------------- analytic checks
A = load("A_value_vs_correlation.json")
m("AMaxDev", max(abs(o["best_fixed"][0] - o["analytic_best_fixed"]) for o in A), "{:.2f}")
ex = [o["random_switch"][0] - o["best_fixed"][0] for o in A]
m("ARandExLo", min(ex), "{:.2f}"); m("ARandExHi", max(ex), "{:.2f}")
B = load("B_noisy_diagnosis.json")
m("BMaxDev", max(abs(o["shrink"][0] - o["analytic"]["shrink"]) for o in B), "{:.3f}")
C = load("C_too_many_middle_cops.json")
k19 = [s for s in C["sweep"] if abs(s["nk"] - 1.9) < 1e-9]
m("CNineLo", min(s["mse"][0] for s in k19)); m("CNineHi", max(s["mse"][0] for s in k19)); m("CNineTh", k19[0]["analytic"])
m("CMaxRel", 100 * max(abs(s["mse"][0] - s["analytic"]) / s["analytic"] for s in C["sweep"]), "{:.1f}")
fx = C["fixes_median_p90"]
vals = [fx[n][lab][0] for n in fx for lab in ("share_k1n", "sequential_k1")]
m("CFixLo", min(vals), "{:.3f}"); m("CFixHi", max(vals), "{:.3f}")
D = {o["K"]: o["distortion"] for o in load("D_requisite_variety.json")}
for K, nm in [(1, "One"), (2, "Two"), (3, "Three"), (4, "Four")]:
    m(f"DK{nm}", D[K], "{:.3f}")
E = load("E_switching_cost.json")
for o in E:
    rn = {0.5: "Half", 0.9: "Nine"}[o["rho"]]; cn = {0.0: "Zero", 0.5: "Half", 2.0: "Two", 5.0: "Five"}[o["c"]]
    m(f"EU{rn}{cn}", o["u_star"], "{:.1f}")
F = load("F_learning.json")
f = [o for o in F["static"] if o["T"] == 10000][0]
m("FObs", f["regret"][0], "{:.2f}"); m("FLo", f["regret"][1], "{:.1f}"); m("FHi", f["regret"][2], "{:.1f}")
H = load("H_crowding_noise.json")
m("HMaxRel", 100 * max(abs(o[k][0] - o["analytic"][k]) / o["analytic"][k] for o in H for k in ("solo", "coord")), "{:.1f}")
I = load("I_polarisation.json")
last = I["no_anchor"][-1]
m("IVarSplit", last["var_split"], "{:.1f}"); m("IVarTh", last["theory_var_split_no_anchor"], "{:.1f}")
m("IGap", last["mse_gap"], "{:.3f}")
anc = [r["var_split"] for r in I["anchor"] if r["t"] >= 500]
m("IAncLo", min(anc), "{:.2f}"); m("IAncHi", max(anc), "{:.2f}"); m("IAncTh", I["anchor_theory_stationary_var"], "{:.2f}")
H2 = load("H2_crowd_extensions.json")
cor = H2["correlated"]
m("HTwoMaxRel", 100 * max(abs(d["loss"][0] - d["analytic"]) / d["analytic"] for d in cor), "{:.1f}")
for rho, nm in [(0.0, "Zero"), (0.25, "Quarter"), (0.5, "Half"), (1.0, "One")]:
    m(f"HTwoThr{nm}", [d for d in cor if d["rho"] == rho][0]["threshold"], "{:.1f}")
m("HTwoNoiseOK", "yes" if all(abs(d["argmin_t"] - d["predicted"]) < 1e-9 for d in H2["noise_helps"]) else "no")
J = load("J_band_dp.json")
m("JN", len(J), "{:d}")
m("JAbove", sum(d["optimal_threshold"] >= d["bound_b"] - 0.0125 for d in J), "{:d}")
jr = [d for d in J if d["rho"] == 0.9 and d["beta"] == 0.95 and d["c"] == 5.0][0]
m("JNineOpt", jr["optimal_threshold"], "{:.2f}"); m("JNineBound", jr["bound_b"], "{:.3f}")

# ---------------------------------------------------------------- agent-based model
TN = {"none": "None", "onesided": "One", "responsive": "Resp", "contingent": "Cont"}
DN = {"challenge_only": "Ch", "full": "Full"}
EN = {"warm_moody": "WM", "warm_steady": "WS", "balanced_moody": "BM", "balanced_steady": "BS"}
PN = {"tuned_fixed": "TF", "tuned_rule": "TR", "bad": "Bad", "good": "Good", "blend": "Blend",
      "corrected": "Corr", "plain": "Plain", "random": "Rand", "matched": "Match", "absent": "Abs"}
MT = {"auc": "Auc", "loss": "Loss", "stress": "Stress", "trust": "Trust", "sf": "Sf", "cf": "Cf", "switch": "Sw",
      "loss_asym": "LossAsym", "final_q": "Q", "welfare": "Wel", "l_s_under": "LSU", "l_s_over": "LSO",
      "l_c_under": "LCU", "l_c_over": "LCO"}


def stance(p):
    return f"({p[0]:.2f},\\,{p[1]:.2f})"


def ruleparams(p):
    return f"gain {p[0]:g}, band {p[1]:g}, floor {p[2]:g}, {'aims at effective challenge' if p[3] else 'nominal challenge'}"


Mn = load("abm_main.json")
halfw = 0.0
for key, ev in Mn.items():
    t, d, e = key.split("|")
    pre = f"M{TN[t]}{DN[d]}{EN[e]}"
    for pol, pn in PN.items():
        for met, mn in MT.items():
            m(f"{pre}{pn}{mn}", ev[pol][met][0], "{:.2f}" if met in ("trust", "sw") else "{:.3f}")
        halfw = max(halfw, ev[pol]["auc"][2] - ev[pol]["auc"][0])
    p = ev["_paired"]
    for nm, k in [("DiffAuc", "rule_minus_fixed_auc"), ("DiffLoss", "rule_minus_fixed_loss"),
                  ("DiffStress", "rule_minus_fixed_stress"), ("DiffWel", "rule_minus_fixed_welfare"),
                  ("CorrBadAuc", "corrected_minus_bad_auc"),
                  ("CorrBadLoss", "corrected_minus_bad_loss")]:
        m(f"{pre}{nm}", sgn(p[k][0])); m(f"{pre}{nm}Lo", sgn(p[k][1])); m(f"{pre}{nm}Hi", sgn(p[k][2]))
    m(f"{pre}TFStance", stance(ev["_tuned"]["fixed"]["params"]))
    m(f"{pre}TRParams", ruleparams(ev["_tuned"]["rule"]["params"]))
m("MHalfAuc", halfw, "{:.3f}")

GN = {"pen": "Pen", "eta_r": "EtaR", "eta_w": "EtaW", "eta_c": "EtaC", "tau": "Tau", "p_stern": "Stern",
      "zeta": "Zeta", "width": "Width", "trust0": "TrustZero", "elder_s": "ElderS", "over": "Over"}
Mp = load("abm_maps.json")
PEN = {0.0: "Zero", 0.02: "Two", 0.05: "Five", 0.1: "Ten", 0.2: "Twenty"}
ER = {0.0: "Zero", 0.015: "Low", 0.03: "Mid", 0.06: "High"}
for d in Mp["pen_resp"]:
    nm = f"MapP{PEN[d['pen']]}R{ER[d['eta_r']]}"
    m(nm, sgn(d["diff_auc"][0])); m(nm + "Lo", sgn(d["diff_auc"][1])); m(nm + "Hi", sgn(d["diff_auc"][2]))
TAU = {0.05: "Low", 0.15: "Mid", 0.3: "High", 0.45: "Higher", 0.6: "Highest"}; PS = {0.05: "Rare", 0.15: "Some", 0.3: "Often"}
for d in Mp["tau_stern"]:
    nm = f"MapT{TAU[d['tau']]}S{PS[d['p_stern']]}"
    m(nm, sgn(d["diff_auc"][0])); m(nm + "Lo", sgn(d["diff_auc"][1])); m(nm + "Hi", sgn(d["diff_auc"][2]))
m("MapRuleWinsCells", sum(d["diff_auc"][1] > 0 for d in Mp["pen_resp"]), "{:d}")
m("MapFixedWinsCells", sum(d["diff_auc"][2] < 0 for d in Mp["pen_resp"]), "{:d}")
m("MapCells", len(Mp["pen_resp"]), "{:d}")
m("MapContRuleWinsCells", sum(d["diff_auc"][1] > 0 for d in Mp["pen_resp_contingent"]), "{:d}")
m("MapContFixedWinsCells", sum(d["diff_auc"][2] < 0 for d in Mp["pen_resp_contingent"]), "{:d}")
for d in Mp["pen_resp_contingent"]:
    nm = f"MapContP{PEN[d['pen']]}R{ER[d['eta_r']]}"
    m(nm, sgn(d["diff_auc"][0]))
tw = [d for d in Mp["tau_stern"] if d["diff_auc"][2] >= 0]      # rule wins or ties
m("MapTauRuleMax", max(d["tau"] for d in tw), "{:.2f}")
fw = [d for d in Mp["tau_stern"] if d["diff_auc"][2] < 0]
m("MapTauFixedMin", min(d["tau"] for d in fw), "{:.2f}")
FG = load("abm_finegrid.json")
for k, nm in [("responsive", "Resp"), ("contingent", "Cont")]:
    m(f"FG{nm}Diff", sgn(FG[k]["diff_auc"][0])); m(f"FG{nm}DiffLo", sgn(FG[k]["diff_auc"][1])); m(f"FG{nm}DiffHi", sgn(FG[k]["diff_auc"][2]))
    m(f"FG{nm}Stance", stance(FG[k]["fine_fixed"]))
m("FGN", FG["responsive"]["n_fixed"], "{:d}")
GR = load("abm_global_retuned.json")
for k, nm in [("helpful", "Help"), ("contingent", "Cont")]:
    v = GR[k]
    m(f"GR{nm}Mean", sgn(v["mean_diff"])); m(f"GR{nm}Median", sgn(v["median_diff"]))
    m(f"GR{nm}RuleSig", 100 * v["share_rule_sig"], "{:.0f}"); m(f"GR{nm}FixedSig", 100 * v["share_fixed_sig"], "{:.0f}")
    m(f"GR{nm}Wins", 100 * v["share_rule_wins"], "{:.0f}"); m(f"GR{nm}Rsq", v["r2"], "{:.2f}")
    for kk, vv in v["srrc"].items():
        m(f"GR{nm}S{GN.get(kk, kk)}", sgn(vv, 2))
m("GRN", GR["helpful"]["n"], "{:d}")
CR = load("abm_crowd.json")
for c in CR:
    nm = f"CR{'Mid' if c['tau'] == 0.15 else 'Hi'}N{['Zero', 'One', 'Two', 'Three', 'Four'][c['n']]}{'Aware' if c['aware'] else 'Alone'}"
    m(nm + "Auc", c["auc"][0]); m(nm + "Loss", c["loss"][0]); m(nm + "Stress", c["stress"][0])

V = load("abm_variants.json")
VN = {"pen_quadratic": "PenQuad", "pen_threshold": "PenThr", "pen_reversal": "PenRev", "pen_unexplained": "PenUnexp",
      "decay": "Decay", "voice_25": "VoiceA", "voice_50": "VoiceB", "voice_75": "VoiceC", "signed": "Signed",
      "signed_nocost": "SignedFree", "friend_weight_60": "Weight", "bias_support": "BiasS", "bias_challenge": "BiasC",
      "noise_zero": "NoNoise", "over_zero": "OverZero", "over_high": "OverHigh"}
for k, ev in V.items():
    p = ev["_paired"]["rule_minus_fixed_auc"]
    nm = f"V{VN[k]}"
    m(nm, sgn(p[0])); m(nm + "Lo", sgn(p[1])); m(nm + "Hi", sgn(p[2]))
    m(nm + "Stress", sgn(ev["_paired"]["rule_minus_fixed_stress"][0]))
    m(nm + "Neg", 100 * ev["tuned_rule"]["negc"][0], "{:.1f}")
    m(nm + "AbsAuc", ev["absent"]["auc"][0]); m(nm + "TRAuc", ev["tuned_rule"]["auc"][0]); m(nm + "TFAuc", ev["tuned_fixed"]["auc"][0])

G = load("abm_global.json")
GN = {"pen": "Pen", "eta_r": "EtaR", "eta_w": "EtaW", "eta_c": "EtaC", "tau": "Tau", "p_stern": "Stern",
      "zeta": "Zeta", "width": "Width", "trust0": "TrustZero", "elder_s": "ElderS", "over": "Over"}
for k, v in G["srrc"].items():
    m(f"GS{GN[k]}", sgn(v, 2))
m("GSRsq", G["r2"], "{:.2f}"); m("GSWins", 100 * G["share_rule_wins"], "{:.0f}"); m("GSN", G["n"], "{:d}")

Pt = load("abm_pattern.json")
for d in Pt:
    nm = {0.3: "Three", 0.5: "Five", 0.7: "Seven", 0.9: "Nine"}[d["elder_support"]]
    m(f"Pat{nm}Auc", d["auc_gain"][0]); m(f"Pat{nm}Stress", d["stress_reduction"][0])

Td = load("abm_trustdecomp.json")
for k, ev in Td.items():
    t, tau, st = k.split("|")
    nm = f"TD{'One' if t == 'onesided' else 'Resp'}{'Noise' if tau == 'tau=0.15' else 'Clean'}{'Stern' if st == 'stern=0.15' else 'Calm'}"
    for pol, pn in [("corrected", "Corr"), ("tuned_rule", "TR"), ("plain", "Plain")]:
        m(nm + pn, ev[pol]["trust"][0], "{:.2f}")

Mu = load("abm_multi.json")
for c in Mu["crowding"]:
    kn = {3: "Three", 6: "Six", 10: "Ten"}[int(round(c['k0'] * 10))]
    nm = f"Mu{['', 'One', 'Two', 'Three'][c['n_adapt']]}{'Aware' if c['aware'] else 'Alone'}K{kn}"
    m(nm + "Loss", c["loss"][0]); m(nm + "Osc", c["osc"][0], "{:.2f}"); m(nm + "Auc", c["auc"][0])
for lam, nm in [("0.0", "Free"), ("0.02", "Anch")]:
    r = Mu["drift"][lam]
    m(f"Dr{nm}Extreme", 100 * r["share_extreme"], "{:.0f}"); m(f"Dr{nm}Central", 100 * r["share_central"], "{:.0f}")

Path(sys.argv[1]).write_text("% generated by pipeline/sim/make_numbers.py -- do not edit by hand\n"
                             + "\n".join(out) + "\n")
print(len(out), "macros written")

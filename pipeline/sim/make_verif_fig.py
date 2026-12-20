"""One composite figure for the analytic verification experiments (A, B, C, H2)."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path(__file__).resolve().parent / "results"; F = Path(__file__).resolve().parent / "figures"
plt.rcParams.update({"font.size": 7, "figure.dpi": 150, "savefig.bbox": "tight"})
A = json.load(open(R / "A_value_vs_correlation.json")); B = json.load(open(R / "B_noisy_diagnosis.json"))
C = json.load(open(R / "C_too_many_middle_cops.json")); H2 = json.load(open(R / "H2_crowd_extensions.json"))
fig, ax = plt.subplots(1, 4, figsize=(9.6, 2.3))
g = [o["gamma"] for o in A]
ax[0].plot(g, [o["best_fixed"][0] for o in A], "o", ms=3, label="best fixed (sim.)")
ax[0].plot(g, [o["analytic_best_fixed"] for o in A], "k--", lw=1, label=r"theory tr$\,\Sigma_r$")
ax[0].plot(g, [o["random_switch"][0] for o in A], "x", ms=3, label="random switcher")
ax[0].set_xlabel(r"co-actor tracks need, $\gamma$"); ax[0].set_ylabel("loss"); ax[0].set_title("Prop. 3", fontsize=7)
ax[0].legend(frameon=False, fontsize=5.5)
x = [o["tau_over_sigma"] for o in B]
ax[1].plot(x, [o["fixed"][0] for o in B], "^", ms=3, label="fixed")
ax[1].plot(x, [o["naive"][0] for o in B], "o", ms=3, label="naive, k=1")
ax[1].plot(x, [o["shrink"][0] for o in B], "s", ms=3, label="calibrated")
ax[1].plot(x, [o["analytic"]["shrink"] for o in B], "k--", lw=1)
ax[1].set_ylim(0, 2.2); ax[1].set_xlabel(r"$\tau/\sigma$"); ax[1].set_title("Prop. 4", fontsize=7); ax[1].legend(frameon=False, fontsize=5.5)
for n in [1, 2, 3, 4]:
    pts = [s for s in C["sweep"] if s["n"] == n]
    ax[2].plot([p["nk"] for p in pts], [p["mse"][0] for p in pts], "o", ms=2.5, label=f"n={n}")
gg = np.linspace(0.05, 1.95, 200); ax[2].plot(gg, 0.1 / (1 - (1 - gg) ** 2), "k--", lw=1)
ax[2].set_yscale("log"); ax[2].set_xlabel(r"total gain $nk$"); ax[2].set_title("Prop. 5", fontsize=7); ax[2].legend(frameon=False, fontsize=5.5)
for rho, col in [(0.0, "C0"), (0.5, "C1"), (1.0, "C2")]:
    pts = [d for d in H2["correlated"] if d["rho"] == rho]
    ax[3].plot([p["n"] for p in pts], [p["loss"][0] for p in pts], "o", ms=3, color=col, label=rf"$\rho_\varepsilon$={rho}")
    ax[3].plot([p["n"] for p in pts], [p["analytic"] for p in pts], "--", lw=.8, color=col)
ax[3].axhline(1.0, color="k", lw=.8); ax[3].set_yscale("log"); ax[3].set_xlabel("helpers acting as if alone, n")
ax[3].set_title(r"Prop. 6 ($\tau^2/\sigma^2=2$)", fontsize=7); ax[3].legend(frameon=False, fontsize=5.5)
fig.savefig(F / "verification.pdf"); print("ok")

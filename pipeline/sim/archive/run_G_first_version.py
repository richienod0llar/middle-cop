"""
FIRST VERSION of the sibling agent-based model and its 'wise' middle-cop rule,
as written before any results were examined and then replaced after it
performed poorly (trust collapsed for every adaptive policy).

Reconstructed verbatim from the development log for transparency, as the
reviewers requested (letter item 36). It is NOT used for any result in the
paper. The version that replaced it is archive/mc_sim_v1_pre_integrity.py
(experiment G), and the current model is ../mc_abm.py.
"""
import math

import numpy as np


def run_G(rng, policy, T_=600, standing=True, switch_pen=0.05):
    z, q, trust = 0.5, 0.2, 0.3
    x_prev = np.array([0.4, 0.4])
    tot_gap = tot_growth = 0.0
    shares = []
    for t in range(T_):
        s_star = 0.4 + z
        c_star = 0.3 + 0.9 * q
        mood = rng.random() < 0.15                       # elder occasionally stern
        s_e = (0.2 if mood else 0.9) + 0.1 * rng.standard_normal()
        c_e = (0.9 if mood else 0.1) + 0.1 * rng.standard_normal()
        obs = np.array([s_star - s_e, c_star - c_e]) + 0.15 * rng.standard_normal(2)
        if policy == "good":
            x = np.array([0.8, 0.0])
        elif policy == "bad":
            x = np.array([0.0, 0.8])
        elif policy == "blend":
            x = np.array([0.4, 0.4])
        elif policy == "naive_mc":
            x = np.clip(obs, 0, 1.2)
        elif policy == "wise_mc":
            target = np.clip(obs, 0, 1.2)
            if standing:
                target[0] = max(target[0], 0.25 * (1 - trust) + 0.05)
                target[1] = target[1] / max(trust, 0.3) if trust > 0 else target[1]
                target[1] = min(target[1], 1.2)
            x = 0.6 * target + 0.4 * x_prev
        else:
            raise ValueError(policy)
        eff_c = trust * x[1] if standing else x[1]
        S, C = s_e + x[0], c_e + eff_c
        gap = (S - s_star) ** 2 + (C - c_star) ** 2
        tot_gap += gap
        dq = 0.02 * math.exp(-((C - c_star) ** 2) / 0.08) * (1 - q) - 0.004 * q
        q = min(max(q + dq, 0), 1)
        tot_growth += dq
        z = 0.85 * z + 0.15 * (max(s_star - S, 0) + max(C - c_star, 0)) \
            + 0.05 * abs(rng.standard_normal()) * (rng.random() < 0.1)
        z = min(max(z, 0), 2)
        if standing:
            trust += 0.02 * x[0] - switch_pen * np.abs(x - x_prev).sum() - 0.005 * trust
            trust = min(max(trust, 0), 1)
        x_prev = x
        shares.append(x)
    shares = np.array(shares)
    return {"gap": tot_gap / T_, "final_q": q, "growth": tot_growth, "trust": trust,
            "mean_stance": shares.mean(0).tolist()}

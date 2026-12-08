"""C1-C3: chi2 differences, AIC/BIC under parameter-count readings, Fig. 1 V1 arithmetic (standard library)."""
import hashlib, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
PV = json.load(open(os.path.join(HERE, "..", "paper_values.json")))
x = PV["chi2"]; res = {}
def half_unit(v):
    s = repr(float(v)); return 0.05 if (isinstance(v, float) and not float(v).is_integer()) else 0.5
pairs = {"TG_minus_HTG": ("TG", "HTG"), "TQ_minus_TG": ("TQ", "TG"), "LCDM_minus_HTG": ("LCDM", "HTG"), "CPL_minus_HTG": ("CPL", "HTG")}
c1 = {}
for k, (a, b) in pairs.items():
    d = round(x[a] - x[b], 6); p = PV["printed_delta_chi2"][k]
    c1[k] = {"recomputed": d, "printed": p, "tolerance": half_unit(p), "match": abs(d - p) <= half_unit(p) + 1e-9}
res["C1"] = c1
readings = {"R_paper": {"LCDM": 1, "CPL": 2, "HTG": 5}, "R_closure": {"LCDM": 1, "CPL": 3, "HTG": 5}, "R_sampled": {"LCDM": 0, "CPL": 2, "HTG": 3}}
def scale(d):
    a = abs(d)
    return "<2 substantial support for both" if a < 2 else ("2-4 intermediate" if a < 4 else ("4-7 considerably less support" if a <= 7 else ("7-10" if a <= 10 else ">10 essentially none")))
n = PV["n_data"]; c2 = {}
for r, k in readings.items():
    row = {}
    for m in ("LCDM", "CPL"):
        daic = (2 * k[m] + x[m]) - (2 * k["HTG"] + x["HTG"])
        dbic = (k[m] * math.log(n) + x[m]) - (k["HTG"] * math.log(n) + x["HTG"])
        row[m + "_vs_HTG"] = {"delta_k": k[m] - k["HTG"], "delta_aic": round(daic, 4), "delta_bic": round(dbic, 4), "aic_scale": scale(daic)}
    c2[r] = row
c2["R_paper_matches_printed"] = {"aic_LCDM": abs(c2["R_paper"]["LCDM_vs_HTG"]["delta_aic"] - 4.8) <= 0.05,
                                 "aic_CPL": abs(c2["R_paper"]["CPL_vs_HTG"]["delta_aic"] - 0) <= 0.5,
                                 "bic_LCDM": abs(c2["R_paper"]["LCDM_vs_HTG"]["delta_bic"] - (-18.3)) <= 0.05,
                                 "delta_k_LCDM": c2["R_paper"]["LCDM_vs_HTG"]["delta_k"] == PV["printed_delta_k"]["LCDM_minus_HTG"],
                                 "delta_k_CPL": c2["R_paper"]["CPL_vs_HTG"]["delta_k"] == PV["printed_delta_k"]["CPL_minus_HTG"]}
c2["closure_consistency_note"] = "R_paper counts Lambda for LCDM (k = 1) but only w0, wa for CPL (k = 2); R_closure counts the dark-energy density in both."
res["C2"] = c2
h = PV["fig1_cosmology"]["H0"] / 100; Om = PV["fig1_cosmology"]["Omega_m"]
ref = 3 * h ** 2 * (1 - Om)
res["C3"] = {"3h2_Omega_phi": ref, "sets": [{"color": s["color"], "V1": s["V1"], "V1_times_1_minus_V0": round(s["V1"] * (1 - s["V0"]), 6),
             "V1_over_ref": round(s["V1"] / ref, 4), "V_phi0_over_ref": round(s["V1"] * (1 - s["V0"]) / ref, 4)} for s in PV["fig1_sets"]],
             "note": "Arithmetic only; reported, not scored. The paper states V1 ~ 3 H0^2 Omega_phi only as a solver starting point."}
res["_script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
json.dump(res, open(os.path.join(HERE, "out", "c1_c3_counts.json"), "w"), indent=1)
print(json.dumps({k: v["match"] for k, v in c1.items()}), json.dumps(c2["R_paper_matches_printed"]))

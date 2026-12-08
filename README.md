# Matching current observational constraints with nonminimally coupled dark energy

[2409.17019v4](https://arxiv.org/abs/2409.17019v4) · Review 0.1.0-rc2

**Partly reproduced.** Four differences in fit quality reproduce. The information criterion also reproduces with the parameter counts used in the paper.

**Limit:** The inputs and covariance for Figure 1 and the number of independently fitted parameters remain unresolved.

## Checked scope

- The four printed best-fit χ² differences (8.7, 1.3, 12.8, 6) and the three information-criterion differences (ΔAIC 4.8 and ≈ 0, ΔBIC −18.3) reproduce in two independent codes under the authors' parameter counts. The effective number of independently fitted dimensions is not established: five HTG quantities are counted, three have priors, V₁ is tuned. Under alternative counts ΔAIC(CPL − HTG) runs from 0 to 4, while AIC favours HTG over ΛCDM and BIC favours ΛCDM in every scenario; these alternatives are conditional, not an error. The Fig. 1 observable fit of Eq. (6) cannot be regenerated from the letter: compressed measurements, covariance and sufficient predictions or configuration are missing. The earlier reference (Ref. \[9\], Appendix A) was not adjudicated.

Not checked: The inputs and covariance for Figure 1 and the number of independently fitted parameters remain unresolved.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| C1: Results, four fit differences — Four printed differences. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c3_counts.json](reference/c1_c3_counts.json) |
| C2: Information criterion — Information criterion differences at authors’ counts. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c3_counts.json](reference/c1_c3_counts.json) |
| C3: Figure 1 — Compressed measurements, covariance and sufficient predictions/configuration for Fig. 1 unresolved. | source\_check | unresolved / inconclusive | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c3_counts.json](reference/c1_c3_counts.json) |
| C4: Counting fitted parameters — Actual independently fitted dimensions unresolved. Alternative count is conditional. | argument\_review | unresolved / inconclusive | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c3_counts.json](reference/c1_c3_counts.json) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude performed the initial check. Codex carried out a separate review with the first-pass results withheld. Recorded model, token and time coverage is supplied in PROVENANCE.json.

Tools: Anthropic Claude (first pass; exact model and reasoning unrecorded); OpenAI Codex (independent calculation: gpt-6.2-astra, high reasoning); Python. Human involvement: The project owner selected the scientific scope and route.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.14. Install the pinned dependencies with python3 -m pip install -r requirements.txt in a virtual environment. Replays c1 c3 counts. Other saved results and documentary checks are supplied as supporting evidence.

# Reproducibility

Use Python 3.13 with the pinned dependencies:

```bash
python -m pip install -r requirements.txt
python scripts/verify.py --output-dir /absolute/path/to/new-results
```

The output directory must be new and outside the repository. The verifier
runs **28 scientific groups and 8 infrastructure tests**, checks local links
and source integrity, and compares all five numerical reports with their
canonical references.

## Scientific checks

| Component | What it checks |
|---|---|
| `scripts/check_consolidation.py` | Gaussian-state witness, quadrature statistics, readout resolution, cutoff refinement, and remainder bounds |
| `scripts/check_comparison.py` | Source-frame dictionary, number marking, reduced-state count and fidelity comparisons, onset scaling, and passive measurements |
| `scripts/check_pilot.py` · `scripts/pump_model.py` | Residual generators, finite-state evolution, conserved-number sectors, and crossover bounds |
| `scripts/check_proof_review.py` | Continuous-coordinate remainder norms, energy identities, exact first-crossing certificates, source expansions, and phase-mixture formulas |
| `scripts/check_manuscript_basis.py` | Finite error domination, count identities, source conventions, changing-frequency witnesses, and the growing-parameter sequence |

The supplemental [signal–idler verifier](scripts/check_signal_idler.py)
diagonalizes complete excitation sectors, checks the number-bin singlet
fractions and coherent information, and compares the kernel and entropy
bounds. Its three checks produce a separate result without changing the
five existing canonical report comparisons. At pump amplitudes 4, 8, and
16 with bin width equal to the amplitude, the exact-sector singlet fractions
are approximately 0.98293, 0.98079, and 0.97989.

The analytical proofs establish the infinite-dimensional statements.
The numerical and symbolic checks verify identities, finite examples, and
the implementation of the stated bounds.

The first-crossing certificates use rational sign comparisons: alternating
Taylor bounds for purity, integer square-root bounds, and exponential Taylor
sums with a geometric remainder. Their exact witnesses are in
[proof-review.json](verification/proof-review.json). The symbolic checker
runs with `PYTHONHASHSEED=0` for reproducibility. Growing-window examples
evaluate the proved inequalities at high precision; their decimal values
are distinct from the rational interval certificates.

## Verification receipt

`verification.json` records the tested commit and tree, the complete source
hash inventory, assertion outcomes, and every canonical report difference.
The `scientific/` directory contains three reports and their logs;
`proof_review.json` and `manuscript_basis.json` are compared with the two
references under `verification/`. The `signal_idler.json` file records the
new finite examples and approximation checks.

Strict mode requires byte-identical canonical reports. The explicit option
`--allow-numeric-report-differences` permits finite numerical changes with
identical types and structure after every assertion passes. Such a run is
labeled `PASS_REQUIRES_NUMERIC_REVIEW` and lists every changed field.
Source changes, missing reports, nonnumeric changes, and failed assertions
are errors in either mode. Hosted CI uses this portability option; inspect
the receipt to distinguish assertion success from report byte identity.

## Figures

[Figure data and captions](manuscript/FIGURES.md) identify the limiting curves
and finite error bounds. Render the SVGs with

```bash
python manuscript/render_figures.py --output-dir /absolute/new/figure-directory
```

Rendering additionally requires Matplotlib. The CSV files store plotted
values, and `manuscript/figures/generation.json` records rendering versions.

## Source integrity

The research pages are maintained directly, with
[THEOREM.md](research/THEOREM.md) as the canonical state theorem.
[integrity.json](verification/integrity.json) records SHA-256 hashes for the
core scientific implementations, their three reference reports, the theorem,
and the owner's license. The verifier checks every protected file before
running the suites, and confirms that execution leaves the complete source
inventory unchanged.

The five canonical reports are [consolidation.json](verification/consolidation.json),
[comparison.json](verification/comparison.json), [pilot.json](verification/pilot.json),
[proof-review.json](verification/proof-review.json), and
[manuscript-basis.json](verification/manuscript-basis.json). Reference reports
and scientific tolerances are preserved; execution receipts for a PR head
and merged main are recorded separately in the PR.

[Sources and attribution](research/SOURCES.md) · [Proof map](research/PROOF_MAP.md)

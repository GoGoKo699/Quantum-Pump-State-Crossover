# Thirty milestones for the quantum pump crossover

Use the [Yanagimoto et al. reading bridge](TUTORIAL_BRIDGE.md) first. Its
review provides the optical framework. The repository proofs supply the
controlled nondegenerate dynamics and the output entanglement results.

## Background and preliminaries

| ID | Question | Understanding target | Depends on | Reading |
|---|---|---|---|---|
| 01 | What do the three modes carry? | Identify the pump, signal, and idler and the resonant exchange of a pump photon for one pair. | — | [Model](CLAIMS.md#model-and-scales) |
| 02 | Which excitation counts are conserved? | Derive both conservation laws and describe the finite invariant number sectors. | 01 | [Domains](PROOF_REVIEW.md#1-domain-justification-and-the-exact-residual-generator) |
| 03 | What does a coherent amplitude prescribe? | Use the Fock expansion to compute the pump's initial Poisson weights. | 01 | [Energy argument](PROOF_REVIEW.md#2-checks-that-cannot-be-replaced-by-norm-convergence) |
| 04 | How does squeezing distribute pair numbers? | Recover the geometric pair number distribution and its mean from the two-mode squeezed vacuum. | 01 | [Frame change](TUTORIAL_BRIDGE.md#1-remove-the-nominal-gaussian-evolution) |
| 05 | What does a Gaussian frame remove? | Translate the review's degenerate displacement and squeezing into the nondegenerate setting. | 01, 03, 04 | [Translation and source pointers](TUTORIAL_BRIDGE.md#translate-the-model-before-translating-equations) |
| 06 | Where do cubic interactions enter? | Identify the cubic terms left after removing displacement and squeezing. | 05 | [Amplified interaction](TUTORIAL_BRIDGE.md#2-keep-the-amplified-cubic-term-to-all-orders) |
| 07 | How does a partial trace reveal a pump record? | Explicitly trace two coherent branches and interpret their overlap as an output coherence factor. | 03, 04 | [Photon counts and joint states](TUTORIAL_BRIDGE.md#4-return-to-photon-counts-and-joint-states) |
| 08 | What do trace distance bounds control? | Connect norm comparison of purifications to any bounded output measurement and distinguish this from mean-energy control. | 07 | [Controlled error](TUTORIAL_BRIDGE.md#3-turn-the-frame-picture-into-a-finite-error-bound) |
| 09 | What do purity and entropy measure here? | Identify the pump-versus-output cut from equality of the nonzero spectra of the two reductions. | 07 | [Energy and purity](CLAIMS.md#energy-purity-and-entanglement) |
| 10 | What is the local extraction task? | Compute the singlet fraction of separable inputs and specify the roles of local quantum control, classical communication, and the inaccessible pump. | 07, 08 | [Distillation model](SIGNAL_IDLER_ENTANGLEMENT.md#model-and-statement) |
| 11 | How does a local filter record only a bin? | Use the equal-pair-number support to identify the common bin without learning the number inside it. | 02, 07, 10 | [One-copy extraction](SIGNAL_IDLER_ENTANGLEMENT.md#one-copy-extraction-using-all-number-bins) |
| 12 | What does a coherent information rate count? | Relate the joint and marginal entropies to one-way hashing per prepared output pair. | 09, 10 | [Many-copy rate](SIGNAL_IDLER_ENTANGLEMENT.md#entanglement-distilled-from-many-copies) |

## Narrative and innovation

| ID | Question | Understanding target | Depends on | Reading |
|---|---|---|---|---|
| 13 | What balances initial pump size and gain? | Integrate the amplified term to obtain the crossover parameter and the residual cubic unitary. | 05, 06 | [Leading evolution](TUTORIAL_BRIDGE.md#2-keep-the-amplified-cubic-term-to-all-orders) |
| 14 | Why is the norm estimate finite? | Use conserved number sectors and vacuum polynomial norms to justify Duhamel comparison on the common domain. | 02, 06, 08, 13 | [Remainder norms](PROOF_REVIEW.md#1-domain-justification-and-the-exact-residual-generator) |
| 15 | How is the pair number marked? | Obtain the physical-frame coherent pump shift and identify the second comparison error. | 07, 13, 14 | [Two approximations](THEOREM.md#2-two-controlled-state-descriptions) |
| 16 | What number statistics remain accurate? | Show that the coherence kernel leaves the comparison state's geometric diagonal unchanged. | 04, 07, 15 | [Reduced state](THEOREM.md#3-reduced-state-exact-counts-and-a-vanishing-phase-width) |
| 17 | What controls fractional depletion? | Use sector expectations and Poisson averaging to bound the mean separately from state comparison. | 02, 03, 08, 16 | [Energy transfer](THEOREM.md#4-energy-transfer-without-assuming-moment-convergence) |
| 18 | When does the pure comparison fail? | Separate the small, fixed, and growing crossover regimes using the finite error window. | 14, 15, 17 | [Three regimes](VALIDITY_WINDOW.md#2-three-accuracy-regimes-for-the-same-initial-state) |
| 19 | What makes the purity time a first crossing? | Use a uniform earlier-time margin and continuity to rule out any earlier crossing. | 09, 14, 18 | [First crossing](PROOF_REVIEW.md#3-finite-first-crossing-theorem) |
| 20 | What makes the quadrature signature observable? | Interpret the bounded characteristic-function witness together with its shrinking readout scale. | 08, 15, 18 | [Quadrature signature](THEOREM.md#7-a-bounded-phase-referenced-quadrature-signature) |
| 21 | Why does growing gain rule out every pure target? | Use vanishing purity to bound the largest eigenvalue while the observed counts stay accurate. | 09, 16, 18 | [Pure-state separation](VALIDITY_WINDOW.md#4-accurate-counts-with-distance-one-from-every-pure-state) |
| 22 | What remains inside a number bin? | Compute the exact comparison singlet fraction and identify the uniformity of its geometric weights. | 11, 15, 18 | [All-bin protocol](SIGNAL_IDLER_ENTANGLEMENT.md#one-copy-extraction-using-all-number-bins) |
| 23 | How should the bin width scale? | Take the scaled Riemann sum and choose a width from the limiting fidelity curve. | 18, 22 | [All-bin protocol](SIGNAL_IDLER_ENTANGLEMENT.md#one-copy-extraction-using-all-number-bins) |
| 24 | What limits an arbitrary local protocol? | Compare the output state in positive order to its separable diagonal using the kernel row sum. | 08, 10, 15 | [Converse](SIGNAL_IDLER_ENTANGLEMENT.md#converse-for-arbitrary-local-operations-and-classical-communication) |
| 25 | What is charged if extraction is heralded? | Derive the upper bound on success probability times conditional singlet fraction. | 10, 24 | [Converse](SIGNAL_IDLER_ENTANGLEMENT.md#converse-for-arbitrary-local-operations-and-classical-communication) |
| 26 | How is the iid rate certified? | Combine finite-range hashing and an additive separable test to obtain the exact coherent information. | 09, 12, 24 | [Many-copy rate](SIGNAL_IDLER_ENTANGLEMENT.md#entanglement-distilled-from-many-copies) |
| 27 | How much von Neumann entropy does the pump retain? | Match the purity lower bound with the squeezed-covariance entropy upper bound. | 07, 09, 15, 26 | [Many-copy rate](SIGNAL_IDLER_ENTANGLEMENT.md#entanglement-distilled-from-many-copies) |
| 28 | Can the asymptotic rate be transferred to exact dynamics? | Use excitation conservation and energy-constrained entropy continuity to establish the logarithmic rate. | 14, 17, 26, 27 | [Many-copy rate](SIGNAL_IDLER_ENTANGLEMENT.md#entanglement-distilled-from-many-copies) |
| 29 | What survives at finite pump brightness? | Recompute the exact-sector singlet fractions and compare every bin with the marking approximation. | 02, 22, 24, 28 | [Reproducibility](../REPRODUCIBILITY.md#scientific-checks) |
| 30 | Which comparison answers which optical question? | Reconcile count validity, pure-state failure, pump entropy, and operational signal–idler extraction in the same model. | 16, 21, 23, 25, 28, 29 | [Overview](../README.md) · [Source attribution](SOURCES.md) |

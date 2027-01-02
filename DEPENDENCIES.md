# Citations and proof dependencies

[Home](README.md) · [All papers](PAPERS.md) · [Research map](RESEARCH-MAP.md) · [Machine-readable data](dependencies.yml)

**39 papers · 154 citation pairs · 2 January 2027**

To find the results a paper uses, start with its **Proof** and **Hypothesis** columns. Follow the paper name for the cited results and links to the relevant PDF pages. The reverse index under each paper lists all papers that cite it.

## Reading the map

Each row in the index starts with the citing paper. Each pair has one primary role, with proof use taking priority. A dependency may affect just one corollary. The map records how results are used and does not certify the proofs.

| Role | Pairs | Meaning |
|---|---:|---|
| Proof | 57 | A proof or derivation uses a cited result. |
| Hypothesis | 4 | A cited result verifies a hypothesis for a particular case. |
| Rederived | 28 | The paper also derives the result or the part it needs. |
| Application | 6 | An example, interpretation or follow-up observation uses or illustrates the result. |
| Context | 59 | The citation identifies background, a comparison, notation or a method. |

The 57 proof links and 4 hypothesis links form an acyclic graph. For example, [Abel](#abel), [Exceptional](#exceptional) and [Bayesian](#bayesian) cite one another. Exceptional and Bayesian both use results from Abel. Exceptional gives a probabilistic interpretation after proving Theorem 5, and Bayesian cites that theorem in a closing observation about Lie algebras.

**Indirect inputs** are papers reachable through two or more proof or hypothesis links, excluding direct inputs. A path alone does not establish that the same theorem is needed at every step.

## Index

| Paper | Proof | Hypothesis | All citations |
|---|---|---|---:|
| [Abel](#abel) | — | — | 2 |
| [Exceptional](#exceptional) | [Abel](#abel) | — | 2 |
| [Bayesian](#bayesian) | [Abel](#abel) | — | 2 |
| [Sum-Direct](#sum-direct) | — | — | 1 |
| [Change-of-Base](#change-of-base) | [Abel](#abel) | — | 1 |
| [MomentDepth-A](#momentdepth-a) | — | — | 0 |
| [RobustQuadrature-B](#robustquadrature-b) | — | — | 1 |
| [IterationPairs-C](#iterationpairs-c) | [Change-of-Base](#change-of-base) | — | 1 |
| [Grid-D](#grid-d) | [MomentDepth-A](#momentdepth-a), [RobustQuadrature-B](#robustquadrature-b) | — | 2 |
| [Period-E](#period-e) | — | — | 4 |
| [Abel-G](#abel-g) | — | [Change-of-Base](#change-of-base) | 2 |
| [Frequency-F](#frequency-f) | — | — | 1 |
| [Abel-G2](#abel-g2) | [Abel-G](#abel-g) | [Change-of-Base](#change-of-base) | 2 |
| [KL-H](#kl-h) | — | — | 1 |
| [Abel-G3](#abel-g3) | [Abel-G](#abel-g) | [Change-of-Base](#change-of-base) | 3 |
| [KL-I1](#kl-i1) | — | — | 1 |
| [KL-J1](#kl-j1) | [KL-H](#kl-h) | — | 2 |
| [KL-I2](#kl-i2) | [KL-H](#kl-h) | — | 2 |
| [KL-J2](#kl-j2) | [KL-H](#kl-h) | — | 3 |
| [KL-I3](#kl-i3) | [KL-H](#kl-h), [KL-I1](#kl-i1) | — | 3 |
| [Abel-G6](#abel-g6) | [Abel-G](#abel-g), [Abel-G2](#abel-g2), [Abel-G3](#abel-g3) | — | 3 |
| [Relative-Invariants](#relative-invariants) | — | — | 5 |
| [Relative-Arithmetic](#relative-arithmetic) | — | — | 3 |
| [Iteration-Information](#iteration-information) | [Abel](#abel), [Change-of-Base](#change-of-base) | — | 2 |
| [Iteration-Successor](#iteration-successor) | [Iteration-Information](#iteration-information) | [Abel](#abel) | 3 |
| [Abel-G4-G7](#abel-g4-g7) | [Change-of-Base](#change-of-base), [Abel-G3](#abel-g3), [Abel-G](#abel-g) | — | 7 |
| [Abel-G9](#abel-g9) | [Change-of-Base](#change-of-base), [Abel-G3](#abel-g3), [Abel-G](#abel-g), [Abel-G4-G7](#abel-g4-g7) | — | 4 |
| [Abel-G8](#abel-g8) | [Change-of-Base](#change-of-base), [Abel-G](#abel-g), [Abel-G3](#abel-g3) | — | 3 |
| [Abel-G10](#abel-g10) | — | — | 1 |
| [Abel-G11](#abel-g11) | [Abel-G](#abel-g), [Abel-G8](#abel-g8), [Abel-G9](#abel-g9), [Abel-G10](#abel-g10), [Change-of-Base](#change-of-base) | — | 6 |
| [Abel-G5](#abel-g5) | [Change-of-Base](#change-of-base), [Abel-G](#abel-g), [Abel-G2](#abel-g2), [Abel-G3](#abel-g3), [Abel-G8](#abel-g8), [Abel-G9](#abel-g9), [Abel-G10](#abel-g10), [Abel-G11](#abel-g11) | — | 9 |
| [Iteration-Dimension](#iteration-dimension) | — | — | 0 |
| [Iteration-Radicals](#iteration-radicals) | [Iteration-Dimension](#iteration-dimension) | — | 1 |
| [Frequency-Erasures](#frequency-erasures) | — | — | 1 |
| [Recovering-Mathematical-Structure](#recovering-mathematical-structure) | [Abel-G11](#abel-g11), [Frequency-Erasures](#frequency-erasures) | — | 34 |
| [Relative-Entropy-Survey](#relative-entropy-survey) | [KL-I2](#kl-i2) | — | 7 |
| [Abel-Transitions-Survey](#abel-transitions-survey) | [Abel-G6](#abel-g6), [Abel-G9](#abel-g9), [Abel-G8](#abel-g8), [Abel-G10](#abel-g10), [Abel-G11](#abel-g11), [Abel-G5](#abel-g5) | — | 13 |
| [Tetration-Rigidity-Survey](#tetration-rigidity-survey) | — | — | 6 |
| [Relative-Arithmetic-Survey](#relative-arithmetic-survey) | [Abel](#abel), [Change-of-Base](#change-of-base), [IterationPairs-C](#iterationpairs-c), [Iteration-Successor](#iteration-successor), [Abel-G11](#abel-g11) | — | 10 |

## Evidence by paper

The heading links in the index lead to the versions examined. Reference labels link to the bibliography. Page links open a relevant passage within the listed PDF pages. “Unversioned” means the original citation omits the version. The YAML uses the same BibTeX keys as [papers.yml](papers.yml).

### Abel

**Abel functions for exponential maps: Kneser's construction, sharp growth and analytic dependence**  
[2612.06091v2](https://hexagonmath.org/2612.06091v2) · `Kato2026Abel`

**Cited by** [Exceptional](#exceptional), [Bayesian](#bayesian), [Change-of-Base](#change-of-base), [Relative-Invariants](#relative-invariants), [Relative-Arithmetic](#relative-arithmetic), [Iteration-Information](#iteration-information), [Iteration-Successor](#iteration-successor), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey), [Tetration-Rigidity-Survey](#tetration-rigidity-survey), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [12](https://hexagonmath.org/pdf/2612.06091v2#page=22) | [Exceptional](#exceptional) · Unversioned | Application | [21](https://hexagonmath.org/pdf/2612.06091v2#page=21) | The growth bounds meet the hypotheses of the exceptional-pair criterion in Theorems 4–5. |
| [13](https://hexagonmath.org/pdf/2612.06091v2#page=22) | [Bayesian](#bayesian) · Unversioned | Application | [21](https://hexagonmath.org/pdf/2612.06091v2#page=21) | Theorem C identifies the phase law studied in §7. Theorems D and E also apply there. |

[Back to index](#index)

### Exceptional

**Lie algebras generated by tetration at integer heights: exceptional pairs and the Kneser case**  
[2612.06796v2](https://hexagonmath.org/2612.06796v2) · `Kato2026Pairs`

**Cited by** [Abel](#abel), [Bayesian](#bayesian), [Sum-Direct](#sum-direct), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Tetration-Rigidity-Survey](#tetration-rigidity-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2612.06796v2#page=13) | [Abel](#abel) · Unversioned | Proof | [11–12](https://hexagonmath.org/pdf/2612.06796v2#page=11) | Theorem 5 uses the normalization of Theorem C and §7.2, analyticity from Theorem D and the growth bound in Theorem E (1.7). The height reparametrization also uses Theorem D. |
| [2](https://hexagonmath.org/pdf/2612.06796v2#page=13) | [Bayesian](#bayesian) · Unversioned | Application | [11–12](https://hexagonmath.org/pdf/2612.06796v2#page=11) | After proving Theorem 5, the paper uses Theorem 7.6 and (7.6) to express velocity through the endpoint density. |

[Back to index](#index)

### Bayesian

**A Bayesian characterization of the Cauchy family and the complex logarithm**  
[2612.06807v2](https://hexagonmath.org/2612.06807v2) · `Kato2026Bayes`

**Cited by** [Abel](#abel), [Exceptional](#exceptional), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Tetration-Rigidity-Survey](#tetration-rigidity-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2612.06807v2#page=19) | [Abel](#abel) · Unversioned | Proof | [15–18](https://hexagonmath.org/pdf/2612.06807v2#page=15) | The quotient in §3 and the normalization in Theorem C and §7.2 identify the phase law. Theorems D and E supply regularity in Theorem 7.6 and the estimate for Corollary 7.7. |
| [2](https://hexagonmath.org/pdf/2612.06807v2#page=19) | [Exceptional](#exceptional) · Unversioned | Application | [18](https://hexagonmath.org/pdf/2612.06807v2#page=18) | The closing observation in §7 invokes Theorem 5 for infinite dimensionality of the Lie algebra. The phase law and Corollary 7.7 precede this observation. |

[Back to index](#index)

### Sum-Direct

**Linear relations associated with integer tetration: Polynomial independence and algebraic rigidity**  
[2612.07299v2](https://hexagonmath.org/2612.07299v2) · `Kato2026Relations`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Tetration-Rigidity-Survey](#tetration-rigidity-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [4](https://hexagonmath.org/pdf/2612.07299v2#page=13) | [Exceptional](#exceptional) · v2 | Rederived | [1–2,4,10](https://hexagonmath.org/pdf/2612.07299v2#page=1) | Theorem 2 and Proposition 6.1 motivate the question. The paper proves the algebraic independence equivalent to Proposition 4.1 again. |

[Back to index](#index)

### Change-of-Base

**Change of base in tetration defines the integers**  
[2612.08229v2](https://hexagonmath.org/2612.08229v2) · `Kato2026Integers`

**Cited by** [IterationPairs-C](#iterationpairs-c), [Abel-G](#abel-g), [Abel-G2](#abel-g2), [Abel-G3](#abel-g3), [Relative-Invariants](#relative-invariants), [Relative-Arithmetic](#relative-arithmetic), [Iteration-Information](#iteration-information), [Iteration-Successor](#iteration-successor), [Abel-G4-G7](#abel-g4-g7), [Abel-G9](#abel-g9), [Abel-G8](#abel-g8), [Abel-G11](#abel-g11), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey), [Tetration-Rigidity-Survey](#tetration-rigidity-survey), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [12](https://hexagonmath.org/pdf/2612.08229v2#page=19) | [Abel](#abel) · v2 | Proof | [3,12,15](https://hexagonmath.org/pdf/2612.08229v2#page=3) | Facts F1–F3 use Theorem A, Proposition 3.1, §7.2 and Theorem F for continuation and definability in Theorems B and C. Appendix A also uses F4–F5. Theorem A of the citing paper is independent. |

[Back to index](#index)

### MomentDepth-A

**Maximum halfspace depth on the moment curve: Uniqueness in every dimension and exact values through dimension seven**  
[2612.10138v1](https://hexagonmath.org/2612.10138v1) · `Kato2026MomentDepth`

**Cited by** [RobustQuadrature-B](#robustquadrature-b), [Grid-D](#grid-d), [Period-E](#period-e), [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

This paper cites no other paper in this collection.

[Back to index](#index)

### RobustQuadrature-B

**Optimal deletion-robust quadrature for arbitrary interior moment targets: Exact sample counts and stability of positive weights**  
[2612.10199v2](https://hexagonmath.org/2612.10199v2) · `Kato2026RobustQuadrature`

**Cited by** [Grid-D](#grid-d), [Period-E](#period-e), [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [4](https://hexagonmath.org/pdf/2612.10199v2#page=17) | [MomentDepth-A](#momentdepth-a) · v1 | Context | [2,8](https://hexagonmath.org/pdf/2612.10199v2#page=2) | The atomless bound recovers the upper estimate of Corollary 6.2 for continuous depth. |

[Back to index](#index)

### IterationPairs-C

**Defining the Integers from Pairs of Individually O-Minimal Iteration Structures**  
[2612.10176v2](https://hexagonmath.org/2612.10176v2) · `Kato2026IterationPairs`

**Cited by** [Period-E](#period-e), [Abel-G](#abel-g), [Relative-Arithmetic](#relative-arithmetic), [Abel-G4-G7](#abel-g4-g7), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** [Abel](#abel)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [11](https://hexagonmath.org/pdf/2612.10176v2#page=19) | [Change-of-Base](#change-of-base) · v2 | Proof | [9,11–13](https://hexagonmath.org/pdf/2612.10176v2#page=9) | The half-line result in Theorem 6.6 supplies asymptotic periodicity and nowhere analyticity for Corollary 3.4, used in Proposition 3.6. |

[Back to index](#index)

### Grid-D

**Deletion robustness on equally spaced moment curves: The cost of prescribing the empirical mean**  
[2612.10361v2](https://hexagonmath.org/2612.10361v2) · `Kato2026Grid`

**Cited by** [Period-E](#period-e), [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [8](https://hexagonmath.org/pdf/2612.10361v2#page=12) | [MomentDepth-A](#momentdepth-a) · v1 | Proof | [6](https://hexagonmath.org/pdf/2612.10361v2#page=6) | Uniqueness in Theorem 1.1 identifies the fixed-degree limit of maximizers. The lower bound in Corollary 6.2 has another justification. |
| [9](https://hexagonmath.org/pdf/2612.10361v2#page=12) | [RobustQuadrature-B](#robustquadrature-b) · v2 | Proof | [1,5,7](https://hexagonmath.org/pdf/2612.10361v2#page=1) | Theorem 1.1 and Proposition 3.2 yield the low-degree bounds for strict and closed constraints. The product bound in the citing paper also has a direct proof. |

[Back to index](#index)

### Period-E

**Exact period recovery from moving windows under polynomial amplitude distortions**  
[2612.10393v2](https://hexagonmath.org/2612.10393v2) · `Kato2026Period`

**Cited by** [Frequency-F](#frequency-f), [KL-H](#kl-h), [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2612.10393v2#page=11) | [IterationPairs-C](#iterationpairs-c) · v2 | Rederived | [2–3,7](https://hexagonmath.org/pdf/2612.10393v2#page=2) | The representative and common target from the proof of Theorem 4.3 are constructed again, with an explicit completeness argument. |
| [13](https://hexagonmath.org/pdf/2612.10393v2#page=11) | [MomentDepth-A](#momentdepth-a) · v1 | Context | [5](https://hexagonmath.org/pdf/2612.10393v2#page=5) | The continuous depth problem for a uniform parameter provides a comparison with finite sites. |
| [14](https://hexagonmath.org/pdf/2612.10393v2#page=11) | [RobustQuadrature-B](#robustquadrature-b) · v2 | Context | [5–6](https://hexagonmath.org/pdf/2612.10393v2#page=5) | Theorem 1.1 supplies the free-site benchmark. Section 1 discusses the open-side criterion. |
| [15](https://hexagonmath.org/pdf/2612.10393v2#page=11) | [Grid-D](#grid-d) · v2 | Rederived | [5–6](https://hexagonmath.org/pdf/2612.10393v2#page=5) | Proposition 3.4 cites Lemma 2.1 for the lower bound and then derives it directly before constructing weights. |

[Back to index](#index)

### Abel-G

**Scales of exponential Abel transitions: Uniform recovery of the unit and criteria for multiplication**  
[2612.10405v2](https://hexagonmath.org/2612.10405v2) · `Kato2026AbelTransitions`

**Cited by** [Abel-G2](#abel-g2), [Abel-G3](#abel-g3), [Abel-G6](#abel-g6), [Relative-Invariants](#relative-invariants), [Abel-G4-G7](#abel-g4-g7), [Abel-G9](#abel-g9), [Abel-G8](#abel-g8), [Abel-G11](#abel-g11), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** [Abel](#abel)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [8](https://hexagonmath.org/pdf/2612.10405v2#page=12) | [IterationPairs-C](#iterationpairs-c) · v2 | Rederived | [1–4](https://hexagonmath.org/pdf/2612.10405v2#page=1) | The paper extends the halving argument and derives the estimates behind Proposition 3.6 again. |
| [9](https://hexagonmath.org/pdf/2612.10405v2#page=12) | [Change-of-Base](#change-of-base) · v2 | Hypothesis | [1,7](https://hexagonmath.org/pdf/2612.10405v2#page=1) | Fact 1.1 uses Theorem 6.6 to establish nonconstant drift and exclude flat intervals in the analytic case. The general Theorem 5.1 does not need this input. |

[Back to index](#index)

### Frequency-F

**The cost of short windows in frequency recovery with a polynomial trend**  
[2612.10553v2](https://hexagonmath.org/2612.10553v2) · `Kato2026Frequency`

**Cited by** [Frequency-Erasures](#frequency-erasures), [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [E](https://hexagonmath.org/pdf/2612.10553v2#page=12) | [Period-E](#period-e) · v2 | Context | [4](https://hexagonmath.org/pdf/2612.10553v2#page=4) | The sampling conditions for a continuum of windows are compared with those for one window. |

[Back to index](#index)

### Abel-G2

**Beyond the halving scale of exponential Abel transitions**  
[2612.10576v2](https://hexagonmath.org/2612.10576v2) · `Kato2026BeyondHalvingScale`

**Cited by** [Abel-G3](#abel-g3), [Abel-G6](#abel-g6), [Relative-Invariants](#relative-invariants), [Abel-G4-G7](#abel-g4-g7), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** [Abel](#abel)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [G](https://hexagonmath.org/pdf/2612.10576v2#page=15) | [Abel-G](#abel-g) · v2 | Proof | [2,5,8,10–12](https://hexagonmath.org/pdf/2612.10576v2#page=2) | Proposition 1.2, Theorem 2.1 and Lemma 3.1 provide the integer and quotient criteria and rapid decay used for shrinking windows and Theorem 11. |
| [T](https://hexagonmath.org/pdf/2612.10576v2#page=15) | [Change-of-Base](#change-of-base) · v2 | Hypothesis | [2,11](https://hexagonmath.org/pdf/2612.10576v2#page=2) | Theorem 6.6 establishes nonconstant drift for the analytic applications of Theorems 4 and 11. |

[Back to index](#index)

### KL-H

**Characterizing relative entropy by one fixed three-point moment constraint**  
[2612.10586v2](https://hexagonmath.org/2612.10586v2) · `Kato2026RelativeEntropy`

**Cited by** [KL-I1](#kl-i1), [KL-J1](#kl-j1), [KL-I2](#kl-i2), [KL-J2](#kl-j2), [KL-I3](#kl-i3), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Entropy-Survey](#relative-entropy-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [K](https://hexagonmath.org/pdf/2612.10586v2#page=14) | [Period-E](#period-e) · v2 | Context | [2](https://hexagonmath.org/pdf/2612.10586v2#page=2) | The projection identity in §4 motivates the characterization problem. |

[Back to index](#index)

### Abel-G3

**Interpreting the real exponential field and recovering parameters from Abel transitions**  
[2612.10843v2](https://hexagonmath.org/2612.10843v2) · `Kato2026AbelParameterRecovery`

**Cited by** [Abel-G6](#abel-g6), [Relative-Invariants](#relative-invariants), [Abel-G4-G7](#abel-g4-g7), [Abel-G9](#abel-g9), [Abel-G8](#abel-g8), [Abel-G11](#abel-g11), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** [Abel](#abel)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [G](https://hexagonmath.org/pdf/2612.10843v2#page=9) | [Abel-G](#abel-g) · v2 | Proof | [1–2,5–6,8](https://hexagonmath.org/pdf/2612.10843v2#page=1) | Theorem 5.1 recovers the unit. Proposition 1.2 supplies integer and density criteria. Theorem 7.1 is used in the implication from (3) in Proposition 4. |
| [G2](https://hexagonmath.org/pdf/2612.10843v2#page=9) | [Abel-G2](#abel-g2) · v2 | Context | [2,7](https://hexagonmath.org/pdf/2612.10843v2#page=2) | Theorems 7 and 11 provide comparisons. The paper spells out the normalization and coordinate shift from §1.1. |
| [T](https://hexagonmath.org/pdf/2612.10843v2#page=9) | [Change-of-Base](#change-of-base) · v2 | Hypothesis | [1](https://hexagonmath.org/pdf/2612.10843v2#page=1) | Theorem 6.6 supplies nonconstant drift for the analytic applications of Theorems 5 and 11. Theorem 6 allows arbitrary drift. |

[Back to index](#index)

### KL-I1

**Identifying rewards and information costs from constrained choice**  
[2612.10978v2](https://hexagonmath.org/2612.10978v2) · `Kato2026ConstrainedChoice`

**Cited by** [KL-J1](#kl-j1), [KL-I2](#kl-i2), [KL-I3](#kl-i3), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Entropy-Survey](#relative-entropy-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [H](https://hexagonmath.org/pdf/2612.10978v2#page=9) | [KL-H](#kl-h) · v2 | Rederived | [3,5](https://hexagonmath.org/pdf/2612.10978v2#page=3) | Theorem 1 gives a special case. The paper reproduces the one-sided counterexample of Proposition 4. |

[Back to index](#index)

### KL-J1

**Characterizing relative entropy by invariance under likelihood tilts**  
[2612.11098v2](https://hexagonmath.org/2612.11098v2) · `Kato2026LikelihoodTilts`

**Cited by** [KL-J2](#kl-j2), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Entropy-Survey](#relative-entropy-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [H](https://hexagonmath.org/pdf/2612.11098v2#page=12) | [KL-H](#kl-h) · v2 | Proof | [2–4,9](https://hexagonmath.org/pdf/2612.11098v2#page=2) | Theorem 1 and Corollary 3 support the dense tests in Theorem 1 and global identification. Proposition 4 also supplies a one-sided counterexample. |
| [I1](https://hexagonmath.org/pdf/2612.11098v2#page=12) | [KL-I1](#kl-i1) · v2 | Context | [2](https://hexagonmath.org/pdf/2612.11098v2#page=2) | The paper compares the problem of recovering rewards and costs on the same three sites. |

[Back to index](#index)

### KL-I2

**Stability of KL choice and finite-design estimation of information costs under a three-point mean constraint**  
[2612.11147v2](https://hexagonmath.org/2612.11147v2) · `Kato2026KLChoiceStability`

**Cited by** [KL-J2](#kl-j2), [KL-I3](#kl-i3), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Entropy-Survey](#relative-entropy-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [H](https://hexagonmath.org/pdf/2612.11147v2#page=16) | [KL-H](#kl-h) · v2 | Proof | [2–3](https://hexagonmath.org/pdf/2612.11147v2#page=2) | Theorem 1 for ordinary projections uses the stationarity estimate from Lemma 2 and Theorem 5. Rewarded choices have a separate quantitative argument. |
| [I1](https://hexagonmath.org/pdf/2612.11147v2#page=16) | [KL-I1](#kl-i1) · v2 | Context | [2,5–7](https://hexagonmath.org/pdf/2612.11147v2#page=2) | Theorems 1 and 3 provide the exact benchmark and test sets. Corollary 4.1 uses the test conditions, and the paper develops the smooth version of the local argument in Lemma A. |

[Back to index](#index)

### KL-J2

**Likelihood-tilt sensitivity of moment-constrained divergence projections on three points**  
[2612.11284v2](https://hexagonmath.org/2612.11284v2) · `Kato2026LikelihoodTiltSensitivity`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Entropy-Survey](#relative-entropy-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [J](https://hexagonmath.org/pdf/2612.11284v2#page=13) | [KL-J1](#kl-j1) · v2 | Context | [2,8](https://hexagonmath.org/pdf/2612.11284v2#page=2) | Theorem 1 provides a comparison with exact invariance. Theorem 3 of the citing paper uses a separate orbit argument. |
| [K](https://hexagonmath.org/pdf/2612.11284v2#page=13) | [KL-H](#kl-h) · v2 | Proof | [2–4](https://hexagonmath.org/pdf/2612.11284v2#page=2) | Proposition 2 uses the stationarity estimate from Lemma 2 and Theorem 5. Theorem 3 is independent of this estimate. |
| [KI2](https://hexagonmath.org/pdf/2612.11284v2#page=13) | [KL-I2](#kl-i2) · v2 | Rederived | [2–3](https://hexagonmath.org/pdf/2612.11284v2#page=2) | Proposition 2 follows from Theorem 1 and (3)–(4). The paper also derives it from the stationarity bound in KL-H. |

[Back to index](#index)

### KL-I3

**From a three-action calibration to reward recovery in regularized control**  
[2612.11320v2](https://hexagonmath.org/2612.11320v2) · `Kato2026RewardRecovery`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Entropy-Survey](#relative-entropy-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [H](https://hexagonmath.org/pdf/2612.11320v2#page=10) | [KL-H](#kl-h) · v2 | Proof | [3](https://hexagonmath.org/pdf/2612.11320v2#page=3) | Theorem 1 on dynamic calibration applies the all-priors case of the projection result in Theorem 1. |
| [I1](https://hexagonmath.org/pdf/2612.11320v2#page=10) | [KL-I1](#kl-i1) · v2 | Proof | [3–4](https://hexagonmath.org/pdf/2612.11320v2#page=3) | Section 2.2 uses Theorems 1 and 3 for one-sided tests and nonzero contrast. Basic dynamic calibration also follows from KL-H. |
| [I2](https://hexagonmath.org/pdf/2612.11320v2#page=10) | [KL-I2](#kl-i2) · v2 | Context | [9](https://hexagonmath.org/pdf/2612.11320v2#page=9) | Static stability estimates provide a comparison with dynamic observation design. |

[Back to index](#index)

### Abel-G6

**Definable families of slopes and centralizers of Abel time changes**  
[2612.12010v2](https://hexagonmath.org/2612.12010v2) · `Kato2026AbelCentralizers`

**Cited by** [Abel-G4-G7](#abel-g4-g7), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** [Abel](#abel), [Change-of-Base](#change-of-base)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [G](https://hexagonmath.org/pdf/2612.12010v2#page=9) | [Abel-G](#abel-g) · v2 | Proof | [5–6](https://hexagonmath.org/pdf/2612.12010v2#page=5) | Proposition 1.2 supplies the integers, a local field and a density criterion in the Abel application. The stronger Theorem 7.1 is unnecessary. |
| [G2](https://hexagonmath.org/pdf/2612.12010v2#page=9) | [Abel-G2](#abel-g2) · v2 | Proof | [1–4](https://hexagonmath.org/pdf/2612.12010v2#page=1) | Proposition 8 and the first part of Theorem 9 give sequence asymptotics and periodic approximation for Theorem 1 and the rigidity arguments. |
| [G3](https://hexagonmath.org/pdf/2612.12010v2#page=9) | [Abel-G3](#abel-g3) · v2 | Proof | [1,5–6](https://hexagonmath.org/pdf/2612.12010v2#page=1) | Lemma 1 and Theorems 2–3 give the interpreted field and coordinates. Theorem 12 supplies rational time dilations for the centralizer argument. |

[Back to index](#index)

### Relative-Invariants

**Two exponential maps determine the scale of Abel differences**  
[2612.12050v2](https://hexagonmath.org/2612.12050v2) · `Kato2026RelativeInvariants`

**Cited by** [Abel-G4-G7](#abel-g4-g7), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [3](https://hexagonmath.org/pdf/2612.12050v2#page=12) | [Abel](#abel) · v2 | Application | [10](https://hexagonmath.org/pdf/2612.12050v2#page=10) | Normalized Kneser coordinates illustrate the choice of one coordinate per base. |
| [4](https://hexagonmath.org/pdf/2612.12050v2#page=12) | [Change-of-Base](#change-of-base) · v2 | Rederived | [2,5](https://hexagonmath.org/pdf/2612.12050v2#page=2) | Proposition 3.1 gives a stronger bound on a smaller domain. Lemma 10 proves the required estimate directly for all bases above one. |
| [5](https://hexagonmath.org/pdf/2612.12050v2#page=12) | [Abel-G](#abel-g) · v2 | Context | [2](https://hexagonmath.org/pdf/2612.12050v2#page=2) | The citation points to related work on transitions and definability. |
| [6](https://hexagonmath.org/pdf/2612.12050v2#page=12) | [Abel-G3](#abel-g3) · v2 | Context | [2,5](https://hexagonmath.org/pdf/2612.12050v2#page=2) | Theorem 7 and Corollary 9 provide another route to identification. The present argument uses simultaneous semiconjugacy. |
| [7](https://hexagonmath.org/pdf/2612.12050v2#page=12) | [Abel-G2](#abel-g2) · v2 | Context | [2–3](https://hexagonmath.org/pdf/2612.12050v2#page=2) | The normalization of the parameter agrees with §1.1. |

[Back to index](#index)

### Relative-Arithmetic

**Arithmetic from ratios on a common domain**  
[2612.12152v2](https://hexagonmath.org/2612.12152v2) · `Kato2026RelativeArithmetic`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [3](https://hexagonmath.org/pdf/2612.12152v2#page=16) | [Abel](#abel) · v2 | Context | [2,14](https://hexagonmath.org/pdf/2612.12152v2#page=2) | The paper compares local multiplication and inversion in §9.2 and the normalized coordinates in §9.5. |
| [15](https://hexagonmath.org/pdf/2612.12152v2#page=16) | [Change-of-Base](#change-of-base) · v2 | Context | [3,11,13](https://hexagonmath.org/pdf/2612.12152v2#page=3) | The comparisons concern periods in Lemma 6.1, coding in Lemma 7.1 and real parameters in Theorem C. |
| [16](https://hexagonmath.org/pdf/2612.12152v2#page=16) | [IterationPairs-C](#iterationpairs-c) · v2 | Context | [3,13](https://hexagonmath.org/pdf/2612.12152v2#page=3) | Proposition 3.1 and Theorem 1.1 illustrate a dichotomy and another method of recovering the integers. |

[Back to index](#index)

### Iteration-Information

**Named iterates and a variable base: limits of arithmetic recovery**  
[2612.12195v3](https://hexagonmath.org/2612.12195v3) · `Kato2026IterationInformation`

**Cited by** [Iteration-Successor](#iteration-successor), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [2](https://hexagonmath.org/pdf/2612.12195v3#page=22) | [Abel](#abel) · v2 | Proof | [1,5,7](https://hexagonmath.org/pdf/2612.12195v3#page=1) | Theorem D and §7 supply analyticity, positive derivatives and range for the named graphs. Theorem F concerns the variable-base comparison. |
| [3](https://hexagonmath.org/pdf/2612.12195v3#page=22) | [Change-of-Base](#change-of-base) · v2 | Proof | [6,11,13,16–17](https://hexagonmath.org/pdf/2612.12195v3#page=6) | Section 6 and later arguments use Theorem A for asymptotic periodicity and nowhere analyticity and Proposition 3.1 for approximation. The bounded drift on page 6 is proved directly. |

[Back to index](#index)

### Iteration-Successor

**Free generation by Kneser tetrations and the exclusion of successor**  
[2612.12397v3](https://hexagonmath.org/2612.12397v3) · `Kato2026IterationSuccessor`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** [Change-of-Base](#change-of-base)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2612.12397v3#page=14) | [Iteration-Information](#iteration-information) · v3 | Proof | [2,13](https://hexagonmath.org/pdf/2612.12397v3#page=2) | Proposition 6 reduces definability to a single word for the second assertion of Corollary 1.2. Theorem 1.1 on freeness does not require this reduction. |
| [2](https://hexagonmath.org/pdf/2612.12397v3#page=14) | [Abel](#abel) · v2 | Hypothesis | [1–2,13](https://hexagonmath.org/pdf/2612.12397v3#page=1) | The analytic Kneser branches have positive derivatives and the required global range for the definability application. The germ argument has weaker hypotheses. |
| [3](https://hexagonmath.org/pdf/2612.12397v3#page=14) | [Change-of-Base](#change-of-base) · v2 | Context | [2](https://hexagonmath.org/pdf/2612.12397v3#page=2) | The detection argument refines the propagation of smallness in Theorem 4.1. |

[Back to index](#index)

### Abel-G4-G7

**Recovering multiplication from Abel transitions via invariant sets and difference relations**  
[2612.13354v1](https://hexagonmath.org/2612.13354v1) · `Kato2026AbelInvariantSets`

**Cited by** [Abel-G9](#abel-g9), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** [Abel](#abel)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [6](https://hexagonmath.org/pdf/2612.13354v1#page=10) | [Abel-G2](#abel-g2) · Unversioned | Context | [3](https://hexagonmath.org/pdf/2612.13354v1#page=3) | The paper compares its invariant-set test with the slow clocks of Theorem 11. |
| [7](https://hexagonmath.org/pdf/2612.13354v1#page=10) | [Change-of-Base](#change-of-base) · Unversioned | Proof | [1,3](https://hexagonmath.org/pdf/2612.13354v1#page=1) | Theorem 6.6 supplies a nonconstant periodic drift in §1, enabling recovery of the time integers. |
| [8](https://hexagonmath.org/pdf/2612.13354v1#page=10) | [Abel-G6](#abel-g6) · Unversioned | Context | [3](https://hexagonmath.org/pdf/2612.13354v1#page=3) | The comparison concerns centralizers of rational time dilations and invariance under variable displacement. |
| [9](https://hexagonmath.org/pdf/2612.13354v1#page=10) | [IterationPairs-C](#iterationpairs-c) · Unversioned | Context | [3](https://hexagonmath.org/pdf/2612.13354v1#page=3) | The paper contrasts observed asymptotic data with recovery of an unknown horizontal coordinate. |
| [10](https://hexagonmath.org/pdf/2612.13354v1#page=10) | [Abel-G3](#abel-g3) · Unversioned | Proof | [1–8](https://hexagonmath.org/pdf/2612.13354v1#page=1) | Lemma 1 and Theorems 2, 3 and 7 supply the interpreted field, approximate coordinates and time map. Proposition 4 and Corollary 10 connect multiplication and coordinate recovery in Theorems A and 5.1. |
| [11](https://hexagonmath.org/pdf/2612.13354v1#page=10) | [Abel-G](#abel-g) · Unversioned | Proof | [1,3](https://hexagonmath.org/pdf/2612.13354v1#page=1) | Proposition 1.2 recovers the time integers. Theorem 7.1 supplies multiplication from a dense and codense time set. |
| [12](https://hexagonmath.org/pdf/2612.13354v1#page=10) | [Relative-Invariants](#relative-invariants) · Unversioned | Context | [3](https://hexagonmath.org/pdf/2612.13354v1#page=3) | Theorem 11 and Corollary 12(ii) concern rigidity of difference relations. Lemma 4.1 of the citing paper constructs a definable correspondence. |

[Back to index](#index)

### Abel-G9

**Sparse interpolation of Abel transitions and the o-minimal two-group question**  
[2612.13465v1](https://hexagonmath.org/2612.13465v1) · `Kato2026SparseAbel`

**Cited by** [Abel-G10](#abel-g10), [Abel-G11](#abel-g11), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** [Abel](#abel)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [7](https://hexagonmath.org/pdf/2612.13465v1#page=15) | [Change-of-Base](#change-of-base) · Unversioned | Proof | [1](https://hexagonmath.org/pdf/2612.13465v1#page=1) | Theorem 6.6 supplies the periodic drift in §1. For distinct parameters the drift is nowhere real analytic and hence nonconstant. |
| [8](https://hexagonmath.org/pdf/2612.13465v1#page=15) | [Abel-G3](#abel-g3) · Unversioned | Proof | [1,2,11](https://hexagonmath.org/pdf/2612.13465v1#page=1) | Lemma 1 and Theorems 2, 3 and 7 give the interpreted exponential field, approximate coordinates, parameters and time map. Section 4.1 reapplies §§2–3 after removing the periodic phase. |
| [9](https://hexagonmath.org/pdf/2612.13465v1#page=15) | [Abel-G](#abel-g) · Unversioned | Proof | [1,2,14](https://hexagonmath.org/pdf/2612.13465v1#page=1) | Proposition 1.2 gives the time integers in §1 and multiplication in the irrational-slope case of Theorem 2. Lemma 4.2 gives smooth convergence to the limiting profile. |
| [10](https://hexagonmath.org/pdf/2612.13465v1#page=15) | [Abel-G4-G7](#abel-g4-g7) · Unversioned | Proof | [3,4,8,13](https://hexagonmath.org/pdf/2612.13465v1#page=3) | Proposition 3.1 uses Theorem A and Proposition 6.1 for coordinate recovery and transfer. Proposition 2.2 and Theorem 2 use Corollary 2.3 only for their additional conclusions about invariant sets. |

[Back to index](#index)

### Abel-G8

**Quasianalytic phases and uniform level bounds for translates of Abel transitions**  
[2612.13434v1](https://hexagonmath.org/2612.13434v1) · `Kato2026QuasianalyticAbel`

**Cited by** [Abel-G11](#abel-g11), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** [Abel](#abel)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [5](https://hexagonmath.org/pdf/2612.13434v1#page=15) | [Change-of-Base](#change-of-base) · Unversioned | Proof | [2,4,6](https://hexagonmath.org/pdf/2612.13434v1#page=2) | Theorem 6.6 gives the periodic limit and shows it is nowhere real analytic for distinct parameters. Nonconstancy is used with quasianalyticity to bound the orders of vanishing in §2. |
| [6](https://hexagonmath.org/pdf/2612.13434v1#page=16) | [Abel-G](#abel-g) · Unversioned | Proof | [2,3,7](https://hexagonmath.org/pdf/2612.13434v1#page=2) | Proposition 1.2 defines the time integers. Lemma 4.2 gives smooth convergence, and its proof supplies derivative estimates used in §3.1. Section 2 proves quantitative bounds separately. |
| [7](https://hexagonmath.org/pdf/2612.13434v1#page=16) | [Abel-G3](#abel-g3) · Unversioned | Proof | [1,2,3,6,12,13](https://hexagonmath.org/pdf/2612.13434v1#page=1) | Lemma 1 and Theorems 2, 3 and 7 supply the numerical exponential field, the coordinate Y and the ordered parameters. Proposition 4 transfers integer definability. The derivative estimates in §2 of the cited paper control orbit gaps and the growth of Y. |

[Back to index](#index)

### Abel-G10

**Finite Abel shifts and the o-minimal two-group question**  
[2701.00083v1](https://hexagonmath.org/2701.00083v1) · `Kato2027FiniteAbelShifts`

**Cited by** [Abel-G11](#abel-g11), [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [8](https://hexagonmath.org/pdf/2701.00083v1#page=19) | [Abel-G9](#abel-g9) · Unversioned | Rederived | [2,14,15](https://hexagonmath.org/pdf/2701.00083v1#page=2) | Section 5 answers the question in §5 of the cited paper about exponential boundedness of the standard interpolant. It adapts the half-shift argument of Proposition 3.3 and gives the orbit coding and group construction of Proposition 3.1 and Corollary 3.4 explicitly in the new setting. |

[Back to index](#index)

### Abel-G11

**Definable sets and multiplication for exponential Abel transitions**  
[2701.00111v1](https://hexagonmath.org/2701.00111v1) · `Kato2027DefinableAbelTransitions`

**Cited by** [Abel-G5](#abel-g5), [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** [Abel](#abel), [Abel-G3](#abel-g3), [Abel-G4-G7](#abel-g4-g7)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [7](https://hexagonmath.org/pdf/2701.00111v1#page=13) | [Abel-G](#abel-g) · Unversioned | Proof | [2,11,12](https://hexagonmath.org/pdf/2701.00111v1#page=2) | Proposition 5.2 uses the null-sequence criterion of Theorem 2.1 to recover multiplication for a smooth example. Proposition 5.1 repeats the period argument of Proposition 1.2. Remark 5.3 explains why Theorem 1.1 does not need the criterion. |
| [8](https://hexagonmath.org/pdf/2701.00111v1#page=13) | [Abel-G3](#abel-g3) · Unversioned | Context | [2](https://hexagonmath.org/pdf/2701.00111v1#page=2) | Section 1 contrasts interpretation of the real exponential field with defining ordinary multiplication on the time line. Theorem 1.1 answers the latter question for analytic pairs. |
| [9](https://hexagonmath.org/pdf/2701.00111v1#page=13) | [Abel-G8](#abel-g8) · Unversioned | Proof | [2,3](https://hexagonmath.org/pdf/2701.00111v1#page=2) | Lemma 2.1 and Theorem 1 supply the smooth conjugacy and derivative estimates in §2. The weight bounds for the restricted Denjoy–Carleman class enter the construction of the base structure. |
| [10](https://hexagonmath.org/pdf/2701.00111v1#page=13) | [Abel-G9](#abel-g9) · Unversioned | Proof | [2,10](https://hexagonmath.org/pdf/2701.00111v1#page=2) | Section 2 uses Lemma 1.1 for the conjugacy estimates (1a)–(1c). The discussion of Proposition 2.2 and the invariance criterion explains which earlier conclusions no longer require sparse interpolation. |
| [11](https://hexagonmath.org/pdf/2701.00111v1#page=13) | [Abel-G10](#abel-g10) · Unversioned | Proof | [2,3,5,7,8,9,12,13](https://hexagonmath.org/pdf/2701.00111v1#page=2) | Fact 2.A uses Lemmas 2.3, 2.5 and 2.6. The proof of Theorem 2.1 adapts §2.3 and Lemmas 2.7–2.8. Section 3 adapts the proof of Theorem 3.1. Section 4 applies the iteration result of Theorem 4.1 via Fact 2.B. Corollary 5.4 and Remark 5.5 compare the smooth and analytic settings. |
| [19](https://hexagonmath.org/pdf/2701.00111v1#page=14) | [Change-of-Base](#change-of-base) · Unversioned | Proof | [2,11](https://hexagonmath.org/pdf/2701.00111v1#page=2) | Theorem 6.6 supplies the periodic limiting drift on half-lines for Proposition 5.1. Distinct parameters give a nonconstant limit, allowing the period argument to recover the time integers. |

[Back to index](#index)

### Abel-G5

**Growth tests on finite intervals and rigidity of interpolation for Abel transitions**  
[2701.00227v1](https://hexagonmath.org/2701.00227v1) · `Kato2027AbelGrowthTests`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure), [Abel-Transitions-Survey](#abel-transitions-survey)  
**Indirect inputs** [Abel](#abel), [Abel-G4-G7](#abel-g4-g7)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [11](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Change-of-Base](#change-of-base) · Unversioned | Proof | [1,42,43,45,46](https://hexagonmath.org/pdf/2701.00227v1#page=1) | Theorem 6.6 gives nonconstant drift for analytic pairs. Appendix B uses it to exclude simultaneous analyticity of the two coordinates and local analyticity of the normalized lift. |
| [12](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G](#abel-g) · Unversioned | Proof | [1,2,5,22](https://hexagonmath.org/pdf/2701.00227v1#page=1) | Lemma 3.1 supplies the limiting drift. Proposition 1.2 yields multiplication from a definable ordering of type ω on a bounded interval. The paper compares its criterion with the null-sequence test of Theorem 2.1. |
| [13](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G2](#abel-g2) · Unversioned | Proof | [2,4,10,22](https://hexagonmath.org/pdf/2701.00227v1#page=2) | Section 9 uses Theorem 11(iii) for zero speed and Proposition 8 for the rational affine asymptote at finite positive speed. |
| [14](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G3](#abel-g3) · Unversioned | Proof | [1,2,3,4,5,6,7,9,10,11,23](https://hexagonmath.org/pdf/2701.00227v1#page=1) | Lemma 1 and Theorems 2 and 3 supply the interpreted exponential field, the clock and its derivative estimates. The time change in Theorem 7 provides an example. |
| [15](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G6](#abel-g6) · Unversioned | Application | [7](https://hexagonmath.org/pdf/2701.00227v1#page=7) | Corollary 5 explains when a definable family contains the dilation germs for infinitely many positive rational slopes. This observation accompanies the examples on page 7. |
| [16](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G8](#abel-g8) · Unversioned | Proof | [7,26,27,42](https://hexagonmath.org/pdf/2701.00227v1#page=7) | Theorem 1 rules out flat contact for a nonconstant analytic-coordinate profile via local quasianalyticity in Section 11. |
| [17](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G9](#abel-g9) · Unversioned | Proof | [7,30,31,32,33](https://hexagonmath.org/pdf/2701.00227v1#page=7) | Appendix A uses Lemma 1.1 to control the nonzero conjugacy error and its decay. Appendix B follows the construction in Propositions 2.6 and 2.7. |
| [18](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G10](#abel-g10) · Unversioned | Proof | [2,21,23,24,32](https://hexagonmath.org/pdf/2701.00227v1#page=2) | Theorem 3.1 and Corollary 3.2 control finite shifts and speeds in Section 9. Theorem 4.1 gives the discrete orbit bounds in Section 10. |
| [19](https://hexagonmath.org/pdf/2701.00227v1#page=47) | [Abel-G11](#abel-g11) · Unversioned | Proof | [2,7,24,27,28,29,30,32,45,46](https://hexagonmath.org/pdf/2701.00227v1#page=2) | Theorem 1.1 supplies d-minimality in Section 12 for Corollary 12.1 and the uniform lower bound in Theorem 12.2. Proposition 5.2 provides a comparison with the smooth example. |

[Back to index](#index)

### Iteration-Dimension

**Local Convergence and Minimal Semialgebraic Realizations of Analytic Orbits**  
[2701.00740v1](https://hexagonmath.org/2701.00740v1) · `Kato2027IterationDimension`

**Cited by** [Iteration-Radicals](#iteration-radicals), [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

This paper cites no other paper in this collection.

[Back to index](#index)

### Iteration-Radicals

**Rational and Radical Realizations of Analytic Orbits via Towers of Normal Closures**  
[2701.00783v1](https://hexagonmath.org/2701.00783v1) · `Kato2027IterationRadicals`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2701.00783v1#page=16) | [Iteration-Dimension](#iteration-dimension) · Unversioned | Proof | [2](https://hexagonmath.org/pdf/2701.00783v1#page=2) | Theorem 2.2 uses Proposition 7.1 for the equivalence of rational realizability and finite generation of the iterate field. Section 1 recalls Theorem 2.1 on minimal semialgebraic dimension. Section 2 also cites Section 7 on scalar recurrences. |

[Back to index](#index)

### Frequency-Erasures

**Frequency identification after arbitrary erasures in a polynomial trend**  
[2701.00909v1](https://hexagonmath.org/2701.00909v1) · `Kato2027FrequencyErasures`

**Cited by** [Recovering-Mathematical-Structure](#recovering-mathematical-structure)  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [7](https://hexagonmath.org/pdf/2701.00909v1#page=11) | [Frequency-F](#frequency-f) · Unversioned | Rederived | [2,3](https://hexagonmath.org/pdf/2701.00909v1#page=2) | Section 1.1 cites the complete-window threshold. Lemma 2.1 independently proves that m + 5 consecutive samples are necessary and sufficient without erasures. |

[Back to index](#index)

### Recovering-Mathematical-Structure

**Recovering Mathematical Structure from Partial Information: Relative quantities, iteration, rigidity, and statistical identification**  
[2701.00948v1](https://hexagonmath.org/2701.00948v1) · `Kato2027RecoveringMathematicalStructure`

**Cited by** [Relative-Entropy-Survey](#relative-entropy-survey), [Abel-Transitions-Survey](#abel-transitions-survey), [Tetration-Rigidity-Survey](#tetration-rigidity-survey), [Relative-Arithmetic-Survey](#relative-arithmetic-survey)  
**Indirect inputs** [Abel](#abel), [Change-of-Base](#change-of-base), [Abel-G](#abel-g), [Abel-G3](#abel-g3), [Abel-G4-G7](#abel-g4-g7), [Abel-G9](#abel-g9), [Abel-G8](#abel-g8), [Abel-G10](#abel-g10)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Abel](#abel) · Unversioned | Context | [2,4,5,21](https://hexagonmath.org/pdf/2701.00948v1#page=2) | Survey discussion of Abel coordinates and arithmetic in Sections 3.2, 4.1, 5.4. |
| [2](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Exceptional](#exceptional) · Unversioned | Context | [5,6,21](https://hexagonmath.org/pdf/2701.00948v1#page=5) | Survey discussion of exceptional pairs and Lie algebras in Sections 4.2, 4.3. |
| [3](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Bayesian](#bayesian) · Unversioned | Context | [6,21](https://hexagonmath.org/pdf/2701.00948v1#page=6) | Survey discussion of the Cauchy family in Section 4.3. |
| [4](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Sum-Direct](#sum-direct) · Unversioned | Context | [5,6,21](https://hexagonmath.org/pdf/2701.00948v1#page=5) | Survey discussion of direct sums in Section 4.2. |
| [5](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Change-of-Base](#change-of-base) · Unversioned | Context | [4,7,21](https://hexagonmath.org/pdf/2701.00948v1#page=4) | Survey discussion of base change and the integers in Sections 3.2, 5.1, 5.2. |
| [6](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [MomentDepth-A](#momentdepth-a) · Unversioned | Context | [15,21](https://hexagonmath.org/pdf/2701.00948v1#page=15) | Survey discussion of moment depth in Section 8.2. |
| [7](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [RobustQuadrature-B](#robustquadrature-b) · Unversioned | Context | [16,21](https://hexagonmath.org/pdf/2701.00948v1#page=16) | Survey discussion of quadrature after deletion in Sections 8.2, 8.3. |
| [8](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [IterationPairs-C](#iterationpairs-c) · Unversioned | Context | [4,21](https://hexagonmath.org/pdf/2701.00948v1#page=4) | Survey discussion of iteration pairs in Section 3.2. |
| [9](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Grid-D](#grid-d) · Unversioned | Context | [16,21](https://hexagonmath.org/pdf/2701.00948v1#page=16) | Survey discussion of deletion on grids in Section 8.2. |
| [10](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Period-E](#period-e) · Unversioned | Context | [16,21](https://hexagonmath.org/pdf/2701.00948v1#page=16) | Survey discussion of period recovery in Section 9.1. |
| [11](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Abel-G](#abel-g) · Unversioned | Context | [6,7,10,21](https://hexagonmath.org/pdf/2701.00948v1#page=6) | Survey discussion of definability of multiplication in Sections 5.1, 5.5. |
| [12](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Frequency-F](#frequency-f) · Unversioned | Rederived | [17,18,21](https://hexagonmath.org/pdf/2701.00948v1#page=17) | Section 9.2 independently proves the sharp complete-window threshold by finite differences. |
| [13](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Abel-G2](#abel-g2) · Unversioned | Context | [8,21](https://hexagonmath.org/pdf/2701.00948v1#page=8) | Survey discussion of transition scales in Section 5.3. |
| [14](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [KL-H](#kl-h) · Unversioned | Context | [13,21](https://hexagonmath.org/pdf/2701.00948v1#page=13) | Survey discussion of characterization of relative entropy in Section 7.2. |
| [15](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [Abel-G3](#abel-g3) · Unversioned | Context | [6,8,9,21](https://hexagonmath.org/pdf/2701.00948v1#page=6) | Survey discussion of interpreted fields in Sections 5.1, 5.3, 5.4. |
| [16](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [KL-I1](#kl-i1) · Unversioned | Context | [14,21](https://hexagonmath.org/pdf/2701.00948v1#page=14) | Survey discussion of identifiability of costs and rewards in Section 7.3. |
| [17](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [KL-J1](#kl-j1) · Unversioned | Context | [13,21](https://hexagonmath.org/pdf/2701.00948v1#page=13) | Survey discussion of single-step constraints in Section 7.2. |
| [18](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [KL-I2](#kl-i2) · Unversioned | Context | [14,21](https://hexagonmath.org/pdf/2701.00948v1#page=14) | Survey discussion of approximate identification in Section 7.4. |
| [19](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [KL-J2](#kl-j2) · Unversioned | Context | [14,21](https://hexagonmath.org/pdf/2701.00948v1#page=14) | Survey discussion of approximate tests in Section 7.4. |
| [20](https://hexagonmath.org/pdf/2701.00948v1#page=22) | [KL-I3](#kl-i3) · Unversioned | Context | [15,20,21](https://hexagonmath.org/pdf/2701.00948v1#page=15) | Survey discussion of feedback in Sections 7.4, 10.3. |
| [21](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Abel-G6](#abel-g6) · Unversioned | Context | [8,21](https://hexagonmath.org/pdf/2701.00948v1#page=8) | Survey discussion of asymptotic slopes in Section 5.3. |
| [22](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Relative-Invariants](#relative-invariants) · Unversioned | Context | [3,4,21](https://hexagonmath.org/pdf/2701.00948v1#page=3) | Survey discussion of difference relations in Sections 2.3, 3.3. |
| [23](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Iteration-Information](#iteration-information) · Unversioned | Context | [4,21](https://hexagonmath.org/pdf/2701.00948v1#page=4) | Survey discussion of iteration data in Section 3.2. |
| [24](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Iteration-Successor](#iteration-successor) · Unversioned | Context | [4,20,21](https://hexagonmath.org/pdf/2701.00948v1#page=4) | Survey discussion of successor recovery in Sections 3.2, 10.3. |
| [25](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Relative-Arithmetic](#relative-arithmetic) · Unversioned | Context | [3,21](https://hexagonmath.org/pdf/2701.00948v1#page=3) | Survey discussion of relative arithmetic in Section 3.1. |
| [26](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Abel-G4-G7](#abel-g4-g7) · Unversioned | Context | [8,21](https://hexagonmath.org/pdf/2701.00948v1#page=8) | Survey discussion of criteria for multiplication in Section 5.3. |
| [27](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Abel-G9](#abel-g9) · Unversioned | Context | [10,21](https://hexagonmath.org/pdf/2701.00948v1#page=10) | Survey discussion of sparse interpolation in Section 5.5. |
| [28](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Abel-G8](#abel-g8) · Unversioned | Context | [7,8,9,20,21](https://hexagonmath.org/pdf/2701.00948v1#page=7) | Survey discussion of quasianalyticity in Sections 5.1, 5.3, 5.5, 10.3. |
| [29](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Abel-G10](#abel-g10) · Unversioned | Context | [7,8,9,10,21](https://hexagonmath.org/pdf/2701.00948v1#page=7) | Survey discussion of bounded shifts in Sections 5.1, 5.4, 5.5. |
| [30](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Abel-G11](#abel-g11) · Unversioned | Proof | [6,7,8,9,10,20,21](https://hexagonmath.org/pdf/2701.00948v1#page=6) | Corollary 5.2 uses the uniform finite rank of unary boundaries from Theorem 1.1 to exclude multiplication. |
| [31](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Abel-G5](#abel-g5) · Unversioned | Context | [8,10,21](https://hexagonmath.org/pdf/2701.00948v1#page=8) | Survey discussion of growth tests in Sections 5.3, 5.5. |
| [32](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Iteration-Dimension](#iteration-dimension) · Unversioned | Rederived | [10,11,12,20,21](https://hexagonmath.org/pdf/2701.00948v1#page=10) | Section 6.2 reconstructs the lower bound and the root-selection argument for Theorem 2.1. |
| [33](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Iteration-Radicals](#iteration-radicals) · Unversioned | Context | [10,11,12,20,21](https://hexagonmath.org/pdf/2701.00948v1#page=10) | Survey discussion of radical realizations in Sections 6.1, 6.3, 6.4, 10.3. |
| [34](https://hexagonmath.org/pdf/2701.00948v1#page=23) | [Frequency-Erasures](#frequency-erasures) · Unversioned | Proof | [2,18,19,20,21](https://hexagonmath.org/pdf/2701.00948v1#page=2) | Section 9.4 uses Theorems 1.2 and 1.3 and Proposition 6.1 for the threshold comparison and the quartic example. The outer-window calculation is also explained directly. |

[Back to index](#index)

### Relative-Entropy-Survey

**Identifying Relative Entropy from Constrained Choice**  
[2701.01472v1](https://hexagonmath.org/2701.01472v1) · `Kato2027RelativeEntropySurvey`

**Cited by** —  
**Indirect inputs** [KL-H](#kl-h)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [14](https://hexagonmath.org/pdf/2701.01472v1#page=41) | [KL-H](#kl-h) · Unversioned | Rederived | [1,4,7,11,12,13,23,24,25,26,27,39,40](https://hexagonmath.org/pdf/2701.01472v1#page=11) | Sections 4 and 9 rederive the fixed-mean characterization and the one-sided and two-sided gap tests (Theorems 1, 8 and 9). |
| [16](https://hexagonmath.org/pdf/2701.01472v1#page=41) | [KL-I1](#kl-i1) · Unversioned | Rederived | [1,10,13,14,15,39,40](https://hexagonmath.org/pdf/2701.01472v1#page=14) | Section 5 proves the local equation and the unknown-reward classification (Lemma A and Theorems 1 and 3). Section 12 applies the classification to calibration. |
| [17](https://hexagonmath.org/pdf/2701.01472v1#page=41) | [KL-J1](#kl-j1) · Unversioned | Rederived | [1,4,13,17,18,19,39,40](https://hexagonmath.org/pdf/2701.01472v1#page=17) | Sections 4.3 and 6–7 reconstruct the partition argument, the subgroup classification and the single-step test (Proposition 4, Lemma 2.1 and Theorems 1–3). |
| [18](https://hexagonmath.org/pdf/2701.01472v1#page=41) | [KL-I2](#kl-i2) · Unversioned | Proof | [1,21,23,24,31,34,39,40,41](https://hexagonmath.org/pdf/2701.01472v1#page=23) | Section 8.3 uses Theorem 7.1(2) for the matching upper bound of order 1/T at the middle target with negative contrast. Sections 8 and 11 also derive cutoff and spline estimates. |
| [19](https://hexagonmath.org/pdf/2701.01472v1#page=41) | [KL-J2](#kl-j2) · Unversioned | Rederived | [1,27,28,31,39,40](https://hexagonmath.org/pdf/2701.01472v1#page=27) | Section 10 rederives the characterization of vanishing sensitivity on distant tilt intervals and the directional example (Theorem 3 and Proposition 4). |
| [20](https://hexagonmath.org/pdf/2701.01472v1#page=41) | [KL-I3](#kl-i3) · Unversioned | Rederived | [1,8,35,36,37,38,39](https://hexagonmath.org/pdf/2701.01472v1#page=36) | Section 12 rederives the recurrent calibration criterion and the reward compatibility equations (Proposition 6 and Theorem 2) and compares conditioning as in Proposition 5. |
| [S](https://hexagonmath.org/pdf/2701.01472v1#page=41) | [Recovering-Mathematical-Structure](#recovering-mathematical-structure) · Unversioned | Context | [1,39](https://hexagonmath.org/pdf/2701.01472v1#page=39) | Section 1 adopts the numbering of the broader overview. Section 13.1 explains its contextual role. |

[Back to index](#index)

### Abel-Transitions-Survey

**Abel Transitions and the Limits of Arithmetic Recovery**  
[2701.01474v1](https://hexagonmath.org/2701.01474v1) · `Kato2027AbelTransitionsSurvey`

**Cited by** —  
**Indirect inputs** [Abel](#abel), [Change-of-Base](#change-of-base), [Abel-G](#abel-g), [Abel-G2](#abel-g2), [Abel-G3](#abel-g3), [Abel-G4-G7](#abel-g4-g7)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel](#abel) · Unversioned | Context | [3,35](https://hexagonmath.org/pdf/2701.01474v1#page=3) | Section 2.1 places the Abel equation in the setting of fractional iteration. The explicit pair is constructed in the survey. |
| [5](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Change-of-Base](#change-of-base) · Unversioned | Rederived | [2,4,5,7,32,35](https://hexagonmath.org/pdf/2701.01474v1#page=7) | Theorem 3.4 gives the complex preimage argument for nowhere analyticity of the periodic drift. Section 2.2 compares what two separate tetrations define. |
| [11](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G](#abel-g) · Unversioned | Rederived | [2,5,6,7,8,13,32,35](https://hexagonmath.org/pdf/2701.01474v1#page=6) | Proposition 3.2 derives the periodic limit and residual estimate from the increment bounds. Theorem 3.5 reconstructs the time unit. |
| [13](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G2](#abel-g2) · Unversioned | Rederived | [13,32,35](https://hexagonmath.org/pdf/2701.01474v1#page=13) | Section 6.2 proves the slow-clock criterion of Theorem 11 by ordering the first visits of fractional parts to intervals. |
| [15](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G3](#abel-g3) · Unversioned | Rederived | [2,9,10,11,12,14,32,35](https://hexagonmath.org/pdf/2701.01474v1#page=10) | Sections 4–5 recover the exponential on the slope field and the ordered parameters (Theorems 2 and 7), then establish the primitive criterion (Theorem 6). |
| [21](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G6](#abel-g6) · Unversioned | Proof | [15,32,33,34,35](https://hexagonmath.org/pdf/2701.01474v1#page=15) | Section 6.5 applies the finite-slope bound of Theorem 2 to conjugated dilation germs to derive the criterion of Corollary 5. |
| [26](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G4-G7](#abel-g4-g7) · Unversioned | Rederived | [5,15,29,32,35](https://hexagonmath.org/pdf/2701.01474v1#page=29) | Section 12.2 obtains the constant-error conclusion of Theorem 2.2 by interlacing under the stronger boundary bound. Section 6.5 compares the invariant-set criterion. |
| [27](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G9](#abel-g9) · Unversioned | Proof | [23,25,27,32,35](https://hexagonmath.org/pdf/2701.01474v1#page=27) | Section 11.3 uses Proposition 2.6 to obtain the orbit successor and definability of the exponential in the interpolation base. |
| [28](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G8](#abel-g8) · Unversioned | Proof | [5,15,16,17,32,34,35](https://hexagonmath.org/pdf/2701.01474v1#page=16) | Sections 7.1–7.2 use the inverse-branch conjugacy and the common quasianalytic weight of Theorem 1 in explaining the analytic input. The translate bound of Theorem 3 is quoted for comparison. |
| [29](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G10](#abel-g10) · Unversioned | Proof | [2,16,17,18,19,20,21,23,25,26,31,32,33,35](https://hexagonmath.org/pdf/2701.01474v1#page=16) | Theorem 3.1 supplies the exponentially bounded base for bounded shifts in Input 7.1. Section 11.1 uses this one-coordinate result for the two-group argument. |
| [30](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G11](#abel-g11) · Unversioned | Proof | [2,16,17,18,19,23,24,26,29,30,32,34,35](https://hexagonmath.org/pdf/2701.01474v1#page=16) | Input 7.1 uses Theorem 3.1 for the joint base with conjugacy. Sections 8–10 derive the boundary bound from this input and transfer it to the time line. |
| [31](https://hexagonmath.org/pdf/2701.01474v1#page=36) | [Abel-G5](#abel-g5) · Unversioned | Proof | [13,14,27,28,29,30,31,32,34,35](https://hexagonmath.org/pdf/2701.01474v1#page=27) | Section 11.3 uses Theorems B.1 and B.5 and Corollary B.7 for the order cut. Section 13 uses the crossing estimate of Proposition 12.3. The boundary proof in Sections 8–10 is independent of these results. |
| [S](https://hexagonmath.org/pdf/2701.01474v1#page=37) | [Recovering-Mathematical-Structure](#recovering-mathematical-structure) · Unversioned | Context | [32,35](https://hexagonmath.org/pdf/2701.01474v1#page=32) | Section 14.1 relates this survey to Section 5 of the collection overview. The numerical citation labels follow that overview. |

[Back to index](#index)

### Tetration-Rigidity-Survey

**Rigidity of Continuous Tetration**  
[2701.01493v1](https://hexagonmath.org/2701.01493v1) · `Kato2027TetrationRigiditySurvey`

**Cited by** —  
**Indirect inputs** —

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2701.01493v1#page=41) | [Abel](#abel) · Unversioned | Rederived | [2,5,8,9,10,29](https://hexagonmath.org/pdf/2701.01493v1#page=5) | Sections 2.1–2.6 reconstruct the Abel coordinate and prove Theorems 2.1–2.4, covering uniqueness, sharp growth, real analyticity and the large-base derivative bounds. |
| [2](https://hexagonmath.org/pdf/2701.01493v1#page=41) | [Exceptional](#exceptional) · Unversioned | Rederived | [2,3,11,12,13,14,15,16,20](https://hexagonmath.org/pdf/2701.01493v1#page=13) | Sections 3–4 derive the integer-height fields, the quadratic criterion and the time integral test. Corollary 4.3 excludes exceptional Kneser pairs using the estimates proved in Section 2. |
| [3](https://hexagonmath.org/pdf/2701.01493v1#page=41) | [Bayesian](#bayesian) · Unversioned | Rederived | [2,22,23,24,26,27,28,29,30](https://hexagonmath.org/pdf/2701.01493v1#page=28) | Section 6 derives the one-level and two-level classifications and the kernel description. Theorem 6.6 identifies the phase law using the quotient developed in Section 2. |
| [4](https://hexagonmath.org/pdf/2701.01493v1#page=41) | [Sum-Direct](#sum-direct) · Unversioned | Rederived | [2,16,17,19,20,21,39](https://hexagonmath.org/pdf/2701.01493v1#page=17) | Theorem 5.1 derives the classification of relations and the rational-exponent extension using valuations. Corollary 5.2 gives the direct sum used in Section 7. |
| [5](https://hexagonmath.org/pdf/2701.01493v1#page=41) | [Change-of-Base](#change-of-base) · Unversioned | Context | [2,38](https://hexagonmath.org/pdf/2701.01493v1#page=38) | Section 7.8 distinguishes the use of ordinary real differentiation from definability in a restricted language. The integer recovery result is background only. |
| [S](https://hexagonmath.org/pdf/2701.01493v1#page=42) | [Recovering-Mathematical-Structure](#recovering-mathematical-structure) · Unversioned | Context | [2,41](https://hexagonmath.org/pdf/2701.01493v1#page=2) | The introduction expands Section 4 of the overview. The numerical citation labels follow that overview. |

[Back to index](#index)

### Relative-Arithmetic-Survey

**Arithmetic from Relative Quantities and Iteration**  
[2701.01490v1](https://hexagonmath.org/2701.01490v1) · `Kato2027RelativeArithmeticSurvey`

**Cited by** —  
**Indirect inputs** [Abel-G](#abel-g), [Abel-G3](#abel-g3), [Iteration-Information](#iteration-information), [Abel-G4-G7](#abel-g4-g7), [Abel-G9](#abel-g9), [Abel-G8](#abel-g8), [Abel-G10](#abel-g10)

| Ref. | Cited paper | Role | PDF pp. | Use |
|---|---|---|---|---|
| [1](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Abel](#abel) · Unversioned | Proof | [3,21,24,25,26,27,28,32,40](https://hexagonmath.org/pdf/2701.01490v1#page=24) | Sections 11–12 use the positive Kneser family and the large-base estimates of Theorems D and E. Theorem 12.3 adapts the matching argument to a set of bases dense on a final interval. |
| [5](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Change-of-Base](#change-of-base) · Unversioned | Proof | [3,30,31,32,37,40,41](https://hexagonmath.org/pdf/2701.01490v1#page=32) | Proposition 13.4 uses Theorem C to define the restricted graph in the expanded field. Section 14.4 uses Theorem 6.6 for distinct shifts. For Corollary 13.3 the periodic limit from Theorem A also has an alternative derivation. |
| [8](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [IterationPairs-C](#iterationpairs-c) · Unversioned | Proof | [3,35,36,37,41](https://hexagonmath.org/pdf/2701.01490v1#page=35) | Sections 14.1–14.2 use the planar trajectories and analytic estimates of Lemmas 2.1–2.2 and Section 2.2 to recover integers from local maxima. Section 14.3 derives the matching argument of Proposition 2.3. |
| [11](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Abel-G](#abel-g) · Unversioned | Context | [31,37](https://hexagonmath.org/pdf/2701.01490v1#page=37) | Section 13.2 compares the drift calculation with Lemma 3.1. Section 14.4 contrasts uniform recovery of the unit (Theorem 5.1) and an interval field (Proposition 1.2) with global multiplication. |
| [22](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Relative-Invariants](#relative-invariants) · Unversioned | Rederived | [3,17,40](https://hexagonmath.org/pdf/2701.01490v1#page=17) | Sections 7–8 derive the one-way rigidity and scale conclusions for Abel differences, including Theorem 11 and Corollary 12, without the asymptotic drift theorem. |
| [23](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Iteration-Information](#iteration-information) · Unversioned | Rederived | [3,21,22,23,27,40](https://hexagonmath.org/pdf/2701.01490v1#page=22) | Section 9 proves the locality and analytic word reductions, including Proposition 6 in Theorem 9.2. Theorem 12.3 addresses the restricted-base question in Section 8. The finite length bounds are background. |
| [24](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Iteration-Successor](#iteration-successor) · Unversioned | Proof | [3,23,24,40](https://hexagonmath.org/pdf/2701.01490v1#page=23) | Section 10 takes freeness from Theorem 1.1 and combines it with Theorem 9.2 to exclude successor in Theorem 10.2. |
| [25](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Relative-Arithmetic](#relative-arithmetic) · Unversioned | Rederived | [3,7,8,10,12,13,34,40](https://hexagonmath.org/pdf/2701.01490v1#page=8) | Sections 4–6 derive the two-scale test, calibration, the uniform degree obstruction and periodic coding. Section 13 compares the coding argument with Corollary 15. |
| [30](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Abel-G11](#abel-g11) · Unversioned | Proof | [3,37,38,39,41](https://hexagonmath.org/pdf/2701.01490v1#page=37) | The boundary bound of Theorem 1.1 rules out global multiplication in Section 14.4 and in the distinct-base case of Proposition 14.2 after a common conjugacy. |
| [S](https://hexagonmath.org/pdf/2701.01490v1#page=43) | [Recovering-Mathematical-Structure](#recovering-mathematical-structure) · Unversioned | Context | [3](https://hexagonmath.org/pdf/2701.01490v1#page=3) | The introduction places the survey in the broader reconstruction programme and retains the numerical reference labels of the overview. |

[Back to index](#index)

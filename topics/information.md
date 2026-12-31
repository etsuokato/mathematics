# Information theory and probability

[Home](../README.md) · [Research map](../RESEARCH-MAP.md) · [BibTeX](../references.bib)

Which optimization problems characterize relative entropy? Start with the fixed three-point mean constraint, then ask what choices reveal when the reward is also unknown. The stability paper studies how errors in observed choices affect recovery and what can be estimated from finite designs. The control paper asks how a three-action calibration helps recover rewards when actions affect future states. The first likelihood tilt paper asks how few changes of reference suffice to identify relative entropy. The second asks when further tilts have a vanishing effect on fitted log odds under a fixed mean constraint. The Bayesian paper in the tetration section gives another characterization via consistency.

## Characterizing relative entropy by one fixed three-point moment constraint

Fix three sites and one interior mean. If the relative-entropy projection minimizes a convex $f$-divergence for every positive prior, Theorem 1 shows that the divergence is a nonnegative multiple of relative entropy.

[2612.10586v2](https://hexagonmath.org/2612.10586v2) · [PDF](https://hexagonmath.org/pdf/2612.10586v2) · BibTeX `Kato2026RelativeEntropy` · [AI use](../AI-DISCLOSURE.md#kato2026relativeentropy)

## Identifying rewards and information costs from constrained choice

With three distinct sites and a fixed interior mean, varying the prior identifies the KL cost and a nonzero reward contrast up to a common nonnegative scale. For ordinary KL projections over all positive priors, a middle-action bonus can offset a total variation penalty exactly when the sites are equally spaced and the target is the middle site.

[2612.10978v2](https://hexagonmath.org/2612.10978v2) · [PDF](https://hexagonmath.org/pdf/2612.10978v2) · BibTeX `Kato2026ConstrainedChoice` · [AI use](../AI-DISCLOSURE.md#kato2026constrainedchoice)

## Characterizing relative entropy by invariance under likelihood tilts

On a fixed three-point mean slice, a rule minimizes a finite convex f-divergence and fixes feasible inputs. Invariance under one nonzero exponential tilt at every positive reference forces the divergence to be a nonnegative multiple of relative entropy. For tests starting at feasible laws, the paper classifies all additive subgroups of tilt parameters and gives a finite interval test for lattices.

[2612.11098v2](https://hexagonmath.org/2612.11098v2) · [PDF](https://hexagonmath.org/pdf/2612.11098v2) · BibTeX `Kato2026LikelihoodTilts` · [AI use](../AI-DISCLOSURE.md#kato2026likelihoodtilts)

## Stability of KL choice and finite-design estimation of information costs under a three-point mean constraint

On a three-point mean constraint, the paper bounds errors in recovering an information cost and a reward contrast from discrepancies in choice log odds. It gives sharp thresholds for stability under one-sided tests. For finite designs, it shows how distinct costs can produce identical choices and bounds the estimation error of a monotone spline fit.

[2612.11147v2](https://hexagonmath.org/2612.11147v2) · [PDF](https://hexagonmath.org/pdf/2612.11147v2) · BibTeX `Kato2026KLChoiceStability` · [AI use](../AI-DISCLOSURE.md#kato2026klchoicestability)

## Likelihood-tilt sensitivity of moment-constrained divergence projections on three points

For three points with a fixed mean, the paper characterizes when the fitted log odds have uniformly vanishing oscillation on unit intervals as the tilt tends to minus infinity. Under two-sided curvature bounds, this requires both agreement with scaled relative entropy up to an affine term above a sharp threshold and regular variation of the exponential of the generator derivative at zero. The paper also bounds errors for approximate minimizers.

[2612.11284v2](https://hexagonmath.org/2612.11284v2) · [PDF](https://hexagonmath.org/pdf/2612.11284v2) · BibTeX `Kato2026LikelihoodTiltSensitivity` · [AI use](../AI-DISCLOSURE.md#kato2026likelihoodtiltsensitivity)

## From a three-action calibration to reward recovery in regularized control

With a fixed mean and a fixed effective reward contrast, the paper gives conditions under which choices among three actions identify a KL cost up to scale. It shows how a known bonus determines the scale and compares the sensitivity of reward recovery on a cycle and under uniform resets. A recurrent example shows how a return to the calibration state can invalidate the test.

[2612.11320v2](https://hexagonmath.org/2612.11320v2) · [PDF](https://hexagonmath.org/pdf/2612.11320v2) · BibTeX `Kato2026RewardRecovery` · [AI use](../AI-DISCLOSURE.md#kato2026rewardrecovery)

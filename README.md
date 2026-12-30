# The Human Agency Decay Conjecture

### A conditional oversight-capacity theorem for human–AI systems

**Research note, v0.1 | 30 December 2026**  
**Project:** Snehasis Debbarman (GitHub: @SnehasisDebbarman)  
**Disclosure:** This note was developed with AI assistance from the author's research question. It is not peer reviewed, and no claim of mathematical novelty or demonstrated AI takeover is made.

## Abstract

As AI systems assume more consequential decision-making responsibilities, a central question is whether human institutions can maintain independent, effective control. We distinguish the rate of AI decisions requiring individual review from the rate at which an authorized human review process can meaningfully assess them. A simple counting inequality yields a conditional oversight-capacity theorem: where all decisions proceed and the demand for individual oversight grows persistently faster than the capacity to provide it, the maximum fraction individually reviewed before execution tends to zero. This result does not imply loss of all human agency; institutions can retain rule-level control, reversibility, independent vetoes, and safe interruption. We propose the Human Agency Decay Conjecture as an empirical hypothesis about the connection between prolonged oversight deficits and diminished practical agency under specified conditions. We give counterexamples, extensions, reproducible synthetic calculations, and a falsifiable research design focused on preserving human control.

## 1. Motivation and scope

Intelligence and authority are not the same quantity. An AI system may be highly capable while operating within human-chosen limits. Conversely, a less capable system may contribute to institutional dependence if consequential decisions become difficult to audit or reverse. Amodei [1] discusses risks associated with powerful AI. Turner et al. [2] formalize power-seeking tendencies under particular assumptions about decision environments, and Hadfield-Menell et al. [3] study incentives for respecting interruption. Our note addresses a different mechanism: a capacity mismatch in the human governance of delegated decisions. Intent to dominate is not an assumption.

The model does not describe how to obtain control. Its purpose is to characterize a governance bottleneck so that it can be measured and prevented.

## 2. Definitions

Fix an institution, a specified decision class, and a sequence of equal-duration review windows indexed by t >= 0.

- A(t) > 0 is the count of *consequential decisions scheduled to execute* in window t. Each decision in this class is assumed to require separate, contemporaneous review.
- H(t) >= 0 is the maximum number of that class which authorized, sufficiently informed, independent human reviewers can assess and meaningfully approve or reject in time. It is a throughput bound, not a headcount or measure of human intelligence.
- R(t) is the number of those scheduled decisions meaningfully reviewed before execution.
- C(t) = R(t)/A(t) is individual pre-execution review coverage.
- D(t) = 1 - C(t) is the review deficit, not a probability of catastrophe.
- Practical human agency denotes the capacity of legitimate human decision-makers to choose objectives and constraints, understand representative outcomes, veto consequential actions and recover from failures. We do not equate it to C(t).

Meaningful review excludes rubber-stamping: the reviewer must have suitable information, time, independence and authority. We assume review slots cannot be reused across decisions; valid earlier review or authorization that covers multiple actions is outside the individually reviewed decision class. Any capacity imported from another window must be counted in H(t). Rates may be treated as nonnegative real-valued approximations to counts over sufficiently large windows.

## 3. The oversight-capacity theorem

**Theorem 1 (pointwise capacity bound).** If 0 <= R(t) <= min(A(t), H(t)), then

$$
0 \le C(t) \le \min\{1,H(t)/A(t)\}.
$$

When every scheduled decision executes, at least

$$
U(t) \ge \max\{0,A(t)-H(t)\}
$$

decisions execute without individual pre-execution review.

**Proof.** Divide the two upper bounds on R(t) by positive A(t). The unreviewed count is A(t)-R(t), which is nonnegative and at least A(t)-H(t). QED.

**Corollary 1 (asymptotic mismatch).** If H(t)/A(t) tends to zero as t tends to infinity, then C(t) tends to zero.

**Proof.** The result is immediate from the squeeze theorem. QED.

**Corollary 2 (exponential illustration).** Assume
A(t)=A₀ exp(a t), H(t)=H₀ exp(h t), with A₀>0, H₀>0 and constant a>h (rates per review window). Then

$$
C(t) \le \min\{1,(H_0/A_0)e^{-(a-h)t}\}.
$$

For a chosen coverage target 0<q<1, the theoretical capacity ceiling is strictly below q whenever

$$
t > \frac{\log(H_0/(q A_0))}{a-h}.
$$

If the right-hand value is negative, the ceiling is already below q at t=0. In discrete time, the condition holds only at integer windows satisfying the strict inequality. The equality time is a threshold *of an illustrative model*, not a date of real-world loss of control.

**Proof.** Substitute the assumed rates into Theorem 1 and solve the resulting inequality using positive a-h. QED.

An exponential law is neither necessary for Theorem 1 nor asserted to fit AI development. For arbitrary positive demand and review capacity the pointwise bound still holds, and convergence follows only if their ratio has the stated limit.

## 4. Heterogeneous and time-aggregated decisions

Suppose each decision i in a window has a positive pre-specified consequence weight w_i satisfying m <= w_i <= M, where m>0. Define weighted review coverage C_w as the weight reviewed divided by total weight. Then the reviewed weight is at most R M, while the total is at least A m. Accordingly,

$$
C_w \le \min\{1, (M/m) H/A\}.
$$

If M/m stays uniformly bounded and H/A tends to zero, C_w tends to zero as well. Without bounded heterogeneity, reviewers could concentrate on a small number of disproportionately consequential decisions, so unweighted coverage alone says little about weighted control. This is a reason to stratify decisions by importance rather than to treat all AI actions as identical.

For a finite interval of windows I, summing the counting bound gives \(\sum_{t\in I} R(t)\le\sum_{t\in I}\min(A(t),H(t))\). The aggregate reviewed fraction is obtained by dividing by \(\sum_{t\in I}A(t)\), not by averaging individual window fractions unless demand is constant. If the same review can certify many future actions, redefine the review unit and capacity before applying the theorem.

## 5. The Human Agency Decay Conjecture (unproven)

**Conjecture HADC.** For a specified socio-technical domain with sustained individual oversight deficits, consequential irreversible or difficult-to-reverse actions, weak independent veto and fallback mechanisms, and no compensating rule-level governance, practical human agency will tend to decline relative to comparable systems with adequate, meaningful review and independent recovery.

This is a causal, empirical hypothesis, not a theorem of mathematics. Its scope is explicitly conditional; it does not predict a universal takeover, extinction, intention, consciousness, or a numerical probability of any of those outcomes. The capacity theorem establishes only a bound on individual review. It does not establish the conjecture's proposed relationship between review deficit and practical agency.

### Testable predictions

In benign simulated or organizational decision workflows, with pre-registered consequence classes and comparable workload composition:

1. Under permissive execution without backpressure, observed individual review coverage should not exceed the measured capacity ceiling when assumptions hold.
2. Holding other factors approximately constant, persistently greater review deficits should predict lower success on independent veto and recovery tests.
3. Independent, tested intervention mechanisms and rate-limited execution should weaken or eliminate the relationship in prediction 2.
4. If observed review coverage repeatedly exceeds the supposed bound, the measurement or assumptions are wrong: for example, reviews cover multiple decisions, reviewers are counted incorrectly, or the decision units are misclassified.

Predictions 2 and 3 are empirical, not necessary consequences of Theorem 1. Failure to observe the predicted relation or observation of sustained agency despite low coverage would weaken the conjecture.

## 6. Counterexamples and defensive design

- **Fail-closed execution.** If the system refuses or defers every unreviewed action, the executed decisions can remain fully reviewed, even if the fraction of proposed actions serviced declines. The throughput cost must be acknowledged. Here the theorem's assumption that all scheduled actions execute is deliberately violated.
- **Independent rule-level governance.** A constrained system can execute many approved routine decisions under a well-tested policy, without a human separately reviewing each one. A decision-count metric overstates oversight needs.
- **Reversibility and independent veto.** Low individual review coverage can coexist with effective human control if humans retain independent intervention, recovery and meaningful alternatives. Conversely, high nominal review coverage can coexist with weak authority if approvals are superficial.
- **Capacity and demand need not diverge.** Oversight can improve via clearer interfaces, risk tiering and verifiable decision procedures, while policy limits reduce the demand for individual review.

A design target is not simply maximizing review count. It is maintaining meaningful human authority with demonstrable intervention and restoration capacity, appropriate resource budgets, and evidence that safeguards work. High-consequence actions should remain subject to independently enforceable constraints and safe interruption; an overwhelmed review system should defer rather than silently authorize actions.

## 7. Synthetic demonstration

The companion Python script computes the capacity ceiling for three synthetic scenarios. It assumes initial demand A₀=100 decisions per window, oversight capacity H₀=120 and growth parameters per synthetic time unit. The mismatched example uses a=0.15 and h=0.05; the matched and oversight-leading examples use equal or greater h. These numbers are arbitrary, not estimates of real-world AI or worker performance.

For the mismatched example, the 10% equality threshold is log(12)/0.10, about 24.85 synthetic time units. The script reports reviewed fractions under ideal capacity utilization, the permissive-execution unreviewed fraction, and the throughput versus coverage of a fail-closed alternative. The numerical checks test the formulas and bookkeeping; they cannot validate the sociotechnical conjecture.

Run with Python 3.10 or newer (standard library only):

```bash
python simulation.py --out results.csv
python -m unittest -v test_simulation.py
```

The output CSV is deterministic and contains no empirical or proprietary data.

## 8. Research design and limits

Use harmless, bounded decision workflows where refusal and recovery are observable. Define criticality ex ante, distinguish requested, approved and executed decisions, and audit whether reviews were genuinely independent. Record review completion times, intervention success rates and recovery time under benign fault injections, not just approval clicks. Stratify by consequence and reversibility. Compare systems with matched workloads using different governance architectures; report uncertainty, potential confounding and measurement error. A controlled comparison is needed for causal interpretation.

No experiment in this repository tests autonomous AI takeover, evaluates actual deployments or measures world-scale governance. Exponential growth can saturate or change, people can reorganize institutions, and measurements vary across domains. The math is elementary and makes no claim of being a new mathematical discovery. The contribution is a proposed framing and a testable hypothesis, offered for critical review rather than as established science.

## 9. Related literature

1. Dario Amodei. *The Adolescence of Technology*. [Essay](https://darioamodei.com/essay/the-adolescence-of-technology). Contextual inspiration, not the source of HADC or a mathematical endorsement.
2. Alexander Matt Turner, Logan Smith, Rohin Shah, Andrew Critch and Prasad Tadepalli. *Optimal Policies Tend to Seek Power*. NeurIPS 2021. [arXiv:1912.01683](https://arxiv.org/abs/1912.01683).
3. Dylan Hadfield-Menell, Anca Dragan, Pieter Abbeel and Stuart Russell. *The Off-Switch Game*. IJCAI 2017. [arXiv:1611.08219](https://arxiv.org/abs/1611.08219).
4. Alexander Matt Turner. *On Avoiding Power-Seeking by Artificial Intelligence*. 2022. [arXiv:2206.11831](https://arxiv.org/abs/2206.11831).

## Conclusion

The capacity theorem is a counting result under explicit assumptions. The Human Agency Decay Conjecture is a separate, unverified research hypothesis. Its practical motivation is to protect meaningful human choice as AI systems become more capable, not to assume or encourage human displacement. Review, veto, reversibility and safe limits must scale with the consequences of delegation.

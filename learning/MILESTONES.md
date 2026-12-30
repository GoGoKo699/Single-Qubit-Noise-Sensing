# From one rare outcome to a fluorescence experiment

[Project overview](../README.md) · [Educational anchor and notation](ANCHOR.md) · [Finite checks](../verification/README.md)

A qubit changes state. Was the cause the noise of interest, ordinary relaxation or a photon the detector missed? The first nine milestones build the language to pose that question precisely. The remaining twenty-one follow the proof from a single transition to an arbitrary controller, then turn the resulting information bound into an experiment with a clock and an imperfect detector.

## Background and preliminaries

### M01 What counts as leaving a state?

Start with a pure qubit and the two outcomes of a [return measurement](../science/sensitivity.md#what-reset-achieves). Identify the prepared line and its orthogonal complement. The probability assigned to the second line will carry the signal.

### M02 How does a jump create a transition?

Apply the [Lindblad generator](../science/sensitivity.md#experiment-and-result) to the preparation in M01. Explain why only the component of a jump perpendicular to the prepared state contributes to the initial leakage rate. Independent jumps add their rates.

### M03 Can a phase flip leave energy unchanged?

Use M02 to compare the [lowering and phase-flip operators](../science/damping.md). A phase flip preserves both energy populations, yet it can take a superposition to an orthogonal state. This makes the choice of measurement basis part of the sensor design.

### M04 What makes a rare outcome informative?

Relate the slope of the binary probability in M01 to its sampling fluctuations. Use [Paris, §2, Eq. (2)](https://arxiv.org/pdf/0804.2981#page=3) to see how a small background probability can amplify the information supplied by a [change in the transition rate](../science/sensitivity.md#what-reset-achieves).

### M05 Why label the same signal in two ways?

Apply the chain rule from M04 to the rate and its square root. Explain the factor of four times the rate in the [conversion of Fisher information](../science/sensitivity.md#experiment-and-result). A vanishing limit in one coordinate can coexist with finite sensitivity in the other.

### M06 How much information can any measurement reveal?

Use [Paris, §2, Eq. (3) and Eqs. (12)–(17)](ANCHOR.md#three-translations) to connect the probability slopes of M04 to the symmetric logarithmic derivative. Relate its matrix elements on the state's support to the [optimization over final observables](../science/sensitivity.md#an-observable-carried-through-the-experiment).

### M07 What survives an intermediate measurement?

Combine M03 and M06 in a [two-exposure example](../verification/README.md#information-in-one-qubit). A weak measurement leaves a classical outcome and a conditional qubit. Weighting each state by its outcome probability preserves both contributions when calculating information.

### M08 What can a controller carry through an exposure?

In the [control model](../science/sensitivity.md#experiment-and-result), trace the resources in M07 through a branching experiment. Distinguish a stored outcome, the sensing qubit and an extra protected qubit. Account for the time used on every possible history.

### M09 Which comparisons would settle the sensing problem?

Bring M05–M08 together. Compare the best local information of a [reset experiment and an adaptive controller](../science/sensitivity.md#experiment-and-result) at equal exposure. Separately ask how much dephasing permits a [decision with both errors bounded](../science/damping.md#a-test-with-finite-time). The two questions require different evidence.

## Narrative and innovation

### M10 When does a short reset trial reveal a weak signal?

Combine the transition rates in M02 with the binary information in M04–M05. Reconstruct the [information per exposure time](../science/sensitivity.md#what-reset-achieves) and find when a line preserved by every background jump can still leak under the signal.

### M11 Why does the spacing between resets matter?

Apply M10 to the [nonnormal jump example](../science/sensitivity.md#what-reset-achieves). It has zero initial background leakage but positive leakage at second order. Explain why a fixed trial duration can hide the leading signal. Identify which limit comes first in the reset benchmark.

### M12 How can one observable account for a whole adaptive record?

Combine M06–M08 by fixing a final test and [carrying it backward](../science/sensitivity.md#an-observable-carried-through-the-experiment) through each possible continuation. Pair it with the state moving forward to locate the rate response at each exposure, including changes in branch probabilities.

### M13 What limits the accumulated response?

Track the [second moment of the transported test](../science/sensitivity.md#an-observable-carried-through-the-experiment) from M12. Show how jump commutators contribute nonnegative squares and why an instrument cannot decrease that moment in forward time. Its final value bounds the integrated cost regardless of the number of interventions.

### M14 Where does the qubit dimension enter?

Diagonalize the test in M13. In the [two-dimensional calculation](../science/sensitivity.md#the-two-dimensional-step), each off-diagonal block is a scalar. Match the population part of the response to the reset rates of M10 and identify the additional term from coherence.

### M15 Can the coherence term change the leading answer?

Use the [equal-population example](../science/sensitivity.md#the-two-dimensional-step) to see why M14's extra term can be nonzero. Bound it using the test variance and M13. At fixed time its contribution to the square root of the information rate vanishes with the signal amplitude, closing the comparison in M09.

### M16 What if the observation time grows too?

The error estimate in M15 grows with time. Trace the [two routes to a uniform bound](../science/sensitivity.md#a-bound-independent-of-the-exposure-budget) when the background is nonzero. A positive minimum of the summed transition rates controls coherence directly. A shared diagonal basis requires a second quantity built from pure-state decompositions.

### M17 What is left when the leading coefficient vanishes?

Use M10 and M16 near a common invariant line. The [quadratic transition polynomial](../science/sensitivity.md#when-the-limit-is-zero) bounds how quickly the background can vanish. Explain why a nontrivial signal then has square-root-rate information per time of order the rate itself, even if its jump lies outside the background span.

### M18 Which ideal controls does the theorem actually cover?

Combine M11–M17 to state the [optimal leading coefficient](../science/sensitivity.md#experiment-and-result) and its scope. In passing to [limits of schedules](../science/sensitivity.md#limits-of-ideal-controls), explain why a bound on the second derivative lets convergence of expectations control their slopes. Keep the policy fixed in differentiation.

### M19 How does hidden relaxation set a sharp ceiling?

Apply M17 to the phase flip and relaxation in M03. For the rate coordinate, use [Bloch-vector positivity and square completion](../science/damping.md#the-sharp-ceiling) to bound each squared response by the relaxation cost from M13. The ceiling on information per unit time is four divided by the hidden relaxation rate.

### M20 Why approach the ground state without reaching it?

To approach the ceiling in M19 with [short probes](../science/damping.md#which-probes-approach-the-bound), compare the quadratic fall of background leakage with the linear fall of signal response as the excited population decreases. Recover the sharp coefficient by taking the weak-signal limit first. The ground state itself is insensitive.

### M21 How small a rate can a finite experiment detect?

Combine M09 and M19. The chance of even one signal flip and the integrated information bound impose [two limits on distinguishability](../science/damping.md#a-test-with-finite-time). Explain why an equatorial preparation reaches the correct detection scale even though M20 gives a better local coefficient.

### M22 What changes with a protected second qubit?

Revisit M08 with a [Bell pair](../science/damping.md#why-one-more-qubit-matters). A phase flip and a relaxation jump now occupy distinguishable output directions. Identify which bound in M21 survives and which part of the single-qubit argument no longer applies.

### M23 What does silence mean at a photon counter?

Return to the one-qubit setting of M19. Both missed and registered emissions reset the emitter. In the [conditional evolution](../science/fluorescence.md#what-a-steady-drive-reveals), keep the missed-emission contribution and read the trace as the probability of no registered click. This gives the waiting-time law.

### M24 Can a longer record compensate for an unknown calibration?

Use the [waiting-time transform](../science/fluorescence.md#what-a-steady-drive-reveals) from M23 to construct two allowed parameter points with identical coefficients, one without dephasing. Explain why every completed interval and even the final unfinished wait can agree under a single steady drive.

### M25 What does changing the drive tell us?

Break the ambiguity in M24 with a [two-setting pilot](../science/fluorescence.md#a-two-setting-pilot). Compare the fitted coefficients to recover the drive and decay scales. Explain the weak-dephasing condition that selects the correct root and why these estimates suffice to set pulse times.

### M26 How can an instant of zero intensity become a useful window?

Use M23 and M25 to [switch off the drive at a revival](../science/fluorescence.md#turning-a-zero-into-an-observation-window). Track the joint event of no early click followed by a late click. Early clicks and empty windows each contribute a zero to the sample mean.

### M27 How can a missed photon imitate a phase flip?

Insert either event once into the pulse in M26. The [two response ratios](../science/fluorescence.md#two-independent-responses) change with drive strength, allowing the effects to be separated. Compare the [finite pair](../verification/README.md#a-finite-pair-with-identical-first-power-scores) whose first-power scores coincide.

### M28 Why can the signal be smaller than the pilot error?

Combine M25–M27. A timing error at a quadratic zero changes the ideal score only at second order. Explain how the response matrix stabilizes a [fit of the exact probabilities](../science/fluorescence.md#estimating-the-rate-and-testing) and why a purely linear fit can retain bias at positive loss.

### M29 What does the clock charge for a failed trial?

Use M08 and M28 to [account for pilot waits, early clicks, dark windows and restarts](../science/fluorescence.md#paying-for-the-complete-record). Compare with a run allowed to finish, then bound the cost of overrunning the deadline. Conditioning on early completion could distort the score distribution.

### M30 How much unobserved decay can feedback tolerate?

Bring M18, M21–M22 and M27–M29 together. In the [continuous counting converse](../science/fluorescence.md#why-adaptive-driving-cannot-improve-the-order), a registered jump contributes another nonnegative square while hidden decay limits sensitivity. Compare with the [two-power guarantee](../science/fluorescence.md#experiment-and-result) to locate the crossover when the time budget approaches the inverse hidden decay rate at the loss cap. State where the result fixes an exact coefficient, where it fixes only a scale, and which detector and memory assumptions each conclusion needs.

## Apply the final milestone

Compute the two-by-two determinant between no jump and a jump at time t, then integrate its square and compare with the error caused by projecting onto the original basis.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)

# Why fewer late photons can mean more dephasing

[Start with the review](ANCHOR.md) · [Study map](MILESTONES.md) · [Experiment](../science/fluorescence.md)

Two emitters produce the same fraction of late photons in a first experiment. You increase the drive strength and one now produces *fewer* late photons than the other. Which emitter has extra dephasing?

## A rare transition (M01–M11)

Think first of a short return measurement lasting $`h`$. Suppose its positive probability is $`h(b+\kappa s)`$ to first order. The background contributes $`b`$ and the signal contributes $`\kappa s`$. For a Bernoulli trial the information is the squared probability derivative divided by the variance of the outcome. With $`\theta=\sqrt\kappa`$, dividing by time gives the short-step limit

```math
\frac{(2\theta s)^2}{b+\kappa s}.
```

For $`s=1`$ and zero background this is four for every positive signal rate. Add any fixed positive background and the expression goes to zero. The difference is physical. A rare event that could only have come from the signal has a different meaning from one that also happens in its absence.

## The price of a missed event (M12–M22)

An arbitrary controller could keep the qubit coherent through many trials. The [backward observable proof](../science/sensitivity.md#the-two-dimensional-step) explains why the extra coherence cannot change that leading limit. It also shows why the next question concerns the *rate* rather than its square root.

For unit unobserved relaxation and dephasing, a probe with excited population $`p`$ has $`b=p^2`$ and $`s=2p(1-p)`$. Returning to the rate coordinate removes the factor $`4\kappa`$. Thus the limiting rate information per time is $`4(1-p)^2`$ at each fixed positive $`p`$. Choosing $`p=1/2`$ gives one. Choosing $`p=1/4`$ gives 2.25. Taking $`p=0`$ directly leaves the sensor in the ground state under either hypothesis. Approaching a sensitive limit and sitting exactly on its endpoint give different experiments.

## Build a dark window (M23–M27)

Use units in which the decay rate and dark-window duration are one. A perfectly observed atom driven at $`\Omega`$ returns to the ground state on the no-photon trajectory after $`2\pi/\sqrt{\Omega^2-1/4}`$. Switch off at this time. A registered photon in the following window, with no earlier registered event, scores one.

A phase flip can spoil the return. An emission that the detector misses can reset the atom partway through the pulse, spoiling it too. Write $`\varepsilon`$ for the missed fraction. At small rates the two probabilities have linear parts

```math
\begin{aligned}
P_1&\simeq0.08127(\kappa+\varepsilon),\\
P_2&\simeq0.17278(0.75\kappa+\varepsilon).
\end{aligned}
```

Here the subscripts refer to drives one and two. Divide the probabilities by the two outer factors and subtract. One quarter of the dephasing rate survives, while the loss cancels to first order. **At equal first scores, the more dephased emitter gives the smaller second score.** At equal loss, increasing dephasing instead increases both scores near zero.

## Check the direction with exact probabilities (M28–M30)

Use the following pair, constructed by [solving the no-click evolution](../verification/README.md#a-finite-pair-with-identical-first-power-scores).

| Dephasing | Missed fraction | Expected first positives per 100,000 | Expected second positives per 100,000 |
| ---: | ---: | ---: | ---: |
| 0 | 0.009944018 | 80.97 | 170.84 |
| 0.004 | 0.006 | 80.97 | 154.50 |

For this calibrated pair, classify at most 162 positive second scores in 100,000 trials as dephasing. The binomial probabilities of false alarm and miss are about 0.264 and 0.257. The small difference in counts is already useful.

A real calibration problem within the model has unknown rates and a finite clock. The [full proof](../science/fluorescence.md#estimating-the-rate-and-testing) learns the pulse times from separate waits and fits the exact nonlinear probabilities. An error in timing enters quadratically at the ideal return, while the signal enters linearly. That difference lets a pilot accurate only to order $`1/\sqrt T`$ support detection at order $`1/T`$ when the missed fraction is small enough. Restarting after a silent window consumes time, so the proof also counts those waits.

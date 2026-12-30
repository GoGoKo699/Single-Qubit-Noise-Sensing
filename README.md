# Single-qubit noise sensing

**Can a single sensor detect weak noise better by keeping its quantum state between measurements?** In the weak-signal limit, rapid measurement and reset attain the same leading sensitivity as any strategy that keeps the qubit and uses unlimited classical feedback. A second qubit can change the answer.

A useful probe state has a simple property. Background jumps leave it on the same line, while at least one signal jump moves it off that line. Then an orthogonal measurement can reveal an event that the background alone cannot produce to first order.

## How often to intervene

For the nonnormal background in the reset example, a qubit measured along its predicted no-jump direction keeps a nonvanishing fraction of fast-control sensitivity exactly when the tick length is O(√κ). The [regular-grid proof](science/extension.md) covers adaptive control at tick boundaries and the [channel check](verification/check_extension.py) compares two readouts.

## How much information survives?

Write $`\kappa`$ for the signal rate and $`T`$ for the total exposure time. For a pure state $`u`$, let $`b(u)`$ and $`s(u)`$ be its rates of leaving its line under the background and unit-strength signal, respectively. With known Markovian jumps, ideal fast control and no retained auxiliary quantum system, the optimal quantum Fisher information obeys

```math
\lim_{\kappa\downarrow0}
\frac{F^*_{\sqrt\kappa}(T)}{T}
=4\max_{u:\,b(u)=0}s(u).
```

An empty maximum is zero. The parameter here is the **square root** of the rate. The limit comes from positive rates at fixed exposure. With nonzero background it is uniform in exposure time. Equality at finite signal strength is a separate question.

## A photon-counting test

Suppose the signal is dephasing and the background is spontaneous decay. A single continuous drive can give exactly the same photon record for a dephasing emitter and a differently calibrated emitter with zero dephasing. The following test breaks that ambiguity.

1. Use photon waiting times at two known relative drive strengths to estimate the decay rate and the drive scale.
2. At each strength, switch off the drive at the first predicted return to the ground state on the ideal no-emission trajectory.
3. Count trials with silence during the pulse and a photon in the following dark window. Fit both probabilities to separate dephasing from missed emissions.

For unknown decay rate $`\gamma`$ and unknown missed fraction between zero and a small cap $`b`$, the smallest detectable dephasing rate, up to constants, is

```math
\boxed{\displaystyle
\max\{1/T,\sqrt{\gamma b/T}\}.}
```

Both testing errors are at most one third above a sufficiently large constant times this scale. The lower bound allows adaptive drives and exact photon times. The upper bound pays for calibration, failed trials and restarts within elapsed time $`T`$.

| Measurement condition | Consequence |
| --- | --- |
| Perfect registration | The detectable rate scales as $`1/T`$. |
| Small fixed positive loss cap | The worst-case rate scales as $`1/\sqrt T`$. |
| Unobserved relaxation at known rate $`\lambda\gt0`$ | Even general single-qubit feedback gives $`F_\kappa\le4T/\lambda`$, sharp in the weak limit. |

The fluorescence result assumes resonance, two distinct underdamped powers in a compact parameter range, weak dephasing, ideal timing and no dark counts. It is an analytical prediction. The finite examples use model probabilities.

## Read the science

- [Information and feedback](science/sensitivity.md) proves the single-qubit limit, including the zero case and uniformity in time.
- [Hidden relaxation](science/damping.md) separates local information from detection and explains the effect of a protected reference.
- [Fluorescence](science/fluorescence.md) gives the two-drive protocol, its calibration and the converse for the full click record.
- [Related work](references/RELATED_WORK.md) compares the result with earlier reset, feedback and photon-counting bounds. [Bibliography](references/references.bib)

## Learn and reproduce

Follow the [guide to the Paris review](learning/ANCHOR.md), the [30 milestones](learning/MILESTONES.md) and the [worked example](learning/TUTORIAL.md). The [reading guide](llms.txt) maps specific questions to the proofs.

```sh
python3 -m pip install numpy scipy
python3 verification/verify.py
```

The [verification guide](verification/README.md) includes a pair of emitters whose first pulse scores agree. The second pulse separates them with both errors below 0.27 in a specified test with 100,000 completed trials.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

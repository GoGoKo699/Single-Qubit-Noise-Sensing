# Reproduce the finite checks

[Project overview](../README.md) · [Verification code](verify.py)

Run from the repository root with Python 3, NumPy and SciPy. A tested combination is Python 3.12, NumPy 2.3.5 and SciPy 1.17.0.

```sh
python3 -m pip install numpy scipy
python3 verification/verify.py
```

The script works offline once the packages are installed. An assertion failure stops the run. The last displayed digits can depend on the numerical libraries.

```text
Observable transport: 120 cases, coherence-only drift = 0.5
Reset FI/time for sqrt(k) at k=0.0001: 3.999900, 0.00039996
Damping: near-ground gain = 3.992004, record + qubit FI = 0.444341
Calibration: 3 two-power inversions, 246 density comparisons passed
Pulse Jacobian determinant = 0.0035102960, ratios = 1 and 0.75
Local pulse probabilities = 0.000809727, 0.001545015
Inverted k = 0.004000, loss = 0.006000
Matched null loss = 0.009944018, cutoff = 162
False alarm = 0.264090, miss = 0.257254
```

## What the checks measure

The code represents a density matrix by its four entries in row-major order. Applying each generator to the four matrix units constructs the full evolution matrix. The notation `k` in the program denotes the signal rate $`\kappa`$.

### Information in one qubit

- [Observable transport and reset](../science/sensitivity.md). For 120 seeded pure and mixed inputs, differentiate the second moment under simultaneous forward state and backward observable evolution. Compare with the sum of transition intensities in the observable basis. A separate example has equal populations and drift $`1/2`$ entirely from coherence. The reset checks use the Fréchet derivative of a matrix exponential to compute binary Fisher information for $`\sqrt{\kappa}`$. A nonnormal background jump has a ground eigenvector with vanishing first-order leakage but nonzero leakage after a finite interval. The second example uses background Pauli operators $`X,Z`$ and signal $`Y`$.
- [Hidden relaxation](../science/damping.md). Compare the matrix and Bloch forms of the information gain in 160 seeded cases and optimize the scale of each test observable. At unit damping, the input with excited population $`0.001`$ approaches the ceiling of four for the rate parameter $`\kappa`$. A separate two-exposure protocol uses a weak $`X`$ measurement after time $`0.4`$, a rotation chosen from its outcome and a further $`0.6`$ exposure. Diagonalizing both subnormalized output blocks counts information in the record and in the conditional qubit. The classical part is also checked against a binary likelihood.

### Photon counting

The [fluorescence checks](../science/fluorescence.md) solve the no-count evolution including hidden emission. Three Laplace values per drive come from matrix resolvents. The inversion recovers the decay, drive, dephasing and loss with nonzero dephasing $`0.02`$ and loss $`0.018`$. For each individual power, the check also evaluates an alternative zero-dephasing model at 41 delays for each of three decay rates.

For the pulse experiment the decay rate and dark duration are one. The Rabi frequencies are one and two. The trace lost in the dark interval gives the joint probability of silence through the pulse and a registered photon afterwards. A one-sided finite difference at the physical boundary checks the two derivatives at each power. The local inversion uses unrounded probabilities.

### A finite pair with identical first-power scores

Compare a dephased emitter with $`\kappa=0.004`$ and missed fraction $`0.006`$ to an undephased emitter. Adjust the latter's missed fraction until the first-power score probability matches. This gives approximately $`0.009944018`$. At the second power the score probabilities separate.

| Model | First power | Second power |
| --- | ---: | ---: |
| Undephased | 0.000809727 | 0.001708361 |
| Dephased | 0.000809727 | 0.001545015 |

With 100,000 independent second-power trials, declare dephasing for 162 or fewer positive scores. The exact binomial tails evaluated numerically give both error probabilities below one third. This calculation assumes the specified pair, calibrated durations and a fixed number of completed trials. The elapsed-time result with unknown calibration also has to pay for pilot data and restarts. Its justification is the analytical argument in the [fluorescence chapter](../science/fluorescence.md).

## Numerical scope

The ordinary matrix identities use absolute and relative tolerances of $`2\times10^{-11}`$. A two-step forward stencil of spacing $`10^{-5}`$ checks pulse derivatives to $`10^{-9}`$ and their ratios to $`10^{-8}`$. The finite-step reset comparisons allow for the analytical short-time remainder. These checks cover selected finite instances. The uniform bounds over control schedules and the limiting detection laws rely on the proofs.

## [How often must a single qubit be interrogated?](../science/extension.md)

Run `python3 verification/check_extension.py` from the repository root with Python 3.11 and numpy, scipy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

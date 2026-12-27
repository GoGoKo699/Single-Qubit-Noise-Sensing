# Hidden relaxation sets a detection threshold

[One-qubit information theorem](sensitivity.md) · [Fluorescence experiment](fluorescence.md)

An excited qubit can lose energy to an unobserved bath. Can the same qubit tell whether it also suffers very weak phase noise? Take ground and excited states $`|0\rangle,|1\rangle`$, $`M=|0\rangle\langle1|`$, and generator

```math
\lambda\mathcal D[M]+\tfrac{\kappa}{2}\mathcal D[Z].
```

Here $`\lambda`$ is the known hidden relaxation rate and $`\kappa`$ is the extra coherence decay rate. Use the classical feedback model of [Theorem 1](sensitivity.md). A signal phase flip has rate $`\kappa/2`$. For $`\lambda\gt0`$ the only background eigenline is the ground state, which a phase flip leaves invariant. The leading information in $`\sqrt\kappa`$ therefore vanishes. We now compute the sharp limiting coefficient in the **rate** coordinate and derive a testing result.

## The sharp ceiling

**Theorem 2.** For every positive $`\lambda,\kappa,T`$ the final record and qubit satisfy

```math
F_\kappa(T)\le4T/\lambda,\qquad
\lim_{\kappa\downarrow0} F^*_\kappa(T)/T=4/\lambda .
```

Use the backward observable from [the general proof](sensitivity.md). Write the state Bloch vector as $`(w,z)`$, with $`w`$ its two transverse components and $`z=1`$ at the ground state. The observable $`B`$ has Pauli coefficients $`(a,d)`$ and an irrelevant scalar part. Define the instantaneous response and the hidden commutator cost by

```math
\begin{aligned}
R&=\mathrm{Tr}(B\mathcal D[Z]\rho/2)=-w\cdot a,\\
L&=\lambda\,\mathrm{Tr}(\rho[M,B]^\dagger[M,B])\\
 &=\lambda\left(|a|^2+2(1-z)d^2-2d\,w\cdot a\right).
\end{aligned}
```

These follow by multiplying the two-by-two matrices. For $`z\lt1`$ complete the square in $`d`$. Positivity gives $`|w|^2\le (1-z)(1+z)`$, hence

```math
L\ge\lambda\left(|a|^2-\frac{(w\cdot a)^2}{2(1-z)}\right)
\ge\frac{\lambda(1-z)}{2}|a|^2 .
```

In particular $`R^2\le4L/\lambda`$, including $`z=1`$ where the response is zero. The integrated cost is at most the final test second moment $`V_f`$. The phase noise contributes a further nonnegative square. Integration and Cauchy–Schwarz yield

```math
|\partial_\kappa\langle B_f\rangle|^2
\le (4T/\lambda)V_f.
```

Taking the supremum proves the bound. The inequality only needs the unobserved part of the relaxation. An extra counted decay channel is treated explicitly in [the timestamp converse](fluorescence.md#why-adaptive-driving-cannot-improve-the-order).

## Which probes approach the bound?

Prepare a pure state with excited population $`p`$ and test the orthogonal line after a short time. The squared transition amplitudes for background and signal are $`\lambda p^2`$ and $`2p(1-p)`$, respectively. As the step size tends to zero the Fisher information per unit time for $`\kappa`$ is

```math
\frac{4p^2(1-p)^2}{\lambda p^2+2\kappa p(1-p)}.
```

At fixed $`0\lt p\lt1`$ take $`\kappa\downarrow0`$, then let $`p\downarrow0`$. The ratio approaches $`4/\lambda`$. Directly using the ground state gives zero information. An equatorial input yields only $`1/\lambda`$ in the weak limit. Moving nearer the ground state suppresses the background probability faster than it suppresses the signal response.

This statement concerns a local slope. Whether the signal can be **detected** at a specified error also depends on the number of rare outcomes during the available time.

## A test with finite time

**Theorem 3.** With known $`\lambda\ge0`$, the separation for testing zero dephasing against positive rates, at both errors at most one third, is of order

```math
r_T=\max\{1/T,\sqrt{\lambda/T}\}.
```

The constants can be chosen uniformly. Let $`P_\kappa`$ denote the distribution of any final decision, including a measurement of the qubit. Coupling the experiments until a signal phase flip gives $`\mathrm{TV}(P_\kappa,P_0)\le1-e^{-\kappa T/2}`$. Also, for $`\lambda\gt0`$ every bounded decision statistic with absolute value at most one has derivative bounded by $`2\sqrt{T/\lambda}`$ by Theorem 2. Integrate from zero by continuity and divide by two for total variation. Thus

```math
\mathrm{TV}(P_\kappa,P_0)
\le\min\{1-e^{-\kappa T/2},\ \kappa\sqrt{T/\lambda}\}.
```

The second term is omitted at zero relaxation. If $`\kappa=c r_T`$ with $`c\lt1/3`$, the applicable term is strictly below one third, so the two errors cannot both be at most one third.

For a simple upper bound take $`n=\lceil100+\lambda T\rceil`$ independent shots of duration $`h=T/n`$. Prepare the positive X eigenstate and measure X. The probability of a minus sign is

```math
q_\kappa=(1-e^{-(\lambda/2+\kappa)h})/2.
```

Reject the null above the midpoint between $`q_0`$ and $`q_{\kappa_*}`$ in the sample fraction, where $`\kappa_*=100 r_T`$. At larger rates the miss probability can only decrease. The probability gap is at least

```math
\Delta\ge\tfrac12 e^{-1/2}(1-e^{-1})
\min\{\kappa_* h,1\}.
```

Indeed $`\lambda h\le1`$. Writing $`v=\lambda T`$, we have $`\sqrt n\ge10`$ and $`\kappa_*T/\sqrt n\ge 100/\sqrt{102}`$ by separating $`v\le1`$ and $`v\ge1`$. Thus $`n\Delta^2/2\gt\log 3`$. The Bernoulli Hoeffding bound makes each error at most $`e^{-n\Delta^2/2}\lt 1/3`$. The constants are deliberately loose. This test attains the order even though the equatorial input misses the sharp local information coefficient.

## Why one more qubit matters

The restriction on quantum memory is essential. With a noiseless reference, prepare $`|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2`$ and test for $`|\Phi^-\rangle=(|00\rangle-|11\rangle)/\sqrt2`$ after a short exposure of the first qubit. Relaxation sends the excited component to $`|01\rangle`$, orthogonal to the tested state, while a phase flip maps the input exactly to it. The detection probability is $`\kappa h/2+O(h^2)`$. The no-jump distortion contributes only second order under the null.

At fixed $`T`$ the probability of at least one detection in $`T/h`$ repetitions tends to $`1-e^{-\kappa T/2}`$, with vanishing false alarms. The phase-flip coupling is therefore tight with a protected reference in this fast-control limit. This known [assisted benchmark](../references/RELATED_WORK.md) explains why an assisted information bound alone cannot give the single-qubit ceiling.

[Next, a test with photon counting alone](fluorescence.md) · [Numerical checks](../verification/README.md)

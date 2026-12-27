# What can one qubit learn about a weak noise source?

[Overview](../README.md) · [Hidden relaxation](damping.md) · [Photon counting](fluorescence.md)

A detector can keep the qubit after a weak measurement, combine the result with a long classical history, then choose the next operation. Why should discarding the qubit after every short exposure ever be optimal? The issue is the information already present in the incoming qubit. We bound the contribution of its coherence over the entire experiment.

## Experiment and result

For a known matrix $`A`$, put

```math
\mathcal D[A]\rho=A\rho A^\dagger
-\tfrac12\{A^\dagger A,\rho\}.
```

During exposure the qubit generator is

```math
\mathcal L_\theta=\mathcal B+\theta^2\mathcal S,
\qquad
\mathcal B=\sum_j\mathcal D[N_j],
\quad
\mathcal S=\sum_i\mathcal D[S_i].
```

The two finite lists consist of known traceless qubit matrices. Background rates are included in $`N_j`$. The unknown signal rate is $`\kappa=\theta^2`$, with $`\theta\gt0`$. A supplied parameter-independent Hamiltonian is allowed and may be canceled. Neither dissipative bath is observed here.

The experiment starts independently of the parameter. It allows arbitrary instantaneous qubit instruments including preparations, measurements, resets and unitary rotations. Each outcome can change all later choices. Unlimited classical storage is free. Only the qubit passes through each exposure. A temporary auxiliary system must be discarded or measured before that exposure. The duration budget $`T\gt0`$ holds on every history. Stopping early can be represented by an idle branch. The final output includes the full record and remaining qubit. We allow arbitrarily many finite interventions and the limits specified below. Local designs may use a nominal operating point, with settings held fixed in differentiation.

For a unit vector $`u`$, let $`P=|u\rangle\langle u|`$, $`Q=I-P`$, and define the transition rates

```math
b(P)=\sum_j\|QN_j u\|^2,
\qquad s(P)=\sum_i\|QS_i u\|^2.
```

**Theorem 1.** Let $`F^*_\theta(T)`$ be the supremum of symmetric logarithmic derivative (SLD) quantum Fisher information for $`\theta`$ over this class. Set an empty maximum to zero. Then

```math
\boxed{\displaystyle
\lim_{\theta\downarrow0}\frac{F^*_\theta(T)}{T}
=4m,\qquad m=\max_{P:\,b(P)=0}s(P).}
```

The limit holds at every fixed positive $`T`$. With at least one nonzero background operator it is uniform over all $`T\gt0`$. If $`m=0`$ and the signal is nontrivial, the information per unit time for $`\theta`$ is of order $`\kappa`$ as $`\kappa\downarrow0`$. Equivalently the information rate for $`\kappa`$ stays bounded above and below by positive constants. This uses $`F_\theta=4\kappa F_\kappa`$ at positive rates.

Take the right eigenlines of any nonzero background matrix, retain only lines invariant under every background matrix, and evaluate the signal transition rate there. With no background, maximize over the Bloch sphere. A positive result means that some orthogonal outcome is absent to first order under the background and present to first order under the signal.

[Gardner and colleagues](../references/RELATED_WORK.md) identified the single-qubit reset criterion for one signal and one noise operator. We compare it to general sequential control within the same single-qubit memory budget.

## What reset achieves

Prepare $`P`$, expose for time $`h`$, and measure $`\{P,Q\}`$. The probability of $`Q`$ and its derivative are

```math
p=h(b+\kappa s)+O(h^2),\qquad
\partial_\theta p=2\theta h(s+O(h)).
```

Expand the exponential channel. The anticommutator and Hamiltonian have zero diagonal matrix element on the orthogonal line at time zero. Repeat for $`h=T/n`$ and take $`n\to\infty`$ at fixed positive $`\theta`$. The Bernoulli information per time tends to $`4\kappa s^2/(b+\kappa s)`$ whenever the denominator is positive. Define

```math
M_\kappa=\max_P
\frac{\kappa s(P)^2}{b(P)+\kappa s(P)}
\quad (0/0:=0).
```

Thus $`F^*_\theta(T)/T\ge4M_\kappa`$. The fraction never exceeds $`s(P)`$. Along any converging sequence of maximizing projectors at decreasing rates, a limit point with positive background gives zero, and any other limit point gives at most $`m`$. Testing the invariant lines gives the reverse bound. Hence $`M_\kappa\to m`$.

The order of limits matters. For example, take

```math
N=\begin{pmatrix}1&1\\0&-1\end{pmatrix},
\qquad S=X,\qquad u=|0\rangle.
```

Here $`b=0`$ and $`s=1`$, yet expansion of the background alone gives $`p=h^2/4+O(h^3)`$. At fixed small $`h`$ the limiting information for $`\theta`$ in this test vanishes. A simultaneous choice $`h=o(\kappa)`$ suffices to expose the first-order signal in fixed units. This idealization charges time and allows increasingly frequent interventions.

## An observable carried through the experiment

Write $`\langle X\rangle`$ for the average of a Hermitian observable, which may depend on the classical record. At any positive parameter the SLD information of the final output is

```math
F_\theta=\sup_X
\frac{(\partial_\theta\langle X\rangle)^2}
{\langle X^2\rangle}.
```

The supremum uses bounded observables with positive second moment and holds the observable fixed. In an eigenbasis of the state the SLD entries are $`2\rho'_{ab}/(p_a+p_b)`$ for positive denominator. The null-null derivative vanishes by two-sided positivity. The real inner product from the symmetrized second moment gives the formula by Cauchy–Schwarz, with equality at the SLD. A classical record gives a direct sum or integral of these inner products, using subnormalized blocks so the probability derivatives are included. Truncation of the SLD gives the same supremum if it is unbounded. Optimizing the scale also gives the variational form $`\sup_X(2\partial_\theta\langle X\rangle-\langle X^2\rangle)`$.

Fix a terminal test $`X_f`$. Propagate it **backwards** through the adjoints of the actual channels at the nominal parameter. Propagate the state forwards. On a branch write $`\rho`$ for the normalized state and $`X`$ for the current test. The forward-time second moment is

```math
V(t)=\mathbb E\,\mathrm{Tr}(\rho X^2),
\qquad V_f=\langle X_f^2\rangle .
```

Across an instrument $`V`$ cannot decrease. Its unital adjoint on the outcome blocks satisfies the Schwarz inequality. During exposure use $`\dot X=-\mathcal L_\theta^*(X)`$ and the forward master equation. The Hamiltonian cancels by the product rule, and each jump contributes a square,

```math
\dot V=\mathbb E\sum_{J}
\mathrm{Tr}\big(\rho[J,X]^\dagger[J,X]\big),
\qquad J\in\{N_j,\theta S_i\}.
```

Indeed the dissipator acting on the product in the adjoint equation leaves precisely this square after subtracting both single-factor derivatives. Differentiating each exposure channel once by Duhamel's formula gives

```math
\partial_\theta\langle X_f\rangle
=2\theta\int_0^T
\mathbb E\,\mathrm{Tr}(X\mathcal S\rho)\,dt.
```

Expectations inside exposure integrals omit idle histories. All effects of changing history probabilities are included by the adjoint recursion. The integral of the squares is at most $`V_f`$. This is why the estimate does not incur one error per feedback operation.

## The two-dimensional step

On each branch diagonalize the test as $`X=\alpha I+xP`$. Write $`p=\mathrm{Tr}(\rho P)`$, $`q=1-p`$, and $`c=\rho_{12}`$ in this basis. For a scalar test the following terms are zero. The branch contribution to $`\dot V`$ equals

```math
x^2[p(b+\kappa s)(P)+q(b+\kappa s)(Q)] .
```

This equality uses the fact that the off-diagonal blocks of a two-dimensional commutator are scalars. The response has a different form,

```math
\mathrm{Tr}(X\mathcal S\rho)
=x\,[q s(Q)-p s(P)+R],\qquad
|R|\le C|c|.
```

The diagonal terms are the two transition rates. For the rest take $`C=2\sup_P\|\mathcal S^*(P)\|`$, finite by compactness. Dropping this term would be incorrect for a general jump. For example, the Hermitian jump $`(\sigma_x+\sigma_z)/\sqrt2`$ at the positive eigenstate of $`\sigma_x`$ gives population drift $`1/2`$ in the computational basis despite equal populations.

Apply weighted Cauchy–Schwarz to the two diagonal terms and then to histories and time. The square of $`\theta(qs(Q)-ps(P))`$ is at most $`M_\kappa`$ times the weighted sum of rates in the preceding second-moment formula. Their absolute contribution to the derivative is at most $`2\sqrt{M_\kappa T V_f}`$. For coherence, $`x^2|c|^2\le x^2pq`$ is bounded by the branch second moment since $`x^2pq`$ is the variance of the test. Consequently

```math
2\sqrt{M_\kappa}
\le\sqrt{F^*_\theta(T)/T}
\le 2\sqrt{M_\kappa}+2C\theta\sqrt T .
```

This proves the fixed-time limit even for arbitrarily deep schedules chosen separately at each nominal rate.

## A bound independent of the exposure budget

Assume some $`N_j\ne0`$. We show that

```math
\int_0^T\mathbb E\,x^2|c|^2\,dt\le D V_f
```

for a constant $`D`$ determined by the background. Then Cauchy–Schwarz replaces the last error term above by $`2C\theta\sqrt D`$.

First suppose $`\beta=\min_P[b(P)+b(I-P)]\gt0`$. The background contribution to the square bound dominates $`\beta x^2pq`$ on each branch, so take $`D=1/\beta`$.

If $`\beta=0`$, all background matrices are diagonal in a common orthonormal basis. Tracelessness gives $`N_j=a_j Z`$ there. Write $`g=\sum_j|a_j|^2\gt0`$. Define a second quantity on each branch,

```math
K(\rho,X)=(\mathrm{Tr}\rho X)^2+x^2\det\rho
=\mathrm{Tr}(\rho X^2)-x^2|c|^2.
```

This is the maximum ensemble average of the squared expectation of $`X`$ over pure decompositions of $`\rho`$. In the test basis a pure state's variance is $`x^2|c|^2`$ for its own coherence. Jensen's inequality bounds the ensemble variance cost from below by the same expression at the average coherence. Equality follows by mixing the two pure states with that coherence and the two allowed endpoint populations. This includes degenerate cases by continuity.

The history average of $`K`$ cannot decrease across any channel or instrument with the backward test. For an optimal input ensemble, each expectation is the mean of its output expectations. Conditioning on outcomes and then refining outputs into pure states can only increase the average square. Optimizing the output ensemble preserves this inequality.

In continuous evolution the derivative splits by generator, since $`x^2=2\mathrm{Tr}(X^2)-(\mathrm{Tr}X)^2`$ is smooth. Each dissipative part contributes nonnegatively by the same channel argument, and unitary evolution contributes zero. Let $`c_Z`$ be the state's coherence in the background basis and $`\delta`$ the angle between its fixed Z axis and the test axis. The background alone damps transverse state components at rate $`2g`$ and grows transverse backward-test components in forward time at that rate. Hence

```math
\frac{d}{dt}\det\rho=4g|c_Z|^2,
\qquad
\frac{d x^2}{dt}=4g x^2\sin^2\delta .
```

The branch expectation is constant under this paired evolution. Thus the increase of average $`K`$ controls the integral of $`4g x^2|c_Z|^2`$, while $`\dot V`$ controls $`g x^2\sin^2\delta`$. Both increases are at most $`V_f`$. The two transverse Bloch projections differ in operator norm by $`|\sin\delta|`$, so $`|c|\le |c_Z|+|\sin\delta|/2`$. Squaring and integrating gives the asserted bound with $`D=1/g`$. The axis at a scalar test is immaterial.

## When the limit is zero

If $`m=0`$, the signal also preserves every common background eigenline. Near such a line use the chart $`u=(1,z)^t/\sqrt{1+|z|^2}`$ in a basis starting at the line. A transition amplitude for a matrix $`A`$ has numerator

```math
A_{21}+(A_{22}-A_{11})z-A_{12}z^2
```

and denominator $`1+|z|^2`$. A nonzero traceless background gives a nonzero polynomial. Its zeros have order at most two. Locally $`b\ge c_0 |z|^4`$ and $`s=O(|z|^2)`$. Away from these finitely many lines the background has a positive minimum on the remaining compact set. Thus $`s^2/b`$ is bounded wherever defined and $`M_\kappa=O(\kappa)`$. A fixed input with $`s\gt0`$ supplies the matching order. With zero background, $`m=0`$ forces every traceless signal matrix to vanish.

For example, background jumps $`X,Z`$ have no common eigenline. The signal $`Y`$ is outside the linear span of $`I,X,Z`$ yet its square-root-rate information per time goes to zero. A protected reference changes the experiment. See the [Bell-pair comparison](damping.md).

## Limits of ideal controls

The inequalities hold for every finite adaptive protocol with a pathwise time cap, including continuous instrument outcomes. One may pad with idle time and use history-dependent exposure indicators. Equivalently integrate along each history and sum by conditional expectation. The forward/backward identities above follow first on finite partitions, then for measurable bounded controls by propagator convergence.

For a limit protocol require convergence of output expectations for all bounded tests in a common output space throughout an open parameter interval, with each schedule frozen while differentiating. Two Duhamel insertions give for $`f=\langle X_f\rangle`$ the uniform bound

```math
|f''(\theta)|\le \|X_f\|
(2T L+4\theta^2 T^2L^2),
\qquad L=\|\mathcal S\|_{1\to1,\mathrm{Herm}} .
```

Here $`L`$ denotes the induced trace norm on Hermitian inputs, also bounding its blockwise action on the classical record. Each intervening channel contracts that norm, and the two ordered time integrals occupy a triangle. First differences therefore recover convergent derivatives at each interior point. For a test against zero we also require the limiting experiment to include the null law. In the damping model the uniform phase-flip coupling gives its continuous extension to zero. Testing $`X_f^2`$ as well passes the bound to the limit, followed by the supremum over tests. An unmodeled quantum register carried through an exposure would invalidate the two-dimensional calculation.

[Next, the sharp damping bound](damping.md) · [Finite checks](../verification/README.md)

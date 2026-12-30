# How often must a single qubit be interrogated?

An input can be stationary under a jump and still drift while no jump occurs. Tracking this drift in the final measurement removes a quadratic background error. The residual cubic error comes from uncertainty about **when** a background jump occurred.

## Regular time grid

Use the [single-qubit experiment](sensitivity.md#experiment-and-result) with no Hamiltonian and

```math
N=\begin{pmatrix}1&1\\0&-1\end{pmatrix},\quad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\mathcal L_\theta=\mathcal D[N]+\kappa\mathcal D[X],
\quad \theta=\sqrt{\kappa}\gt0.
```

Time is in the fixed background units of these matrices. Each tick exposes the single qubit to the unobserved channel $`\mathcal E=e^{h\mathcal L_\theta}`$. Instruments are allowed only between whole ticks. Include arbitrary preparations, weak measurements, adaptive control, resets, classical records and the retained qubit. No auxiliary quantum system survives through exposure. Every branch uses at most $`n`$ ticks, with budget $`T=nh`$. Design choices are fixed when differentiating.

For sufficiently small $`h,\kappa\gt0`$ the optimal symmetric logarithmic derivative information satisfies

```math
\frac{F^*_\theta(T,h)}{T}
=\Theta\!\left(\frac{\kappa}{h^2+\kappa}\right)
```

uniformly in $`n\ge1`$. Consequently a nonvanishing fraction of the fast-control sensitivity requires and suffices that $`h=O(\sqrt\kappa)`$. For $`h=o(\sqrt\kappa)`$ the information per time tends to the full value 4. These conclusions concern local information at positive rates. They do not assert a finite-sample detection probability.

## The measurement that follows the drift

Prepare $`u=|0\rangle`$. Put $`A=-N^\dagger N/2`$ and $`E_t=e^{tA}`$. Measure the projector $`Q_h`$ onto the line orthogonal to $`E_hu`$ and reset after every tick. This projector is computed from known background parameters alone.

At zero signal the channel has a sum over jump histories. A branch with jumps at $`0\lt t_1\lt\cdots\lt t_j\lt h`$ contributes the outer product of the vector

```math
v_j=E_{h-t_j}N E_{t_j-t_{j-1}}\cdots N E_{t_1}u
```

integrated over these times. The no-jump vector is $`E_hu`$. This expansion follows by iterating the variation-of-constants identity for the generator split into $`A\rho+\rho A`$ and $`N\rho N^\dagger`$. It converges absolutely since the time simplex has volume $`h^j/j!`$.

The no-jump contribution to the dark probability is zero. For one jump use the squared determinant of the two columns, divided by $`\|E_hu\|^2`$. With $`[N,A]=NA-AN`$,

```math
\det(u,E_{-t}NE_tu)=
\det(u,Nu)+t\det(u,[N,A]u)+O(t^2)=t+O(t^2).
```

The extra factor $`|\det E_h|^2/\|E_hu\|^2=1+O(h)`$ gives a one-jump contribution $`h^3/3+O(h^4)`$. For $`j\ge2`$, replacing every exponential in the product by identity changes its vector by at most $`C h\|N\|^j`$ by telescoping the time intervals. Since $`N^j u=u`$ and $`Q_hu=O(h)`$, their summed dark probability is $`O(h^4)`$.

At positive signal the dark probability $`p`$ therefore satisfies

```math
p=h^3/3+O(h^4)+\kappa h(1+O(h)),\qquad
\partial_\kappa p=h(1+O(h)).
```

Indeed $`\partial_\kappa\mathcal E=h\mathcal D[X]+O(h^2)`$ uniformly on bounded rates by the matrix exponential series, and $`Q_h`$ differs by $`O(h)`$ from the projector onto $`|1\rangle`$. Thus the independent Bernoulli record has information per time

```math
\frac{4\kappa(\partial_\kappa p)^2}{h p(1-p)}
=\frac{4\kappa}{\kappa+h^2/3}(1+O(h)).
```

Projecting back onto the initial orthogonal line instead would count the no-jump rotation itself. Its background probability starts at $`h^2/4`$ as in the [fixed-projector example](sensitivity.md#what-reset-achieves).

## No input avoids the cubic term

We first prove a uniform lower bound on the smaller eigenvalue of every output state. Take an arbitrary normalized complex input vector $`w=(x,y)^T`$. At zero signal keep just the no-jump vector and the one-jump vectors in the positive expansion. The determinant of the full state is at least

```math
|\det E_h|^2\int_0^h|\det(w,E_{-t}NE_tw)|^2\,dt.
```

To see this, the determinant of a sum of two-dimensional outer products is the sum of squared two-column minors. The integral version follows by Riemann approximation. We retained just those minors pairing no jump with one jump.

The constant and linear coefficients of the integrand's complex amplitude are

```math
a=-2xy-y^2,\qquad b=x^2+xy+\tfrac32 y^2.
```

At each zero of $`a`$, either $`y=0`$ or $`y=-2x`$, so $`|b|=1`$ on the unit sphere there. Compactness gives $`|a|^2+|b|^2\ge c\gt0`$. For complex coefficients,

```math
\int_0^h|a+bt|^2dt=h|a+bh/2|^2+h^3|b|^2/12
\ge c_0 h^3(|a|^2+|b|^2),\qquad h\le1.
```

The last bound follows from the positive definite Gram matrix of $`1,t`$ on the unit interval after scaling. The Taylor remainder has uniformly bounded $`L^2`$ norm of order $`h^{5/2}`$, too small to cancel the leading lower bound in norm. The smaller output eigenvalue dominates the determinant because the larger is at most one. Convexity of mixtures preserves the resulting matrix inequality.

Since $`X`$ is unitary, the signal term is a rate-$`\kappa`$ Poisson process of flips interleaved with background channels. Its zero-flip component weighs $`e^{-\kappa h}`$. Thus at every sufficiently small positive rate and gap,

```math
\mathcal E(\rho)\succeq c_1 h^3 I
```

for every normalized input, including inputs selected by prior records.

## From one tick to arbitrary feedback

Pull a final Hermitian test backwards as in the [observable argument](sensitivity.md#an-observable-carried-through-the-experiment). On one history write its value just after a tick as $`Y=\alpha I+zP`$ with $`P`$ rank one. The increase of second moment across this tick equals

```math
\mathrm{Tr}\rho\,[\mathcal E^*(Y^2)-\mathcal E^*(Y)^2]
=z^2\mathrm{Tr}\rho\,(H-H^2),\qquad H=\mathcal E^*(P).
```

Using the output bound for both $`P`$ and its complement gives $`c_1h^3I\preceq H\preceq(1-c_1h^3)I`$. The increase is at least $`c_2h^3z^2`$. The response to differentiating just this tick has magnitude at most $`C\sqrt\kappa\, h|z|`$ by the exponential derivative and trace preservation.

All instrument steps have nonnegative second-moment increase by the unital Schwarz inequality. Summing weighted by history probabilities gives $`\sum \mathbb E[h^3 z^2]\le C V_f`$, with $`V_f`$ the final second moment. The product rule puts the derivative of each tick between its actual incoming state and downstream test. Cauchy–Schwarz across the at most $`n`$ ticks and their histories yields

```math
|\partial_\theta\langle Y_f\rangle|^2
\le C\kappa\,\frac{n}{h} V_f
=C\,\frac{\kappa T}{h^2}V_f .
```

Taking the supremum of the ratio gives the required information bound for coarse ticks. For the other regime imagine supplying the entire Poisson flip path of length $`T`$, including unused time. Conditional on that path the experiment is parameter independent. The path has information $`4T`$ for $`\theta`$ because its count is Poisson with mean $`\theta^2 T`$ and conditional times are uniform order statistics. Data processing completes the upper bound. The constants in the cubic estimate need not give the optimal coefficient at $`h\asymp\sqrt\kappa`$.

## Relation to fast control

[Gardner et al.](https://arxiv.org/abs/2501.03364) analyze weak-noise sensing with fast control and identify the relevant single-qubit reset lines. The [existing comparison](../references/RELATED_WORK.md) explains the role of an incoming coherent probe. The finite tick here changes the question to how fast the control must be for a particular nonnormal background. This calculation uses the drift of both background eigenlines. For a background with an exactly stationary eigenline the determinant argument can fail.

The [numerical check](../verification/check_extension.py) uses the full exponential channel and its Fréchet derivative, including a comparison with the fixed projector. It requires NumPy and SciPy.

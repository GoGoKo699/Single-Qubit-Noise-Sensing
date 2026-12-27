# Detecting dephasing from fluorescence alone

A resonant pulse can return an emitter to its ground state on the branch with no photon. Switch the drive off at that instant. An ideal emitter then stays dark for a whole observation window. A phase flip during the pulse can leave it excited, so a late photon is evidence of dephasing. A missed emission can produce the same late photon.

Use **two drive strengths**. The mechanisms contribute in different proportions at the two strengths. The experiment learns the pulse times from its own photon record and estimates the contributions together.

## Experiment and result

Take a qubit with ground state $`|g\rangle`$, excited state $`|e\rangle`$, lowering operator $`M=|g\rangle\langle e|`$, and $`Z=|g\rangle\langle g|-|e\rangle\langle e|`$. Its state obeys

```math
\dot\rho=-i[\Omega(t)X/2,\rho]+\gamma D[M]\rho
         +\frac{\kappa}{2}D[Z]\rho,
```

where $`D[L]\rho=L\rho L^\dagger-\{L^\dagger L,\rho\}/2`$. Each emission is independently registered with probability $`\eta=1-\varepsilon`$. Both registered and missed emissions reset the emitter to its ground state. The only observations are registered photon times. The drive is on resonance, switching and time stamps are exact, and there are no dark counts, dead time, additional noise or auxiliary quantum systems.

Use fixed units of time and inverse time throughout. The experiment starts in the ground state and has a hard elapsed-time budget $`T`$. It can choose zero drive or either of

```math
\Omega_1=\omega,\qquad \Omega_2=r\omega,\qquad r>1.
```

The ratio $`r`$ is known. The pair $`a=(\gamma,\omega)`$ is unknown in a known compact set $`K`$ inside $`\gamma>0,\ \omega>\gamma/2`$. The decay, dephasing and loss fraction are common to the two settings. Controls may depend causally on the registered history and private classical randomness.

**Theorem.** There are positive constants $`b_0\lt 1,\kappa_0,c,C,T_0`$ such that the following holds for $`T\ge T_0`$ and any supplied loss cap $`0\le b\le b_0`$, including caps varying with $`T`$. Write

```math
R_T=\max\{T^{-1},\sqrt{b/T}\}.
```

- One test of $`\kappa=0`$ against $`C R_T\le\kappa\le\kappa_0`$ has false-alarm and miss probabilities each at most $`1/3`$, uniformly over $`a\in K`$ and $`0\le\varepsilon\le b`$.
- No test attains both error bounds uniformly if the alternative includes $`\kappa=cR_T`$. The lower bound allows adaptive driving and the complete time record.

The constants can depend on the compact set, ratio and a fixed positive observation window $`\tau`$. Since $`\gamma`$ is bounded above and away from zero, the equivalent scale in physical units is $`\max\{1/T,\sqrt{\gamma b/T}\}`$. Thus loss of order $`1/(\gamma T)`$ is the crossover. This is a local result for weak dephasing and small loss. It makes no claim of an optimal prefactor.

## What a steady drive reveals

After a registered click the future starts afresh. At one constant drive $`\Omega`$, let $`\rho(t)`$ now denote the unnormalized state conditioned on **no registered click** up to time $`t`$. Its generator is the master equation above with the term $`\eta\gamma M\rho M^\dagger`$ subtracted. The hidden recycling term $`\varepsilon\gamma M\rho M^\dagger`$ remains. Define $`n=\mathrm{Tr}\,\rho`$, $`e=\rho_{ee}`$ and $`y=2\,\mathrm{Im}\,\rho_{ge}`$. Starting at $`(1,0,0)`$ gives

```math
\begin{aligned}
\dot n&=-\eta\gamma e,\\
\dot e&=\Omega y/2-\gamma e,\\
\dot y&=\Omega(n-2e)-(\gamma/2+\kappa)y .
\end{aligned}
```

The density of the waiting time $`W`$ is $`\eta\gamma e(t)`$. Taking Laplace transforms yields

```math
\begin{aligned}
L(u)&=\mathbb E[e^{-uW}]
=\frac{D_0}{u^3+A u^2+B u+D_0},\\
A&=3\gamma/2+\kappa,\\
B&=\Omega^2+\gamma^2/2+\gamma\kappa,\\
D_0&=\eta\gamma\Omega^2/2 .
\end{aligned}
```

This uses the renewal and imperfect-counting framework of [Kiilerich and Mølmer](https://arxiv.org/abs/1403.1192). Here the loss and the physical rates must be inferred together.

**An exact ambiguity.** With one steady drive, set the dephasing rate to zero and replace the other parameters by

```math
\begin{aligned}
\gamma'&=\gamma+2\kappa/3,\\
(\Omega')^2&=\Omega^2+\gamma\kappa/3-2\kappa^2/9,\\
\eta'&=\eta\gamma\Omega^2/[\gamma'(\Omega')^2].
\end{aligned}
```

All three coefficients stay fixed. Whenever both parameter points are allowed, even the full arrival record, including the last unfinished wait, has the same law. This occurs for small positive $`\kappa`$ at interior nuisance parameters. The ambiguity need not survive a known efficiency or independently calibrated parameters.

### A two-setting pilot

Collect $`m`$ completed waits per drive, switching only at a click. For three fixed distinct positive values of $`u`$, estimate $`L(u)`$ by the mean of $`e^{-uW}`$. The three values of $`(1/L(u)-1)/u`$ determine the quadratic

```math
(u^2+A u+B)/D_0 .
```

Use its coefficients at each drive to obtain $`B_1,B_2`$ and use the first drive for $`A`$. Then

```math
\begin{aligned}
\omega^2&=(B_2-B_1)/(r^2-1),\\
U&=B_1-\omega^2=\gamma(A-\gamma),\\
\gamma&=(A+\sqrt{A^2-4U})/2 .
\end{aligned}
```

Choose $`\kappa_0\lt \min_K\gamma/2`$. The square root is $`\gamma/2-\kappa`$, uniformly positive. This choice resolves the two roots locally. The denominators, leading quadratic coefficients and discriminant are bounded away from zero on the compact parameter range. Thus the inverse is uniformly Lipschitz in a neighborhood of the true data.

Project the estimate to a nearest point of $`K`$ and use any fixed point of $`K`$ if inversion fails. Projection increases distance to the truth by at most a factor of two. Concentration of the six bounded sample means and a union bound give, for a fixed $`A_0`$ and all sufficiently large $`m`$,

```math
\Pr\{\|\hat a-a\|>A_0/\sqrt m\}\le 1/24.
```

This pilot supplies the decay and drive scales. The weaker signal can require substantially better precision than the pilot gives for $`\kappa`$ itself.

## Turning a zero into an observation window

For drive $`i`$, set

```math
d_i=\sqrt{\Omega_i^2-\gamma^2/4},
\qquad t_i(a)=2\pi/d_i .
```

Start each trial at a registered click. Drive for $`t_i(\hat a)`$ unless a click arrives sooner. An early click ends the trial with score zero. Otherwise turn off the drive for up to $`\tau`$ and assign score one if a click arrives in that window. The first such click ends the trial. If the window expires silently, record zero, restore drive 1 and wait until a registered click to restart. Every attempted trial enters the denominator.

At a specified pulse duration $`t`$, the exact score probability for $`z=(\kappa,\varepsilon)`$ is

```math
P_i(a,z;t)=\eta(1-e^{-\gamma\tau})e_i(t),
```

where $`e_i(t)`$ is the unnormalized excited population from the three differential equations. With no drive there can be at most one physical emission in the window and pure dephasing leaves the population unchanged.

### Two independent responses

At $`z=0`$ the no-emission amplitude matrix at one setting, with the drive subscript suppressed, is

```math
V(u)=e^{-\gamma u/4}
\begin{pmatrix}
C_u+\alpha S_u & -i\beta S_u\\
-i\beta S_u & C_u-\alpha S_u
\end{pmatrix},
```

where $`C_u=\cos(du/2)`$, $`S_u=\sin(du/2)`$, $`\alpha=\gamma/(2d)`$ and $`\beta=\Omega/d`$. Thus $`e(t)=e^{-\gamma t/2}\beta^2 S_t^2`$ vanishes quadratically at $`t=2\pi/d`$. In particular the gradient with respect to $`a`$ **at fixed pulse time** vanishes there.

To differentiate with respect to loss, insert one unregistered jump at time $`u`$. The integrand for the derivative of the final excited population is

```math
\gamma |\langle e|V(t-u)M V(u)|g\rangle|^2
=\gamma e^{-\gamma t/2}\beta^4 S_u^4 .
```

For dephasing, insert one phase flip at rate $`\kappa/2`$. The negative term from the no-flip probability multiplies zero excited population at the revival. The remaining integrand is

```math
\tfrac12 |\langle e|V(t-u)Z V(u)|g\rangle|^2
=2e^{-\gamma t/2}\beta^2 S_u^2(C_u+\alpha S_u)^2.
```

Over the pulse the averages of $`S_u^4,S_u^2 C_u^2,S_u^3 C_u`$ are $`3/8,1/8,0`$. The derivative of the prefactor $`\eta`$ also multiplies zero. Hence the rows of the Jacobian $`J(a)`$ with columns for dephasing and loss are

```math
\begin{aligned}
J_i(a)&=h_i\left(\Omega_i^2+\gamma^2/2,\ 3\gamma\Omega_i^2/2\right),\\
h_i&=\frac{(1-e^{-\gamma\tau})\Omega_i^2 t_i}{4d_i^4}
       e^{-\gamma t_i/2}.
\end{aligned}
```

The ratio of the two entries is $`2/(3\gamma)+\gamma/(3\Omega_i^2)`$. Distinct strengths give distinct ratios. Compactness gives a strictly positive lower bound $`s_*`$ on the smallest singular value. For $`\gamma=\tau=1`$ and drives 1 and 2 the ratios are 1 and $`3/4`$, and the determinant is approximately $`0.003510296`$. Repeating the same strength gives determinant zero. A late photon alone does not certify a phase flip.

## Estimating the rate and testing

Use $`m`$ new trials per strength and denote their two sample means by $`Y`$. Write $`P(a,z;t)`$ for the two probabilities evaluated at the corresponding entries of a time pair $`t`$. Fit the **exact probabilities** at the pilot parameters,

```math
\begin{aligned}
f(z)&=P(\hat a,z;t(\hat a)),\\
\hat z&\in\arg\min_{z'\in[0,\kappa_0]\times[0,b]}
      \|Y-f(z')\|.
\end{aligned}
```

The Jacobian is used to prove stability. Using it as a linear model at a fixed positive loss could leave a bias that survives as $`T`$ grows.

The probabilities are smooth matrix exponentials on a compact neighborhood. Shrink $`b_0,\kappa_0`$ so that $`\|Df(z')-J(\hat a)\|\le s_*/2`$ throughout the rectangle, uniformly in $`\hat a\in K`$. Integrating along the segment between two points and subtracting the same constant matrix proves

```math
\|f(z')-f(z)\|\ge(s_*/2)\|z'-z\|.
```

In particular $`\|\hat z-z\|\le 4\|Y-f(z)\|/s_*`$. This argument also covers parameters on the boundary.

Let $`\delta=\|a-\hat a\|`$ and $`P^*=P(a,z;t(\hat a))`$. For nearby parameters, the quadratic zero and bounded mixed derivatives imply

```math
\begin{aligned}
\|P^*-f(z)\| &\le C_1(\delta^2+\delta\|z\|),\\
\|P^*\| &\le C_2(\delta^2+\|z\|).
\end{aligned}
```

Indeed, at $`z=0`$ the fixed-time derivative in the physical parameters vanishes at $`\hat a`$. Moving from zero to $`z`$ changes this derivative by at most a constant times $`\|z\|`$. This is what keeps the pilot error from swamping a signal of order $`1/T`$.

First analyze an experiment that runs until all scores have been collected. Conditional on the pilot, each reset prepares the same state, so each set of scores is independent Bernoulli data of mean $`P_i^*`$. Conditional variances of the means are at most $`P_i^*/m`$. On the good pilot event, Chebyshev's inequality therefore gives, except with conditional probability at most $`1/24`$,

```math
\|Y-P^*\|\le C_3\sqrt{(\kappa+b+m^{-1})/m}.
```

Combining the bounds and absorbing $`(\kappa+b)/\sqrt m`$ using the bounded parameter range yields

```math
|\hat\kappa-\kappa|
\le C_4\left(m^{-1}+\sqrt{b/m}+\sqrt{\kappa/m}\right).
```

### Paying for the complete record

For fixed positive drive and any fixed interval length $`L>0`$, the probability to detect a photon within $`L`$ is uniformly positive over the allowed parameters, both strengths and all initial qubit states. Otherwise compactness and continuity would give a state with zero integrated excited population. By positivity it would stay exactly in the ground state, which contradicts the nonzero drive in the equation for $`y`$. Repeating the bound conditionally gives a geometric tail in blocks of length $`L`$ for every pilot wait and every restart.

Pulse lengths and the window are bounded. Consequently one constant $`D_*`$ bounds the conditional expected time for each pilot wait or each complete pulse trial including its restart. It can be chosen using the known parameter bounds. Choose

```math
m=\left\lfloor T/(96D_*)\right\rfloor .
```

The expected total duration of the $`4m`$ units is at most $`T/24`$. Stop at $`T`$ and report the null on an overrun. Markov's inequality charges at most $`1/24`$ additional error. Coupling to the unlimited-duration experiment avoids any claim of independent scores conditional on finishing early.

With probability at least $`1-3/24`$, the experiment finishes and

```math
|\hat\kappa-\kappa|\le A_* (R_T+\sqrt{\kappa/T})
```

for a fixed known bound $`A_*`$. Reject when $`\hat\kappa>2A_*R_T`$. Under the alternative $`\kappa\ge C R_T`$, the error on that event is at most $`A_*\kappa(1/C+1/\sqrt C)`$. Take $`C`$ large enough that this is at most $`\kappa/2`$ and $`C>4A_*`$. This proves the two error guarantees.

## Why adaptive driving cannot improve the order

For the lower bound fix $`a`$ and choose $`\varepsilon=b`$ under both hypotheses. Even revealing these parameters to the experimenter is harmless for the lower bound. Coupling the two experiments until the first independent phase flip gives

```math
\mathrm{TV}(P_\kappa,P_0)\le 1-e^{-\kappa T/2}.
```

Here $`P_\kappa`$ denotes the entire observed record law. For $`b>0`$ there is also an inaccessible amplitude-damping channel of rate $`\lambda=\gamma b`$. The [single-qubit damping bound](damping.md) gives

```math
\mathrm{TV}(P_\kappa,P_0)\le \kappa\sqrt{T/\lambda}.
```

The following verifies its use with exact continuous time stamps. At fixed $`\kappa`$, take any real terminal record statistic $`G`$ with $`|G|\le1`$. Propagate its observable $`B`$ backwards conditional on the record so far. The terminal value is $`G I`$. Denote the continuation observable just after a click by $`B_+`$, and write $`L_c=\sqrt{\eta\gamma}M`$. The registered part of the backward generator acts by

```math
B\longmapsto L_c^\dagger B_+ L_c
            -\tfrac12\{L_c^\dagger L_c,B\}.
```

This follows by conditioning on a click or no click in the next time increment. The contribution to the forward derivative of $`V=\mathbb E\,\mathrm{Tr}(\rho B^2)`$, with the current normalized conditional state, is the expectation of $`\mathrm{Tr}(\rho Q^\dagger Q)`$ where

```math
Q=B_+ L_c-L_c B .
```

Indeed, apply the displayed generator to the squared observables and subtract its action on $`B`$ multiplied on the left and right by $`B`$. The resulting square is positive even when a click changes every subsequent decision. The Hamiltonian term cancels. The hidden jumps give the usual nonnegative commutator squares. Thus their total integrated cost is at most $`V(T)\le1`$.

Holding the policy fixed at each history, only the dephasing generator has an explicit rate derivative. Differentiating the forward law and pairing with the backward observable gives

```math
\partial_\kappa\mathbb E G
=\int_0^T\mathbb E\,\mathrm{Tr}
   (B D[Z]\rho/2)\,dt .
```

These identities also follow by integrating along the no-click segments and summing over ordered click times. The no-click generators and jump maps have uniformly bounded norms. The term for $`j`$ clicks has a norm bound $`e^{c_1T}(c_2T)^j/j!`$ from the simplex volume, with an extra factor at most $`c_3 T`$ for one derivative insertion. This justifies the calculation for bounded measurable causal drive choices at fixed $`T`$, including histories on which the drive switches.

The pointwise square completion in [the damping argument](damping.md) bounds the squared response $`|\mathrm{Tr}(B D[Z]\rho/2)|^2`$ by $`4/\lambda`$ times the hidden commutator cost. Cauchy–Schwarz gives $`|\partial_\kappa\mathbb E G|\le2\sqrt{T/\lambda}`$. Integrate in $`\kappa`$ and use the dual formula for total variation, with its factor of one half. This proves the second bound without any time-bin assumption.

At $`\kappa=cR_T`$, use the first bound if $`bT\le1`$ and the second otherwise. For sufficiently small $`c`$ their applicable upper bound is strictly below $`1/3`$ uniformly in $`K`$. The sum of the two testing errors is at least one minus total variation, hence exceeds $`2/3`$. This proves the converse.

[Return to the overview](../README.md)

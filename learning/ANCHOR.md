# From a quantum state to an adaptive experiment

[Overview](../README.md) · [30 milestones](MILESTONES.md) · [Worked example](TUTORIAL.md)

Read Matteo G. A. Paris, [*Quantum estimation for quantum technology*, arXiv:0804.2981v3](https://arxiv.org/abs/0804.2981v3), revised 25 August 2009. Start with [Section 2, Local quantum estimation theory](https://arxiv.org/pdf/0804.2981v3#page=2). The source gives the single-state information geometry used throughout this project.

## Three translations

| In Paris | In this project |
| --- | --- |
| The parameter $`\lambda`$ in Eq. (3) | Use $`\theta=\sqrt\kappa`$ in the general theorem, then $`\kappa`$ in the damping proof. Here $`\lambda`$ is reserved for relaxation. |
| The logarithmic derivative $`L_\lambda`$ | An optimizing terminal observable. It can depend on the complete classical record. |
| The quantum information $`H(\lambda)`$ in Eqs. (12)–(17) | The information of the whole output, including probabilities of the different records. |

**First, work with a single state.** Insert the defining equation $`2\rho'=L\rho+\rho L`$ into the derivative of the expectation of a fixed Hermitian observable $`B`$. Cauchy–Schwarz in the real inner product $`\mathrm{Re}\,\mathrm{Tr}(\rho AB)`$ gives

```math
|\partial_\theta\langle B\rangle|^2
\le \mathrm{Tr}(\rho L^2)\,\mathrm{Tr}(\rho B^2).
```

The choice $`B=L`$ attains equality at the operating point. The review's spectral formulas explain the restriction to pairs of eigenvalues with positive sum. Evaluate at a positive rate before taking the weak limit. At a rank change, inserting zero first can erase the effect.

**Next, include the record.** With probabilities $`p_j`$ and normalized conditional states $`\rho_j`$, the output has blocks $`p_j\rho_j`$. On each positive block its logarithmic derivative is the conditional derivative operator plus $`p_j'/p_j`$ times the identity. Squaring and averaging gives

```math
F=\sum_j\frac{(p_j')^2}{p_j}
+\sum_j p_j F(\rho_j).
```

The cross term vanishes by normalization. A rare outcome can carry information even if its final qubit is always the ground state.

**Finally, compare protocols.** The review optimizes the measurement of a supplied state. Here the state and its history are created by the experiment. [The observable argument](../science/sensitivity.md#an-observable-carried-through-the-experiment) carries an arbitrary final test back through the control sequence. The increase of its second moment pays for its response to noise. [The damping calculation](../science/damping.md#the-sharp-ceiling) evaluates that cost when the signal is dephasing. [The fluorescence test](../science/fluorescence.md#estimating-the-rate-and-testing) goes beyond local estimation by constructing a decision rule and bounding both errors, including the cost of learning the drive scale.

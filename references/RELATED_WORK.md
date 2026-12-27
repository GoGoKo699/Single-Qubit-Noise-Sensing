# Which comparison does the single-qubit bound settle?

[Overview](../README.md) · [Bibliography](references.bib)

## Reset and sequential control

[Gardner, Haine, Hope, Chen and Gefen](https://arxiv.org/pdf/2501.03364v2#page=12) analyze weak Lindblad signals with fast control. Their Figure 1 distinguishes strategies by the quantum memory available during an exposure. Theorem 1 allows a noiseless extension. Lemma 1 in Section IV identifies the eligible single-qubit input states for fast measurement and reset with one noise and one signal operator. Sections IV.C and IV.F already give the dephasing and relaxation example and the entanglement advantage. Section IV.G explicitly leaves open the comparison of their Figures 1(d) and 1(e).

[Theorem 1 here](../science/sensitivity.md#experiment-and-result) addresses that comparison for a single qubit. It permits intermediate instruments and retained qubit coherence. It also permits finite lists of known jumps. The equality concerns leading information in the square root of the rate. When this coefficient vanishes we give the order of the next term and, for hidden relaxation, [a sharp coefficient](../science/damping.md#the-sharp-ceiling). The variational bound for an extended system cannot supply that coefficient. For instance, with a reference the Bell test has an outcome whose probability grows at first order in the dephasing rate even in the presence of relaxation.

## Information already in the probe

[Santos and Nimmrichter](https://arxiv.org/pdf/2612.04655v1#page=2), Eqs. (5)–(8), use the maximum information gained in a single channel use to bound protocols with classical feedback. Their distinction between an incoming parameter-dependent probe and a fresh input is essential. A general gain bound still requires an evaluation uniform in the control schedule. In the short-exposure limit the fraction of information retained can approach one, so dividing by one minus that fraction need not yield the needed per-time coefficient.

[Wan and Lasenby](https://arxiv.org/pdf/2108.11390v3#page=2) use a differential Fisher-information bound with a dissipative commutator cost for a Hamiltonian parameter. We pair the response to a **dissipative** parameter with a backward observable. Its two eigenlines reduce the moment cost to transition rates. The coherence term requires a separate estimate, particularly for a simultaneously diagonal background where one test direction costs nothing. The [ensemble argument](../science/sensitivity.md#a-bound-independent-of-the-exposure-budget) handles that case.

[Brady and colleagues](https://arxiv.org/abs/2604.14298v1) study multiparameter Markovian noise metrology, including ancillary control and learning many Pauli rates. The problem here fixes a single unknown scale and constrains quantum storage even between successive uses. The elementary example with two background Paulis and the third as signal distinguishes operator independence from single-qubit visibility.

## Detecting dephasing against existing noise

[Cai](https://arxiv.org/abs/2603.17736v3) considers detecting dissipation against purely Hamiltonian dynamics. Here both hypotheses may already contain an unobserved jump. That difference permits a square-root dependence on the hidden relaxation rate in the time-limited test.

[Kiilerich and Mølmer](https://arxiv.org/pdf/1403.1192v2#page=4), Sections III–IV, develop waiting-time inference for resonance fluorescence with ideal and inefficient photon counting. We use that renewal description. The additional question is how to discriminate dephasing when decay, drive calibration and registration efficiency are unknown. The [pulse protocol](../science/fluorescence.md) converts an isolated zero into a whole observation window, separates the two ways it fills and pays for returns and calibration. Its lower bound uses the entire registered record.

## Related models

- [Coherence calibration thermometry](https://github.com/GoGoKo699/Coherence-Calibration-Thermometry/blob/21c2e6493d019956477f5270a6cf9da24dfdab13/science/coherent-feedback-gap.md) uses a qubit information increment along a regular temperature direction that cancels a coherence derivative. Here dephasing is the signal itself, and the limit approaches the boundary.
- [Collective homodyne metrology](https://github.com/GoGoKo699/Collective-Homodyne-Metrology/blob/b4cb53f45f4e0598b43d52cd54cc3aec5521fba8/science/efficiency-and-cadence.md) separates observed and lost decay for a Hamiltonian frequency with ancillary access. The single-qubit damping bound here would fail with that memory.
- [Fluorescence Markov cost](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/580e9cdae2f4ce23fe3589897c292e1b95887956/science/model.md) uses the zero-dephasing waiting transform to count classical simulator states. Equality of waiting laws plays a different role here, as an obstruction to identification.

These comparisons refer to the linked versions. They do not establish priority over every possible control strategy in the literature. See the [source bridge](../learning/ANCHOR.md) for the SLD conventions.

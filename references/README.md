# Related work and attribution

The [time laws](../science/model.md) concern a fixed computational subspace with zero internal Hamiltonian, a pointwise population ceiling for **all** inputs, and bounds on whole control blocks. Those choices determine which earlier results transfer.

## Pulses and experiments

[Kinos, Dalgaard and Mølmer](https://arxiv.org/abs/2204.04007) analyze phase acquisition in a driven pair. Section II A 4 and Figures 2–3 describe capture and release of an eigenstate and compare duration, detuning and excitation. Appendix A gives the ground-amplitude speed relation. [Su and collaborators](https://doi.org/10.1038/s41534-026-01286-z) implement related phase controls in a trapped ion. We credit the constant-population idea to this work. In the [complex solution](../science/complex.md), rephasing the auxiliary turns the three constant phase slopes into a capture, hold and release detuning sequence. The new step is the lower bound for **every** admissible multilevel trajectory, including its radial cost.

[Z.-A. Zhao and collaborators](https://arxiv.org/abs/2607.00660) use cyclic control to improve closure of a superconducting controlled-Z gate under waveform distortion. The 11 and 20 states motivate the marked pair here. Our independently adjustable block controls and exact population cap are idealizations. The results do not assign a speed limit to their apparatus or predict the same errors.

[Y. Zhao and collaborators](https://arxiv.org/abs/2611.07388) study integrated Rydberg exposure under a shared global drive and perfect blockade. Both the cost and available couplings differ. In particular, our construction can drive one computational state while leaving three idle. A laser that necessarily drives several transitions in fixed ratios need not allow it.

## Path geometry and controls

[Sönnerborn's isoholonomic inequality](https://arxiv.org/abs/2412.12013) and its [projective formulation](https://arxiv.org/abs/2405.20812) connect holonomy to path length and address saturation with enough dimensions. The connection here is exact at one level. The frame $`U^\dagger P`$ has zero internal connection because $`PHP=0`$. Its leakage norm equals that of $`QUP`$ by block unitarity. Its holonomy at return is the adjoint code gate. An unconstrained path-length estimate alone does not enforce the small excursion, the fixed-basis reality condition or a derivative bound. Our [projective constant](../science/projective.md) depends on the number of available auxiliary directions even below four.

[Albertini, D'Alessandro and Sheller](https://arxiv.org/abs/1803.06687) study bounded couplings through a distinguished level, including optimal three-level gates. [Nelson and Barnes](https://doi.org/10.1103/28zn-ch8y) derive gate speed limits with a bounded spectral width. A path can satisfy such a strength constraint while substantially populating an auxiliary level. The carrier rate of the [slew-limited pulses](../science/slew.md) diverges as their amplitude shrinks, so these pulses cannot be assumed feasible with a fixed hard frequency cutoff.

## Coupling bandwidth

[Lucarelli, Sec. IV](https://arxiv.org/pdf/1611.00188#page=5) studies time and bandwidth through a Slepian control basis and target fidelity. [Karmakar and Jordan](https://arxiv.org/abs/2306.03963) show how a bandlimited function can approximate prescribed behavior on a finite interval. This matters because rapid local motion alone cannot rule out a low global cutoff. A finite-interval approximation also leaves open the peak amplitude outside the gate and the exact return of each input.

The [hard-bandwidth result](../science/hard-bandwidth.md) imposes a global peak bound on the entire coupling, a strict spectral cutoff and an all-input population ceiling during the gate. Localizing the derivative estimate to that interval gives the multilevel lower bound. The small-bandwidth construction accounts for amplitudes away from the gate. At zero coupling bandwidth, the constant-drive capture and release in [Kinos et al., Sec. II A 4](https://arxiv.org/pdf/2204.04007#page=4) attains the leading time. The new constraint comes from bounding the first excursion for all allowed multilevel controls.

## A related phase constraint

[Symmetry Audit Limits](https://github.com/GoGoKo699/Symmetry-Audit-Limits/tree/b45f7d9dbbcc083d73976301cfb54be6afd04f25/science) already connects a small parity excursion to inverse-square-root time scaling under unrestricted modulation and constructs a latitude path. Its observable is a relative block determinant of a three-qubit two-local evolution. Here a prescribed gate on one block must be synthesized. The transpose winding for a real coupling, directional mean-square estimate for finite slew and simultaneous phase bounds distinguish tasks with the same population ceiling.

## Bibliography

| Source | Locator |
|---|---|
| A. Kinos, M. Dalgaard and K. Mølmer, *Optical control of the complex phase of a quantum ground state amplitude* | [arXiv:2204.04007](https://arxiv.org/abs/2204.04007) |
| S.-L. Su et al., *Demonstrating optical control of complex phases in a trapped-ion qubit* | [npj Quantum Information 12, 151 (2026)](https://doi.org/10.1038/s41534-026-01286-z) |
| Z.-A. Zhao et al., *Overcoming the Speed–Fidelity Trade-off in Fast CZ Gates via Cyclic Control* | [arXiv:2607.00660](https://arxiv.org/abs/2607.00660) |
| Y. Zhao et al., *Certifying the Rydberg-exposure limit of a globally driven controlled-Z gate* | [arXiv:2611.07388](https://arxiv.org/abs/2611.07388) |
| O. Sönnerborn, *Isoholonomic inequality and tight implementations of holonomic quantum gates* | [arXiv:2412.12013](https://arxiv.org/abs/2412.12013) |
| O. Sönnerborn, *Parallel transport in rotating frames and projective holonomic quantum computation* | [arXiv:2405.20812](https://arxiv.org/abs/2405.20812) |
| F. Albertini, D. D’Alessandro and B. Sheller, *Sub-Riemannian geodesics on SU(n)/S(U(n − 1) × U(1)) and optimal control of three level quantum systems* | [arXiv:1803.06687](https://arxiv.org/abs/1803.06687) |
| H. Nelson and E. Barnes, *Exact quantum speed limits for quantum gates from space curve geometry* | [Physical Review A 114, 052426 (2026)](https://doi.org/10.1103/28zn-ch8y) |
| D. Lucarelli, *Quantum optimal control via gradient ascent in function space and the time-bandwidth quantum speed limit* | [arXiv:1611.00188](https://arxiv.org/abs/1611.00188) |
| T. Karmakar and A. N. Jordan, *Beyond Superoscillation: General Theory of Approximation with Bandlimited Functions* | [arXiv:2306.03963](https://arxiv.org/abs/2306.03963) |
| C. P. Koch, *Introduction to quantum control: From basic concepts to applications in quantum technologies* | [arXiv:2512.04990v1, Appendix 5.1](https://arxiv.org/pdf/2512.04990v1#page=47) |

The comparison identifies the assumptions behind these connections. It does not establish exhaustive priority. The [tutorial](../learning/README.md) uses Koch's chapter for the two-level frame transformation.

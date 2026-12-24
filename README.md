# Leakage-limited gate speed

**How fast can a controlled-Z gate run if the state must stay almost entirely within the computational space?** Consider a gate that can only act by coupling to auxiliary levels. If the peak probability of occupying them is reduced by a factor of 16, the minimum time grows by a factor of **4, 8 or 16** in the small-leakage limit. The difference comes from how the coupling can change.

Let $`p`$ bound the **total** auxiliary population for every input at every time. The gate returns exactly. Take $`\hbar=1`$, bound the coupling strength by $`g`$ and the auxiliary Hamiltonian by $`D`$, both in operator norm. The slew bound $`L`$ limits the derivative of the full complex coupling, including its phase. The angular frequency cutoff $`\Omega`$ limits its Fourier spectrum. Neither restricts how fast the auxiliary Hamiltonian changes.

| Controls | Minimum time with a phase reference |
|---|---|
| Complex coupling, unrestricted modulation | $`\pi/(g\sqrt p)`$ exactly |
| Complex coupling, bounded slew | $`\pi/(\sqrt L\,p^{3/4})`$ to leading order |
| Real coupling in a fixed basis, bounded auxiliary Hamiltonian | $`\pi/(Dp)`$ to leading order |
| Complex coupling, fixed $`\Omega\gt0`$ | $`\pi/[(D+\Omega)p]`$ to leading order |
| Constant coupling ($`\Omega=0`$) | $`2\pi/(Dp)`$ to leading order |

One auxiliary level suffices. Even coherent mixing through many levels cannot improve the leading constants. The first formula holds for $`0\lt p\lt 1`$. The other rows give the limit as $`p\to0`$ with the displayed control budgets fixed.

## What happens as bandwidth vanishes?

With a constant coupling, the very first excursion limits the strength for the entire gate. Any fixed positive bandwidth lets a pulse start gently and then sustain a larger phase rate. The [hard-cutoff theorem](science/hard-bandwidth.md) treats the gate as part of a waveform bounded by $`g`$ on the whole real line. It supplies exact pulses with finitely many frequencies and an optimality proof for arbitrary admissible waveforms.

When $`\Omega/(Dp)\to\infty`$, the minimum time satisfies

```math
T_{\rm ref}\min\{g\sqrt p,(D+\Omega)p\}\to\pi.
```

Even some cutoffs that vanish faster than $`Dp`$ retain the limiting coefficient $`DpT_{\rm ref}\to\pi`$. For instance, $`\Omega=Dp/\log(1/p)`$ suffices. For $`\Omega=o(Dp^{5/4})`$ the coefficient doubles to $`2\pi`$.

## When more levels help

If an overall phase is free, the first three rows acquire the same multiplier to leading order. The scheduling proof uses sequential pulses and does not cover a hard frequency cutoff. With two auxiliary levels, for example, one can divide the phase between the marked state and three other inputs. Two inputs at a time can use the full coupling strength.

| Available auxiliary levels | 1 | 2 | 3 | 4 or more |
|---|---:|---:|---:|---:|
| Multiplier | 1 | 3/4 | 3/5 | 1/2 |

[Why the phase convention matters](science/projective.md) gives both the three-round schedule and the limit on parallel control. With a single auxiliary and unrestricted complex modulation, [equality holds at every cap](science/one-level.md). The comparison allows a common phase only. Free local gates, direct computational interactions and separate strength allowances for every link would change the problem.

## Reading routes

- [Model and results](science/model.md) defines the controls and time objective.
- [Complex drive](science/complex.md), [finite slew](science/slew.md) and [real drive](science/real.md) pair lower bounds with explicit pulses. [Hard bandwidth](science/hard-bandwidth.md) gives the crossover, the exact criterion for attaining the fastest coefficient as bandwidth vanishes and the constant-coupling limit.
- [Science guide](science/README.md) connects the proofs to the physical cost of a changing phase. [Related work](references/README.md) separates the pulse precedents from the bounds.
- [Tutorial](learning/README.md) starts from a driven two-level system. [Thirty milestones](learning/milestones.md) lead from that example to the many-level result. [Reading guide](llms.txt) indexes the claims.

## Reproduce the controls

From the repository root with Python 3.10 or newer, run

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_pulses.py
python3 verification/verify_schedule.py
python3 verification/verify_bandwidth.py
```

The [checks](verification/README.md) integrate the time-dependent Hamiltonians, reconstruct the finite spectra and verify the parallel schedules. The proofs cover continuous time and arbitrary allowed controls. No claim about a device's error rate follows from duration alone.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

# Leakage-limited gate speed

**How fast can a controlled-Z gate run if the state must stay almost entirely within the computational space?** Consider a gate that can only act by coupling to auxiliary levels. If the peak probability of occupying them is reduced by a factor of 16, the minimum time grows by a factor of **4, 8 or 16** in the small-leakage limit. The difference comes from how the coupling can change.

Let $`p`$ bound the **total** auxiliary population for every input at every time. The gate returns exactly. Take $`\hbar=1`$, bound the coupling strength by $`g`$ and the auxiliary Hamiltonian by $`D`$, both in operator norm. In the middle row $`L`$ bounds the rate of change of the full complex coupling, including its phase.

| Controls | Minimum time with a phase reference |
|---|---|
| Complex coupling, unrestricted modulation | $`\pi/(g\sqrt p)`$ exactly |
| Complex coupling, bounded slew | $`\pi/(\sqrt L\,p^{3/4})`$ to leading order |
| Real coupling in a fixed basis, bounded auxiliary Hamiltonian | $`\pi/(Dp)`$ to leading order |

One auxiliary level suffices for these times. Even coherent mixing through many levels cannot improve the leading constants. The first formula holds for $`0\lt p\lt 1`$. Take $`p\to0`$ at fixed positive resource bounds for the other two.

## When more levels help

If an overall phase is free, all three **leading** times acquire the same multiplier. With two auxiliary levels, for example, one can divide the phase between the marked state and three other inputs. Two inputs at a time can use the full coupling strength.

| Available auxiliary levels | 1 | 2 | 3 | 4 or more |
|---|---:|---:|---:|---:|
| Multiplier | 1 | 3/4 | 3/5 | 1/2 |

[Why the phase convention matters](science/projective.md) gives both the three-round schedule and the limit on parallel control. With a single auxiliary and unrestricted complex modulation, [equality holds at every cap](science/one-level.md). The comparison allows a common phase only. Free local gates, direct computational interactions and separate strength allowances for every link would change the problem.

## Reading routes

- [Model and results](science/model.md) defines the controls and time objective.
- [Complex drive](science/complex.md), [finite slew](science/slew.md) and [real drive](science/real.md) pair lower bounds with explicit pulses.
- [Science guide](science/README.md) connects the proofs to the physical cost of a changing phase. [Related work](references/README.md) separates the pulse precedents from the bounds.
- [Tutorial](learning/README.md) starts from a driven two-level system. [Thirty milestones](learning/milestones.md) lead from that example to the many-level result. [Reading guide](llms.txt) indexes the claims.

## Reproduce the controls

From the repository root with Python 3.10 or newer, run

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_pulses.py
python3 verification/verify_schedule.py
```

The [checks](verification/README.md) integrate the time-dependent Hamiltonians and verify the parallel schedules. The proofs cover continuous time and arbitrary allowed controls. No claim about a device's error rate follows from duration alone.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

# Reproducing the gate checks

Use Python 3.10 or newer in the repository root. The only dependencies are NumPy and SciPy. The scripts need no network, devices or downloaded data after installation.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_pulses.py
python3 verification/verify_schedule.py
```

Tested with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Both scripts return a nonzero exit status on failure.

## Referenced pulses

[verify_pulses.py](verify_pulses.py) integrates the complex two-component Schrödinger equation in the original basis with DOP853. Each segment begins from the computed endpoint of its predecessor. The phase of the coupling is integrated analytically from its prescribed rate. The code checks the resulting state against the vector $`(-1,0)`$, so a wrong sign fails even with perfect return probability.

| Population cap | Coupling, energy, slew caps | Complex time | Slew time | Real time |
|---|---|---:|---:|---:|
| 0.04 | 1, 1, 1 | 15.7079633 | 39.7668312 | 75.8009395 |
| 0.01 | 1, 1, 1 | 31.4159265 | 105.3665823 | 311.2180075 |
| 0.025 | 0.75, 1.3, 0.6 | 26.4922354 | 71.0410154 | 94.6711935 |

The expected last line is **All nine pulse checks passed.** The printed time ratio divides by the leading expression in the [model](../science/model.md). It can be below one for a finite cap. The speed and energy tests use segment extrema. For the slew calculation, the amplitude is piecewise linear, and its nonnegative phase rate is constant or increases with amplitude on the tested pieces. The test includes the phase contribution to the derivative and continuity at every slew-limited join.

## Three-round schedules

[verify_schedule.py](verify_schedule.py) first assigns signed phase increments in rational multiples of $`\pi`$. It propagates all four input columns through the full Hamiltonian, without resetting the reused auxiliary levels. The largest singular value squared of the auxiliary block tests the worst input at each sample. The code checks return after each round and compares the computational block with the predicted common phase times controlled-Z.

Expect twelve rows, three groups with auxiliary counts 1 through 4. Each group gives fractions 1, 3/4, 3/5, 1/2 for the **analytical leading coefficient** divided by $`\pi`$ and sampled peaks of 0.04. These fractions are schedule angles, not measurements of finite-cap duration ratios. See the [optimality proof](../science/projective.md).

For both scripts the state tolerance is $`10^{-9}`$, comfortably above observed integration residuals. The sampled peaks do not certify behavior between samples. Continuous compliance follows from the amplitude formulas and the direct sums in the proofs. The tests do not optimize over arbitrary controls.

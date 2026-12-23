# Real couplings and a sign change

For real coupling in the [fixed basis](model.md), an arbitrarily fast train of switches cannot replace a finite auxiliary energy range. For $`p\lt1/2`$,

```math
T_{\rm ref}\ge\frac{\pi(1-2p)}{Dp}.
```

An explicit control comes within $`\pi/D+2\alpha/g`$ of this bound for all sufficiently small $`p`$. In particular $`Dp\,T_{\rm ref}\to\pi`$.

## Why a transpose detects the cost

Form the **ordinary transpose** product

```math
M=X^{\mathsf T}X-Y^{\mathsf T}Y.
```

The adjoint would produce a different quantity. Transpose the two block equations, then use $`V^\dagger=V^{\mathsf T}`$. The terms containing $`V`$ cancel in the difference. The result is

```math
\dot M=iY^{\mathsf T}(B^{\mathsf T}+B)Y,
\qquad \Vert\dot M\Vert\le2Dp.
```

For real symmetric $`B`$ this derivative is $`2iY^{\mathsf T}BY`$. Its rank is at most $`k=\min(r,4)`$. Even Hermitian $`B`$ gives the displayed bound. The cancellation is why the speed now depends on population rather than amplitude.

Both endpoints of $`M`$ equal identity. The path cannot be shrunk to a point among invertible matrices. To see this, continuously vary $`a`$ from zero to one in

```math
M_a=X^{\mathsf T}X-aY^{\mathsf T}Y.
```

Each path is a loop at identity with smallest singular value at least $`c^2-ap\ge1-2p`$. The determinant of $`M_0`$ is $`(\det X)^2`$. Since $`\det X`$ goes from $`1`$ to $`-1`$ without crossing zero, its argument changes by an odd multiple of $`\pi`$. Thus $`\det M_0`$ winds an odd number of times around zero. The winding stays the same along the deformation to $`M`$.

If no $`M(t)`$ had a negative real eigenvalue, straight interpolation of every $`M(t)`$ to identity would stay invertible. That would force zero winding. Consequently there is a time with $`M(t)z=-\rho z`$ for some fixed unit vector $`z`$ and $`\rho\gt0`$. Track this **same** vector along the entire loop. The normalized $`M(t)z`$ goes from $`z`$ to $`-z`$ and back on the real unit sphere. It has length at least $`2\pi`$ and speed at most $`2Dp/(1-2p)`$. This proves the lower bound, without dividing the required phase by the number of levels.

The argument uses an orientation change. Two simultaneous sign flips have positive determinant and do not force this winding. For a common phase that can vary, the [lifted-angle proof](projective.md) keeps the missing parity information.

## Exact signed phases with one auxiliary

For a fixed positive phase $`\beta`$, drive the marked pair with the following constant segments. All other levels are idle.

| Segment | Coupling $`v`$ | Auxiliary energy $`B`$ | Duration |
|---|---|---|---|
| Enter | $`g`$ | 0 | $`\alpha/g`$ |
| Turn | 0 | $`D`$ | $`\pi/(2D)`$ |
| Hold | $`D\varepsilon c/(1-2p)`$ | $`D`$ | $`\beta(1-2p)/(Dp)`$ |
| Undo turn | 0 | $`-D`$ | $`\pi/(2D)`$ |
| Exit | $`-g`$ | 0 | $`\alpha/g`$ |

The first segment prepares $`(c,-i\varepsilon)`$ and the second makes it $`(c,-\varepsilon)`$. During the hold, multiplication by the pair Hamiltonian gives this same vector times $`-Dp/(1-2p)`$. Occupation is frozen and the phase advances by $`\beta`$. The two inverse segments return the state exactly, keeping the acquired phase. The hold coupling tends to zero, so any fixed $`g\gt0`$ admits it eventually. Negating every Hamiltonian complex conjugates this real-control trajectory, giving $`-\beta`$.

Setting $`\beta=\pi`$ proves the claimed leading time. The cost is tied to the energy available while the coupling is real in the working basis. A time-dependent rephasing of the auxiliary shifts this energy, as the [frame calculation](README.md) illustrates.

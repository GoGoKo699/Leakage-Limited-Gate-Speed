# Controlled-Z up to a global phase

In the [block model](model.md), require $`Y(T)=0`$ and $`X(T)=e^{i\gamma}W`$, where $`W=\mathrm{diag}(1,1,1,-1)`$. Allow a different real $`\gamma`$ for every protocol. Write $`T_{\rm proj}`$ for the infimum of feasible durations, $`k=\min(r,4)`$, $`\varepsilon=\sqrt p`$ and $`c=\sqrt{1-p}`$.

**Theorem.** With the positive control bounds fixed, each row below satisfies

```math
\lim_{p\to0} s\,T_{\rm proj}=C_k=\frac{3\pi}{k+2}.
```

| Controls | Rate $`s`$ |
| --- | --- |
| [Complex](complex.md) | $`g\varepsilon`$ |
| [Real in the fixed basis](real.md) | $`Dp`$ |
| [Complex with bounded slew](slew.md) | $`\sqrt L\,p^{3/4}`$ |

The following phases attain the limits.

| $`k`$ | $`\gamma`$ | $`C_k`$ |
| --- | --- | --- |
| 1 | $`0`$ | $`\pi`$ |
| 2 | $`\pi/4`$ | $`3\pi/4`$ |
| 3 | $`2\pi/5`$ | $`3\pi/5`$ |
| 4 | $`\pi/2`$ | $`\pi/2`$ |

## Two facts about matrix paths

First, let $`F=RS`$ be the polar decomposition of an absolutely continuous square matrix path with $`S\ge mI`$, $`m\gt0`$, and $`R`$ unitary. Both factors are absolutely continuous by smoothness on invertible matrices. With $`K=R^\dagger\dot R`$, differentiation and subtraction of the adjoint give

```math
SK+KS=R^\dagger\dot F-\dot F^\dagger R=:J.
```

The solution is $`K=\int_0^\infty e^{-uS}Je^{-uS}\,du`$, as differentiation in $`u`$ verifies. Since $`\|e^{-uS}\|\le e^{-um}`$, for either the operator or nuclear norm $`N`$,

```math
N(\dot R)=N(K)\le N(\dot F)/m.
```

Second, for an absolutely continuous unitary path $`R`$ starting at identity, its eigenvalues admit absolutely continuous angles $`\theta_j`$ starting at zero. At the endpoint,

```math
\max_j|\theta_j(T)|\le\int_0^T\|\dot R\|\,dt,
```

```math
\sum_j|\theta_j(T)|\le\int_0^T\|\dot R\|_*\,dt.
```

To prove this, locally choose a cut avoiding the spectrum and form the Hermitian $`G=-i\log R`$. Smoothness of this branch gives absolute continuity. The ordered eigenvalues of $`G`$ are absolutely continuous by the Hermitian min-max inequality. Subdivide the compact interval into finitely many such pieces. Match labels at joins and add multiples of $`2\pi`$ for continuity.

At almost every time, $`G`$ and all angles are differentiable. For each eigenvalue of $`G`$ with spectral projection $`E`$, the angle derivatives in that group are the eigenvalues of $`E\dot G E`$ on its range. Indeed, take orthonormal eigenbases at nearby times and pass to a convergent subsequence. Project the eigenvalue equations onto $`E`$, subtract the common eigenvalue times the projected vector, and divide by the time increment. The limiting vectors give an orthonormal eigenbasis of the compression with those derivatives. Differentiating $`R=e^{iG}`$ within this block yields

```math
E\dot G E=E(-iR^\dagger\dot R)E.
```

Keeping only the diagonal blocks contracts both norms, since this operation averages conjugations by independent block signs. Thus the maximum and sum of absolute angle derivatives are bounded by the respective norms of $`\dot R`$. Integration proves both claims, including through degeneracies.

## Complex controls

Since $`X^\dagger X=I-Y^\dagger Y\ge c^2 I`$, apply the two facts to $`F=X`$. At the endpoint set $`t=\mathrm{dist}(\gamma,2\pi\mathbb Z)\in[0,\pi]`$. The four principal angle magnitudes are $`t,t,t,\pi-t`$. Every lift has at least their total magnitude. We show

```math
\pi-t\le \nu T,\qquad \pi+2t\le k\nu T.
```

With unrestricted switching take $`\nu=g\varepsilon/c`$. Indeed $`i\dot X=V^\dagger Y`$ has norm at most $`g\varepsilon`$ and rank at most $`k`$.

For the [slew bound](slew.md), use the root mean square estimates there with

```math
A=D\varepsilon+2gp+\sqrt{L\varepsilon},
\qquad \nu=\varepsilon A/c.
```

The nuclear bound follows by integrating

```math
\|\dot X\|_*\le\|V\|_F\|Y\|_F
\le\sqrt{k}\,\varepsilon\|V\|_F
```

and using the root mean square bound $`\sqrt{k}A`$ on $`\|V\|_F`$. For the first inequality, take the fixed fourth basis vector $`b`$. The curve $`w=X^\dagger b/\|X^\dagger b\|`$ lies on the real unit sphere in $`\mathbb C^4`$. Its endpoints are spherical distance $`\pi-t`$ apart. Differentiating normalization projects the velocity onto the real tangent space and divides by the radius, so

```math
\|\dot w\|\le\varepsilon\|Vb\|/c.
```

The root mean square of $`\|Vb\|`$ is at most $`A`$. This proves the first bound without interchanging a maximum over vectors and a time average.

## Real controls and the determinant lift

For real symmetric $`B`$ and $`p\lt1/2`$, use the [real identity](real.md)

```math
M=X^{\mathsf T}X-Y^{\mathsf T}Y,\qquad
\dot M=2iY^{\mathsf T}BY.
```

The least singular value of $`M`$ is at least $`c^2-p=1-2p`$. For general Hermitian $`B`$, substitute $`(B^{\mathsf T}+B)/2`$ for $`B`$ in the derivative. In either case the derivative has rank at most $`k`$ and norm at most $`2Dp`$. The polar unitary runs from identity to $`e^{2i\gamma}I`$. Its final lifted angles are $`2\gamma+2\pi n_j`$ for integers $`n_j`$.

Crucially, $`\sum_j n_j`$ is odd. Put $`N=YX^{-1}`$. Then

```math
\det M=(\det X)^2\det(I-N^{\mathsf T}N).
```

Since $`\|N\|\le\varepsilon/c\lt1`$, the last factor has a continuous logarithm along the path given by the trace of the matrix logarithm series about identity. This logarithm vanishes at both ends because $`Y(0)=Y(T)=0`$. The polar unitary and $`M`$ have the same determinant argument. Its continuous lift from zero therefore ends at twice the lifted argument of $`\det X`$, namely $`2(4\gamma+\pi+2\pi m)`$ for some integer $`m`$. Equating this to the sum of the lifted angles proves the parity claim.

Choose $`\ell\in\mathbb Z`$ minimizing $`t=|\gamma+\pi\ell|\le\pi/2`$. Each half-angle has magnitude at least $`t`$. At least one $`n_j-\ell`$ is odd, so its half-angle has magnitude at least $`\pi-t`$. The two path bounds divided by two now give the same pair of inequalities as in the complex case, with $`\nu=Dp/(1-2p)`$.

## Optimization and exact return

In every case $`\nu/s\to1`$. For any allowed phase we have

```math
\nu T\ge\max\left\{\pi-t,\frac{\pi+2t}{k}\right\}.
```

The decreasing and increasing terms intersect at

```math
t_*=\frac{(k-1)\pi}{k+2},\qquad
\pi-t_*=\frac{\pi+2t_*}{k}=C_k.
```

This point lies in both allowed intervals, proving the lower limit uniformly over global phases.

For equality, set $`a=\pi/(k+2)`$. Use three rounds. In each, give the fourth code state phase $`-a`$ and give $`k-1`$ of the first three states phase $`+a`$ each. Cycle the selected subset by one position each round, so each of the first three states receives $`(k-1)a=t_*`$ overall. The fourth receives $`-3a=t_*-\pi`$.

Each active state uses a distinct auxiliary and the corresponding signed phase construction linked above. In the slew case the coupling vanishes at both ends of each pulse, so reassigning auxiliaries at a round boundary preserves the derivative bound almost everywhere. Run the disjoint pairs in parallel, padding shorter pulses by idle time. Operator norms of the blocks, including the bounded derivative where required, combine by maximum. The same holds for $`\|Y\|`$, so the leakage constraint covers every code superposition. Each round returns exactly and takes $`(a+o(1))/s`$. Three rounds attain the claimed limit.

Thus freeing the global phase saves time to leading order only when at least two auxiliary directions can work simultaneously. With one direction the total angle cost already forces $`\pi`$. For unrestricted complex modulation this conclusion extends to [every finite cap](one-level.md). With four, all phases can move together and the largest individual displacement sets the limit.

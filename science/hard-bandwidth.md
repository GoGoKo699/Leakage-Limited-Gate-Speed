# A hard cutoff on the coupling waveform

A gate can use a weak coupling that rotates quickly even when its slew is bounded. A fixed frequency cutoff removes that option. A second effect appears as the cutoff approaches zero. A constant coupling must be weak enough to respect the very first excursion, even if a stronger coupling could sustain the subsequent phase motion.

## Setting and time laws

Use the [referenced gate](model.md). The four computational levels have zero internal Hamiltonian. With any finite number of auxiliary levels the compressed evolution satisfies

```math
i\dot X=V^\dagger Y,\qquad i\dot Y=VX+BY.
```

It starts at $`(I,0)`$ and must end exactly at $`(\mathrm{diag}(1,1,1,-1),0)`$. Require $`\Vert Y(t)\Vert^2\le p`$ for the entire gate. All matrix norms below are operator norms. The Hermitian auxiliary block has $`\Vert B(t)\Vert\le D`$ and can switch freely. Both $`D`$ and the coupling bound $`g`$ are fixed and strictly positive.

The complex coupling $`V`$ is the restriction to the gate of a waveform on the real line with $`\Vert V(t)\Vert\le g`$ **everywhere** and angular Fourier support in $`[-\Omega,\Omega]`$ entrywise. We use angular frequency, with a tone $`e^{i\omega t}`$ at $`\omega`$. The Fourier transform is distributional, so pure tones and constants qualify. We take the smooth representative of each bandlimited waveform. Only the gate interval is charged and only there do we impose the dynamics and population cap. The waveform need not vanish outside the interval. A nonzero strictly bandlimited waveform cannot have compact time support. The cutoff applies to the whole coupling in the fixed physical frame. It does not constrain the spectrum of $`B`$.

Write $`T_*`$ for $`T_{\rm ref}`$ under this spectral restriction. All limits below take $`p\to0`$, allowing $`\Omega`$ to depend on $`p`$.

If $`\Omega/(Dp)\to\infty`$, then

```math
T_*\min\{g\sqrt p,(D+\Omega)p\}\longrightarrow\pi.
```

Thus any fixed positive cutoff gives inverse-population time. Increasing the cutoff to order $`g/\sqrt p`$ recovers inverse-amplitude time.

When $`\Omega\to0`$, the fastest limiting coefficient obeys the following equivalence.

```math
DpT_*\to\pi
\quad\Longleftrightarrow\quad
\frac{\log^+(Dp/\Omega)}{\log(1/p)}\to0.
```

Here $`\log^+ x=\max(0,\log x)`$, with infinite numerator at zero bandwidth. Even a cutoff of order $`Dp/\log(1/p)`$ suffices. A cutoff of order $`Dp^{1+\kappa}`$ for any fixed $`\kappa\gt0`$ incurs a strictly positive asymptotic penalty.

If $`\Omega=o(Dp^{5/4})`$, including constant coupling at $`\Omega=0`$, then $`DpT_*\to2\pi`$. The precise coefficient for intermediate shrinking bandwidths remains open here.

All upper bounds use one auxiliary. The lower bounds are independent of its dimension. They address the fixed phase reference. Concatenating separate bandlimited gates would in general change their spectra, so a projective scheduling law needs a separate argument.

## A derivative estimate on a finite gate

Write $`\varepsilon=\sqrt p`$, $`c=\sqrt{1-p}`$, $`\alpha=\arcsin\varepsilon`$, and let $`b`$ be the marked computational basis vector. Since $`X^\dagger X=I-Y^\dagger Y`$, the least singular value of $`X`$ is at least $`c`$. The normalized vector along $`X^\dagger b`$ travels from $`b`$ to $`-b`$ on the real unit sphere. Its speed is at most $`\varepsilon\Vert Vb\Vert/c`$. Consequently

```math
\pi c\le\varepsilon\int_0^T\Vert Vb\Vert\,dt
\le g\varepsilon T.
```

As in the [slew estimate](slew.md), differentiating $`Z=YX^\dagger`$ gives

```math
\begin{aligned}
i\dot Z&=V+E,\qquad \Vert Z\Vert\le\varepsilon,\\
E&=V(XX^\dagger-I)+BZ-YY^\dagger V,\\
\Vert E\Vert&\le D\varepsilon+2gp.
\end{aligned}
```

A whole-line spectral bound cannot simply be applied after truncating the signal to the gate. To account for the ends, take a smooth real cutoff $`0\le\chi\le1`$ supported in $`[0,T]`$, equal to one except within distance $`h=1/(D\sqrt\varepsilon)`$ of each endpoint. Rescaling fixed ramps gives $`\Vert\chi'\Vert_2=O(h^{-1/2})`$. The length bound above leaves enough room. Write $`m=\Vert\chi Vb\Vert_2`$ and $`a=\varepsilon\Vert\chi\Vert_2`$ with time norms on the line.

For every fixed $`\delta\gt0`$,

```math
\Vert\chi\dot Vb\Vert_2
\le(1+\delta)\Omega m+C_\delta g\Vert\chi'\Vert_2.
```

Indeed choose a smooth scalar function $`0\le\rho\le1`$, equal to one on a neighborhood of $`[-1,1]`$ and supported in $`[-1-\delta,1+\delta]`$. For $`\Omega\gt0`$ the multiplier $`i\xi\rho(\xi/\Omega)`$ differentiates $`Vb`$ exactly. Its convolution kernel $`K`$ has $`\int |sK(s)|\,ds=C_\delta`$ independent of $`\Omega`$ by scaling. Applied to $`\chi Vb`$, the multiplier has the stated first bound by Plancherel. Moving $`\chi`$ outside the convolution costs at most the second term since

```math
\Vert\chi(\cdot)-\chi(\cdot-s)\Vert_2
\le |s|\,\Vert\chi'\Vert_2.
```

The same kernel argument with multiplier $`(i\xi)^j\rho(\xi/\Omega)`$ gives $`\Vert V^{(j)}\Vert_\infty\le C_j g\Omega^j`$ by its kernel's integral norm. At zero bandwidth $`V`$ is constant, as is also seen by applying this last bound for all positive cutoffs.

Insert $`Vb=i\dot Zb-Eb`$ in one factor of $`m^2`$. Integrate by parts, using $`\Vert Zb\Vert\le\varepsilon`$ and differentiating both $`Vb`$ and $`\chi^2`$. Cauchy–Schwarz yields

```math
\begin{aligned}
m^2&\le (D+2g\varepsilon)am\\
&\quad+2\varepsilon\Vert\chi'\Vert_2 m+a\Vert\chi\dot Vb\Vert_2.
\end{aligned}
```

To prove the lower bound it suffices to consider $`T=O(1/p)`$ by the constant pulse below. Then $`a=O(1)`$. The last term contributes at most $`(1+\delta)\Omega am+o(1)`$. For nonnegative $`m,H,J`$, the inequality $`m^2\le Hm+J`$ implies $`m\le H+\sqrt J`$ even when $`H`$ grows. Thus

```math
m\le[D+2g\varepsilon+(1+\delta)\Omega]a+o(1).
```

Since $`\int\chi^2\Vert Vb\Vert\,dt\le m\Vert\chi\Vert_2`$, the discarded end layers add at most $`2g\varepsilon h=o(1)`$ to the bound on $`\pi c`$. Hence

```math
\begin{aligned}
\pi c&\le am+2g\varepsilon h\\
&\le [D+2g\varepsilon+(1+\delta)\Omega]pT+o(1).
\end{aligned}
```

Letting $`\delta`$ decrease to zero and retaining the amplitude bound proves the two simultaneous lower bounds. The estimates use no derivative of $`B`$.

## Exact return with a finite spectrum

Here is a family of exact pulses. Couple only the marked state to one auxiliary. Choose $`\theta(t)=\alpha f(t/T)`$ with $`f(0)=f(1)=0`$ and $`0\le f\le1`$ on the unit interval. With positive $`C`$, set $`\omega=C-D`$ and

```math
\begin{aligned}
v(t)&=e^{i\omega t}(C\theta-i\dot\theta),\\
B(t)&=C(2\theta\cot(2\theta))-\omega,\\
\dot\phi&=C\theta\tan\theta,\qquad \phi(0)=0.
\end{aligned}
```

Use the continuous value $`B=D`$ at zero angle. Direct substitution gives the marked amplitudes

```math
x=\cos\theta\,e^{i\phi},\qquad
y=-\sin\theta\,e^{i(\phi+\omega t)}.
```

In the frame rotating with the carrier, the real part of the coupling sets the phase advance, and the quadrature proportional to $`\dot\theta`$ makes the prescribed excursion exact. Choose

```math
T=\frac{\pi}{C\int_0^1 \alpha f(u)\tan(\alpha f(u))\,du}.
```

This produces phase $`\pi`$ and exact return. The other inputs are idle. For $`C\le g/\alpha`$ and sufficiently small $`p`$, one has $`D-O(g\sqrt p)\le B\le D`$. Every envelope below tends to one at each interior point, hence $`T\sim\pi/(Cp)`$ by dominated convergence.

For $`\Omega/(Dp)\to\infty`$, now use $`m`$ for an integer controlling the envelope shape. Set

```math
\begin{aligned}
A&=\min\{g/\alpha,D+\Omega\},\quad R=\frac{A-D}{Ap},\\
m&=\lfloor R^{1/3}\rfloor,\quad s=R^{-1/3},\\
C&=D+(1-s)(A-D).
\end{aligned}
```

When $`A=D+\Omega`$, the ratio $`R=\Omega/((D+\Omega)p)`$ diverges by hypothesis. In the other branch $`R\sim1/p`$. Thus $`C/A\to1`$ in either case. Use $`f(u)=1-\cos^{2m}(\pi u)`$. It is bounded between zero and one on the entire line and $`|f'|\le2\pi m`$. Thus all frequencies of $`v`$ lie within $`2\pi m/T`$ of $`\omega`$. Since

```math
2\pi m/T=O(mAp)=o(s(A-D)),
```

the highest absolute frequency is at most $`\Omega`$ and $`|v|\le\alpha(C+2\pi m/T)\le g`$ globally. Since $`\alpha/\sqrt p\to1`$, the achieved $`Cp`$ is asymptotic to the smaller of the two speeds in the first time law.

## How little bandwidth can suffice?

Suppose $`\Omega\to0`$ and $`\log^+(Dp/\Omega)=o(\log(1/p))`$. The issue is now to fit an almost flat excursion into a small fraction of a waveform period. Use the same exact pulse with $`C=D`$ and $`\omega=0`$. For integers $`m\to\infty`$ choose

```math
\begin{aligned}
d&=\min\{1,\Omega/(4mDp)\},\\
f(u)&=1-\left(\frac{\sin(d(u-1/2))}{\sin(d/2)}\right)^{2m}.
\end{aligned}
```

Take $`m`$ slowly enough that $`2m\log(\pi/d)=o(\log(1/p))`$. This is possible because $`\log(\pi/d)`$ is at most a constant plus $`\log m+\log^+(Dp/\Omega)`$. For example take the integer part of

```math
\sqrt{\frac{\log(1/p)}{1+\log^+(Dp/\Omega)}}.
```

On the gate $`0\le f\le1`$ and $`f(0)=f(1)=0`$. For each interior point the absolute ratio is bounded strictly below one uniformly in $`0\lt d\le1`$ by continuity at $`d=0`$. Therefore $`T\sim\pi/(Dp)`$. The highest absolute frequency is $`2md/T\le\Omega`$ eventually. On the full line,

```math
|f|+|f'|\le1+(1+2m)(\pi/d)^{2m}.
```

This growth is $`p^{-o(1)}`$, so $`\alpha(D|f|+|f'|/T)\to0`$ uniformly and the global amplitude budget holds. This construction uses the room between a coupling of order $`D\sqrt p`$ during the gate and the allowed peak $`g`$ outside it.

## Why still narrower spectra incur a penalty

Consider any subsequence with $`\Omega\le Dp^{1+\kappa}`$ for fixed $`\kappa\gt0`$. Take $`T=O(1/(Dp))`$ as justified by the constant pulse below. Average $`i\dot Z=V+E`$ over a window of length $`h=1/(D\sqrt\varepsilon)`$ inside the gate containing $`t`$. Uniformly,

```math
\begin{aligned}
\Vert V(t)\Vert
&\le 2\varepsilon/h+D\varepsilon+2gp+C_1g\Omega h\\
&=D\varepsilon+o(\varepsilon).
\end{aligned}
```

**The endpoints have half the allowance.** Let $`\tau=\pi/D`$ and let $`U_B`$ be the auxiliary propagator from time zero. For a top right singular vector $`w`$ of $`V(0)`$, set $`u=V(0)w`$. In the interaction picture,

```math
\Vert Y(\tau)w\Vert=
\left\Vert\int_0^\tau U_B(t)^\dagger V(t)X(t)w\,dt\right\Vert.
```

Replacing $`V(t)X(t)w`$ by $`u`$ costs $`o(\varepsilon)`$ by the derivative bound, the uniform coupling estimate and $`\Vert\dot X\Vert\le\varepsilon\Vert V\Vert`$. If $`u\ne0`$, project the integral onto $`U_B(\tau/2)^\dagger u/\Vert u\Vert`$ using the real inner product. The normalized curve $`U_B(t)^\dagger u/\Vert u\Vert`$ moves at speed at most $`D`$. Its projection at time $`t`$ is at least $`\cos(D|t-\tau/2|)`$. Integrating gives

```math
\varepsilon\ge 2\Vert V(0)\Vert/D-o(\varepsilon).
```

The bound also holds trivially when $`u=0`$. Running the trajectory backward with the negated, reversed Hamiltonian and right multiplying its columns by $`X(T)^\dagger`$ starts at $`(I,0)`$. It gives the same estimate at $`T`$.

**A bounded polynomial cannot bypass the endpoints.** Set $`z(u)=V(Tu)b/(D\varepsilon)`$ on $`[0,1]`$. It has norm at most $`1+o(1)`$, with endpoint norms at most $`1/2+o(1)`$. For any integer $`j`$ with $`j\kappa\gt1/2`$,

```math
\Vert z^{(j)}\Vert_\infty
\le C_j g(\Omega T)^j/(D\varepsilon)=o(1).
```

Taylor expansion thus gives a vector polynomial of degree at most $`j-1`$ uniformly within $`o(1)`$ of $`z`$. Its derivative is bounded by a constant depending only on the degree for all sufficiently small $`p`$. For example interpolate at $`j`$ fixed distinct nodes and sum the norms of the coefficient vectors times the bounds on the derivatives of the Lagrange polynomials. This interpolation estimate is independent of the vector dimension. On an interval of fixed positive length adjoining zero, $`\Vert z\Vert`$ is therefore at most $`3/4`$. For some $`\eta_\kappa\gt0`$ the integrated norm is at most $`1-\eta_\kappa`$ eventually. The marked row requires

```math
\pi c\le DpT\int_0^1\Vert z(u)\Vert\,du.
```

Every failure of the logarithmic criterion supplies such a subsequence, proving necessity. If $`\Omega=o(Dp^{5/4})`$ the second derivative is already $`o(1)`$. The affine interpolant between the two endpoints then gives $`\Vert z\Vert\le1/2+o(1)`$ throughout. This proves the doubled lower bound.

## A constant coupling attains the doubled coefficient

Use $`v=D\varepsilon/(2c)`$ throughout. Apply $`B=D`$ for time $`\pi c/D`$, then

```math
B=\frac{D(1-2p)}{2c^2}
\quad\text{for time}\quad
\frac{2\pi c^3}{Dp},
```

then repeat the first segment. For either outer segment the pair splitting is $`\sqrt{D^2+4v^2}=D/c`$. From the computational state the first segment has population $`p\sin^2(Dt/(2c))`$ and ends at $`(c,-\varepsilon)`$ up to phase. The middle Hamiltonian has this eigenvector with eigenvalue $`-Dp/(2c^2)`$. It adds phase $`\pi c`$ at constant population. Together the two outer segments execute a full cycle with phase $`\pi(1-c)`$ and with decreasing population on the last segment. Thus the gate is exact, with total duration $`2\pi c/(Dp)`$.

## Attribution and scope

[Kinos, Dalgaard and Mølmer, Sec. II A 4](https://arxiv.org/pdf/2204.04007#page=4) give the constant-drive eigenstate capture and release used in this last pulse. The multilevel lower bound explains its optimal leading time at zero bandwidth. [Lucarelli, Sec. IV](https://arxiv.org/pdf/1611.00188#page=5) studies time and bandwidth using Slepian control sequences and target accuracy. [Karmakar and Jordan](https://arxiv.org/abs/2306.03963) develop bandlimited approximation on finite intervals. Here the global peak constraint, exact return and the maximum excursion for every input are imposed simultaneously. The finite-interval derivative estimate and the initial-excursion bound determine how those restrictions affect the leading time. The [numerical checks](../verification/README.md) test the original two-level equations and the spectrum of each example.

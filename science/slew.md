# When the whole waveform has a bounded derivative

The [complex pulse](complex.md) turns faster as the auxiliary population falls. If the derivative of the complex coupling has operator norm at most $`L`$, the referenced time obeys

```math
\lim_{p\to0}\sqrt L\,p^{3/4}T_{\rm ref}=\pi.
```

The additional factor $`p^{-1/4}`$ comes from a restriction on the drive one can sustain while staying inside the cap. The bound applies even if the direction of the strongest drive moves among many levels.

## An average bound in each fixed direction

Use the [block notation](model.md). Put $`Z=YX^\dagger`$, so that $`\Vert Z\Vert\le\varepsilon`$ and $`Z(0)=Z(T)=0`$. Differentiate using both block equations.

```math
i\dot Z=V+E,
```

```math
E=V(XX^\dagger-I)+BZ-YY^\dagger V.
```

The spectra of $`XX^\dagger`$ and $`X^\dagger X`$ agree, so $`\Vert E\Vert\le\delta=D\varepsilon+2gp`$. This estimate does not differentiate $`B`$.

Write $`\langle f\rangle`$ for the time average on the full interval. For a **fixed** unit computational vector $`b`$ define $`m_b^2=\langle\Vert Vb\Vert^2\rangle`$. Insert $`Vb=i\dot Zb-Eb`$ into one side of the inner product. The derivative transfers to $`V`$ by integration by parts because $`Z`$ vanishes at both endpoints. Taking absolute values and then Cauchy–Schwarz gives

```math
m_b^2\le L\varepsilon+\delta m_b,\qquad
m_b\le A=\delta+\sqrt{L\varepsilon}.
```

The same argument in the Frobenius inner product gives a second bound. Every matrix here of size $`r\times4`$ has rank at most $`k=\min(r,4)`$. Thus the Frobenius norms of $`\dot V,Z,E`$ are at most $`\sqrt{k}`$ times their respective operator bounds. For $`m_F^2=\langle\Vert V\Vert_F^2\rangle`$ this gives

```math
m_F^2\le kL\varepsilon+\sqrt k\,\delta m_F,
\qquad m_F\le\sqrt k\, A.
```

This second estimate will charge simultaneous motion in the [projective problem](projective.md).

## Why a fixed direction suffices

The marked **row**, written as the column $`x=X^\dagger b`$ with $`b`$ the fourth basis vector, obeys $`\dot x=iY^\dagger Vb`$. Normalize it to $`u=x/\Vert x\Vert`$. In the real sphere metric, normalization projects onto the tangent space and divides by the radius, which is at least $`c`$. Consequently

```math
\pi\le\int_0^T\Vert\dot u\Vert\,dt
\le\frac{\varepsilon T}{c}\,m_b
\le\frac{\varepsilon T}{c}\, A.
```

The first inequality uses the antipodal endpoints. Since $`\delta/\sqrt{L\varepsilon}\to0`$, the sharp lower limit follows. Tracking a column of $`X`$ directly would introduce $`V^\dagger`$ applied to a moving auxiliary direction. A fixed-vector average does not bound the average of an instantaneous maximum.

Even a scalar real drive can exceed the inferred average scale momentarily. For $`B=0`$, let $`x=\cos\theta`$, $`y=-i\sin\theta`$ and $`v=\dot\theta`$. Between turning points $`-\alpha`$ and $`+\alpha`$, accelerate at $`L`$ for half the trip and decelerate at $`L`$ for the rest. The peak speed is $`\sqrt{2L\alpha}`$. Such a sweep can be joined to rest-to-rest ramps from and back to zero. One cannot replace the average estimate by the same pointwise bound.

## A pulse with controlled slew at every join

Use one pair, $`B=0`$, and a desired fixed phase $`\beta\gt0`$. Take $`p`$ sufficiently small, so $`w=q-1/q\gt0`$. First drive $`v=-i a(t)`$ with a triangular envelope of slopes $`+L,-L`$ and total area $`\alpha`$. Each half lasts $`\sqrt{\alpha/L}`$. The state reaches $`(c,-\varepsilon)`$ with drive zero.

On the middle segment use $`v=a(t)e^{i\delta_v(t)}`$ with $`\dot\delta_v=wa`$ and $`\delta_v`$ initially zero. The [constant-population equations](complex.md) give computational phase rate $`a/q`$. Thus the required area is $`\beta q`$. Use a trapezoid with peak $`a_0`$, rise and fall duration $`R`$, and flat duration $`F`$, where

```math
a_0=\sqrt{\frac{(1-\varepsilon)L}{w}},
\qquad R=\frac{a_0}{L\sqrt{1-(1-\varepsilon)^2}},
```

```math
F=\frac{\beta q}{a_0}-R.
```

The two slopes together contribute area $`a_0R`$. For sufficiently small $`p`$, $`F`$ is positive. On the ramps and flat piece the full complex derivative satisfies

```math
|\dot v|^2=\dot a^2+w^2a^4\le L^2.
```

The radial and middle peaks $`\sqrt{L\alpha}`$ and $`a_0`$ both tend to zero. They respect $`g`$ for sufficiently small $`p`$. Exit with a copy of the initial triangle, now multiplying its envelope by $`i e^{i\delta_{v,\rm end}}`$. The relative phase at the start of this segment makes it the inverse radial rotation, returning the pair to $`(e^{i\beta},0)`$. Each change of modulation convention occurs at zero coupling, so the full waveform is absolutely continuous. Negating the conjugate Hamiltonian reverses the phase at the same cost.

The duration is

```math
T=4\sqrt{\alpha/L}+R+\frac{\beta q}{a_0}.
```

Here $`R`$ stays bounded and $`a_0\sim\sqrt{L\varepsilon}`$. The last term is asymptotic to $`\beta/(\sqrt L\,p^{3/4})`$. Choosing $`\beta=\pi`$ completes the proof. The phase still rotates ever faster as $`p`$ shrinks. The decreasing envelope pays for that rotation under a slew constraint. At a [fixed positive frequency cutoff](hard-bandwidth.md) this increasing rate is unavailable and the leading time grows inversely with the population cap.

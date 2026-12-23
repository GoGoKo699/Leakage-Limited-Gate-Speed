# Free phase modulation gives an exact time

For the [referenced gate](model.md) with complex controls, the shortest time at any $`0\lt p\lt1`$ is

```math
T_{\rm ref}=\frac{\pi}{g\sqrt p}.
```

The difficulty is charging both entry into and exit from the auxiliary space. A bound on the speed at the population ceiling alone underestimates the time.

## The marked input

Let $`b`$ be the fourth basis vector. Write $`x=Xb=\cos\theta\,u`$ with $`\Vert u\Vert=1`$ and $`\sin\theta=\Vert Yb\Vert`$. Then $`0\le\theta\le\alpha`$ and $`\theta`$ starts and ends at zero. All these curves are absolutely continuous since $`c\gt0`$. Regard complex vectors as real vectors with inner product $`\mathrm{Re}(u^\dagger v)`$. The unit vector $`u`$ must go from $`b`$ to $`-b`$. Its length is at least $`\pi`$, even when the other three computational states participate.

The radial and angular velocities are orthogonal in this real metric. The block equations therefore imply

```math
\sin^2\theta\,\dot\theta^2+\cos^2\theta\,\Vert\dot u\Vert^2
\le g^2\sin^2\theta.
```

Write $`m=\max_t\theta(t)`$, which must be positive, and $`j=\cot m`$. At positive angle divide by $`\sin^2\theta`$ and take a scalar product with the unit vector whose entries are $`\sqrt{1-j^2\tan^2\theta}`$ and $`j\tan\theta`$. Cauchy–Schwarz gives

```math
g\ge\sqrt{1-j^2\tan^2\theta}\,|\dot\theta|
+j\Vert\dot u\Vert.
```

On the zero set both velocities vanish almost everywhere, so this estimate integrates across returns to the code. The first term costs at least the integral from zero to the maximum and back, by applying the chain rule to a primitive on each side of a maximizing time. Thus

```math
gT\ge j\pi+2\int_0^m\sqrt{1-j^2\tan^2 z}\,dz.
```

Substituting $`j\tan z=\sin t`$ turns the integral into the integral of $`j\cos^2 t/(j^2+\sin^2 t)`$ from zero to $`\pi/2`$. Splitting the numerator and using $`\tan t`$ as variable gives $`\pi(\sqrt{1+j^2}-j)/2`$. Hence $`gT\ge\pi/\sin m\ge\pi/\varepsilon`$. No bound on the number of auxiliary levels entered the argument.

## A pulse that attains equality

Use just one auxiliary, set $`B=0`$ and couple only the marked state to it by the scalar entry $`v`$ of $`V`$. In this pair write the amplitudes as

```math
x=\cos\theta\,e^{i\phi},\qquad
y=-\sin\theta\,e^{i\psi}.
```

Start both phases at zero. Choose $`h=\pi\varepsilon/(2g)`$ and $`T=\pi/(g\varepsilon)`$. Set

```math
\sin\theta(t)=\varepsilon\sin(gt/\varepsilon)
\quad (0\le t\le h).
```

Hold $`\theta=\alpha`$ until $`T-h`$, then reverse the entry profile. Throughout, use

```math
\dot\psi=gq,\qquad \dot\phi=gq\tan^2\theta,
```

```math
v=e^{i(\psi-\phi)}(gq\tan\theta-i\dot\theta).
```

Substitution gives $`i\dot x=\bar v y`$ and $`i\dot y=v x`$. The entry profile obeys $`\dot\theta^2=g^2(1-q^2\tan^2\theta)`$, also true on the hold and exit. Thus $`|v|=g`$ throughout. Each ramp contributes $`\pi(1-c)/2`$ to $`\phi`$, by integrating with $`z=gt/\varepsilon`$ and using

```math
\int_0^{\pi/2}\frac{dz}{1-p\sin^2z}=\frac{\pi}{2c}.
```

The hold lasts $`\pi c^2/(g\varepsilon)`$ and contributes $`\pi c`$. The final state is exactly $`(-1,0)`$ and the other columns never move.

For a direct implementation, the argument of $`v`$ starts at $`-\pi/2`$ and changes continuously with successive slopes $`2gq`$, $`g(q-1/q)`$ and $`2gq`$. These follow by differentiating the expression for $`v`$ on each piece. The [numerical test](../verification/README.md) integrates those drive segments directly. Even with fixed magnitude the required slope grows as the cap falls.

## A shorter derivation for arbitrary phase to leading order

For a fixed positive angle $`\beta`$, first drive $`v=-ig`$ for $`\alpha/g`$ to prepare $`(c,-\varepsilon)`$. At this latitude set $`v=a e^{i\delta}`$, with real amplitude $`a`$ and initial $`\delta=0`$. Substitution into the same pair equations gives

```math
\dot\phi=a/q,\quad \dot\psi=qa,\quad
\delta=\psi-\phi.
```

Take $`a=g`$ for $`\beta q/g`$, then $`v=ig e^{i\delta_{\rm end}}`$ for $`\alpha/g`$ to undo the radial motion. This gives phase $`\beta`$ in time $`(\beta q+2\alpha)/g`$. To reverse the phase, complex conjugate the trajectory and replace its Hamiltonian by $`-\overline H`$. This preserves every bound. Zero phase needs no pulse.

This simpler construction supplies the signed phases in the [parallel schedule](projective.md). Its ramp cost is negligible in the limit, but replacing the optimized ramps by radial ones loses the exact finite-cap equality. The [comparison with earlier work](../references/README.md) credits the two-level pulse geometry.

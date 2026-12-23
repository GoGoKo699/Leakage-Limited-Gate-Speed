# One auxiliary, even at a finite cap

With unrestricted complex modulation and exactly one auxiliary, dropping the phase reference **never** shortens the optimal controlled-Z gate, for any $`0\lt p\lt1`$.

```math
T_{\rm proj}=T_{\rm ref}=\frac{\pi}{g\sqrt p}.
```

The [leading-order argument](projective.md) already charges the total phase motion. To recover the cost of entering and leaving the auxiliary, we must track how this motion shares the drive strength with the radial velocity.

## A rank-one speed inequality

Use the polar decomposition $`X=RS`$ and set $`\sin\theta=\Vert Y\Vert`$. Wherever $`\theta\gt0`$, write the single row $`Y=\sin\theta\,b^\dagger`$ with $`b`$ a unit vector. In an instantaneous basis starting with $`b`$,

```math
S=\mathrm{diag}(d,1,1,1),\quad d=\cos\theta.
```

The block equation implies $`R^\dagger\dot X=v b^\dagger`$ with $`\Vert v\Vert\le g\sin\theta`$. Write $`v=v_1 b+v_\perp`$. Differentiating $`X^\dagger X=I-Y^\dagger Y`$ and taking its expectation in the current $`b`$ gives

```math
\mathrm{Re}\,v_1=-\sin\theta\,\dot\theta.
```

Indeed the two derivatives have expectations $`2d\,\mathrm{Re}\,v_1`$ and $`-2d\sin\theta\,\dot\theta`$, since $`bb^\dagger`$ is a rank-one projector with zero diagonal derivative along its own range. These are instantaneous matrix identities, with no differentiated change of basis.

The [polar equation](projective.md) for $`K=R^\dagger\dot R`$ gives

```math
K=\begin{pmatrix}
i\,\mathrm{Im}(v_1)/d & -v_\perp^\dagger/(1+d)\\
v_\perp/(1+d)&0
\end{pmatrix}.
```

The Hermitian matrix $`-iK`$ is supported on at most two directions. The determinant on their two-dimensional span is $`-\Vert v_\perp\Vert^2/(1+d)^2`$, so the two eigenvalues have opposite signs or one is zero. Their absolute sum is their separation. This also covers $`v_\perp=0`$ by adding any perpendicular direction. Consequently

```math
\Vert K\Vert_*^2=
\frac{(\mathrm{Im}\,v_1)^2}{d^2}
+\frac{4\Vert v_\perp\Vert^2}{(1+d)^2}.
```

Since $`2d\le1+d`$, it follows that

```math
\sin^2\theta\,\dot\theta^2+d^2\Vert K\Vert_*^2
\le\Vert v\Vert^2\le g^2\sin^2\theta.
```

## Completing the argument

The nuclear length of $`R`$ is at least $`\pi`$ for every global phase by the [eigenangle bound](projective.md). The last inequality has exactly the form used in the [radial proof](complex.md), with $`\Vert K\Vert_*`$ in place of the marked direction's speed. On the zero set the radial and polar velocities vanish almost everywhere by absolute continuity and $`\dot X=0`$. Integrating with the same weight $`j=\cot(\max\theta)`$ proves $`gT\ge\pi/\sqrt p`$. The referenced optimal pulse attains it.

For more auxiliaries the factorization of $`\dot X`$ through a single row no longer holds. The [three-round construction](projective.md) then saves time at small caps. Its optimality at arbitrary finite caps is open here.

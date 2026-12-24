# A gate mediated by auxiliary levels

A cyclic gate can leave the computational space and return with a conditional phase. Measuring the population only at the end would miss that excursion. Here the question is how much **time** a prescribed ceiling on the excursion costs, even if the controller can mix computational inputs coherently through every available auxiliary level.

## Admissible dynamics

Let $`P`$ project onto four computational states ordered as 00, 01, 10, 11. Let $`Q=I-P`$ have dimension $`r\ge1`$. Use fixed orthonormal bases and identify compressed maps with their matrices between the indicated spaces. With $`\hbar=1`$,

```math
i\dot U=HU,\quad U(0)=I,\qquad
H=\begin{pmatrix}0&V^\dagger\\ V&B\end{pmatrix}.
```

Here $`V`$ has size $`r\times4`$ and $`B=B^\dagger`$. Controls are bounded measurable functions of time. Require $`\Vert V\Vert\le g`$ and $`\Vert B\Vert\le D`$ almost everywhere. An undecorated norm is Euclidean for vectors and the largest singular value for matrices. Write $`\Vert\cdot\Vert_F`$ for the Frobenius norm and $`\Vert\cdot\Vert_*`$ for the sum of singular values. The operator budgets apply to the whole blocks. Disjoint pairs can run in parallel at full strength because a direct sum takes the largest block norm.

The four control sets share these positive, finite bounds.

1. **Complex.** Arbitrary complex $`V`$ and Hermitian $`B`$. Modulation speed is unrestricted.
2. **Slew limited.** The same controls with $`V`$ absolutely continuous and $`\Vert\dot V\Vert\le L`$ almost everywhere for fixed $`L\gt0`$. No derivative constraint is placed on $`B`$. A bound on the derivative of the magnitude alone would miss phase modulation.
3. **Real.** Real $`V`$ and real symmetric $`B`$ in the fixed bases. Switching is unrestricted. The lower bound even allows Hermitian $`B`$ with real $`V`$.
4. **Bandlimited.** Complex $`V`$ extends to a waveform bounded by $`g`$ on the entire real line with angular Fourier support in $`[-\Omega,\Omega]`$. The gate uses its restriction to $`[0,T]`$. The Hermitian $`B`$ has only the norm bound. At $`\Omega=0`$, the coupling is constant while $`B`$ may still switch.

There are no direct gates on $`P`$, measurements, resets, additional systems or cost-free changes of basis during the control. The zero computational block fixes the energy convention. An external phase reference, when used, is inert. A time-dependent auxiliary basis can turn a complex coupling into a real one at the expense of a term in $`B`$. Such a transformation must respect the bounds in the specified physical frame.

## What the population bound means

Write $`X=PUP`$ and $`Y=QUP`$ on the initial computational space. Then

```math
i\dot X=V^\dagger Y,\qquad i\dot Y=VX+BY,
```

```math
X^\dagger X+Y^\dagger Y=I,\quad X(0)=I,\quad Y(0)=0.
```

At every time require $`\Vert Y(t)\Vert^2\le p`$ with $`0\lt p\lt1`$. This is the largest **sum** of auxiliary probabilities over all unit computational inputs, including superpositions. Individual basis-state tests can miss it. For example, if two columns of $`Y`$ are the same vector of norm $`\sqrt p`$ and the others vanish, their equal superposition has population $`2p`$. For $`p\le1/2`$ such a block is compatible with unitarity by taking $`X=(I-Y^\dagger Y)^{1/2}`$ and completing the isometry.

Use the following notation throughout.

```math
\varepsilon=\sqrt p,\quad c=\sqrt{1-p},\quad
\alpha=\arcsin\varepsilon,\quad q=c/\varepsilon.
```

In particular, $`\sigma_{\min}(X)\ge c`$ and $`\Vert\dot X\Vert\le g\varepsilon`$. The first inequality keeps the computational block invertible. The second gives a preliminary speed bound.

## Two endpoint conventions

Set $`W=\mathrm{diag}(1,1,1,-1)`$. Require $`Y(T)=0`$. The **referenced** gate has $`X(T)=W`$ exactly. The **projective** gate has $`X(T)=e^{i\gamma}W`$ for a single freely chosen real $`\gamma`$. This preserves every relative phase within the code. Independent phase shifts of the four states are not available. No action is prescribed on initial auxiliary inputs.

Define $`T_{\rm ref}`$ and $`T_{\rm proj}`$ as infima of elapsed times in a given control set. Write $`k=\min(r,4)`$. For fixed positive $`g,D,L`$ the first three control sets satisfy

```math
\lim_{p\to0} s(p)T_{\rm ref}=\pi,\qquad
\lim_{p\to0} s(p)T_{\rm proj}=\frac{3\pi}{k+2}.
```

| Control set | Rate $`s(p)`$ | Decisive constraint |
|---|---|---|
| [Complex](complex.md) | $`g\sqrt p`$ | The marked column must reach its antipode. |
| [Slew limited](slew.md) | $`\sqrt L\,p^{3/4}`$ | A small auxiliary amplitude limits the sustained drive in each direction. |
| [Real](real.md) | $`Dp`$ | A sign change forces a loop in a transpose product. |

For complex controls $`g\sqrt p\,T_{\rm ref}=\pi`$ for the whole interval $`0\lt p\lt1`$. The [projective proof](projective.md) accounts for the finite number of simultaneous phase changes. These three asymptotic comparisons keep the resources fixed as the cap shrinks.

## A cutoff on coupling frequencies

The [bandlimited result](hard-bandwidth.md) concerns $`T_{\rm ref}`$ only. At fixed positive $`g,D`$ the cutoff may vary. If $`\Omega/(Dp)\to\infty`$ then

```math
T_{\rm ref}\min\{g\sqrt p,(D+\Omega)p\}\to\pi.
```

For $`\Omega\to0`$, the fastest coefficient $`DpT_{\rm ref}\to\pi`$ holds exactly when $`\log^+(Dp/\Omega)=o(\log(1/p))`$. The positive part of the logarithm is infinite at zero bandwidth. For $`\Omega=o(Dp^{5/4})`$ one instead has $`DpT_{\rm ref}\to2\pi`$, attained to leading order by constant coupling. Joining pulses can broaden the spectrum, so the three-round projective schedules do not give a bandlimited result. None of these closed-system time laws is an estimate of device fidelity.

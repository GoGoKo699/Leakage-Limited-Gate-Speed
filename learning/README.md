# From a driven pair to a gate speed limit

A measurement at the end of a pulse can say the auxiliary is empty. It cannot tell whether the system spent most of the pulse there. Start by seeing how the difference appears in a single example, then follow the [thirty milestones](milestones.md) through the proofs.

## One starting source

Read Christiane P. Koch, [*Introduction to quantum control: From basic concepts to applications in quantum technologies*, arXiv:2512.04990v1, Appendix 5.1, pp. 47–48](https://arxiv.org/pdf/2512.04990v1#page=47). Work through the change of frame for a two-level system and the discussion of a time-dependent phase on page 48. The chapter explains how an electromagnetic field becomes a drive in rotating coordinates. This project begins with a prescribed effective Hamiltonian. It does not require a further rotating-wave approximation.

| In the chapter | Here |
|---|---|
| Two states coupled by a field | One computational state and an auxiliary |
| Drive coefficient multiplying the transverse Pauli matrix | The off-diagonal matrix element $`v`$, equal to half the Rabi angular frequency in the convention $`H=\Omega X/2`$ |
| Detuning | The difference between auxiliary and computational diagonal energies, called $`B`$ for a single pair |
| Choice of rotating frame | A mathematical change of variables whose derivative can shift the allowed auxiliary energy |

The chapter supplies the frame calculation. The population ceiling, exact gate objective, resource comparison and many-level proofs enter here.

## A pulse that returns with a minus sign

Start in 11 with the auxiliary empty. For real constant $`v=g`$ and $`B=0`$, the pair evolves as

```math
(x(t),y(t))=(\cos(gt),-i\sin(gt)).
```

At $`T=\pi/g`$ the computational amplitude is $`-1`$. The three idle states keep amplitude $`+1`$, so the sign is observable in a superposition. Yet at the midpoint the auxiliary is fully occupied. This pulse violates every cap below one. It illustrates M01–M06.

Now allow at most one percent in the auxiliary. A pulse reaching that ceiling leaves the computational amplitude with magnitude $`\sqrt{0.99}`$. Its instantaneous speed is at most $`0.1g`$. At the endpoints it must slow to zero. The [radial proof](../science/complex.md) accounts for the full journey and yields the exact time $`10\pi/g`$ when complex modulation is free. These are M07–M15.

## The same orbit under three control restrictions

At the ceiling write $`x=c e^{i\phi}`$ and $`y=-\varepsilon e^{i\psi}`$. Let $`v=a e^{i(\psi-\phi)}`$ and $`B=0`$. Insert these expressions into $`i\dot x=\bar v y`$ and $`i\dot y=v x`$. For the one-percent example,

```math
\dot\phi=\frac{a}{\sqrt{99}},\qquad
\dot\psi=a\sqrt{99}.
```

The small component must rotate much faster than the large one. Their phase difference advances at about $`9.85a`$. Keeping $`a=1`$ therefore requires a full complex derivative of magnitude about 9.85. A unit bound on the envelope derivative alone would miss this cost.

With full slew bounded by one, even the constant-magnitude part of that orbit requires $`a\le1/\sqrt{9.85}`$ approximately. The [slew construction](../science/slew.md) leaves extra room for smooth entry and exit. For the lower bound, follow a row of the propagator and average in one direction. A drive can be faster for a short interval, and the direction of its largest singular value can move. This is the key step in M16–M19.

Alternatively remove the phase from $`v`$ by rotating the auxiliary coordinates. As in [the frame calculation](../science/README.md), the new auxiliary energy is the old one plus the phase rate. Keeping this energy below one now requires $`a`$ of about 0.102 or less on this orbit. It takes a separate [winding argument](../science/real.md) to exclude faster paths that never follow this orbit. See M20–M23.

## A second auxiliary and a free phase

Suppose only relative phases matter. With two auxiliary levels, one can use the following schedule. The entries are phase increments in units of $`\pi/4`$. The two nonzero entries in each round use disjoint pairs.

| Round | 00 | 01 | 10 | 11 |
|---|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | −1 |
| 2 | 0 | 1 | 0 | −1 |
| 3 | 0 | 0 | 1 | −1 |
| Total | 1 | 1 | 1 | −3 |

The last input differs from the others by $`-\pi`$, exactly the desired relative sign. This gives three quarters of the referenced time to leading order. Choosing angles of magnitude $`\pi/2`$ for all four inputs looks even better if one counts only the largest turn. But their total is $`2\pi`$, and only two independent directions can move at full speed. That choice costs at least the full referenced leading time with two auxiliaries.

[The projective proof](../science/projective.md) explains why these two budgets constrain even a general mixing strategy. [The one-level result](../science/one-level.md) goes further for unrestricted complex drives. Finish with M24–M30 and the [numerical reproduction](../verification/README.md).

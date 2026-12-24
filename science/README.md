# What sets the speed of a cyclic gate?

When the state hardly visits an auxiliary level, it can still acquire a large phase there. Two restrictions decide how fast this happens. The first is how much of the state can occupy the auxiliary manifold. The second is how rapidly the controller can change the direction in which that small component moves.

Start with the [block model and theorem](model.md). The gate must work on all superpositions and return the auxiliary population to zero. The proof uses a different observable for each set of controls.

| Question | Quantity to follow | Result |
|---|---|---|
| How much time do entry and exit cost? | Radius and direction of one computational column | [Exact complex-control time](complex.md) |
| Can rotating the drive among levels evade a slew bound? | A fixed row and a time average of the drive | [Sharp slew-limited law](slew.md) |
| Can a fixed frequency cutoff support a fast weak drive? | Drive energy in a finite interval and population on the first excursion | [Hard bandwidth](hard-bandwidth.md) |
| Why can rapid real switches be slower? | Winding of a transpose product | [Real-control obstruction](real.md) |
| When does auxiliary dimension matter? | Largest phase change and sum of phase changes | [Optimal projective schedule](projective.md) |

## The cost of changing frames

Consider one computational state coupled to an auxiliary with $`v=a e^{i\delta}`$ and scalar auxiliary energy $`B`$. Write the physical auxiliary amplitude as $`y=e^{i\delta}\tilde y`$. Then

```math
i\dot x=a\tilde y,\qquad
i\dot{\tilde y}=a x+(B+\dot\delta)\tilde y.
```

The population is unchanged. A hardware bound on the auxiliary energy need not survive this rewriting. On the constant-population part of the [complex pulse](complex.md), a real envelope $`a`$ gives phase rate $`a/q`$ and needs $`\dot\delta=(q-1/q)a`$. As $`p`$ falls, $`q`$ grows like $`1/\sqrt p`$.

- With free phase modulation, the envelope can stay at $`g`$ while its direction rotates faster.
- A finite slew bound charges $`a|\dot\delta|`$ even when $`a`$ is constant. The sustainable envelope on this arc falls on the scale $`\sqrt L\,p^{1/4}`$.
- To replace that modulation by bounded detuning with a real coupling, the envelope on this arc falls on the scale $`D\sqrt p`$.

This explains the three powers by looking at a **particular path**. The proofs above make them unavoidable even for controllers that use a completely different path, including mixing among logical states.

## What changes with a hard bandwidth limit?

A carrier $`e^{i\omega t}`$ adds $`\omega`$ to the auxiliary energy in the rotating frame. This suggests a phase rate near $`(D+\Omega)p`$ for a coupling with angular frequency cutoff $`\Omega`$. A superposition of tones can vary faster than its cutoff over a short interval, so this observation alone cannot prove a speed limit. The [hard-cutoff proof](hard-bandwidth.md) bounds the average in one fixed direction over the gate, including the cost of restricting the signal to that interval.

One auxiliary suffices to attain the bound for fixed positive bandwidth. A carrier slightly below the cutoff leaves room for a smooth envelope, and a second quadrature controls entry and exit. At zero bandwidth the coupling is constant. Its first excursion from an empty auxiliary limits its amplitude to half the strength that could sustain a long orbit. This doubles the leading time relative to taking the small-population limit first and then sending the bandwidth to zero. The phase reference is fixed throughout this comparison.

## What a population ceiling protects

Take $`g=D=L=1`$ in consistent time units and $`p=0.01`$. The unrestricted, slew-limited and real pulses take about 31.42, 105.37 and 311.22 time units respectively. These are feasible durations. Only the first is asserted to be the exact optimum at this cap. In particular the real pulse takes slightly less than the leading approximation $`\pi/p`$ because of lower-order corrections.

The ceiling bounds the integrated occupancy of each input by $`pT`$. For the exhibited referenced gates this upper bound vanishes with $`p`$ under complex and slew-limited control. In the real construction the hold alone contributes $`\pi(1-2p)/D`$ for the marked input. A low peak and a low integrated exposure are different design goals. No open-system error law is assumed.

A laboratory implementation may tie multiple transition amplitudes together, charge a total power budget, allow direct terms on the computational space or restrict the spectrum of both Hamiltonian blocks. The conclusions require the stated controls. For example, one freely available direct Hamiltonian proportional to the projector onto 11 would implement the target with zero auxiliary population.

See [related work and physical scope](../references/README.md), [reproduction](../verification/README.md) and the [tutorial](../learning/README.md).

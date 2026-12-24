# Thirty milestones for understanding the speed limits

The first eleven milestones assemble the physical model from one driven transition. The remaining nineteen develop the speed bounds, the bandwidth crossover, the pulses and the role of the phase reference. Each question names what to explain, the earlier ideas it uses and where to check the inference. Start with [Koch, Appendix 5.1](https://arxiv.org/pdf/2512.04990v1#page=47) for the two-level background or open the [worked tutorial](README.md).

## Background and preliminaries

**M01 · What does one coupling do?** Follow the two amplitudes of a resonant pair from a pure input. The oscillation sets the time unit for every construction. Start in [Koch, Appendix 5.1](https://arxiv.org/pdf/2512.04990v1#page=47) and the [pair example](README.md).

**M02 · Why can a full return implement a gate?** From M01, distinguish the returned probability from the sign of the returned amplitude. Compare with an idle input in the [endpoint conventions](../science/model.md).

**M03 · What does a rotating frame cost?** Using M01–M02, move the phase of the off-diagonal entry into the diagonal and keep the derivative term. Connect [Koch, Appendix 5.1](https://arxiv.org/pdf/2512.04990v1#page=48) to the [fixed-frame calculation](../science/README.md).

**M04 · What can a controller change?** From M03, distinguish coupling magnitude, the derivative and spectrum of a complex coupling, and auxiliary energy. Identify which waveform sets permit a rapid phase turn in the [model](../science/model.md).

**M05 · How does one pair become a gate on four states?** From M02 and M04, embed the active pair alongside three idle states. Explain why [block dynamics](../science/model.md) permit a larger set of strategies than this embedding.

**M06 · Which input tests leakage?** From M05, maximize the total population over coherent inputs. Use the [two-column example](../science/model.md) to explain why the singular norm matters.

**M07 · Why is compression invertible?** Use M06 and conservation of norm to obtain the smallest singular value of the computational block. This keeps the [normalized directions](../science/complex.md) well defined.

**M08 · How far is a sign change?** From M02 and M07, view complex amplitudes as real coordinates. Explain the half-circle distance to the opposite sign, even with extra directions, in the [marked-input argument](../science/complex.md).

**M09 · How many directions can move together?** Use M05–M07 to compare the largest, root-sum-square and sum of singular values. Relate rank to the number of auxiliary levels in the [two speed budgets](../science/projective.md).

**M10 · What is lost on closing a loop?** Use M02 and M07 to track a complex determinant continuously. Squaring a path from 1 to minus 1 closes it but preserves odd winding, the key to [real control](../science/real.md).

**M11 · How should two protocols be compared?** Combine M03–M10 to specify input, peak cap, endpoint, allowed generators and fixed bounds before taking a limit. Test the distinctions against the [theorem table](../science/model.md).

## Narrative and innovation

**M12 · What speed follows from the cap alone?** Starting from M11, bound the computational velocity by coupling times auxiliary amplitude. Identify the missing entry and exit costs in the [complex proof](../science/complex.md).

**M13 · Where does the drive strength go?** With M08 and M12, separate radial and angular motion. Weight the radial term by the maximum angle reached and show why repeated visits cannot avoid paying for one ascent and descent in the [integral bound](../science/complex.md).

**M14 · Which pulse reaches the bound?** From M13, check the sinusoidal entry profile and add its two phase contributions to the hold. Compare the [exact solution](../science/complex.md) with the simpler radial pulse.

**M15 · What breaks when slew is finite?** Combine M03, M04 and M14 to calculate the full derivative of a constant-magnitude complex drive. Locate the divergent term in the [frame calculation](../science/README.md).

**M16 · Why follow a row?** From M06, M08 and M15, differentiate the auxiliary block times the adjoint code block. Use its small remainder and the vanishing endpoint term to bound the average drive in a fixed direction. Reconstruct the [normalized-row bound](../science/slew.md).

**M17 · What waveform pays both derivative costs?** Using M14–M16, balance the amplitude slope and phase rotation. Verify the area of the [trapezoidal drive](../science/slew.md) and the zero-coupling joins. Explain why its frequency grows.

**M18 · How does the spectrum bound motion on a finite interval?** Start from M16–M17. Multiplying by a gate window broadens the spectrum. Show how a smooth window and a convolution estimate control the [end correction](../science/hard-bandwidth.md#a-derivative-estimate-on-a-finite-gate).

**M19 · What makes exact return compatible with a hard cutoff?** With M03 and M18, insert the carrier and the two drive quadratures into the pair equations. Account for the envelope frequencies and identify where the [speed crosses over](../science/hard-bandwidth.md#exact-return-with-a-finite-spectrum) to the amplitude limit.

**M20 · Why can a small part of a period suffice?** With M11 and M19, compare the envelope on the gate with its maximum on the full line. Track how the [narrow-bandwidth pulse](../science/hard-bandwidth.md#how-little-bandwidth-can-suffice) meets the global strength budget.

**M21 · Why does constant coupling cost twice as much?** Use M08, M16 and M20 to project the [first excursion](../science/hard-bandwidth.md#why-still-narrower-spectra-incur-a-penalty) onto its midpoint direction. Show when a Taylor polynomial propagates the endpoint penalty. Check the [matching constant pulse](../science/hard-bandwidth.md#a-constant-coupling-attains-the-doubled-coefficient).

**M22 · Why does a real drive change the exponent?** From M04 and M12, differentiate the [transpose product](../science/real.md). Identify the cancellation that would fail for a complex coupling.

**M23 · How can a closed path require a full turn?** Use M07, M08, M10 and M22 to deform the determinant loop while keeping it invertible. Use [odd winding](../science/real.md) to find a fixed direction that must pass through the antipode and back.

**M24 · How is the real-drive time approached?** From M01, M21 and M23, check the hold eigenvector and both inverse segments of the [real pulse](../science/real.md). Explain the difference between switching a real coupling and keeping it constant.

**M25 · What changes when a common phase is free?** With M02, M09 and M24, distribute the relative sign among four angles. Compare largest and total displacement in the [projective problem](../science/projective.md).

**M26 · Can phase motion be measured during leakage?** From M07, M09 and M25, bound the speed of the polar unitary. Use local logarithms and diagonal blocks to explain why [eigenvalue crossings](../science/projective.md) preserve the bounds on the lifted phase motions.

**M27 · How does the real obstruction survive a free phase?** Combine M10, M23 and M26. The endpoint of the transpose product forgets the sign, yet the [determinant lift](../science/projective.md) forces an odd offset.

**M28 · Which levels should work together?** Using M16, M19, M25 and M27, equalize the two lower bounds and rotate the selected subset through three rounds. Match the [schedule](../science/projective.md) to the [computed gates](../verification/README.md) and explain why joining pulses need not preserve a cutoff.

**M29 · Why is one auxiliary exceptional?** From M13, M25 and M26, charge nuclear speed and radial velocity simultaneously. Explain why the [one-row argument](../science/one-level.md) gives equality at finite cap.

**M30 · Which prediction belongs to a physical device?** Combine M11, M14, M17, M19–M21, M24 and M28–M29. Identify the strength convention, spectral restrictions, accessible phases and simultaneous couplings. Separate [time and exposure](../science/README.md) and compare with the [experimental settings](../references/README.md).

"""Check the projective CZ protocol, including reuse of the auxiliary levels."""
from fractions import Fraction
from math import asin, ceil, pi, sqrt
import numpy as np
from scipy.integrate import solve_ivp
from verify_pulses import Piece, real_pulse, slew_pulse


def positive_pulse(kind, k):
    # Fixed test: p=.04, g=D=L=1. Each active input needs angle pi/(k+2).
    e, c, beta = .2, sqrt(.96), pi/(k+2)
    if kind == "real":
        pieces = real_pulse(e, c, 1., 1.)
        pieces[2] = Piece(beta*.92/.04, e*c/.92, e*c/.92, B=1.)
        return pieces
    q = c/e
    w = q-1/q
    if kind == "complex":
        h = asin(e)
        return [Piece(h, 1., 1., -pi/2), Piece(beta*q, 1., 1., k=w),
                Piece(h, 1., 1., w*beta*q+pi/2)]
    pieces = slew_pulse(e, c, 1.)
    rise = pieces[2]
    A = rise.end
    flat = Piece(beta*q/A-rise.duration, A, A, rise.angle(rise.duration), k=w)
    fall = Piece(rise.duration, A, 0., flat.angle(flat.duration), k=w)
    h = pieces[0].duration
    end = fall.angle(fall.duration)+pi/2
    return pieces[:3]+[flat, fall, Piece(h, 0., h, end), Piece(h, h, 0., end)]


def check(kind, k):
    # Propagate all computational columns. Only k auxiliaries are needed.
    U = np.eye(4+k, 4, dtype=complex)
    phases = [Fraction(0) for _ in range(4)]
    peak = 0.
    for turn in range(3):
        indices = [3]+[(turn+j) % 3 for j in range(k-1)]
        if len(set(indices)) != k:
            raise AssertionError("Double booking")
        for j, i in enumerate(indices):
            phases[i] += Fraction(1 if j else -1, k+2)
        for pulse in positive_pulse(kind, k):
            t = pulse.duration
            amp, rate, slope = pulse.bounds()
            if t <= 0 or amp > 1+1e-12 or abs(pulse.B) > 1:
                raise AssertionError("Inadmissible piece")
            if kind == "slew" and slope > 1+1e-12:
                raise AssertionError("Slew exceeded")

            def rhs(time, u):
                H = np.zeros((4+k, 4+k), complex)
                v = pulse.v(time)
                for j, i in enumerate(indices):
                    # The distinguished input receives the negative phase.
                    H[4+j, i] = v if j else -v.conjugate()
                    H[i, 4+j] = H[4+j, i].conjugate()
                    H[4+j, 4+j] = pulse.B if j else -pulse.B
                return (-1j*H @ u.reshape(4+k, 4)).ravel()

            n = max(12, ceil(t*(rate+amp+abs(pulse.B))/.3))
            sol = solve_ivp(rhs, (0, t), U.ravel(), method="DOP853",
                            max_step=t/n, rtol=2e-12, atol=2e-14)
            if not sol.success:
                raise RuntimeError(sol.message)
            cols = sol.y.T.reshape(-1, 4+k, 4)
            U = cols[-1]
            peak = max(peak, np.linalg.norm(cols[:, 4:, :], 2, axis=(1, 2)).max()**2)
        if np.linalg.norm(U[4:], 2) > 1e-9:
            raise AssertionError("Auxiliary space not clear for reuse")
    gamma = Fraction(k-1, k+2)
    if phases != [gamma]*3+[gamma-1]:
        raise AssertionError(phases)
    target = np.exp(1j*pi*float(gamma))*np.diag([1, 1, 1, -1])
    err = np.linalg.norm(U[:4]-target, 2)
    if max(err, abs(peak-.04)) > 1e-9:
        raise AssertionError((kind, k, peak, err))
    print(f"{kind:7s} {k}  {str(1-gamma):>4s}   {peak:.10f}  {err:.3e}")


if __name__ == "__main__":
    print("control k  C/pi   sampled peak  code error")
    for kind in ["complex", "real", "slew"]:
        for k in range(1, 5):
            check(kind, k)

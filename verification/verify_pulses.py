"""Run with python verify_pulses.py (requires NumPy and SciPy).

Solve i x' = conj(v) y, i y' = v x + B y in the laboratory frame.
Only the marked input couples to the auxiliary level, so the worst-case
population is |y|^2. The target (-1, 0) fixes the phase relative to spectators.
Control extrema are analytic. State extrema are sampled numerical checks.
"""

from dataclasses import dataclass
from math import asin, ceil, hypot, pi, sqrt
from cmath import exp

import numpy as np
from scipy.integrate import solve_ivp


@dataclass(frozen=True)
class Piece:
    """Affine amplitude a, phase derivative omega + k*a, constant detuning."""

    duration: float
    start: float
    end: float
    phase: float = 0.0
    omega: float = 0.0
    k: float = 0.0
    B: float = 0.0

    def angle(self, t):
        slope = (self.end - self.start) / self.duration
        return self.phase + self.omega*t + self.k*t*(self.start + slope*t/2)

    def v(self, t):
        a = self.start + (self.end - self.start)*t/self.duration
        return a * exp(1j*self.angle(t))

    def bounds(self):
        # All amplitudes and angular rates below are nonnegative. Thus the
        # maximum of |v'|^2 = a'^2 + a^2 (omega + k*a)^2 is at an endpoint.
        a = max(self.start, self.end)
        rate = self.omega + self.k*a
        return a, rate, hypot((self.end - self.start)/self.duration, a*rate)


def complex_pulse(e, c, g):
    # Three constant-frequency arcs, matched continuously at the population cap.
    q = c/e
    h = pi*e/(2*g)
    up = Piece(h, g, g, -pi/2, 2*g*q)
    hold = Piece(pi*c*q/g, g, g, up.angle(h), g*(q - 1/q))
    down = Piece(h, g, g, hold.angle(hold.duration), 2*g*q)
    return [up, hold, down]


def real_pulse(e, c, g, D):
    h = asin(e)/g
    turn = pi/(2*D)
    coupling = D*e*c/(1 - 2*e**2)
    dwell = pi*(1 - 2*e**2)/(D*e**2)
    return [
        Piece(h, g, g),
        Piece(turn, 0, 0, B=D),
        Piece(dwell, coupling, coupling, B=D),
        Piece(turn, 0, 0, B=-D),
        Piece(h, g, g, phase=pi),
    ]


def slew_pulse(e, c, L):
    # A triangular radial pulse of area asin(e) on either side.
    h = sqrt(asin(e)/L)
    q = c/e
    k = q - 1/q
    A = sqrt((1 - e)*L/k)
    ramp = A/(L*sqrt(1 - (1 - e)**2))
    # The area of both sloping sides of the middle pulse is A*ramp.
    plateau = pi*q/A - ramp
    rise = Piece(ramp, 0, A, k=k)
    flat = Piece(plateau, A, A, rise.angle(ramp), k=k)
    fall = Piece(ramp, A, 0, flat.angle(plateau), k=k)
    undo = fall.angle(ramp) + pi/2
    return [
        Piece(h, 0, L*h, -pi/2), Piece(h, L*h, 0, -pi/2),
        rise, flat, fall,
        Piece(h, 0, L*h, undo), Piece(h, L*h, 0, undo),
    ]


def check(kind, pieces, p, g, D, L, reference):
    state = np.array([1+0j, 0j])
    peak = drift = vmax = bmax = slew = 0.0
    previous = 0j
    for piece in pieces:
        t = piece.duration
        if t <= 0 or min(piece.start, piece.end, piece.omega, piece.k) < 0:
            raise ValueError(f"Invalid pulse segment {piece}")
        a, rate, speed = piece.bounds()
        vmax = max(vmax, a)
        bmax = max(bmax, abs(piece.B))
        slew = max(slew, speed)
        if kind == "real" and (rate != 0 or abs(piece.v(0).imag) > 1e-12):
            raise AssertionError("Complex coupling in the real pulse")
        if kind == "slew" and abs(piece.v(0) - previous) > 1e-12:
            raise AssertionError("Discontinuous slew-limited coupling")
        previous = piece.v(t)

        def rhs(time, z):
            v = piece.v(time)
            return [-1j*v.conjugate()*z[1], -1j*(v*z[0] + piece.B*z[1])]

        # Restart the physical ODE at each join. Include every segment endpoint
        # and bound the phase advance per sample and per solver step.
        n = max(24, ceil(t*(rate + a + abs(piece.B))/0.2))
        result = solve_ivp(rhs, (0, t), state, method="DOP853",
                           rtol=2e-12, atol=2e-14, max_step=t/n,
                           t_eval=np.linspace(0, t, n + 1))
        if not result.success:
            raise RuntimeError(result.message)
        state = result.y[:, -1]
        probabilities = abs(result.y)**2
        peak = max(peak, probabilities[1].max())
        drift = max(drift, abs(probabilities.sum(axis=0) - 1).max())

    T = sum(segment.duration for segment in pieces)
    error = np.linalg.norm(state - [-1, 0])
    if vmax > g + 1e-12 or bmax > D + 1e-12:
        raise AssertionError("Amplitude or detuning bound exceeded")
    if kind == "slew" and (slew > L + 1e-12 or abs(previous) > 1e-12):
        raise AssertionError("Slew bound or final coupling failed")
    if kind == "complex" and abs(T/reference - 1) > 1e-12:
        raise AssertionError("Incorrect complex pulse duration")
    if not max(error, drift, abs(peak - p)) < 1e-9:
        raise AssertionError((kind, p, error, drift, peak))
    slope = f"{slew:.6f}" if kind == "slew" else "      --"
    print(f"{kind:7s} {T:12.7f} {T/reference:10.7f} {vmax:9.6f} {bmax:8.5f}"
          f" {slope} {peak-p:+11.3e} {error:11.3e} {drift:11.3e}")


def main():
    for p, g, D, L in [(0.04, 1, 1, 1), (0.01, 1, 1, 1),
                       (0.025, 0.75, 1.3, 0.6)]:
        e, c = sqrt(p), sqrt(1 - p)
        print(f"\np={p:g}  g={g:g}  D={D:g}  L={L:g}")
        print("pulse              T   T/T_lead    max|v|   max|B|  max|v'|"
              "      peak-p  end_error  norm²_drift")
        check("complex", complex_pulse(e, c, g), p, g, D, L, pi/(g*e))
        check("real", real_pulse(e, c, g, D), p, g, D, L, pi/(D*p))
        check("slew", slew_pulse(e, c, L), p, g, D, L, pi/(sqrt(L)*p**0.75))
    print("\nAll nine pulse checks passed.")


if __name__ == "__main__":
    main()

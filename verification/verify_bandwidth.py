"""Check exact-return pulses against the original pair Hamiltonian.

The ODE uses trigonometric expressions. A separate convolution of the Fourier
coefficients reconstructs the complex drive, including both sidebands.
"""
from cmath import exp
from math import asin, ceil, cos, floor, log, pi, sin, sqrt, tan

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm


def check_spectrum(carrier, C, alpha, duration, m, d, base, drive, cutoff):
    # base gives the coefficients at scaled frequencies -d, 0 and d.
    coefficients = np.array([1.0 + 0j])
    for _ in range(2 * m):
        coefficients = np.convolve(coefficients, base)
    coefficients = -coefficients
    coefficients[2 * m] += 1
    offset = np.arange(-2 * m, 2 * m + 1) * d / duration
    coefficients *= alpha * (C + offset)
    frequencies = carrier + offset
    highest = max(abs(frequencies))
    if highest > cutoff + 1e-12:
        raise AssertionError("Coupling exceeds the cutoff")
    # Check one whole envelope period as well as the gate interval.
    error = 0.0
    for interval in [duration, 2 * pi * duration / d]:
        for t in np.linspace(0, interval, 251):
            value = coefficients @ np.exp(1j * frequencies * t)
            error = max(error, abs(value - drive(t)))
    if not error < 1e-10:
        raise AssertionError(("Fourier reconstruction", error))
    return highest


def finite_pulse(name, p, g, D, cutoff, narrow=False):
    alpha = asin(sqrt(p))
    if narrow:
        C = D
        m = floor(sqrt(log(1/p) / (1 + max(0, log(D*p/cutoff)))))
        d = min(1, cutoff / (4 * m * D * p))
        scale = 1 / sin(d/2)
        base = np.array([-exp(1j*d/2), 0j, exp(-1j*d/2)]) * scale / (2j)

        def wave(u):
            return scale * sin(d*(u-.5)), d * scale * cos(d*(u-.5))

        fmax = max(1, scale**(2*m) - 1)
        slope = 2*m*d*scale**(2*m)
    else:
        A = min(g/alpha, D+cutoff)
        R = (A-D)/(A*p)
        m = floor(R**(1/3))
        C = D + (1-R**(-1/3))*(A-D)
        d = pi
        base = np.array([.5, 0, .5])

        def wave(u):
            return cos(pi*u), -pi * sin(pi*u)

        fmax = 1
        slope = 2*pi*m

    carrier = C-D

    def theta(u):
        return alpha*(1-wave(u)[0]**(2*m))

    area = quad(lambda u: theta(u)*tan(theta(u)), 0, 1, epsabs=1e-14)[0]
    duration = pi/(C*area)

    def drive(t):
        z, dz = wave(t/duration)
        derivative = -alpha * 2*m*z**(2*m-1)*dz / duration
        return exp(1j*carrier*t)*(C*theta(t/duration)-1j*derivative)

    # The envelope estimate includes the extension outside the gate.
    vbound = alpha * (C*fmax + slope/duration)
    # 2 theta cot(2 theta) decreases on the tested angle range.
    bmin = C*2*alpha/tan(2*alpha) - carrier
    if vbound > g or bmin < -D or abs(C-carrier-D) > 1e-12:
        raise AssertionError(("Control bounds", vbound, bmin))
    highest = check_spectrum(carrier, C, alpha, duration, m, d, base, drive, cutoff)

    def rhs(t, state):
        v = drive(t)
        angle = 2*theta(t/duration)
        B = C*angle/tan(angle) - carrier if angle else D
        H = np.array([[0, v.conjugate()], [v, B]])
        return -1j * H @ state

    # On the gate the trigonometric base has modulus at most one.
    gate_slope = 2*m*d*scale if narrow else slope
    gate_bound = alpha * (C + gate_slope/duration)
    n = 2 * ceil(duration*(D+highest+gate_bound)/.4)
    result = solve_ivp(rhs, (0, duration), [1+0j, 0j], method="DOP853",
                       rtol=2e-12, atol=2e-14, max_step=duration/n,
                       t_eval=np.linspace(0, duration, n+1))
    if not result.success:
        raise RuntimeError(result.message)
    peak = max(abs(result.y[1])**2)
    endpoint = np.linalg.norm(result.y[:, -1] - [-1, 0])
    drift = max(abs(np.sum(abs(result.y)**2, axis=0) - 1))
    report(name, duration, highest, p, peak, endpoint, drift)


def constant_pulse(p, g, D):
    c = sqrt(1-p)
    v = D*sqrt(p)/(2*c)
    B = D*(1-2*p)/(2*c**2)
    ramp = pi*c/D
    hold = 2*pi*c**3/(D*p)
    if v > g or abs(B) > D:
        raise AssertionError("Constant pulse exceeds the budgets")
    initial = np.array([1, 0], dtype=complex)
    step = expm(-1j*ramp*np.array([[0, v], [v, D]]))
    dwell = expm(-1j*hold*np.array([[0, v], [v, B]]))
    entered = step @ initial
    if np.linalg.norm(dwell @ entered - exp(1j*pi*c)*entered) > 1e-10:
        raise AssertionError("Incorrect eigenstate or hold phase")
    final = step @ dwell @ entered
    report("constant", 2*ramp+hold, 0., p, abs(entered[1])**2,
           np.linalg.norm(final + initial), abs(np.linalg.norm(final)**2-1))


def report(name, duration, highest, cap, peak, error, drift):
    if not max(abs(peak-cap), error, drift) < 1e-9:
        raise AssertionError((name, peak, error, drift))
    print(f"{name:12s} {duration:12.7f} {highest:12.8f} {peak:10.7f} {error:11.3e}")


if __name__ == "__main__":
    print("case                    T     max freq       peak   end error")
    finite_pulse("fixed", 1/64, 1, 1, 1)
    finite_pulse("wide", 1/64, 1, 1, 12)
    finite_pulse("narrow", 1/64, 64, 1, 1/128, narrow=True)
    constant_pulse(1/64, 1, 1)
    print("All four bandwidth checks passed.")

"""Reproducible finite checks of one-qubit sensing and photon counting."""

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm, expm_frechet
from scipy.optimize import brentq, root
from scipy.stats import binom


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
LOWER = np.array([[0., 1.], [0., 0.]])
GROUND = np.diag([1., 0.])


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def close(actual, expected, tol=2e-11):
    assert_allclose(actual, expected, atol=tol, rtol=tol)


def adj(a):
    return a.conj().T


def mean(rho, observable):
    return np.trace(rho @ observable).real


def matrix(action):
    """Row-major superoperator on the four matrix units."""
    units = np.eye(4).reshape(4, 2, 2)
    return np.column_stack([action(u).ravel() for u in units])


def apply(channel, rho):
    return (channel @ rho.ravel()).reshape(2, 2)


def dissipator(jump):
    gram = adj(jump) @ jump
    return matrix(lambda r: jump @ r @ adj(jump) - (gram @ r + r @ gram) / 2)


SIGNAL = dissipator(Z) / 2
RELAX = dissipator(LOWER)
CLICK = matrix(lambda r: LOWER @ r @ adj(LOWER))


def variance_flow(generator, rho, test):
    """Derivative of the second moment under backward observable transport."""
    dt_test = -apply(adj(generator), test)
    return (mean(apply(generator, rho), test @ test)
            + mean(rho, dt_test @ test + test @ dt_test))


def check_observables():
    rng = np.random.default_rng(301)
    for i in range(120):
        def sample():
            return rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))

        raw = sample()[:, :1 + i % 2]
        rho = raw @ adj(raw)
        rho /= np.trace(rho)
        basis, _ = np.linalg.qr(sample())
        p0 = basis[:, :1] @ adj(basis[:, :1])
        test = -0.7 * I + 1.4 * p0
        jumps = [sample() / 2 for _ in range(3)]
        jumps = [j - np.trace(j) * I / 2 for j in jumps]
        r = adj(basis) @ rho @ basis
        p, q = r[0, 0].real, r[1, 1].real
        cost = 0.
        for j in jumps:
            a = adj(basis) @ j @ basis
            cost += p * abs(a[1, 0]) ** 2 + q * abs(a[0, 1]) ** 2
        generator = sum(map(dissipator, jumps))
        close(variance_flow(generator, rho, test), 1.4 ** 2 * cost)
        check(1.4 ** 2 * p * q <= mean(rho, test @ test) + 1e-12,
              "second moment failed to bound the variance")

        # Separate population drift and coherence in the observable basis.
        sig = dissipator(jumps[-1])
        s = adj(basis) @ jumps[-1] @ basis
        dual = adj(basis) @ apply(adj(sig), p0) @ basis
        diagonal = q * abs(s[0, 1]) ** 2 - p * abs(s[1, 0]) ** 2
        cross = 2 * (dual[1, 0] * r[0, 1]).real
        close(mean(apply(sig, rho), test), 1.4 * (diagonal + cross))
        check(abs(cross) <= 2 * abs(dual[1, 0]) * np.sqrt(p * q) + 1e-12,
              "coherence estimate failed")

    # Equal populations can give nonzero signal drift solely by coherence.
    sig = dissipator((X + Z) / np.sqrt(2))
    close(mean(apply(sig, I / 2), GROUND), 0.)
    close(mean(apply(sig, (I + X) / 2), GROUND), 0.5)
    print("Observable transport: 120 cases, coherence-only drift = 0.5")


def reset_information(background, signal, k, h):
    """FI for sqrt(k) per exposure time, ground input and energy readout."""
    channel, tangent = expm_frechet(h * (background + k * signal),
                                    2 * np.sqrt(k) * h * signal)
    loss, slope = channel[3, 0].real, tangent[3, 0].real
    check(0 < loss < 1, "invalid reset leakage")
    return slope ** 2 / (h * loss * (1 - loss))


def check_resets():
    n = np.array([[1., 1.], [0., -1.]])
    bg = dissipator(n)
    sig = dissipator(X)
    # The ground eigenline has zero linear loss, but is not stationary.
    close(bg[3, 0], 0.)
    check(expm(0.01 * bg)[3, 0] > 0., "finite-step drift absent")
    k = 1e-4
    visible = reset_information(bg, sig, k, k ** 2)
    close(visible, 4., 1e-4)
    # X and Z have no common eigenline. Y supplies an additional Pauli jump.
    hidden = reset_information(sig + dissipator(Z), dissipator(Y), k, 1e-7)
    close(hidden / k, 4 / (1 + k), 1e-6)
    print(f"Reset FI/time for sqrt(k) at k={k:g}: {visible:.6f}, {hidden:.8f}")


def record_information(lam, k):
    """Two exposures with a weak readout, branch control and a final qubit."""
    gen = lam * RELAX + k * SIGNAL
    first, d_first = expm_frechet(0.4 * gen, 0.4 * SIGNAL)
    last, d_last = expm_frechet(0.6 * gen, 0.6 * SIGNAL)
    initial = (I + X) / 2
    total = classical = mass = 0.
    for sign in (-1, 1):
        x_basis = (X + Z) / np.sqrt(2)
        weights = np.sqrt([0.5 + 0.25 * sign, 0.5 - 0.25 * sign])
        measurement = x_basis @ np.diag(weights) @ adj(x_basis)
        control = expm(-1j * sign * 0.31 * Y)
        op = control @ measurement
        mid = op @ apply(first, initial) @ adj(op)
        d_mid = op @ apply(d_first, initial) @ adj(op)
        out = apply(last, mid)
        tangent = apply(d_last, mid) + apply(last, d_mid)
        # Each subnormalized block includes the classical probability score.
        vals, vecs = np.linalg.eigh(out)
        check(min(vals) > 0., "rank loss in test branches")
        d = adj(vecs) @ tangent @ vecs
        total += np.sum(2 * abs(d) ** 2 / (vals[:, None] + vals[None, :]))
        mass += np.trace(out).real
        classical += np.trace(tangent).real ** 2 / np.trace(out).real
    close(mass, 1.)
    contrast = 0.5 * np.exp(-0.4 * (lam / 2 + k))
    close(classical, (0.4 * contrast) ** 2 / (1 - contrast ** 2))
    check(1e-5 < classical < total < 4 / lam, "adaptive record violates bounds")
    return total


def check_damping():
    rng = np.random.default_rng(302)
    for i in range(160):
        lam, k = rng.uniform(0.25, 3.), rng.uniform(0., 0.2)
        r = rng.normal(size=3)
        r *= (1. if i % 2 else rng.uniform()) / np.linalg.norm(r)
        rho = (I + r[0] * X + r[1] * Y + r[2] * Z) / 2
        u, v, b = rng.normal(size=3)
        test = 0.8 * I + u * X + v * Y + b * Z
        cost = variance_flow(lam * RELAX + k * SIGNAL, rho, test)
        drift = mean(apply(SIGNAL, rho), test)
        wa = u * r[0] + v * r[1]
        bloch = (-(lam + 2 * k) * (u * u + v * v)
                 - 2 * lam * (1 - r[2]) * b ** 2 + 2 * lam * b * wa - 2 * wa)
        close(2 * drift - cost, bloch)
        # Maximize over every real multiple of this test direction.
        check(cost > 0 and drift ** 2 / cost <= 4 / lam + 1e-11,
              "damping bound failed")

    for p in (0.5, 0.25, 0.1, 0.01, 0.001):
        psi = np.sqrt([1 - p, p])
        rho = np.outer(psi, psi)
        test = (I - rho) * (2 * (1 - p) / p)
        gain = 2 * mean(apply(SIGNAL, rho), test) - variance_flow(RELAX, rho, test)
        close(gain, 4 * (1 - p) ** 2, 1e-9)
    info = record_information(1., 0.01)
    print(f"Damping: near-ground gain = {gain:.6f}, record + qubit FI = {info:.6f}")


def no_count(g, omega, k, loss):
    drive = matrix(lambda r: -0.5j * omega * (X @ r - r @ X))
    return drive + g * RELAX + k * SIGNAL - (1 - loss) * g * CLICK


def laplace(g, omega, k, loss, u):
    resolvent = u * np.eye(4) - no_count(g, omega, k, loss)
    return (1 - loss) * g * np.linalg.solve(resolvent, GROUND.ravel())[3].real


def coefficients(g, omega, k, loss):
    u = np.array([0.25, 0.75, 1.5])
    y = np.array([1 / laplace(g, omega, k, loss, s) - 1 for s in u])
    c_inv, a_over_c, b_over_c = np.linalg.solve(np.column_stack((u**3, u**2, u)), y)
    return np.array([a_over_c, b_over_c, 1.]) / c_inv


def check_calibration():
    worst = 0.
    k, loss = 0.02, 0.018
    for g in (0.75, 1., 1.3):
        a, b, c = coefficients(g, 1., k, loss)
        _, b2, _ = coefficients(g, 2., k, loss)
        omega_sq = (b2 - b) / 3
        estimated = (a + np.sqrt(a*a - 4 * (b - omega_sq))) / 2
        close([estimated, omega_sq, a - 1.5 * estimated, 1 - 2*c/(estimated*omega_sq)],
              [g, 1., k, loss])
        for omega in (1., 2.):
            gp = g + 2*k/3
            op = np.sqrt(omega**2 + g*k/3 - 2*k*k/9)
            eta_p = (1-loss) * g * omega**2 / (gp * op**2)
            check(0 < eta_p < 1, "unphysical alias")
            first = no_count(g, omega, k, loss)
            alias = no_count(gp, op, 0., 1-eta_p)
            for t in np.linspace(0, 14, 41):
                d = ((1-loss)*g * expm(t*first)[3, 0]
                     - eta_p*gp * expm(t*alias)[3, 0])
                worst = max(worst, abs(d))
    check(worst < 1e-11, "one-power alias mismatch")
    print("Calibration: 3 two-power inversions, 246 density comparisons passed")


def dark_trial(g, omega, k, loss, duration, tau):
    # Trace lost in the second segment = registered photon during darkness.
    driven = expm(duration * no_count(g, omega, k, loss))
    dark = expm(tau * no_count(g, 0., k, loss))
    return np.trace(apply((np.eye(4) - dark) @ driven, GROUND)).real


def check_pulses():
    g = tau = 1.
    powers = np.array([1., 2.])
    times = 2 * np.pi / np.sqrt(powers**2 - g*g/4)

    def scores(params):
        k, loss = params
        return np.array([dark_trial(g, w, k, loss, t, tau)
                         for w, t in zip(powers, times)])

    # At the physical boundary, use a one-sided second-order stencil.
    zero = scores((0., 0.))
    close(zero, np.zeros(2))
    h = 1e-5
    response = np.column_stack([(-3*zero + 4*scores(h*v) - scores(2*h*v))/(2*h)
                                for v in np.eye(2)])
    for w, t, row in zip(powers, times, response):
        fac = ((1 - np.exp(-g*tau)) * w**2 * np.exp(-g*t/2)
               * t / (4 * (w*w - g*g/4)**2))
        close(row, fac * np.array([w*w + g*g/2, 1.5*g*w*w]), 1e-9)
    close(response[:, 0] / response[:, 1], [1., 0.75], 1e-8)
    det = np.linalg.det(response)
    close(det, 0.00351029597905, 1e-9)
    actual = np.array([0.004, 0.006])
    probs = scores(actual)
    estimate = root(lambda x: scores(x) - probs, np.linalg.solve(response, probs))
    check(estimate.success, "pulse inversion did not converge")
    close(estimate.x, actual, 1e-9)
    print(f"Pulse Jacobian determinant = {det:.10f}, ratios = 1 and 0.75")
    print(f"Local pulse probabilities = {probs[0]:.9f}, {probs[1]:.9f}")
    print(f"Inverted k = {estimate.x[0]:.6f}, loss = {estimate.x[1]:.6f}")

    # A specified pair of hypotheses with identical score at the first power.
    null_loss = brentq(lambda e: scores((0., e))[0] - probs[0], 0., 0.05)
    null = scores((0., null_loss))
    close(null[0], probs[0])
    check(null[1] > probs[1], "second drive did not separate the pair")
    trials = 100_000
    cutoff = int(trials * (null[1] + probs[1]) / 2)
    false_alarm = binom.cdf(cutoff, trials, null[1])
    miss = binom.sf(cutoff, trials, probs[1])
    check(max(false_alarm, miss) < 1 / 3, "finite pair test missed the target")
    print(f"Matched null loss = {null_loss:.9f}, cutoff = {cutoff}")
    print(f"False alarm = {false_alarm:.6f}, miss = {miss:.6f}")


if __name__ == "__main__":
    check_observables()
    check_resets()
    check_damping()
    check_calibration()
    check_pulses()

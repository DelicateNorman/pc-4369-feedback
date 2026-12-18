"""Exact nonnegative decomposition and normalization; independent small LP dual check."""

from fractions import Fraction as Q
from math import comb
from itertools import product


def coefficients(n):
    assert n >= 2
    a = [comb(n, j) * Q(2, n) ** j for j in range(n + 1)] + [Q(0)] * 4
    # x^j (1-x)^t, j counts zero-probability copies, t the exceptions.
    b = {(0, 2): Q(1)}
    if n >= 3:
        beta = max(Q(0), a[3] - (a[2] - 1))
        b[2, 2] = beta
        b[2, 1] = a[3] - 2 * beta
        b[2, 0] = a[2] - 1 - a[3] + beta
        for j in range(4, n + 1, 2):
            b[j, 1] = a[j + 1]
            b[j, 0] = a[j] - a[j + 1] - (beta if j == 4 else 0)
    return {key: v for key, v in b.items() if v}


def mixture(n, k):
    q = Q(1, 2**k)
    A = 1 - 2 * q
    p = q / (1 - 2 * A / n)
    dist = {
        (j, t): v * (p / q) ** n * A**j * (2 * q) ** t
        for (j, t), v in coefficients(n).items()
    }
    assert min(dist.values()) > 0 and sum(dist.values()) == 1
    assert all(j + t <= n and t <= 2 for j, t in dist)
    return p, q, dist


def convolution(ps):
    v = [Q(1)]
    for p in ps:
        v = [a * (1 - p) + b * p for a, b in zip(v + [0], [0] + v)]
    return v


def exact(n, k):
    p, q, dist = mixture(n, k)
    lhs = [Q(0)] * (n + 1)
    for (j, t), v in dist.items():
        probs = [0] * j + [Q(1, 2)] * t + [q] * (n - j - t)
        for s, z in enumerate(convolution(probs)):
            lhs[s] += z * v
    assert lhs == [comb(n, s) * p**s * (1 - p) ** (n - s) for s in range(n + 1)]
    # Top two coordinates as probabilities of N successes and N-1 successes.
    assert q * lhs[-2] == (n - 2) * (1 - q) * lhs[-1] + 2 * q * lhs[-1]
    bigger = (1 + p) / 2
    if bigger > p:
        assert q * n * (1 - bigger) < ((n - 2) * (1 - q) + 2 * q) * bigger


def shell_lp(p, k):
    # Minimize maximum input TV at success mass w=sum z.
    # E = sum d z_d/(2k) is average success error.
    from scipy.optimize import linprog
    import numpy as np

    D = np.arange(k + 1) / (2 * k)
    mat = np.array([np.r_[row, -1.0] for row in (D, D - 1, np.ones(k + 1))])
    c = np.r_[np.zeros(k + 1), 1.0]
    box = [(0.0, comb(k, j) / 2**k) for j in range(k + 1)] + [(0.0, 1.0)]
    r = linprog(
        c,
        A_ub=mat,
        b_ub=[0.0, -float(p), float(p)],
        bounds=box,
        method="highs",
        options={"primal_feasibility_tolerance": 1e-9},
    )
    target = Q(0)
    rest = p
    for j in range(k + 1):
        z = min(rest, Q(comb(k, j), 2**k))
        target += j * z / (2 * k)
        rest -= z
    assert not rest and r.success and abs(r.fun - float(target)) < 1e-9


if __name__ == "__main__":
    for n, k in product(range(2, 19), [2, 3, 4, 8]):
        exact(n, k)
        shell_lp(mixture(n, k)[0], k)
    for n in [19, 20, 31, 64, 101, 200]:
        for k in [2, 3, 8]:
            p, q, dist = mixture(n, k)
            vec = [Q(0)] * (n + 1)
            for (j, t), v in coefficients(n).items():
                for h in range(t + 1):
                    vec[j + h] += v * (-1) ** h * comb(t, h)
            assert vec == [comb(n, j) * (-Q(2, n)) ** j for j in range(n + 1)]
    print(
        "68 exact flag convolutions, 68 numeric shell LPs and 18 larger decompositions passed"
    )
    for n in (2, 3, 4, 5, 10, 100):
        p, q, d = mixture(n, 2)
        assert p == Q(n, 4 * (n - 1))
        print("N, p, distance", n, p, (p - q) / 4)

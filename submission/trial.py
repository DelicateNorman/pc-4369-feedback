"""Exact 3-copy tests, k=2. Zero entry = failure; +/-1 = success and returned sign."""

from itertools import product, permutations
from collections import Counter
from fractions import Fraction as Q
from math import prod
from functools import lru_cache
from mixture import mixture

n = 3
all_ids = (0, 1, 2)
states = (-1, 0, 1)


def request(z, policy):
    # Each entry is (query index, required relative sign).
    labels = [None] * n
    if policy == "switch":
        # Copy 2 is flagged first. It selects the order of the other two.
        i, j = (0, 1) if z[2] else (1, 0)
        if z[i]:
            labels[i] = (0, 1)
        if z[j]:
            labels[j] = (1, z[i] or 1)
        if z[2]:
            labels[2] = (int(z[j] == 1), -1)
    else:
        # First collect all flags, with each word (+,+).
        # With two successes orient cyclically. With three, use 0 then the
        # others in sign-dependent order. No single recursive pivot.
        S = [i for i in all_ids if z[i]]
        if len(S) == 3:
            S = [0, 1, 2] if z[0] > 0 else [0, 2, 1]
        if len(S) == 2 and (S[1] - S[0]) % 3 != 1:
            S.reverse()
        for t, i in enumerate(S):
            labels[i] = (int(t > 0 and z[S[t - 1]] == 1), 1)
    return labels


@lru_cache(None)
def rows(ids, base, policy):
    return tuple(
        (
            vals,
            tuple(
                request(
                    tuple(vals[ids.index(i)] if i in ids else base[i] for i in all_ids),
                    policy,
                )[i]
                for i in ids
            ),
        )
        for vals in product(states, repeat=len(ids))
    )


def with_baseline(ids, z, status, T):
    # Only one time-ordered copy can occur for n=3 at this endpoint.
    j = status.index(1)
    if not z[j]:
        return rows(ids, z, "cycle")
    spec = []
    for vals in product(states, repeat=len(ids)):
        full = list(z)
        for i, x in zip(ids, vals):
            full[i] = x
        label = request(full, "cycle")[j][0]
        full[j] = T[j][2 * label]
        lab = request(full, "cycle")
        assert lab[j][0] == label
        spec.append((vals, tuple(lab[i] for i in ids)))
    return tuple(spec)


@lru_cache(None)
def peel(data):
    if not data[0][0]:
        return ()
    for j in range(len(data[0][0])):
        branches = []
        for kind in (True, False):
            small = {}
            for vals, labels in data:
                if bool(vals[j]) != kind:
                    continue
                key = vals[:j] + vals[j + 1 :]
                lab = labels[:j] + labels[j + 1 :]
                if key in small and small[key] != lab:
                    break
                small[key] = lab
            else:
                sub = peel(tuple(sorted(small.items())))
                if sub is None:
                    break
                branches.append(sub)
                continue
            break
        if len(branches) == 2:
            return (j, *branches, dict(data))
    return None


def play(ids, tree, T):
    if not ids:
        return ()
    pos, yes, no, spec = tree
    h = ids[pos]
    left = ids[:pos] + ids[pos + 1 :]
    trial = play(left, yes, T)
    j, y = spec[trial[:pos] + (1,) + trial[pos:]][pos]
    if T[h][2 * j + 1] == T[h][2 * j] * y:
        return trial[:pos] + (T[h][2 * j],) + trial[pos:]
    other = play(left, no, T)
    return other[:pos] + (0,) + other[pos:]


def target(policy, p):
    out = Counter()
    for z in product(states, repeat=n):
        w = prod(p / 2 if val else 1 - p for val in z)
        R = request(z, policy)
        for choices in product(range(-1, 4), repeat=n):
            value = w
            for h, a in enumerate(choices):
                if a < 0:
                    continue
                if not z[h] or a // 2 != R[h][0]:
                    value = 0
                    break
                value *= z[h] * R[h][1] ** (a % 2)
            if value:
                out[z, choices] = value
    return out


def run(policy):
    import numpy as np
    from math import lcm

    blank = (0,) * 3
    base = peel(rows(all_ids, blank, policy))
    if policy == "switch":
        assert base is not None and base[0] == 2
        p = Q(1, 2)
        branches = {(2, 2, 2): Q(1)}
    else:
        assert base is None
        p, q, mix = mixture(n, 2)
        branches = {}
        for (j, t), weight in mix.items():
            patterns = set(permutations([0] * j + [1] * (n - j - t) + [2] * t))
            for pattern in patterns:
                branches[pattern] = weight / len(patterns)
    den = lcm(*(v.denominator for v in branches.values()))
    assert den * 16**3 < 10**12
    leaves = list(product(states, repeat=n))
    atoms = list(product((-1, 1), repeat=4))
    counts = np.zeros((len(leaves), 16, 16, 16), dtype=np.int64)
    for ti in product(range(16), repeat=n):
        T = tuple(atoms[i] for i in ti)
        for pattern, w in branches.items():
            ids = tuple(i for i in all_ids if pattern[i] == 2)
            z = tuple(
                t[0] if status == 1 and t[0] == t[1] and t[2] == t[3] else 0
                for status, t in zip(pattern, T)
            )
            tree = peel(
                with_baseline(ids, z, pattern, T)
                if 1 in pattern
                else rows(ids, z, policy)
            )
            assert tree is not None
            vals = play(ids, tree, T)
            for i, a in zip(ids, vals):
                z = z[:i] + (a,) + z[i + 1 :]
            if 1 in pattern:
                j = pattern.index(1)
                # Its flag is the baseline time-ordered test. Answer the actual query.
                if z[j]:
                    a = T[j][2 * request(z, policy)[j][0]]
                    z = z[:j] + (a,) + z[j + 1 :]
            counts[(leaves.index(z),) + ti] += int(w * den)
    # Last coordinate is the empty moment.
    B = np.array([list(t) + [1] for t in atoms], dtype=np.int64)
    vals = np.einsum("labc,ai,bj,ck->lijk", counts, B, B, B, optimize=True)
    ref = target(policy, p)
    assert vals[:, 4, 4, 4].sum() == den * 16**3
    for (idx, *js), value in np.ndenumerate(vals):
        signs = tuple(j if j != 4 else -1 for j in js)
        assert Q(int(value), den * 16**3) == ref[leaves[idx], signs]
    print(
        policy,
        p,
        len(branches),
        "patterns, 4096 tables and",
        vals.size,
        "moments passed",
    )


run("switch")
run("cycle")

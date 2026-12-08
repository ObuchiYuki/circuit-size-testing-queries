#!/usr/bin/env python3
"""Sanity checks for the note "Query complexity of testing small circuits over F_2".

Standard library only. Exact arithmetic (integers and fractions) unless a line
says otherwise. Exit code 0 means every check passed.

What this script does:
  CONST  checks a numerical inequality or parameter condition used in a proof,
         exactly, on the stated range or on a finite grid (said in the line);
  SMALL  checks a lemma or construction on small instances by brute force.
It checks small cases and constants. It does not prove the theorems.

    python3 verify.py          # default, well under a minute
    python3 verify.py --deep   # adds larger brute-force instances
"""
import itertools
import math
import random
import sys
import time
from fractions import Fraction as Fr

DEEP = "--deep" in sys.argv
FAILED = []
E_UP = Fr(2719, 1000)    # e < 2.719
E_LO = Fr(2718, 1000)    # e > 2.718


def report(tag, name, ok, detail, t0):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag:5s} {name}: {detail} ({time.time() - t0:.1f}s)")
    if not ok:
        FAILED.append(name)


def popcount(x):
    return bin(x).count("1")


def ceil_log2_frac(x):
    """Smallest integer m with 2^m >= x, for a positive Fraction x."""
    x = Fr(x)
    m = 0
    if x <= 1:
        while Fr(2) ** (m - 1) >= x:
            m -= 1
        return m
    while Fr(2) ** m < x:
        m += 1
    return m


# ---------------------------------------------------------------------------
# Part I. B_2 circuits
# ---------------------------------------------------------------------------

def b2_class(n, smax):
    """Truth tables (as ints over 2^n points) computable with <= s gates, s = 0..smax.
    Exhaustive search over circuits, with states = sets of available wires."""
    N = 1 << n
    full = (1 << N) - 1
    proj = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        proj.append(t)
    base = frozenset(proj + [0, full])

    def gate(op, a, b):
        # op is a 4-bit truth table of g(u, v): bit (2u+v)
        r = 0
        for (u, v) in ((0, 0), (0, 1), (1, 0), (1, 1)):
            if (op >> (2 * u + v)) & 1:
                ma = a if u else (full ^ a)
                mb = b if v else (full ^ b)
                r |= ma & mb
        return r

    by_size = {0: set(base)}
    states = {base}
    for s in range(1, smax + 1):
        new_states = set()
        new_funcs = set()
        for st in states:
            wires = sorted(st)
            for a in wires:
                for b in wires:
                    for op in range(16):
                        g = gate(op, a, b)
                        new_funcs.add(g)
                        if g not in st:
                            new_states.add(st | {g})
        by_size[s] = by_size[s - 1] | new_funcs
        states = new_states
    return by_size, proj


def relevant_vars(t, n):
    N = 1 << n
    rel = 0
    for i in range(n):
        for x in range(N):
            if ((t >> x) & 1) != ((t >> (x ^ (1 << i))) & 1):
                rel += 1
                break
    return rel


def check_b2_counting():
    t0 = time.time()
    cases = [(2, 2), (3, 2)] + ([(3, 3)] if DEEP else [])
    details = []
    ok = True
    for n, smax in cases:
        by_size, _ = b2_class(n, smax)
        for s in range(0, smax + 1):
            cls = by_size[s]
            maxrel = max(relevant_vars(t, n) for t in cls)
            ok &= maxrel <= s + 1                                  # Lemma 1.1
            if s >= 1:
                bound = (16 * (n + s + 2) ** 2) ** s                # Lemma 1.2
                ok &= len(cls) <= bound
                ok &= 16 <= (n + s + 2) ** 4                        # gives bound <= 2^(6 s log(n+s+2))
            details.append(f"|C_{s}({n})|={len(cls)} maxrel={maxrel}")
    report("SMALL", "Lemmas 1.1-1.2 (relevant variables <= s+1, counting bound)", ok,
           "; ".join(details), t0)


def check_remark_3_1():
    """Two-query test of Remark 3.1 for s = 1, n = 6: every f in C_1(6) is accepted
    with probability >= 2/3 (exact, over the random set T); a uniform function is
    rejected with probability exactly 1/2."""
    t0 = time.time()
    n, s = 6, 1
    N = 1 << n
    m = n // (3 * (s + 1))
    # C_1(6): constants, literals, and single gates g(x_i, x_j)
    funcs = set()
    for c in (0, 1):
        funcs.add(lambda x, c=c: c)
    for i in range(n):
        for neg in (0, 1):
            funcs.add(lambda x, i=i, neg=neg: ((x >> i) & 1) ^ neg)
        for j in range(n):
            for op in range(16):
                funcs.add(lambda x, i=i, j=j, op=op: (op >> (2 * ((x >> i) & 1) + ((x >> j) & 1))) & 1)
    Ts = [sum(1 << i for i in T) for T in itertools.combinations(range(n), m)]
    worst = Fr(1)
    for f in funcs:
        acc = Fr(sum(1 for T in Ts if f(0) == f(T)), len(Ts))
        worst = min(worst, acc)
    ok = worst >= Fr(2, 3) and m >= 1
    report("SMALL", "Remark 3.1 (two-query counterexample, s=1, n=6)", ok,
           f"min acceptance over C_1(6) = {worst} >= 2/3; uniform function rejected w.p. 1/2 (two distinct points)", t0)


def rank_f2(rows):
    rows = [r for r in rows]
    rank = 0
    for bit in range(max((r.bit_length() for r in rows), default=0)):
        piv = None
        for i in range(rank, len(rows)):
            if (rows[i] >> bit) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and (rows[i] >> bit) & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def theorem_a_params(n, q, delta):
    r = min(n, ceil_log2_frac(Fr(q * q) / delta))
    L = ceil_log2_frac(Fr(q))
    qs = [q] + [-(-q // (2 ** i)) for i in range(1, L + 1)]
    ds = [ceil_log2_frac(Fr(8 * qs[i - 1] * i * i) / delta) for i in range(1, L + 1)]
    return r, L, qs, ds


def matvec(rows, x):
    """rows: list of ints (row bitmasks); returns the image as an int."""
    y = 0
    for k, row in enumerate(rows):
        if popcount(row & x) & 1:
            y |= 1 << k
    return y


def check_theorem_a_exact():
    """Exact distribution for n = 2, q = 2, delta = 2/5: all H_1 (2^12 maps), P = identity.
    For fixed hashes, f|_X is uniform on the column space of the incidence matrix B."""
    t0 = time.time()
    n, q, delta = 2, 2, Fr(2, 5)
    r, L, qs, ds = theorem_a_params(n, q, delta)
    assert r == n and L == 1
    d1 = ds[0]
    pts = list(range(1 << n))
    worst = None
    for X in itertools.combinations(pts, 2):
        for y in range(4):
            prob = Fr(0)
            count = 0
            for H in itertools.product(range(1 << r), repeat=d1):
                count += 1
                # columns: c (all ones) + one column per bucket
                b0, b1 = matvec(list(H), X[0]), matvec(list(H), X[1])
                # rows of B as bitmasks over columns: col 0 = c, col 1+bucket
                rowsB = [1 | (1 << (1 + b0)), 1 | (1 << (1 + b1))]
                rk = rank_f2(rowsB)
                # y in column space? column space of B (2 x m): check via rank of augmented
                cols = {}
                ncols = 1 + (1 << d1)
                colvecs = []
                for c in range(ncols):
                    v = ((rowsB[0] >> c) & 1) | (((rowsB[1] >> c) & 1) << 1)
                    colvecs.append(v)
                span = {0}
                for v in colvecs:
                    span |= {s ^ v for s in span}
                if y in span:
                    prob += Fr(1, 2 ** rk)
            prob /= count
            ratio = prob * 4
            worst = ratio if worst is None else min(worst, ratio)
    ok = worst >= 1 - delta
    report("SMALL", "Theorem A, exact (n=2, q=2, delta=2/5, all 4096 maps H_1)", ok,
           f"min over X,y of 2^l * Pr[f|_X=y] = {worst} >= 1-delta = {1 - delta}", t0)


def check_theorem_a_sampled():
    """Rank lemma: on the peeling event the incidence matrix has full row rank.
    Deterministic implication, tested on random hashes and structured point sets."""
    t0 = time.time()
    rng = random.Random(20261208)
    configs = [(6, 8), (8, 16), (10, 32)] + ([(12, 64), (14, 128)] if DEEP else [])
    delta = Fr(1, 2) - Fr(1, 100)
    trials = 300 if not DEEP else 1500
    viol = 0
    events = 0
    for n, q in configs:
        r, L, qs, ds = theorem_a_params(n, q, delta)
        for trial in range(trials):
            kind = trial % 3
            if kind == 0:
                X = rng.sample(range(1 << n), q)
            elif kind == 1:
                X = list(range(q))                       # a subcube
            else:
                X = [x ^ 0b101 for x in range(q)]        # a shifted subcube
            # random hashes with d_i reduced by 3 so that failures of the event occur too
            P = [rng.getrandbits(n) for _ in range(r)] if r < n else [1 << i for i in range(n)]
            Hs = [[rng.getrandbits(r) for _ in range(max(1, d - 3))] for d in ds]
            PX = [matvec(P, x) for x in X]
            injective = len(set(PX)) == len(PX)
            R = list(range(len(X))) if injective else None
            event = injective
            buckets = []
            for i, H in enumerate(Hs, start=1):
                b = [matvec(H, u) for u in PX]
                buckets.append(b)
                if event:
                    from collections import Counter
                    cnt = Counter(b[j] for j in R)
                    R = [j for j in R if cnt[b[j]] >= 2]
                    if len(R) > qs[i]:
                        event = False
            # incidence rows
            rows = []
            offs = [1]
            for H in Hs:
                offs.append(offs[-1] + (1 << len(H)))
            for j in range(len(X)):
                row = 1
                for i in range(len(Hs)):
                    row |= 1 << (offs[i] + buckets[i][j])
                rows.append(row)
            if event:
                events += 1
                if rank_f2(rows) < len(X):
                    viol += 1
    ok = viol == 0 and events > 0
    report("SMALL", "Theorem A rank lemma (event => full rank), random and structured sets", ok,
           f"{events} runs with the event, {viol} rank drops among them", t0)


def check_part1_constants():
    t0 = time.time()
    ok = True
    # 1 - H(1/4) > 0.18  <=>  (3/4) log2 3 > 1.18  <=>  3^75 > 2^118
    ok &= 3 ** 75 > 2 ** 118
    # Lemma 1.5: 0.18 N - 12 s log(s+2) >= 6 s log(s+2) when N >= 100 s log(s+2): 18 - 12 >= 6
    ok &= Fr(18, 100) * 100 - 12 >= 6
    # Theorem C, Stage 2: binom(k,2)/R <= 0.005 for R = ceil(100 k^2)
    for k in range(2, 3000):
        R = 100 * k * k
        ok &= Fr(k * (k - 1), 2 * R) <= Fr(5, 1000)
    # Theorem C, Stage 3: N <= 100(s+1)^2 + 1 gives 16(N+s+2)^2 <= (s+2)^26, so ln|C_s(N)| = O(s log(s+2))
    for s in range(1, 20001):
        N = 100 * (s + 1) ** 2 + 1
        ok &= 16 * (N + s + 2) ** 2 <= (s + 2) ** 26
    # Theorem C: rejection probabilities
    ok &= 1 - Fr(1, 3 ** 5) > Fr(99, 100)
    ok &= Fr(955, 1000) - Fr(1, 23) > Fr(9, 10)
    ok &= 1 - Fr(1, 100) - Fr(1, 4) > Fr(1, 2)
    # Theorem B: 0.99*(1/3)+0.01 < 0.35 and gap > 1/12; part 2 gap 1/6 > 1/12
    ok &= Fr(99, 100) * Fr(1, 3) + Fr(1, 100) < Fr(35, 100)
    ok &= Fr(2, 3) - Fr(35, 100) > Fr(1, 12) and Fr(1, 6) > Fr(1, 12)
    # Section 2.2: sum delta/(4 i^2) < (delta/4)(pi^2/6) and 1/2 + (1/4)(pi^2/6) < 1 (pi^2/6 < 1.645)
    ok &= Fr(1, 2) + Fr(1, 4) * Fr(1645, 1000) < 1
    # Section 2.4: sum_{i>=1} i^2/2^i = 6
    ok &= sum(Fr(i * i, 2 ** i) for i in range(1, 200)) < 6
    # Section 2.6: n + s + 2 < 11 q < (q+2)^4 for q >= 2
    ok &= all(11 * q < (q + 2) ** 4 for q in range(2, 10000))
    report("CONST", "Part I constants (entropy, Stage 2-3 of Theorem C, Theorem B gaps, Section 2)", ok,
           "all exact inequalities hold on their stated ranges/grids", t0)


# ---------------------------------------------------------------------------
# Part II. Multiplicative complexity
# ---------------------------------------------------------------------------

def affine_tables(d):
    N = 1 << d
    out = []
    for a in range(1 << d):
        for c in (0, 1):
            t = 0
            for x in range(N):
                if (popcount(a & x) & 1) ^ c:
                    t |= 1 << x
            out.append(t)
    return out


def walsh(t, d):
    """Unnormalized Walsh coefficients of (-1)^t: W(alpha) = sum_x (-1)^(t(x)+alpha.x)."""
    N = 1 << d
    return [sum((-1) ** (((t >> x) & 1) ^ (popcount(a & x) & 1)) for x in range(N)) for a in range(N)]


def span_dim(vectors):
    return rank_f2(list(vectors))


def check_mc_class():
    """Lemma 6.1 on small cases: MC<=1 on 4 variables and MC<=2 on 3 variables.
    Checks the count bound and that the Fourier support spans dimension <= 2s+1."""
    t0 = time.time()
    ok = True
    details = []
    # s = 1, d = 4
    d = 4
    aff = affine_tables(d)
    cls1 = set(aff)
    prods = set()
    for a in aff:
        for b in aff:
            prods.add(a & b)
    for g in prods:
        for c in aff:
            cls1.add(g ^ c)
    bound = 2 ** (1 + (2 * d + 2) * 1 + d + 1)
    ok &= len(cls1) <= bound
    maxdim = max(span_dim([a for a, w in enumerate(walsh(t, d)) if w != 0]) for t in cls1)
    ok &= maxdim <= 3
    details.append(f"|M_1(4)|={len(cls1)}<={bound}, max Fourier span dim {maxdim}<=3")
    # s = 2, d = 3
    d = 3
    aff = affine_tables(d)
    prods = set(a & b for a in aff for b in aff)
    cls2 = set()
    for g1 in prods:
        span1 = set(aff) | {a ^ g1 for a in aff}
        g2s = set(a & b for a in span1 for b in span1)
        for g2 in g2s:
            for c in span1:
                cls2.add(c)
                cls2.add(c ^ g2)
    bound2 = 2 ** (4 + (2 * d + 2) * 2 + d + 1)
    ok &= len(cls2) <= bound2
    details.append(f"|M_2(3)|={len(cls2)}<={bound2}")
    report("SMALL", "Lemma 6.1 (count bound, Fourier dimension <= 2s+1)", ok, "; ".join(details), t0)


def check_fourth_moment():
    """Lemma 6.2 as an exact identity on random real (rational) h, n=3, d in {1,2}:
    E_{X,b} sum_t hR(t)^4 = S4 + 3*2^-d (S2^2 - S4) + 2^-2d (E h^4 - S4 - 3(S2^2 - S4))."""
    t0 = time.time()
    rng = random.Random(7)
    n = 3
    N = 1 << n
    ok = True
    for trial in range(4 if not DEEP else 10):
        h = [Fr(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(N)]
        hh = [sum(h[x] * (-1) ** (popcount(a & x) & 1) for x in range(N)) / N for a in range(N)]
        S2 = sum(v * v for v in hh)
        S4 = sum(v ** 4 for v in hh)
        Eh4 = sum(v ** 4 for v in h) / N
        for d in (1, 2):
            tot = Fr(0)
            cnt = 0
            for Xcols in itertools.product(range(1 << d), repeat=n):   # column j = X e_j
                for b in range(N):
                    cnt += 1
                    # hR(t) = sum_{alpha: X alpha = t} hh(alpha) (-1)^{b.alpha}
                    coef = [Fr(0)] * (1 << d)
                    for a in range(N):
                        t = 0
                        for j in range(n):
                            if (a >> j) & 1:
                                t ^= Xcols[j]
                        coef[t] += hh[a] * (-1) ** (popcount(a & b) & 1)
                    tot += sum(c ** 4 for c in coef)
            lhs = tot / cnt
            rhs = S4 + Fr(3, 2 ** d) * (S2 * S2 - S4) + Fr(1, 4 ** d) * (Eh4 - S4 - 3 * (S2 * S2 - S4))
            ok &= lhs == rhs
            ok &= rhs <= S4 + Fr(3, 2 ** d) * S2 * S2 + Fr(1, 4 ** d) * Eh4
    report("SMALL", "Lemma 6.2 (fourth-moment identity, exact)", ok,
           "identity and upper bound hold exactly on random rational h, n=3, d=1,2", t0)


def check_tail_constant():
    t0 = time.time()
    eta = Fr(1, 16)
    val = Fr(1, 1024) + Fr(3, 4096) + (eta * eta + 32) ** 2 / 2 ** 24
    ok = val < Fr(29761, 2 ** 24) and Fr(29761, 2 ** 24) < Fr(18, 10000)
    # monotone in eta, so eta = 1/16 is the worst case
    report("CONST", "Lemma 6.3 (tail probability < 29761/2^24 < 0.0018)", ok, f"value at eta=1/16: {float(val):.6f}", t0)


def lemma71_M(k, rho):
    # M = ceil(256 (k+1) ln(16/rho) / rho^2); ln evaluated in floating point and rounded up by 1
    return math.ceil(256 * (k + 1) * math.log(16 / rho) / rho ** 2) + 1


def check_lemma71_numbers():
    """Lemma 7.1: case (b) union bound <= 2^-16 and p1 + p2 < 2e-7, on a grid of (k, rho).
    The integers M and d are computed in floating point (M rounded up); every inequality
    is then checked exactly with the rational bounds 2.718 < e < 2.719."""
    t0 = time.time()
    ks = [1, 2, 3, 5, 8, 13, 20, 40] + ([80, 200] if DEEP else [])
    rhos = [Fr(1, 2 ** j) for j in range(2, 25, 2)]
    ok = True
    n = 0
    for k in ks:
        for rho in rhos:
            M = lemma71_M(k, float(rho))
            Lam = math.log2(math.e * M / k)
            d = max(2 * k + 8, math.ceil(k + 2 * Lam + 8))
            # case (b): (eM/k)^k (eM/(k+1))^(k+1) 2^{(k-d)(k+1)} <= 2^-16, exact with e < 2719/1000
            lhs = (E_UP * M / k) ** k * (E_UP * M / (k + 1)) ** (k + 1)
            ok &= lhs <= Fr(2) ** ((d - k) * (k + 1) - 16)
            # case (a): 2^{2k-d} <= 2^-8
            ok &= 2 * k - d <= -8
            # p1 <= (eM/k)^k exp(-(M-k) beta^2 / 8) < 1e-7, with beta = rho/2
            beta = rho / 2
            A = (M - k) * beta * beta / 8
            fl = math.floor(A)
            ok &= (E_UP * M / k) ** k * 10 ** 7 < E_LO ** fl
            # p2 = exp(-M beta^2 / 2) < 1e-7
            B = M * beta * beta / 2
            ok &= 10 ** 7 < E_LO ** math.floor(B)
            n += 1
    # k = 0: 2^-d / (1.5 rho) <= 2^-8 / 1.5 when d >= log(1/rho) + 8; total < 0.005
    ok &= Fr(1, 2 ** 8) + Fr(1, 2 ** 16) + Fr(2, 10 ** 7) < Fr(5, 1000)
    report("CONST", "Lemma 7.1 numbers (cases (a),(b), p1, p2)", ok, f"{n} grid points (k, rho)", t0)


def dprime(k, eps):
    """d'(k, eps) of Theorem 8.3 (floating point for the logarithms)."""
    M = math.ceil(4096 * (k + 1) * math.log(64 / eps) / eps ** 2)
    return max(2 * k + math.ceil(4 * math.log2(1 / eps)) + 36,
               4 * k + 8 * math.log2(1 / eps) + 75,
               k + 2 * math.log2(math.e * M / max(k, 1)) + 8), M


def check_theorem83_containment():
    """Theorem 8.3: the three terms of d' imply all conditions used in Cases A and B."""
    t0 = time.time()
    ok = True
    cnt = 0
    for k in list(range(0, 40)) + [100, 1000]:
        for j in range(1, 31):
            eps = 2.0 ** (-j)
            dp, M = dprime(k, eps)
            d = math.ceil(dp)
            eta = eps * 2 ** (-k / 2) / 64
            ok &= d >= math.ceil(4 * math.log2(1 / eta) - 1e-9) + 12          # Lemma 6.3
            ok &= d >= 8 * math.log2(1 / eta) + 27 - 1e-9                    # (ii) of Lemma 8.2
            rho = eps / 4
            M71 = math.ceil(256 * (k + 1) * math.log(16 / rho) / rho ** 2)
            ok &= M71 == M or abs(M71 - M) <= 1
            if k >= 1:
                ok &= d >= 2 * k + 8 and d >= k + 2 * math.log2(math.e * M / k) + 8 - 1e-9
            else:
                ok &= d >= math.log2(1 / rho) + 8
            ok &= d >= k + 7 and d >= math.log2(1 / eps) + 11                # Case B
            cnt += 1
    # Lemma 8.2 arithmetic: sqrt(1 - x/2) <= 1 - x/4; (1 - 3x/16)^2 <= 1 - 3x/16; failure sum
    ok &= Fr(18, 10000) + Fr(1, 256) + Fr(5, 1000) < Fr(11, 1000)
    ok &= Fr(989, 1000) >= Fr(98, 100) and 1 - Fr(1, 64) >= Fr(98, 100)
    report("CONST", "Theorem 8.3 (d' contains every condition of Lemma 8.2 and Case B)", ok,
           f"{cnt} grid points (k = 0..39, 100, 1000; eps = 2^-1..2^-30), floating-point logs", t0)


def check_theorem_t_size():
    t0 = time.time()
    ratios = []
    ok = True
    for s in [0, 1, 2, 5, 10, 30, 100, 300, 1000, 3000]:
        for j in [1, 2, 5, 10, 20, 30]:
            eps = 2.0 ** (-j)
            d = math.ceil(dprime(2 * s + 1, eps)[0])
            lnC = (s * s + (2 * d + 2) * s + d + 1) * math.log(2)
            t = math.ceil(256 / (3 * eps) * (lnC + math.log(10)))
            ratios.append(t * eps / ((s + 1) ** 2 + (s + 1) * math.log2(2 / eps)))
    # (1 - 3eps/256)^t |M| <= 1/10 is equivalent to the choice of t (exp bound); rejection >= 0.88
    ok &= Fr(1) - Fr(2, 100) - Fr(1, 10) >= Fr(88, 100)
    report("CONST", "Theorem T (query count t vs ((s+1)^2+(s+1)log(2/eps))/eps)", ok,
           f"ratio in [{min(ratios):.0f}, {max(ratios):.0f}] on the grid (arithmetic of the formula, not a growth claim)", t0)


def lb_params(S, eps):
    # t = floor(log2(1/(4 eps)))
    x = Fr(1) / (4 * eps)
    t = 0
    while Fr(2) ** (t + 1) <= x:
        t += 1
    r = 4 * (S - t)
    return t, r


def check_lb_parameters():
    """Section 10.1 / Theorems LB and LBad: parameter conditions, exactly, on a grid."""
    t0 = time.time()
    ok = True
    cnt = 0
    for S in range(6, 121):
        epsgrid = set()
        for j in range(2, (2 * S) // 3 + 3):
            for num in (1, 3, 5, 7):
                e = Fr(num, 2 ** j * (1 if num == 1 else 4))
                epsgrid.add(e)
        for eps in epsgrid:
            # range: 2^{-2S/3-2} <= eps <= 1/4, i.e. (eps*4)^3 >= 2^{-2S}
            if not (eps <= Fr(1, 4) and (4 * eps) ** 3 >= Fr(1, 2 ** (2 * S))):
                continue
            t, r = lb_params(S, eps)
            cnt += 1
            ok &= 0 <= t and 3 * t <= 2 * S
            ok &= Fr(1, 2 ** (t + 2)) >= eps
            ok &= Fr(2) ** t * 8 * eps > 1
            ok &= r >= 8 and 2 * t <= r and 4 * S == r + 4 * t
            ok &= 2 * r + t <= 8 * S
            ok &= 2 * (S - r) + 1 <= -3            # S + 1/2 - r <= -3/2
            ok &= 3 * r >= 4 * S                   # r >= 4S/3
            if S >= 24:
                m = r // 8
                ok &= r >= 32 and m >= 4
                for rho in (r // 4, r):
                    tv = Fr(2) ** (m - rho) + Fr(1, 2 ** (m + 1)) + Fr(1, 2 ** 20)
                    ok &= 2 * tv < Fr(1, 3)
                # q > (m+1) 2^t / (2e) > S/(288 eps)
                ok &= (m + 1) * Fr(2) ** t / (2 * E_UP) > Fr(S) / (288 * eps)
    # Lemma 10.1(b): 1/2 - 2^{-5/2} > 1/4  <=>  2^{-5/2} < 1/4  <=>  2^5 > 16
    ok &= 2 ** 5 > 16
    report("CONST", "Theorems LB/LBad parameters (t, r, m, distance, TV and query bounds)", ok,
           f"{cnt} (S, eps) pairs, S = 6..120", t0)


def check_bent():
    """Lemma 10.1(b): for invertible M, all Fourier coefficients of (-1)^{x^T M y} have |.| = 2^-r;
    for rank rho the polar form of q_M has rank 2 rho. Exhaustive for r = 2, 3."""
    t0 = time.time()
    ok = True
    cnt = 0
    for r in (2, 3):
        for Mbits in range(1 << (r * r)):
            Mrows = [(Mbits >> (r * i)) & ((1 << r) - 1) for i in range(r)]
            rk = rank_f2(Mrows[:])
            if rk == r:
                d = 2 * r
                t = 0
                for z in range(1 << d):
                    x, y = z & ((1 << r) - 1), z >> r
                    v = 0
                    for i in range(r):
                        if (x >> i) & 1:
                            v ^= popcount(Mrows[i] & y) & 1
                    if v:
                        t |= 1 << z
                W = walsh(t, d)
                ok &= all(abs(w) == 2 ** r for w in W)   # |hat| = 2^r / 2^{2r}
                cnt += 1
            # polar form B(u,v) = q(u+v)+q(u)+q(v) has matrix [[0,M],[M^T,0]], rank 2 rk
            polar = []
            for i in range(r):
                polar.append(Mrows[i] << r)
            for j in range(r):
                col = 0
                for i in range(r):
                    if (Mrows[i] >> j) & 1:
                        col |= 1 << i
                polar.append(col)
            ok &= rank_f2(polar) == 2 * rk
    report("SMALL", "Lemma 10.1(b) bent property and polar-form rank (r = 2, 3, all M)", ok,
           f"{cnt} invertible matrices", t0)


def check_lbad_step2():
    """Theorem LBad, Step 2: TV distance from uniform of the coefficient vector
    (q(x0); q(v_i)+B(x0,v_i); B(v_i,v_l)) for uniform x0, v_1..v_j in F_2^{2r},
    compared with the bound 2^{-rho-1} + sum_{i<j} (2^{i-2rho} + 2^{i-rho-1}). Exact."""
    t0 = time.time()
    ok = True
    out = []
    r = 3
    jmax = 1 if not DEEP else 2
    for rho in (1, 2, 3):
        Mrows = [(1 << i) if i < rho else 0 for i in range(r)]
        d = 2 * r

        def q(z):
            x, y = z & 7, z >> 3
            v = 0
            for i in range(r):
                if (x >> i) & 1:
                    v ^= popcount(Mrows[i] & y) & 1
            return v

        def B(u, w):
            return q(u ^ w) ^ q(u) ^ q(w)

        for j in range(0, jmax + 1):
            counts = {}
            total = 0
            for x0 in range(1 << d):
                for vs in itertools.product(range(1 << d), repeat=j):
                    vec = [q(x0)] + [q(v) ^ B(x0, v) for v in vs] + \
                          [B(vs[a], vs[b]) for a in range(j) for b in range(a + 1, j)]
                    key = tuple(vec)
                    counts[key] = counts.get(key, 0) + 1
                    total += 1
            L = 1 + j + j * (j - 1) // 2
            tv = Fr(sum(abs(Fr(counts.get(k, 0), total) - Fr(1, 2 ** L))
                        for k in itertools.product((0, 1), repeat=L)), 2)
            bound = Fr(1, 2 ** (rho + 1)) + sum(Fr(2) ** (i - 2 * rho) + Fr(2) ** (i - rho - 1) for i in range(j))
            ok &= tv <= bound
            out.append(f"rho={rho},j={j}: {float(tv):.3f}<={float(bound):.3f}")
    report("SMALL", "Theorem LBad Step 2 (coefficient distribution near uniform, 2r = 6)", ok, "; ".join(out), t0)


def main():
    t_all = time.time()
    print(f"verify.py: mode={'deep' if DEEP else 'default'}")
    print("CONST = exact check of a numerical inequality used in a proof; SMALL = small-instance check, not a proof")
    check_b2_counting()
    check_remark_3_1()
    check_theorem_a_exact()
    check_theorem_a_sampled()
    check_part1_constants()
    check_mc_class()
    check_fourth_moment()
    check_tail_constant()
    check_lemma71_numbers()
    check_theorem83_containment()
    check_theorem_t_size()
    check_lb_parameters()
    check_bent()
    check_lbad_step2()
    print(f"total {time.time() - t_all:.1f}s")
    if FAILED:
        print("FAILED:", ", ".join(FAILED))
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()

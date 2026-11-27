"""Exact first tests for the survivor-only repair; no universal upper claim.

All pass/fail decisions use integers
or Fractions. Histogram decimals are diagnostics only. This finite driver
also replays the retained finite optimum/selection controls without changing
their evidence. The linked claim and research pages give the infinite arguments.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import contextlib
import io
import json


from . import finite_phase, price_witnesses


def need(value, message):
    if not value:
        raise AssertionError(message)


def block(word, a=3, c=1):
    P, B, Q = 1, 0, 1
    for e in word:
        if e:
            P, B = a * P, a * B + c * Q
        Q *= 2
    return P, B, Q


def v2(n):
    need(n != 0, "finite nonzero valuation")
    n = abs(n)
    return (n & -n).bit_length() - 1


def orbit(m, horizon, a=3, c=1):
    x, P, Q = m, 1, 1
    rows = []
    for u in range(horizon + 1):
        rows.append((u, x, P, Q))
        if P < Q:
            break
        if x & 1:
            x, P = (a * x + c) // 2, a * P
        else:
            x //= 2
        Q *= 2
    return rows


def periodic_toll_test(word, repeats, a=3, c=1):
    """Construct a positive literal realizer of W^r and check the toll."""
    w = tuple(word) * repeats
    P, B, Q = block(w, a, c)
    m = (-B * pow(P, -1, Q)) % Q
    if m == 0:
        m = Q
    x = m
    for e in w:
        need((x & 1) == e, "literal parity admission")
        x = (a * x + c) // 2 if e else x // 2
    p, b, q = block(word, a, c)
    D = p - q
    n = D * m + b
    need(D > 0 and n > 0, "positive expanding centre")
    need(n % Q == 0 and n >= Q, "source-paid periodic divisibility")
    need(D * x + b == p ** repeats * (n // Q), "same-centre telescope")
    return dict(word="".join(map(str, word)), r=repeats, a=a, c=c,
                m=str(m), toll_numerator=str(n), v2=v2(n), length=len(w))


EXPANDING_FOUR = [(w, *block(w)) for w in product((0, 1), repeat=4)
                  if block(w)[0] > 16]


def reserve4(x):
    """Current expanding periodic-word reserve; candidate only."""
    return max([F(1)] + [F(P, Q) ** (v2((P-Q)*x + B) // 4)
                        for _, P, B, Q in EXPANDING_FOUR])


def reserve_rows(cases):
    rows = []
    for m, H in cases:
        traces = orbit(m, H)
        aligned = [(u, F(P, Q*(u+1))) for u, x, P, Q in traces
                   if u % 4 == 0 and P >= Q]
        u, ratio = max(aligned, key=lambda pair: pair[1])
        price = reserve4(m)
        y = m+1
        a = v2(y)
        y >>= a
        b = 0
        while y % 3 == 0:
            b += 1
            y //= 3
        d = y
        for t, xx, P, Q in traces:
            if t % 4 == 0 and P >= Q:
                need(P**40 * 2**(40*a)
                     <= Q**40 * 3**(40*a) * ((b+1)*(d+1)*(t+1))**41,
                     "S_(1/40), C=1 on every displayed aligned live endpoint")
        rows.append(dict(m=str(m), H=H, u=u, optimum=str(ratio),
                         K4=str(price), holds=ratio <= price,
                         S_one_fortieth=True))
    need(reserve4(27) == F(27, 16), "literal K4(27)")
    bad = next(r for r in rows if r['m'] == '27' and r['H'] == 55)
    need(not bad['holds'] and bad['u'] == 44, "K4 fails on the fixed original 27")
    return rows


def periodic_ghost(H=120):
    """The branch-prescribed positive lift of (110)^infinity from 27."""
    x, lam = F(27), F(1)
    Gamma = F(28)
    Gamma_inf = F(32)
    tails = [F(4), F(6), F(9)]
    values = []
    first_wrong = None
    first_fraction = None
    for u in range(H + 1):
        need(x + 1 == Gamma_inf*lam - tails[u % 3], "exact full future tail")
        need((x+1)/lam == Gamma, "same original shifted carry")
        need(x > 0 and lam >= 1, "positive formal survivor")
        if u % 3 == 0:
            need(lam == F(9, 8)**(u//3), "future ladder coefficient")
        values.append(x)
        if x.denominator > 1 and first_fraction is None:
            first_fraction = [u, str(x)]
        if u == H:
            break
        e = (1, 1, 0)[u % 3]
        if x.denominator == 1 and (x.numerator & 1) != e and first_wrong is None:
            first_wrong = [u, str(x), e]
        if not e:
            Gamma += 1/lam
        x = (3*x+1)/2 if e else x/2
        lam *= F(3 if e else 1, 2)
    need(len(values) == len(set(values)), "all formal real states are distinct")
    need(first_wrong == [5, '71', 0] and first_fraction == [6, '71/2'],
         "precise lost integrality/parity boundary")
    return dict(H=H, Gamma_inf=str(Gamma_inf), tails=list(map(str, tails)),
                first_wrong=first_wrong, first_fraction=first_fraction,
                endpoint=str(values[-1]), distinct=len(set(values)))


def changing_centres(m=27, blocks=11):
    """Exact signed centre-switch telescope, with its terminal retained."""
    traces = orbit(m, 4*blocks)
    need(len(traces) > 4*blocks, "all four-step records exist")
    ys, centres, factors = [], [], []
    for j in range(blocks):
        word = tuple(traces[4*j+i][1] & 1 for i in range(4))
        P, B, Q = block(word)
        centre = F(-B, P-Q)
        ys.append(F(traces[4*j][1]))
        centres.append(centre)
        factors.append(F(P, Q))
    ys.append(F(traces[4*blocks][1]))
    need(all(ys[j] > centres[j] and ys[j+1] > centres[j]
             for j in range(blocks)), "positive signed logarithm arguments")
    switch = F(1)
    for j in range(1, blocks):
        switch *= (ys[j]-centres[j-1])/(ys[j]-centres[j])
    endpoint = (ys[-1]-centres[-1])/(ys[0]-centres[0])
    lam = F(traces[-1][2], traces[-1][3])
    need(lam == switch*endpoint, "full centre-switch equality")
    return dict(m=m, blocks=blocks, centres=list(map(str, centres)),
                switch=str(switch), endpoint=str(endpoint), coefficient=str(lam),
                clock=4*blocks+1)


def post_run_histograms():
    """A first test only: incomplete periods of n -> 3^n after log_2 N."""
    rows = []
    for k in (6, 8, 10, 12, 14):
        N, modulus = 1 << k, 1 << (2*k+3)
        z, counts = 1, Counter()
        for n in range(1, N+1):
            z = (3*z) % modulus
            x, odd = z-1, 0
            for u in range(2*k):
                e = x & 1
                if u >= k:
                    odd += e
                x = (3*x+1)//2 if e else x//2
            counts[odd] += 1
        need(sum(counts.values()) == N, "all original exponents counted once")
        tv = F(sum(abs(counts[j]-comb(k, j)) for j in range(k+1)), 2*N)
        rows.append(dict(k=k, N=N, counts=[counts[j] for j in range(k+1)],
                         fair_binomial=[comb(k,j) for j in range(k+1)],
                         total_variation=str(tv)))
    return rows


def sparse_defect_word(blocks):
    defects, j = set(), 1
    while j < blocks:
        defects.add(j)
        j *= 4
    word = tuple(e for j in range(blocks)
                 for e in ((1,1,1,0) if j in defects else (1,1,0)))
    return word, defects


def empirical_test():
    rows = []
    for blocks in (64, 256, 1024, 4096):
        word, defects = sparse_defect_word(blocks)
        ell = 6
        counts = Counter(tuple(word[u:u+ell]) for u in range(len(word)-ell+1))
        periodic = [(1,1,0,1,1,0), (1,0,1,1,0,1), (0,1,1,0,1,1)]
        total = sum(counts.values())
        off = total-sum(counts[w] for w in periodic)
        need(off <= ell*len(defects), "only windows crossing an inserted symbol differ")
        rows.append(dict(blocks=blocks, length=len(word), defects=len(defects),
                         odd=sum(word), off_cycle=off, total_windows=total,
                         off_cycle_fraction=str(F(off,total))))
    return rows


def bounded_runs_word(blocks=1024):
    """High drift with no run of three identical aligned four-step records."""
    letters = [j.bit_count() & 1 for j in range(blocks)]
    need(all(not (letters[j] == letters[j+1] == letters[j+2])
             for j in range(blocks-2)), "Thue-Morse has no constant triples here")
    word = tuple(e for b in letters for e in ((1,1,1,0) if b else (1,1,0,1)))
    P, B, Q = block(word)
    need(P == 3**(3*blocks) and Q == 2**(4*blocks), "positive drift in every record")
    # One exact positive source for a modest displayed prefix; its own price is kept.
    w = word[:128]
    p, b, q = block(w)
    m = (-b*pow(p, -1, q)) % q
    x, lam = m, F(1)
    for e in w:
        need((x & 1) == e, "one literal ordinary source for the displayed prefix")
        x = (3*x+1)//2 if e else x//2
        lam *= F(3 if e else 1, 2)
        need(lam >= 1, "each original prefix lives")
    return dict(blocks=blocks, coefficient_per_record='27/16',
                max_identical_aligned_record_run=2, literal_length=len(w),
                literal_source=str(m), endpoint=str(x))


def atomic_martingale():
    """Mean-one residue martingale grows at EVERY fixed positive integer.

    This has different one-step ratios from the native coefficient. It
    refutes the generic average-to-pointwise implication, not L529 or S_eps.
    """
    def M(u,r):
        first = r if r else 1 << u
        gap = 1 << u
        return F(1 << u, 1 << first) / (1-F(1,1 << gap))

    levels = []
    for u in range(8):
        vals = [M(u,r) for r in range(1 << u)]
        need(sum(vals, F(0)) == 1 << u, "mean-one atomic residue martingale")
        for r, value in enumerate(vals):
            need(value == (M(u+1,r)+M(u+1,r+(1 << u)))/2,
                 "exact fair-bit conditional expectation")
        levels.append(dict(u=u, residues=1 << u, mean='1'))
    need(M(12,3) > 2**9, "same fixed ordinary source after its bits are exhausted")
    return dict(levels=levels, source=3, horizon=12, strict_lower_bound=512,
                general_lower_bound='M_u(m)>2^(u-m) once 2^u>m')


def native_five_mean_test():
    H, R, count = 3, F(2), 0
    for m in range(1 << H):
        x, lam, best = m, F(1), F(1)
        for _ in range(H):
            e = x & 1
            lam *= F(5 if e else 1, 2)
            x = (5*x+1)//2 if e else x//2
            best = max(best,lam)
        count += best >= R
    need(count == 5 and count*R > 1 << H, "native five is not the mean-one law")
    return dict(H=H, R=str(R), count=count, residues=1 << H,
                native_mean_multiplier='3/2')


def complemented_bit_martingale():
    """Exact coefficient factors and a fixed positive surviving source,
    but a different coding of source bits into letters from native Collatz.
    """
    def Z(u,r):
        return F(3**(u-r.bit_count()), 2**u)

    for u in range(9):
        need(sum((Z(u,r) for r in range(1 << u)),F(0)) == 1 << u,
             "complemented-bit martingale has mean one")
        for r in range(1 << u):
            need(Z(u+1,r)/Z(u,r) == F(3,2)
                 and Z(u+1,r+(1 << u))/Z(u,r) == F(1,2),
                 "exactly the native pair of coefficient multipliers")
    source = 4
    for u in range(81):
        r = source % (1 << u)
        need(Z(u,r) >= 1, "all prefixes survive at the same positive source 4")
    return dict(source=source, horizon=80, letters='110111111...',
                coefficient_after_source_bits='3^(u-1)/2^u for u>=3',
                first_native_failure='time 0: prescribed odd, but source 4 is even')


def finite_controls():
    mod = finite_phase
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        mod.run()
    rows = [json.loads(line) for line in out.getvalue().splitlines()]
    need(sum(r['test'] == 'paid' for r in rows) == 11, "eleven original finite optima")
    need(sum(r['test'] == 'cuts' for r in rows) == 4, "four original selected corrections")
    # Independent repeated odd-core check at the original 27.
    tr = orbit(27, 27)
    cores = [(x+1) >> v2(x+1) for _, x, _, _ in tr]
    need(cores[1] == cores[26] == 21 and cores[2] == cores[27] == 63,
         "unchanged original repeated odd cores")
    return rows


def run():
    cases = [(27,22),(27,55),(27,100),(31,22),(31,55),(31,100),
             (63728127,100),(63728127,375),(63728127,800),
             (2**22-1,21),(2**55-1,54)]
    martingale = price_witnesses.run()
    need(all(F(r['ratio_cubed']) < 8 for r in martingale['witnesses']),
         "these witnesses do not refute the constant-multiple repair 2*K")
    need(all(abs(F(-block(w)[1],block(w)[0]-16)) < 4
             for w in product((0,1),repeat=4)), "all sixteen centres lie in (-4,4)")
    return dict(martingale_and_witnesses=martingale,
                periodic_tolls=[periodic_toll_test(w,r,a,c)
                               for a,c in [(3,1),(5,1)]
                               for w in [(1,1,0),(1,1,1,0)]
                               for r in [1,2,4,8,16,32]],
                reservoir=reserve_rows(cases), ghost=periodic_ghost(),
                signed_centres=changing_centres(),
                histograms=post_run_histograms(), empirical=empirical_test(),
                bounded_runs=bounded_runs_word(), atomic_martingale=atomic_martingale(),
                complemented_bits=complemented_bit_martingale(),
                native_five=native_five_mean_test(), finite_controls=finite_controls())


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))

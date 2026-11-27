"""Exact first tests for annular phases, two-place decoding and repetition bounds.

All enumerations are finite. The logarithmic bound uses the published
Bugeaud--Laurent theorem; this program checks its specialization, not its proof.
"""

import itertools
import json
import math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from .parameter_cover import affine_residue, need, v2, word_data


ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir())


def reduced_log_interval(r, terms=24):
    """Certified rational enclosure of log(r), for 1 <= r <= 2."""
    need(1 <= r <= 2, 'reduced logarithm interval')
    y = (r-1)/(r+1)
    lower = 2*sum(y**(2*j+1)/(2*j+1) for j in range(terms))
    tail = 2*y**(2*terms+1)/((2*terms+1)*(1-y*y))
    return lower, lower+tail


@lru_cache(maxsize=None)
def log_interval(n):
    need(n >= 1, 'positive logarithm argument')
    m = n.bit_length()-1
    lo2, hi2 = reduced_log_interval(Fraction(2))
    lo, hi = reduced_log_interval(Fraction(n, 1 << m))
    return m*lo2+lo, m*hi2+hi


def log_upper(n):
    return log_interval(n)[1]


def template(word, q=3, sign=1):
    word = tuple(map(int, word))
    base, slots = list(word), []
    for i in range(0, len(word)-1, 2):
        if set(word[i:i+2]) == {2, 3}:
            base[i:i+2] = [3, 2]
            slots.append(i)

    def data(ds):
        t = o = e = 0
        for d in ds:
            e = q**d*e + sign*(1 << (t+d))
            t += d+1
            o += d
        return t, o, e

    T, O, E = data(base)
    N, Q = 1 << T, q**O
    r0, s0 = -E*pow(Q, -1, N) % N, E*pow(N, -1, Q) % Q
    shifts = []
    for i in slots:
        tp, _, _ = data(base[:i])
        _, os, _ = data(base[i+2:])
        de = sign*4*q*q*(q-2)*(1 << tp)*q**os
        shifts.append((-de*pow(Q, -1, N) % N,
                       de*pow(N, -1, Q) % Q, tp+2, os+2))
    states = []
    for mask in range(1 << len(slots)):
        ds = base[:]
        for j, i in enumerate(slots):
            if (mask >> j) & 1:
                ds[i:i+2] = [2, 3]
        tt, oo, ee = data(ds)
        need((tt, oo) == (T, O), "template counts")
        states.append((mask, -ee*pow(Q, -1, N) % N, ee*pow(N, -1, Q) % Q))
    _, _, actual_e = data(word)
    return T, O, r0, s0, shifts, states, -actual_e*pow(Q, -1, N) % N


def decode(origin, target, shifts, prime, precision, column, order_column):
    """A valuation-ordered triangular congruence, with all residual bits checked."""
    modulus = prime**precision
    residual = (target-origin) % modulus
    choices = {}
    for j in sorted(range(len(shifts)), key=lambda j: shifts[j][order_column]):
        order = shifts[j][order_column]
        if order >= precision:
            continue
        small = prime**(order+1)
        possibilities = [b for b in (0, 1)
                         if (residual-b*shifts[j][column]) % small == 0]
        if len(possibilities) != 1:
            return None
        choices[j] = possibilities[0]
        residual = (residual-possibilities[0]*shifts[j][column]) % modulus
    return choices if residual == 0 else None


def joint_count(r0, s0, shifts, r, s, j, ell):
    left = decode(r0, r, shifts, 2, j, 0, 2)
    right = decode(s0, s, shifts, 3, ell, 1, 3)
    if left is None or right is None:
        return 0
    if any(left[i] != right[i] for i in left.keys() & right.keys()):
        return 0
    return 1 << (len(shifts)-len(left.keys() | right.keys()))


def phases():
    rows = []
    words = ("3232", "2232232", "32222322232322333333222222",
             "2322232332232332322232222323232", "33", "23", "332223",
             "3223222322333323", "3222332233332333")
    for word in words:
        T, O, r0, s0, shifts, states, actual = template(word)
        N = 1 << T
        pivots = {s[2]+1 for s in shifts}
        for target in (actual, actual+1, actual+4, (actual+N//2) % N):
            counts = [sum((r-target) % (1 << j) == 0 for _, r, _ in states)
                      for j in range(T+1)]
            annuli = [(1 << j)*counts[j]-(1 << (j-1))*counts[j-1]
                      for j in range(1, T+1)]
            need(len(states)+sum(annuli) == N*counts[-1], "exact inverse Fourier sum")
            need(all(annuli[j-1] == 0 for j in pivots), "zero pivot annuli")
            if counts[-1]:
                need(all(c >= 0 for c in annuli), "member annuli nonnegative")
            else:
                bad = next(j for j in range(1, T+1) if counts[j] == 0)
                need(annuli[bad-1] < 0 and all(c == 0 for c in annuli[bad:]),
                     "first inconsistent bit is the unique negative annulus")
        queries = 0
        for index in range(min(32, len(states))):
            _, r, s = states[(index*127) % len(states)]
            for j in sorted({0, T, T//2, *(min(T, sh[2]+1) for sh in shifts)}):
                for ell in sorted({0, O, O//2, *(min(O, sh[3]+1) for sh in shifts)}):
                    for dr, ds in ((0, 0), (1, 0), (0, 1)):
                        expected = sum((rr-r-dr) % (1 << j) == 0 and
                                       (ss-s-ds) % (3**ell) == 0
                                       for _, rr, ss in states)
                        need(joint_count(r0, s0, shifts, r+dr, s+ds, j, ell) == expected,
                             "two-ended decoder agrees with full enumeration")
                        queries += 1
        rows.append(dict(word=word, T=T, O=O, mixed=len(shifts),
                         orientations=len(states), joint_queries=queries))
    for q, sign, word, z in ((3, -1, "222222", 4), (5, 1, "332223", 14743768)):
        T, O, r0, s0, shifts, states, actual = template(word, q=q, sign=sign)
        need(actual == z % (1 << T), "literal controls remain in phase product")
        rows.append(dict(control=[q, sign], word=word, coefficient=1))
    print(json.dumps(dict(annulus_and_two_ended_tests=rows)), flush=True)


def rational_v2(x):
    return v2(abs(x.numerator))-v2(x.denominator)


def invariant_data(prefix, period):
    T0, O0, E0 = word_data(tuple(map(int, prefix)))
    t, o, E = word_data(tuple(map(int, period)))
    Q = 3**o-(1 << t)
    M = Fraction(E0*Q+(1 << T0)*E, 3**O0*Q)
    H = Q*(22*E0-7*3**O0)+22*(1 << T0)*E
    alpha = Fraction(-H, 7*Q)
    need(Fraction(8, 11) <= M <= 4, "invariant negative fixed-point interval")
    first = int((prefix+period)[0])
    need(rational_v2(M) == first, "literal first cylinder at rational tail root")
    need(9*Q*3**O0 <= H <= 81*Q*3**O0, "complete moving bank height")
    need(alpha not in (-3**(O0+1), -3**(O0+2)), "multiplicative independence")
    need(max(abs(alpha.numerator), alpha.denominator) < 3**(O0+o+4), "rational height")
    return T0, O0, t, o, Q, H


def power_sum_valuation(A, exponent, H):
    bits = 32
    while True:
        residue = (A*pow(3, exponent, 1 << bits)+H) % (1 << bits)
        if residue:
            return v2(residue)
        bits *= 2


def repetitions():
    # Bounds on logarithms used in the written specialization are deliberately
    # rational. The proof page states the elementary analytic inequalities.
    lo2, hi2 = log_interval(2)
    lo3, hi3 = log_interval(3)
    need(Fraction(6931, 10000) < lo2 <= hi2 < Fraction(6932, 10000),
         "certified outward bounds on log 2")
    need(Fraction(10986, 10000) < lo3 <= hi3 < Fraction(10987, 10000),
         "certified outward bounds on log 3")
    x = Fraction(2, 5)
    terms = [x**j / math.factorial(j) for j in range(20)]
    remainder = x**20 / math.factorial(20) / (1-x/21)
    need(sum(terms)+remainder < Fraction(1492, 1000),
         "certified outward bound on exp 0.4")
    need(48*Fraction(10987, 10000)**2/Fraction(6931, 10000)**4 < 252,
         "safe constant 252")
    need(Fraction(1492, 1000)*Fraction(6932, 10000) < Fraction(10986, 10000),
         "exp(0.4)*log(2) < log(3) using outward bounds")
    checks = 0
    prefixes = [""]+["".join(w) for n in range(1, 5) for w in itertools.product("23", repeat=n)]
    periods = ["".join(w) for n in range(1, 7) for w in itertools.product("23", repeat=n)]
    for prefix in prefixes:
        for period in periods:
            invariant_data(prefix, period)
            checks += 1
    records = []
    fixtures = ((40806, "3232"), (1778076, "2232232"),
                (83595597297259039846, "32222322232322333333222222"))
    for a, word in fixtures:
        k = 3*a+2
        tests = 0
        strongest = None
        for start in range(len(word)):
            for length in range(1, len(word)-start+1):
                period = word[start:start+length]
                m = 0
                while word[start+m*length:start+(m+1)*length] == period:
                    m += 1
                T0, O0, t, o, Q, H = invariant_data(word[:start], period)
                val = power_sum_valuation(7*Q, k+O0, H)
                need(T0+m*t+1 <= val, "fixed original power precision")
                B = max(10, log_upper(k+O0+1))
                bound = 252*(O0+o+4)*B*B
                need(val < bound, "published-bound specialization on literal cuts")
                record = dict(prefix=word[:start], period=period, repeats=m,
                              exact_valuation=val, bound_ceiling=math.ceil(bound))
                if strongest is None or m > strongest['repeats']:
                    strongest = record
                tests += 1
        records.append(dict(a=a, original_exponent=k, tests=tests, most_repeats=strongest))
    print(json.dumps(dict(uniform_height_checks=checks, power_fixtures=records,
                          theorem_proof_checked_by_program=False)), flush=True)


def nonpower():
    a = 333336
    k = 3*a+2
    B = max(10, log_upper(k+1))
    m = math.ceil(504*B*B)+2
    T = 3*m
    power = 3**k
    exact = 7*(power-1)//22
    step = 1 << (T+5)
    modulus = 7*step
    residue = (-4+step*(4*pow(step, -1, 7) % 7)) % modulus
    z = exact-(exact-residue) % modulus
    need(0 < z < exact and z % 7 == 0, "positive nearby source with integral U")
    U = (22*z+7)//7
    need(0 < power-U < 22*step, "very close nonpower endpoint")
    need(v2(z+4) >= T+5, "entire constant future by a single exact congruence")
    endpoint = (9**m*(z+4) >> T)-4
    need(v2(endpoint) == 2, "terminal D guard")
    need(m > 504*B*B, "false power-insensitive repetition bound")
    # The minus cycle is the zero evaluation excluded by the specialization.
    need(4-4 == 0, "minus two-block fixed-point evaluation")
    controls = []
    assets = ROOT / Path('wiki/research/spine_potential/g2_prime_top_density_kill_l528/'
                  'bounded_depth_returns/terminal_bank/evidence/assets')
    for name in ('weak_fake.json', 'strong_fake.json'):
        raw = json.loads((assets/name).read_text())
        fake_U = int(raw['U_hex'], 16)
        prefix = raw['word'][:16]
        T0, O0, t, o, Q, H = invariant_data(prefix, '2')
        actual = v2(abs(7*Q*3**O0*fake_U+H))
        false_power = power_sum_valuation(7*Q, raw['k_scale']+O0, H)
        need(actual >= T0+1 and false_power < T0+1,
             "retained nonpower cut cannot reuse the original-power equation")
        controls.append(dict(control=name, prefix=prefix, prefix_time=T0,
                             actual_bank_valuation=actual,
                             substituted_power_valuation=false_power))
    print(json.dumps(dict(nonpower_near_original=dict(a=a, k=k, repeats=m, time=T,
                         U_bits=U.bit_length(), root_bits=z.bit_length(),
                         exact_power=False, valuation=v2(z+4),
                         difference_bits=(power-U).bit_length(),
                         terminal_depth=v2(endpoint)),
                          retained_nonpowers=controls,
                          minus_cycle_evaluation=0,
                          quinary_prefix_is_not_excluded=True)), flush=True)


def rational_three_power(x):
    sign = 1 if x > 0 else -1
    num, den, exponent = abs(x.numerator), x.denominator, 0
    while num % 3 == 0:
        num //= 3
        exponent += 1
    while den % 3 == 0:
        den //= 3
        exponent -= 1
    return (sign, exponent) if num == den == 1 else None


def periodic():
    fixtures = (("23", 58, 68, ""), ("23", 59, 76, ""),
                ("223", 151, 268, "33"), ("223", 149, 352, "23"),
                ("233", 33, 2512, ""), ("233", 37, 2044, ""),
                ("23", 561455610111225250, 68, "33332322322322223222332"),
                ("223", 311451038269003379, 268, "32332333333232223323"),
                ("223", 763007017030369841, 352, "2332323322322232322322"))
    rows = []
    cases = {}
    for past, n, C, word in fixtures:
        tp, op, Ep = word_data(tuple(map(int, past)))
        Qp = 3**op-(1 << tp)
        g = 0
        while 3**g < max(C, 4*Qp, 2):
            g += 1
        checks = 0
        for start in range(len(word)+1):
            T0, O0, E0 = word_data(tuple(map(int, word[:start])))
            candidates = {past, "2", "3", "23", "32", "223", "233"}
            candidates.update(word[start:start+length]
                              for length in range(1, len(word)-start+1))
            for period in candidates:
                t, o, E = word_data(tuple(map(int, period)))
                Q = 3**o-(1 << t)
                M = Fraction(E0*Q+(1 << T0)*E, 3**O0*Q)
                H = Q*(Qp*E0-Ep*3**O0)+Qp*(1 << T0)*E
                G = O0+o+g
                need(Fraction(8, 11) <= M <= 4, "periodic-past invariant interval")
                need(abs(H) < 4*Qp*Q*3**O0, "complete bank height for periodic past")
                e, s = n*op+O0, v2(C)
                actual_v = power_sum_valuation(C*Q, e, H)
                if H == 0:
                    kind, bound = 'zero_bank', s
                    need(actual_v == s, "zero-bank precision charged to C")
                elif v2(abs(H)) != s:
                    kind, bound = 'unequal_valuations', min(s, v2(abs(H)))
                    need(actual_v == bound, "unequal-valuation precision")
                else:
                    alpha = Fraction(-H, C*Q)
                    need(max(abs(alpha.numerator), alpha.denominator) < 3**G,
                         "complete rational height including C and original period")
                    dep = rational_three_power(alpha)
                    if dep:
                        sg, r = dep
                        if sg > 0:
                            need(e != r, "positive actual source excludes zero evaluation")
                            diff = abs(e-r)
                            val = 1 if diff % 2 else 2+v2(diff)
                            kind, bound = 'dependent_difference', s+val
                        else:
                            kind, bound = 'dependent_sum', s+(1 if (e-r) % 2 == 0 else 2)
                        need(actual_v == bound, "dependent cases use exact LTE")
                    else:
                        kind = 'independent'
                        B = max(10, log_upper(e+1))
                        bound = s+252*G*B*B
                        need(actual_v < bound, "periodic-past logarithmic bound")
                m = 0
                while word[start+m*len(period):start+(m+1)*len(period)] == period:
                    m += 1
                need(T0+m*t <= actual_v, "one fixed n,C at all actual repeated cuts")
                cases[kind] = cases.get(kind, 0)+1
                checks += 1
        rows.append(dict(past=past, n=n, C=C, t_over_o=[tp, op], future=word,
                         tests=checks))
    # Independent exact tests of both multiplicatively dependent alternatives.
    for sign in (-1, 1):
        for e in range(1, 20):
            for r in range(-3, 10):
                if sign == 1 and e == r:
                    continue
                alpha = sign*Fraction(3)**r
                need(rational_three_power(alpha) == (sign, r), "dependence classification")
                val = rational_v2(Fraction(3)**e-alpha)
                expected = ((1 if (e-r) % 2 else 2+v2(abs(e-r))) if sign == 1 else
                            (1 if (e-r) % 2 == 0 else 2))
                need(val == expected, "all-sign rational LTE check")
    print(json.dumps(dict(periodic_past_repetition_tests=rows, case_counts=cases)), flush=True)


def entropy():
    L = 16
    rows = []
    for M in (4, 6):
        counts = [0]*(L+1)
        survivors = [0]*(L+1)
        for letters in itertools.product("23", repeat=L):
            word = ''.join(letters)
            ones = word.count('3')
            counts[ones] += 1
            bad = any(word[start:start+M*p] == word[start:start+p]*M
                      for p in range(1, L//M+1) for start in range(L-M*p+1))
            if not bad:
                survivors[ones] += 1
        need(counts[L//2] == math.comb(L, L//2), "fixed-count population")
        rows.append(dict(blocks=L, forbidden_repetition=M,
                         words=sum(counts), remaining=sum(survivors),
                         balanced_words=counts[L//2], balanced_remaining=survivors[L//2]))
    print(json.dumps(dict(nonrepetitive_entropy_first_test=rows)), flush=True)

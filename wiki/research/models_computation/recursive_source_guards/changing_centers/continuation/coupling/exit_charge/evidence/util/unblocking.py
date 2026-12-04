"""Exact finite tests for unblocking and whole-bank early formal payment.

All sources are fixed positive integers in the prescribed progression.
The modular representation follows their native bits; it does not substitute
a variable sequence of originals for an infinite positive survivor.
"""
import json
from fractions import Fraction
from pathlib import Path

from .common import need

A0, DA = 121033243190, 125524238436
HERE = Path(__file__).resolve().parent
FIRST_CENTERS = HERE.parents[2] / 'evidence' / 'assets' / 'first_centers.json'


def source_data(j, T):
    A = A0 + DA * j
    y = pow(3, A, 1 << (T + 3))
    x = (y - 10) % (1 << (T + 3))
    o, c = 0, -10
    counts, constants, bits = [o], [c], []
    for t in range(T):
        p = x & 1
        bits.append(p)
        if p:
            x = (3 * x + 1) >> 1
            o += 1
            c = 3 * c + (1 << t)
        else:
            x >>= 1
        counts.append(o)
        constants.append(c)
    return A, counts, constants, bits


def balanced_unblock():
    # After the obligatory OOOO prefix, choose a FINITE counterexample word
    # keeping mu>=1. Then find and freeze one original realizing that word.
    mu, K, o, D = Fraction(1), -9, 0, 0
    bits, mus, ks = [], [mu], [K]
    while K < 0:
        t = len(bits)
        p = int(t < 4 or mu < 2)
        bits.append(p)
        if p:
            mu *= Fraction(3, 2)
            K *= 3
            o += 1
            D = 3 * D + (1 << t)
        else:
            mu /= 2
            K += 1 << t
        mus.append(mu)
        ks.append(K)
        need('len(bits) < 200', len(bits) < 200)
    T = len(bits)
    modulus = 1 << T
    xres = (-D * pow(3, -o, modulus)) % modulus
    yres = (xres + 10) % modulus
    need('yres % 16 == 9', yres % 16 == 9)
    j = 0
    for s in range(4, T):
        mask = (1 << (s + 1)) - 1
        if pow(3, A0 + DA * j, mask + 1) != (yres & mask):
            j += 1 << (s - 4)
        need('pow(3, A0 + DA * j, mask + 1) == yres & mask', pow(3, A0 + DA * j, mask + 1) == (yres & mask))
    A, counts, constants, actual = source_data(j, T)
    need('actual == bits and A >= 3', actual == bits and A >= 3)
    need('all((constants[t] + (1 << t) < 0 for t in range(T)))', all(constants[t] + (1 << t) < 0 for t in range(T)))
    need('constants[T] + (1 << T) == K > 0', constants[T] + (1 << T) == K > 0)
    need('min(mus) == 1', min(mus) == 1)
    # At each frozen clock compute the odd part and its exact 3-adic
    # cancellation using a native residue with enough future bits.
    # 3^(A+o)+C+2^(t+q) has the same 3-valuation as its small carry.
    x = (pow(3, A, 1 << (T + 64)) - 10) % (1 << (T + 64))
    ranks = []
    N = 3 * (A - 2) // 2
    for t in range(T + 1):
        q = (x & -x).bit_length() - 1
        need('x and q < 64', x and q < 64)
        codd = constants[t] + (1 << (t + q))
        need('codd', codd)
        r, temp = 0, codd
        while temp % 3 == 0:
            r, temp = r + 1, temp // 3
        need('r < A + counts[t]', r < A + counts[t])
        # x_t>=3^(A-1); rho(x_t)>=3^(A-1-r)/2^q.
        # The integer inequality 3^12>2^19 gives rho(x_t)>2^N>R.
        lower_exponent = 19 * ((A - 1 - r) // 12) - q
        need('lower_exponent >= N', lower_exponent >= N)
        ranks.append([q, r])
        x = native(x)
    # Every native power donor has odd affine constant >=-1. This source
    # has a negative odd constant <-1 at all clocks 1..U, so no formal hit.
    need('all((c < -1 for c in constants))', all(c < -1 for c in constants))
    # x_t+1 = mu_t * (3^A - 9 + S_t), S_t>=0. Hence x_t>=x_0
    # at every clock <=T, even though the original unblocks at T.
    return dict(j=j, A=A, N=N, U=T,
                word=''.join(map(str, bits)),
                min_mu=str(min(mus)), mu_at_U=str(mu), K_at_U=K,
                source_residue=xres, modulus_bits=T,
                no_source_descent_through_U=True,
                no_canonical_rank_payment_through_U=True,
                largest_v2=max(q for q, r in ranks),
                largest_odd_part_v3=max(r for q, r in ranks),
                no_formal_power_donor_payment_through_U=True,
                short_two_clock_rigidity_condition=A >= 3*T+3)


def all_offsets(j, T):
    A, counts, constants, bits = source_data(j, T)
    N = 3 * (A - 2) // 2
    lo, hi = counts[T] - T, counts[T]
    # A common-clock equal-coefficient merger at s<=T has
    # d=o_s-o_B,s in [o_s-s,o_s] subset [o_T-T,o_T].
    need('1 <= A + lo and A + hi < N - 1', 1 <= A + lo and A + hi < N - 1)
    modulus = 1 << (T + 3)
    power = pow(3, A + lo, modulus)
    twos = [1 << s for s in range(T)]
    best = T + 1
    offsets = []
    steps = 0
    for d in range(lo, hi + 1):
        z, o, c = (power - 1) % modulus, 0, -1
        for s in range(min(T, best)):
            if z & 1:
                z = (3 * z + 1) >> 1
                o += 1
                c = 3 * c + twos[s]
            else:
                z >>= 1
            steps += 1
            t = s + 1
            if d + o == counts[t] and c == constants[t]:
                if t < best:
                    best, offsets = t, [d]
                elif t == best:
                    offsets.append(d)
                break
            if d + o > counts[min(T, best)]:
                break
        power = 3 * power % modulus
    need('best <= T', best <= T)
    return dict(j=j, original_record=T, first_formal_clock=best,
                first_offsets=offsets, complete_offset_range=[lo, hi],
                all_offsets_originally_affordable=True,
                native_donor_steps=steps)


def native(n, a=3, eps=1):
    return (a * n + eps) // 2 if n & 1 else n // 2


def independent_small_bank():
    # Literal integer replay independently checks the affine test, including
    # positivity and parity. Formal equality is narrower than literal meeting.
    checked = 0
    for A in range(4, 18):
        T = 90
        x, so, sc = 3**A - 10, 0, -10
        donors = {B: [3**B - 1, 0, -1] for B in range(1, 30)}
        for t in range(T):
            p = x & 1
            if p:
                so += 1
                sc = 3 * sc + (1 << t)
            x = native(x)
            need('(1 << t + 1) * x == 3 ** (A + so) + sc', (1 << (t + 1)) * x == 3**(A + so) + sc)
            for B, state in donors.items():
                z, o, c = state
                if z & 1:
                    o += 1
                    c = 3 * c + (1 << t)
                z = native(z)
                need('(1 << t + 1) * z == 3 ** (B + o) + c', (1 << (t + 1)) * z == 3**(B + o) + c)
                if B + o == A + so and c == sc:
                    need('z == x and so - (t + 1) <= B - A <= so', z == x and so - (t + 1) <= B - A <= so)
                state[:] = [z, o, c]
                checked += 1
    return checked


def small_two_clock_rigidity():
    comparisons, hits = 0, 0
    def trace(x, c, T):
        rows, o = [(x, 0, c)], 0
        for t in range(T):
            if x & 1:
                o += 1
                c = 3*c + (1 << t)
            x = native(x)
            rows.append((x, o, c))
        return rows
    for T in [*range(1, 11), 16, 32, 64]:
        for A in range(3*T+3, 3*T+11):
            xs = trace(3**A-10, -10, T)
            for B in range(1, A+T+3):
                zs = trace(3**B-1, -1, T)
                for t, (x, o, c) in enumerate(xs):
                    for s, (z, p, d) in enumerate(zs):
                        comparisons += 1
                        if x == z:
                            need('t == s and A + o == B + p and (c == d)', t == s and A+o == B+p and c == d)
                            hits += 1
    need('hits > 0', hits > 0)
    # The scale condition is essential: after termination the small source
    # 71 and donor 2 meet with different clocks and formal exponents.
    xs, zs = trace(71, -10, 100), trace(2, -1, 100)
    witness = next((t, s) for t, a in enumerate(xs) for s, b in enumerate(zs)
                   if t != s and a[0] == b[0])
    return dict(comparisons=comparisons, literal_hits=hits,
                outside_scope_unequal_clock_witness=[4, 1, *witness])


def retained_first_centers_and_controls():
    fixture = FIRST_CENTERS
    out = []
    for row in json.loads(fixture.read_text()):
        k, j = row['k'], row['j']
        A = A0 + DA * j
        Q, P = 3**k - 2**(k+1), 9 * (3**k - 2**(k+1)) - 2**k
        M = 1 << 160
        r = (Q * pow(3, A, M) - P) % M
        v = (r & -r).bit_length() - 1
        u = 2 + ((A-2) & -(A-2)).bit_length() - 1
        need("r and v == row['valuation'] and (u == k)", r and v == row['valuation'] and u == k)
        need('Q * 9 - P == 2 ** k', Q * 9 - P == 2**k)
        out.append(dict(k=k, j=j, resonance=u, valuation=v,
                        excluded_A2_valuation=k))
    cycles = []
    for a, eps, start in ((3,-1,5),(3,-1,17),(5,1,1),(5,1,13),(5,1,17)):
        x, values = start, []
        while x not in values:
            values.append(x)
            x = native(x, a, eps)
            need('len(values) < 50', len(values) < 50)
        need('x == start and min(values) > 0', x == start and min(values) > 0)
        cycles.append(dict(a=a, eps=eps, cycle=values,
                           odd_steps=sum(v & 1 for v in values)))
    need('all((native(x, 3, -1) in (1, 2, 4) for x in (1, 2, 3, 4)))', all(native(x, 3, -1) in (1,2,4) for x in (1,2,3,4)))
    return dict(first_centers=out, positive_cycles=cycles,
                independent_integer_comparisons=independent_small_bank(),
                short_two_clock_rigidity=small_two_clock_rigidity())

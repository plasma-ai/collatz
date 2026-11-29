"""Independent orbit-level checks of clauses (iii) and (iv) of L13486.

Route (differs from the author's):
  - integers that follow a window are built by 2-adic lifting of the parity
    vector one bit at a time (keeping x = T^j(r) and the odd-step count),
    not by composing the block maps and inverting 3^(dn) modulo 2^L; three
    members of the residue class are used per window, not only the least;
  - convergents come from convergents_independent.find_convergents (joint
    nullspace of the contact system, no use of rank T_m);
  - the cleared integer I is computed in rational arithmetic as
    D^(m+1) (y Q(q) + (1-u) P(q)) and asserted to be an integer;
  - (A) is decided exactly, with no logarithm, as the integer comparison
        3^(K d (N-m-1)) > y_N^K m^(K m/2) 2^(K + K (m+1) Delta + K/100),
    K = 200 * denominator(Delta), at slopes rho = 0, 1/2, 1 with Delta the
    exact spread, at EVERY N with 2m+1 <= N <= min(contact, n);
  - the sharp inequality the proof derives when I != 0,
        d log2 3 (N-m-1) < log2 y_N + h_N(qhat) + eps,
    is decided exactly as a rational comparison
        3^(d(N-m-1)) < y_N |qhat|_q 2^(s_N - mu_N) (y+2)/(y+eta_N).
"""

import math
import random
from fractions import Fraction

from convergents_independent import exact_contact, fibonacci, find_convergents, minor_vector, prefix, v2


def depth(d):
    a = (3**d).bit_length() - 1 - 2
    return a, a - d


def lift(v):
    """Least residue r mod 2^len(v) whose T-orbit has parity vector v."""
    r, x, odd = 0, 0, 0  # x = T^j(r); T^j(r + 2^j k) = x + 3^odd k
    for j, bit in enumerate(v):
        if x % 2 != bit:
            r += 1 << j
            x += 3**odd
        if x % 2:
            x, odd = (3 * x + 1) // 2, odd + 1
        else:
            x //= 2
    return r


def block_values(d, word, y):
    """Iterate T literally; return y_0..y_n or None if a parity disagrees."""
    a, big_g = depth(d)
    out, x = [y], y
    for b in word:
        for _ in range(d):
            if x % 2 == 0:
                return None
            x = (3 * x + 1) // 2
        for _ in range(big_g + b):
            if x % 2:
                return None
            x //= 2
        out.append(x)
    return out


def a_holds(d, big_n, m, y_n, delta):
    """Decide (A) exactly: d log2 3 (N-m-1) > log2 y_N + ht(m) + 1/100."""
    k = 200 * delta.denominator
    lhs = 3 ** (k * d * (big_n - m - 1))
    expo = k + k * (m + 1) * delta + k // 100
    assert expo.denominator == 1
    rhs = y_n**k * m ** (k * m // 2) * 2 ** int(expo)
    return lhs > rhs


def a_margin(d, big_n, m, y_n, delta):
    """Floating value of the margin of (A), for reporting only."""
    ht = 1 + (m / 2 * math.log2(m) if m > 1 else 0) + (m + 1) * float(delta)
    return d * math.log2(3) * (big_n - m - 1) - math.log2(y_n) - ht - 0.01


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(degenerate=0, certified_absent=0, UNCERTIFIED=0, uncertified_cases=[],
                 ctrl_nonconsec_contact_lt=0, rec=rec)
    rng = random.Random(486)
    best = -1e9
    a_true = 0
    vanish = 0
    instances = 0
    for d in (7, 9, 11, 13, 16):
        a, big_g = depth(d)
        big_d = 3**d
        q = Fraction(2**a, big_d)
        one_u = Fraction(big_d - 2**d, big_d)
        for n in (12, 20, 32, 50, 80):
            words = {
                "zeros": [0] * n,
                "ones": [1] * n,
                "(01)*": [i % 2 for i in range(n)],
                "(001)*": [int(i % 3 == 2) for i in range(n)],
                "thue_morse": [bin(i).count("1") % 2 for i in range(n)],
                "fibonacci": fibonacci(n),
                "run_then_switch": [int(i >= n // 2) for i in range(n)],
                "iid": [rng.randint(0, 1) for _ in range(n)],
                "pairs": [x for e in (rng.randint(0, 1) for _ in range(n // 2)) for x in ((1, 0) if e else (0, 1))],
            }
            for name, word in words.items():
                n_w = len(word)
                s = prefix(word)
                c = [2**x for x in s]
                convs = find_convergents(c, n_w, stats)
                usable = [(m, pi) for m, pi, _ in convs if 2 * m + 1 <= n_w]
                v = []
                for b in word:
                    v += [1] * d + [0] * (big_g + b)
                r = lift(v)
                mod = 1 << len(v)
                for t in (0, 1, 5):
                    y = r + t * mod
                    if y < 256:
                        continue
                    ys = block_values(d, word, y)
                    rec("lifted integer follows the window (literal T-orbit)", ys is not None)
                    if ys is None:
                        continue
                    instances += 1
                    # window identity (W)
                    eta = Fraction(0)
                    w_ok = True
                    for big_n in range(1, n_w + 1):
                        eta += one_u * c[big_n - 1] * q ** (big_n - 1)
                        w_ok &= (y + eta == c[big_n] * q**big_n * ys[big_n]) and (one_u <= eta < 2)
                    rec("window identity (W) and 1-u <= eta_N < 2", w_ok)
                    flags = {rho: [] for rho in (Fraction(0), Fraction(1, 2), Fraction(1))}
                    for m, (q_gen, p_gen) in usable:
                        if m == 0:
                            qhat = [1]
                        else:
                            _, qhat = minor_vector(c, m)
                        phat = [sum(qhat[k] * c[j - k] for k in range(min(j, m) + 1)) for j in range(m + 1)]
                        contact = exact_contact((qhat, phat), c, n_w)
                        rec("qhat pair has the generator's contact", contact == exact_contact((q_gen, p_gen), c, n_w))
                        val_q = sum(qhat[k] * q**k for k in range(m + 1))
                        val_p = sum(phat[k] * q**k for k in range(m + 1))
                        big_i = big_d ** (m + 1) * (y * val_q + one_u * val_p)
                        rec("I is an integer", big_i.denominator == 1)
                        big_i = int(big_i)
                        gen_i = big_d ** (m + 1) * (
                            y * sum(q_gen[k] * q**k for k in range(m + 1))
                            + one_u * sum(p_gen[k] * q**k for k in range(m + 1))
                        )
                        vanish += big_i == 0
                        rec("I = 0 iff the generator's I = 0", (big_i == 0) == (gen_i == 0))
                        norm = sum(abs(qhat[k]) * q**k for k in range(m + 1))
                        rec("(S) |I| < D^(m+1) (y+2) |Q|_q", abs(big_i) < big_d ** (m + 1) * (y + 2) * norm)
                        top = min(contact, n_w)
                        holds_any = {rho: False for rho in flags}
                        for big_n in range(2 * m + 1, top + 1):
                            mu = min(v2(qhat[k]) + s[big_n - k] for k in range(m + 1) if qhat[k])
                            if big_i:
                                rec("(V) v2(I) >= aN + mu_N", v2(big_i) >= a * big_n + mu)
                                eta_n = one_u * sum(c[i] * q**i for i in range(big_n))
                                sharp = Fraction(3 ** (d * (big_n - m - 1))) < (
                                    ys[big_n] * norm * Fraction(2) ** (s[big_n] - mu) * (y + 2) / (y + eta_n)
                                )
                                rec("sharp inequality d log2 3 (N-m-1) < log2 y_N + h_N + eps when I != 0", sharp)
                            for rho in flags:
                                e = [s[i] - rho * i for i in range(n_w + 1)]
                                delta = max(e) - min(e)
                                holds = a_holds(d, big_n, m, ys[big_n], delta)
                                a_true += holds
                                holds_any[rho] |= holds
                                rec("(iii) (A) implies I = 0", (not holds) or big_i == 0)
                                if rho == Fraction(1, 2):
                                    best = max(best, a_margin(d, big_n, m, ys[big_n], delta))
                        for rho in flags:
                            flags[rho].append(holds_any[rho])
                    for rho, fl in flags.items():
                        rec("(iv) no two consecutive convergents both satisfy (A)",
                            not any(x and z for x, z in zip(fl, fl[1:])))
    print(f"orbit instances: {instances}; degenerate degrees certified absent "
          f"{stats['certified_absent']}/{stats['degenerate']}; uncertified {stats['UNCERTIFIED']}")
    print(f"(A) held in {a_true} (convergent, N, slope) cases; I = 0 in {vanish} cases")
    print(f"largest margin of (A) at slope 1/2 over all N: {best:.4f}")
    failed = stats["UNCERTIFIED"]
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
        failed += bad[name]
    print("ALL HOLD" if failed == 0 else f"FAILURES: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

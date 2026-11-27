"""Exact first tests of antiperiodic W closure and repeated-row packing.

Every ordinary constructed source is explicitly a changed-forcing control.
The forcing-one argument is recorded in L2349; these are finite controls.
"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import random
import sys

UTIL = Path(__file__).resolve().parents[3] / "evidence" / "util"
sys.path.insert(0, str(UTIL))
from paired import build, numerator, period


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def rotated(word, start, length=None):
    if length is None:
        length = len(word)
    return [word[(start + j) % len(word)] for j in range(length)]


def inspect(H, gamma, k, rev):
    n, b = len(gamma), sum(gamma)
    B, X, Y = 1 << H, 1 << b, 3 ** n
    need(k >= 2 and period(gamma) == n and X > Y, "source domain")
    phases, literal = build(H, gamma * k, rev)
    if period(literal) != len(literal):
        return None
    forcing = lcm(*(x.denominator for pair in phases for x in pair))
    phases = [(forcing * ell, forcing * sig) for ell, sig in phases]
    need(forcing % 2 == 1, "ordinary denominator clearing is odd")
    for ell, sig in phases:
        need(ell.denominator == sig.denominator == 1, "both inverse phases integral")
        need(int(ell) % 2 == int(sig) % 2 == 1 and 0 < sig < ell < B * B * sig,
             "positive odd inverse grid")
    W = [ell - B * sig for ell, sig in phases]
    S = [ell + B * sig for ell, sig in phases]
    for i, a in enumerate(gamma * k):
        j = (i + 1) % (n * k)
        eps = -1 if i in rev else 1
        need((1 << a) * S[j] == 3 * S[i] + forcing * (B + 1), "complete S transport")
        need((1 << a) * W[j] == eps * (3 * W[i] - forcing * (B - 1)), "complete W transport")
    G = F(Y, X)
    geom = sum(G ** j for j in range(k)) / (1 + G ** k)
    C = geom / (k - 1)
    need(C < F(5, 4), "uniform closure/packing constant")
    if k >= 3:
        need(C <= 1, "three-or-more copies constant")
    highs = [i for i, a in enumerate(gamma) if a > H]
    variable = [i for i in highs if 0 < sum(i + j * n in rev for j in range(k)) < k]
    need(variable, "identical complete flag rows would have the same contracting fixed point")
    cuts = sorted((i + 1) % n for i in highs)
    max_ratio = F(0)
    tested = 0
    for cut in cuts:
        values = [W[cut + j * n] for j in range(k)]
        need(len(set(values)) == k, "original primitive rank gives distinct copies")
        next_high = next(j for j in range(n) if gamma[(cut + j) % n] > H)
        block = rotated(gamma, cut, next_high + 1)
        A = sum(block)
        mod = 1 << (A + 1)
        need(all((value - values[0]) % mod == 0 for value in values), "all rows share pre-final odd residue")
        span = max(values) - min(values)
        need(span >= (k - 1) * mod, "all-copy packing")
        Fcut = F(forcing * (B - 1) * numerator(rotated(gamma, cut)), X)
        radius = F(B - 1, B + 1) * S[cut]
        need(Fcut == (1 - G) * radius, "complete unsigned forcing rather than closed radius")
        need(max(abs(value) for value in values) <= geom * Fcut, "odd-parity full W closure")
        need((1 << A) <= C * Fcut, "spacing with no near-critical denominator")
        need((1 << A) < F(5, 4) * Fcut, "universal packing upper bound")
        for j in range(k):
            source = cut + j * n
            sign = (-1) ** sum((source + v) % (n * k) in rev for v in range(n))
            dest = (source + n) % (n * k)
            offset = W[dest] - sign * G * W[source]
            need(abs(offset) <= Fcut, "each actual signed forcing is bounded by the same full sum")
        max_ratio = max(max_ratio, F(1 << A, 1) / Fcut)
        tested += 1
    # Retaining A_i >= N_i+H strengthens the reset consequence to
    # log2(5*f*h/4)>H+2/5. No floating logarithms enter the check.
    need((5 * forcing * len(highs)) ** 5 > 4 ** 5 * (1 << (5 * H + 2)),
         "changed-forcing high-letter consequence")
    vcuts = sorted((i + 1) % n for i in variable)
    for j, cut in enumerate(vcuts):
        end = vcuts[(j + 1) % len(vcuts)]
        A = sum(rotated(gamma, cut, (end - cut) % n or n))
        values = [W[cut + row * n] for row in range(k)]
        need(all((w - values[0]) % (1 << (A + 1)) == 0 for w in values),
             "all-copy spacing through the next variable flag column")
        need(max(values) - min(values) >= (k - 1) * (1 << (A + 1)),
             "variable-column ordinary packing")
        Fcut = F(forcing * (B - 1) * numerator(rotated(gamma, cut)), X)
        need(1 << A <= C * Fcut, "variable-column full forcing bound")
    need((5 * forcing * len(variable)) ** 5 > 4 ** 5 * (1 << (5 * H + 2)),
         "mandatory-cost bound for variable columns")
    need(len(variable) <= len(rev) and len(variable) <= k * len(highs) - len(rev),
         "each variable column consumes a one and a zero flag")
    grouped = 0
    peaks = 0
    mean_valuations = 0
    mean_cylinders = 0
    if k == 2:
        differ = [i for i in highs if (i in rev) != (i + n in rev)]
        need(len(differ) % 2 == 1, "odd number of differing columns")
        dcuts = sorted((i + 1) % n for i in differ)
        for j, cut in enumerate(dcuts):
            end = dcuts[(j + 1) % len(dcuts)]
            word = rotated(gamma, cut, (end - cut) % n or n)
            A = sum(word)
            dw = abs(W[cut] - W[cut + n])
            need(dw and int(dw) & -int(dw) == 1 << (A + 1), "exact first-difference group valuation")
            Fcut = F(forcing * (B - 1) * numerator(rotated(gamma, cut)), X)
            need(1 << A <= C * Fcut, "same full W bound for differing-column groups")
            prev = dcuts[(j - 1) % len(dcuts)]
            Nprev = (cut - prev) % n or n
            after = dcuts[(j + 2) % len(dcuts)]
            Anext = sum(rotated(gamma, end, (after - end) % n or n))
            wa, wb = W[cut], W[cut + n]
            wa1 = W[(cut + len(word)) % (2 * n)]
            wb1 = W[(cut + len(word) + n) % (2 * n)]
            gain = F(3 ** len(word), 1 << A)
            sign = (-1) ** sum((cut + v) % (2 * n) in rev for v in range(len(word)))
            offset = wa1 - sign * gain * wa
            kap = F(forcing * (B - 1) * numerator(word), 1 << A)
            need(wb1 == -sign * gain * wb - offset, "opposite final flag gives opposite full affine return")
            need(wa1 + wb1 == sign * gain * (wa - wb), "pair mean gets the homogeneous difference")
            need(abs(offset) <= kap, "actual signed group forcing")
            need(abs(wa + wb) >= 2 * 3 ** Nprev, "incoming ternary spacing at a differing cut")
            p0 = (wa - wb) * (wa + wb)
            p1 = (wa1 - wb1) * (wa1 + wb1)
            need(p0 != 0 and p1 != 0, "ordinary grid and primitive distinctness prohibit zero products")
            if p0 * p1 < 0:
                need(kap > (1 << Anext) and kap > gain * 3 ** Nprev,
                     "an absolute-order exchange forces both local peak inequalities")
                need(abs(wa1 - wb1) < 2 * abs(offset), "exchange consumes actual forcing")
                if not any((cut + v) % (2 * n) in rev for v in range(len(word) - 1)):
                    vin = (wa + wb) / 2
                    uu = abs(wa1 - wb1) / (1 << (Anext + 1))
                    vv = vin / (3 ** Nprev)
                    need(uu.denominator == vv.denominator == 1 and uu > 0 and vv > 0
                         and int(uu) % 2 == int(vv) % 2 == 1, "same-source positive odd mean-cylinder units")
                    need(forcing * (B - 1) * numerator(word) ==
                         3 ** (len(word) + Nprev) * vv + (1 << (A + Anext)) * uu,
                         "full coupled next-block mean cylinder")
                    mean_cylinders += 1
                peaks += 1
            # At the final differing flag the odd mean's true valuation has
            # the next grouped exponent total in addition to the old letter.
            idx = (cut + len(word) - 1) % (2 * n)
            avg = (W[idx] + W[(idx + n) % (2 * n)]) / 2
            need(avg.denominator == 1 and int(avg) % 2 == 1, "ordinary odd mean")
            num = int(3 * avg - forcing * (B - 1))
            val = (abs(num) & -abs(num)).bit_length() - 1
            need(val == word[-1] + Anext and val >= 2 * H + 2,
                 "exact extra valuation of the same-source mean")
            mean_valuations += 1
            grouped += 1
        need(peaks % 2 == 1, "one primitive sum period swaps the two rows")
        need((5 * forcing * len(differ)) ** 5 > 4 ** 5 * (1 << (5 * H + 2)),
             "changed-forcing differing-column consequence")
    # Higher flag windows, including the wrap when q does not divide h.
    # Work over v=q/gcd(q,h) copies of gamma, partitioned into q-high blocks.
    # The k original ordinary copies, not v artificial copies, supply spacing.
    window_groups = 0
    max_q = (k - 1).bit_length()
    for q in range(1, max_q + 1):
        need(k > 1 << (q - 1), "enough original copies for this flag window")
        g = gcd(len(highs), q)
        v, m = q // g, len(highs) // g
        start = 0
        Gsum = sum(G ** j for j in range(v))
        for _ in range(m):
            letters = []
            slots = []
            while len(slots) < q:
                idx = start + len(letters)
                a = gamma[idx % n]
                letters.append(a)
                if a > H:
                    slots.append(idx)
            A, N = sum(letters), len(letters)
            need(A >= N + q * H, "all q high letters contribute their mandatory excess")
            buckets = {}
            for j in range(k):
                tag = tuple((slot + j * n) % (n * k) in rev for slot in slots[:-1])
                buckets.setdefault(tag, []).append(j)
            largest = max(buckets.values(), key=len)
            need(len(largest) >= (k + (1 << (q - 1)) - 1) // (1 << (q - 1)), "tag class size")
            pair = largest[:2]
            w1 = W[(start + pair[0] * n) % (n * k)]
            w2 = W[(start + pair[1] * n) % (n * k)]
            need(w1 != w2 and (w1 - w2) % (1 << (A + 1)) == 0,
                 "matching actual prefix flags give the whole q-window spacing")
            Fone = F(forcing * (B - 1) * numerator(rotated(gamma, start)), X)
            Flong = F(forcing * (B - 1) * numerator(rotated(gamma, start, v * n)), X ** v)
            need(Flong == Fone * Gsum and Flong >= Fone, "same exact positive forcing over the unfolded period")
            need((1 << A) < (1 << q) * Flong, "q-window bound from the original antiperiodic W closure")
            start += N
            window_groups += 1
        need(start == v * n, "q-high groups cover the exact unfolded period")
        need((forcing * m) ** 5 > (1 << (5 * q * (H - 1) + 2)),
             "uniform count hierarchy with explicit changed forcing")
    variable_window_groups = 0
    for q in range(1, max_q + 1):
        g = gcd(len(variable), q)
        v, m = q // g, len(variable) // g
        start = vcuts[0]
        origin = start
        for _ in range(m):
            slots = []
            letters = []
            while len(slots) < q:
                idx = start + len(letters)
                letters.append(gamma[idx % n])
                if idx % n in variable:
                    slots.append(idx)
            A, N = sum(letters), len(letters)
            need(A >= N + q * H, "q variable columns force qH excess")
            buckets = {}
            for row in range(k):
                tag = tuple((slot + row * n) % (n * k) in rev for slot in slots[:-1])
                buckets.setdefault(tag, []).append(row)
            largest = max(buckets.values(), key=len)
            p = len(largest)
            need(p >= 2 and k <= (1 << q) * (p - 1), "all-copy/tag-class cancellation of k")
            values = [W[(start + row * n) % (n * k)] for row in largest]
            need(len(set(values)) == p and all((w - values[0]) % (1 << (A + 1)) == 0 for w in values),
                 "complete variable-tag class ordinary spacing")
            Fone = F(forcing * (B - 1) * numerator(rotated(gamma, start)), X)
            Flong = Fone * sum(G ** j for j in range(v))
            need(1 << A <= geom * Fone / (p - 1) < (1 << q) * Flong,
                 "variable-column hierarchy uses actual full W")
            start += N
            variable_window_groups += 1
        need(start == origin + v * n, "variable groups cover the unfolded period")
        need((forcing * m) ** 5 > (1 << (5 * q * (H - 1) + 2)),
             "uniform variable-column count hierarchy")
    return dict(k=k, H=H, h=len(highs), f=forcing, cuts=tested, groups=grouped,
                variable_columns=len(variable), variable_window_groups=variable_window_groups,
                absolute_order_exchanges=peaks, exact_mean_valuations=mean_valuations,
                coupled_mean_cylinders=mean_cylinders,
                window_groups=window_groups, max_spacing_over_full_forcing=str(max_ratio))


def main():
    rng = random.Random(234949)
    rows = []
    for k in range(2, 9):
        for _ in range(30):
            H = rng.randrange(1, 7)
            n = rng.randrange(4, 16)
            gamma = [rng.randrange(1, H + 4) for _ in range(n)]
            gamma[-1] = H + 1
            if period(gamma) != n or (1 << sum(gamma)) <= 3 ** n:
                continue
            choices = [j * n + i for j in range(k) for i, a in enumerate(gamma) if a > H]
            r = rng.randrange(1, len(choices) + 1, 2)
            rev = set(rng.sample(choices[:-1], r - 1)) | {k * n - 1}
            row = inspect(H, gamma, k, rev)
            if row is not None:
                rows.append(row)
    # The literal forcing-25 countercontrol to unqualified contraction has
    # gamma=(2), H=1, k=2. Reconstruct its two possible placements exactly.
    control = inspect(1, [2], 2, {1})
    need(control is not None and control['f'] == 25, "retained forcing-25 graph cycle")
    rows.append(control)
    # Pure antiperiodic scalar tests, independent of the source generator.
    scalar = 0
    for k in range(2, 81):
        for den in (11, 101):
            for num in (1, den // 2, den - 1):
                G = F(num, den)
                geom = sum(G ** j for j in range(k)) / (1 + G ** k)
                need(geom / (k - 1) < F(5, 4), "exact resolvent/packing constant")
                if k >= 3:
                    need(geom / (k - 1) <= 1, "uniform k>=3 bound")
                scalar += 1
    # The strengthened reset lemma on independent rational envelopes. The
    # abstract version permits any 1<lambda<=8/5 with total gain below one;
    # lambda=3/2,19/12,8/5 surround the intended log2(3) value.
    reset_cases = 0
    for H in (1, 2, 5, 20, 40):
        for m in (1, 2, 3, 5, 10, 20, 40):
            for lam in (F(3, 2), F(19, 12), F(8, 5)):
                for _ in range(5):
                    N = [rng.randrange(1, 5 * H + 1) for _ in range(m)]
                    A = [v + H + rng.randrange(0, 4 * H + 1) for v in N]
                    if sum(A) <= lam * sum(N):
                        A[0] += int(lam * sum(N) - sum(A)) + 1
                    T = []
                    for cut in range(m):
                        terms = []
                        for j in range(m):
                            term = F(3, 8) * lam * N[j]
                            v = (j + 1) % m
                            while v != cut:
                                term += lam * N[v] - A[v]
                                v = (v + 1) % m
                            terms.append(term)
                        T.append(max(terms))
                    need(all(T[(i + 1) % m] == max(T[i] + lam * N[i] - A[i], F(3, 8) * lam * N[i])
                             for i in range(m)), "exact reset recurrence")
                    Lmin = max(F(a) - t for a, t in zip(A, T))
                    need(Lmin >= H + F(2, 5), "mandatory excess-cost reset bound")
                    reset_cases += 1
    # First tests of the two exceptional ordinary normal-prefix families.
    # Only prefix oddness and a positive mean below c are assumed. At a
    # crossing, these prefixes cannot be long enough to supply a peak.
    exceptional = 0
    for H in range(1, 13):
        c = (1 << H) - 1
        for initial in range(1, c, 2):
            for N in range(1, H + 4):
                families = [[1] * (N - 1)]
                if N >= 2:
                    families.append([1] * (N - 2) + [2])
                for prefix in families:
                    V = initial
                    valid = True
                    for a in prefix:
                        num = 3 * V - c
                        if num == 0 or (abs(num) & -abs(num)) != (1 << a):
                            valid = False
                            break
                        V = num // (1 << a)
                    if not valid or 3 * V - c >= 0:
                        continue
                    need(N <= H, "exceptional mean-crossing prefix length")
                    word = prefix + [H + 1]
                    rho = numerator(word)
                    need(rho < 3 ** N, "the two exceptional numerator families")
                    kap = F(c * rho, 1 << sum(word))
                    need(kap < F(3, 2) ** N < (1 << H),
                         "forcing-one exceptional core cannot pay the next ordinary spacing")
                    exceptional += 1
    balanced = 0
    for N in (71, 72):
        for Nnext in (71, 72):
            H = 42
            word = [1] * (N - 1) + [H + 1]
            kap = F(((1 << H) - 1) * numerator(word), 1 << sum(word))
            need(kap < (1 << 43) < (1 << (Nnext + H)),
                 "all repetition counts of the balanced two-copy group profile are excluded by the exchange peak")
            balanced += 1
    # Exact integer thresholds, using fifth powers.
    thresholds = []
    for H in (21, 31, 35, 37, 40, 41, 42, 44, 64, 100):
        lo, hi = 0, 2 << H
        target = 4 ** 5 * (1 << (5 * H + 2))
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if (5 * mid) ** 5 > target:
                hi = mid
            else:
                lo = mid
        need((5 * lo) ** 5 <= target < (5 * hi) ** 5, "least admissible high count")
        need(hi > (1 << H), "uniform high count exceeds the entire height modulus")
        thresholds.append(dict(H=H, h_at_least=hi, period_n_at_least=H * hi + 1))
    out = dict(ordinary_changed_forcing_sources=len(rows),
               cuts=sum(x['cuts'] for x in rows),
               differing_column_groups=sum(x['groups'] for x in rows),
               q_window_groups=sum(x['window_groups'] for x in rows),
               variable_column_groups=sum(x['variable_columns'] for x in rows),
               variable_q_window_groups=sum(x['variable_window_groups'] for x in rows),
               absolute_order_exchanges=sum(x['absolute_order_exchanges'] for x in rows),
               exact_mean_valuations=sum(x['exact_mean_valuations'] for x in rows),
               coupled_mean_cylinders=sum(x['coupled_mean_cylinders'] for x in rows),
               exceptional_normal_prefix_tests=exceptional,
               balanced_group_transitions=balanced,
               scalar_resolvent_tests=scalar,
               reset_envelope_tests=reset_cases,
               by_k={k: sum(x['k'] == k for x in rows) for k in range(2, 9)},
               forcing_25_control=control, thresholds=thresholds,
               standing="author exact tests; forcing-one theorem conditional on its stated full-source premises")
    return out


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))

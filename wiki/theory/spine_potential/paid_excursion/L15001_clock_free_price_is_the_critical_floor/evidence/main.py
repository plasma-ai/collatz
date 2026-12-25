"""Check the steps of the proof of L15001 on every start up to a bound.

L15001 says that the live-time coefficient price L9002 implies the same
polynomial price at every time, with the constant C_1 = exp(K/3) of
L3924, and that this price is equivalent to the linear floor of the even
steps at c_0 = 1 - log_3 2 and to a polynomial excursion bound. The
statements are universal, so no instance of them is tested. The program
tests the steps of the proof on every start n <= N (N = 20000; 1000
with --quick) and every time t up to the first repeat plus two laps of
the cycle reached:

- the constants: 465 < K < 466 and 10^67 < C_1 < 10^68;
- the cycle reduction: the lap factor 3^h/2^p of the cycle is below 1,
  with the product identity, and x_t = x_t', lambda_t <= lambda_t';
- the last-minimum split: lambda_s <= 1, t' - s is a live time of x_s
  (its own first dip is computed from x_s), and the coefficients
  multiply, lambda_t' = lambda_s * lambda_(t'-s)(x_s);
- the bound of L3924, x_t <= C_1 n lambda_t at every t before the
  first repeat (the split time s is one of them), in the sharper form
  n lambda_t <= x_t <= (4/3) n lambda_t that holds on these starts;
- the shifted inequality (n + 1) lambda_t <= x_t + 1 for every t;
- the bit-length facts n + 1 <= 2^b(n) <= 2n for n <= 2^20;
- the constant transfers on the finite data, with exact rational
  arithmetic, at A = 1 and A = 2, with 4/3 in place of C_1, and a
  control: with the same constant, the exponent A in place of A + 1
  does not suffice on the data;
- the transfer from the floor back to the price at alpha B = 1 and 2,
  with the constant 9^B = 4^(alpha B), and a control with 2^(alpha B);
- witness pins: the largest lambda_t(n)/(n + 1) is 3^33/(2^45 * 28),
  at n = 27, t = 45; the largest lambda_u(m)/(m + 1) at a live time u
  of an orbit value m is the same number, only at m = 27, u = 45; and
  the ratio 4/3 is attained at n = 1, t = 1.

Arithmetic is exact: Python integers and fractions.Fraction. Run from
the repository root with the repository environment; the full run takes
under a minute, the quick run about a second.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

FOUR_THIRDS = Fraction(4, 3)


def T(x: int) -> int:
    """Apply the shortcut map."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def ln_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Bound ln x for x >= 1 by a positive series and a geometric tail."""
    y = (x - 1) / (x + 1)
    partial = 2 * sum((y**k / k for k in range(1, 81, 2)), Fraction(0))
    return partial, partial + 2 * y**81 / (81 * (1 - y * y))


class Live:
    """First dip and live odd counts of each start, computed on demand."""

    def __init__(self: Live, cap: int) -> None:
        """Set the step cap that a first dip must not exceed."""
        self.cap = cap
        self.odd: dict[int, list[int]] = {}

    def counts(self: Live, m: int) -> list[int]:
        """Return [O_0(m), ..., O_sigma(m)(m)], ending at the first dip."""
        if m not in self.odd:
            counts = [0]
            x, u = m, 0
            while True:
                counts.append(counts[-1] + (x & 1))
                u += 1
                x = T(x)
                if u > self.cap:
                    raise ValueError(f'No coefficient dip for {m} within {self.cap} steps')
                if 3 ** counts[-1] < 2**u:
                    break
            self.odd[m] = counts
        return self.odd[m]


def main() -> int:
    """Run the checks and return the exit code."""
    args = evidence_parser('Check the steps of the proof of L15001.').parse_args()
    n_max = 1000 if args.quick else 20000
    checker = Checker()

    # constants: 465 < K < 466 with K = 8/(1 - 2^(-1/40)), and
    # 10^67 < exp(155) < C_1 < exp(466/3) < 10^68
    lo, hi = 1 - Fraction(8, 465), 1 - Fraction(8, 466)
    checker.check('465 < K < 466', lo**40 < Fraction(1, 2) < hi**40)
    ln10_lo, ln10_hi = ln_bounds(Fraction(10))
    checker.check('C_1 < exp(466/3) < 10^68', Fraction(466, 3) < 68 * ln10_lo)
    checker.check('C_1 > exp(155) > 10^67', Fraction(155) > 67 * ln10_hi)

    # bit-length facts used in the transfers between (ii) and (iii)
    bits_ok = all(n + 1 <= 2 ** n.bit_length() <= 2 * n for n in range(1, 2**20 + 1))
    checker.check('n + 1 <= 2^b(n) <= 2n for n <= 2^20', bits_ok)

    live = Live(cap=10**5)
    cycle_ok = reduce_ok = split_ok = dip_ok = mult_ok = size_ok = shift_ok = True
    first_bad: dict[str, tuple[int, int]] = {}
    # data for the constant transfers: per start the largest lambda_t and
    # the largest x_t + 1, both over all checked times
    lam_max: dict[int, tuple[int, int]] = {}
    top: dict[int, int] = {}
    starts_seen: set[int] = set()
    ratio_max, ratio_arg = Fraction(0), (0, 0)

    for n in range(1, n_max + 1):
        # orbit up to the first repeat: x_0, ..., x_(rho-1) are distinct
        xs, index = [n], {n: 0}
        while (y := T(xs[-1])) not in index:
            index[y] = len(xs)
            xs.append(y)
        rho, mu = len(xs), index[y]
        p = rho - mu
        starts_seen.update(xs)
        # extend by two laps, applying T at each step, and form the odd
        # counts O_t
        ext = list(xs)
        for _ in range(2 * p + 1):
            ext.append(T(ext[-1]))
        odd = [0]
        for x in ext:
            odd.append(odd[-1] + (x & 1))

        # the lap factor 3^h/2^p is below 1, with the product identity
        h = odd[rho] - odd[mu]
        prod = Fraction(1)
        for x in xs[mu:]:
            if x & 1:
                prod *= 1 + Fraction(1, 3 * x)
        if not (h >= 1 and 3**h < 2**p and Fraction(2**p, 3**h) == prod):
            cycle_ok = False
            first_bad.setdefault('cycle', (n, rho))

        # last minimizer s(t') over [0, t'] for every t' < rho
        last_min, s = [], 0
        for v in range(rho):
            if 3 ** odd[v] * 2**s <= 3 ** odd[s] * 2**v:
                s = v
            last_min.append(s)

        best = (1, 1)
        for t in range(len(ext)):
            x_t = ext[t]
            # cycle reduction to t' < rho
            tp = t if t < rho else mu + (t - mu) % p
            if not (x_t == ext[tp] and 3 ** odd[t] * 2**tp <= 3 ** odd[tp] * 2**t):
                reduce_ok = False
                first_bad.setdefault('reduce', (n, t))
            # the split at the last minimum of [0, t']
            s = last_min[tp]
            x_s = ext[s]
            if 3 ** odd[s] > 2**s:
                split_ok = False
                first_bad.setdefault('split', (n, t))
            counts = live.counts(x_s)
            sigma = len(counts) - 1
            if tp - s >= sigma:
                dip_ok = False
                first_bad.setdefault('dip', (n, t))
            elif odd[tp] != odd[s] + counts[tp - s]:
                mult_ok = False
                first_bad.setdefault('mult', (n, t))
            # the bound of L3924 at every t < rho (the split s is one of
            # them), with 4/3 in place of C_1
            if t < rho:
                ratio = Fraction(x_t * 2**t, n * 3 ** odd[t])
                if ratio > ratio_max:
                    ratio_max, ratio_arg = ratio, (n, t)
                if not (1 <= ratio <= FOUR_THIRDS):
                    size_ok = False
                    first_bad.setdefault('size', (n, t))
            # the shifted inequality (n + 1) lambda_t <= x_t + 1
            if (n + 1) * 3 ** odd[t] > (x_t + 1) * 2**t:
                shift_ok = False
                first_bad.setdefault('shift', (n, t))
            if 3 ** odd[t] * best[1] > best[0] * 2**t:
                best = (3 ** odd[t], 2**t)
        lam_max[n] = best
        top[n] = max(ext) + 1

    def detail(key: str) -> str:
        return f'first failure at (n, t) = {first_bad[key]}' if key in first_bad else ''

    checker.check(
        'cycle lap factor below 1, product identity', cycle_ok, detail('cycle')
    )
    checker.check("x_t = x_t' and lambda_t <= lambda_t'", reduce_ok, detail('reduce'))
    checker.check('lambda_s <= 1 at the last minimum', split_ok, detail('split'))
    checker.check("t' - s is a live time of x_s", dip_ok, detail('dip'))
    checker.check("lambda_t' = lambda_s lambda_(t'-s)(x_s)", mult_ok, detail('mult'))
    checker.check(
        'n lambda_t <= x_t <= (4/3) n lambda_t for t < rho', size_ok, detail('size')
    )
    checker.check('(n + 1) lambda_t <= x_t + 1', shift_ok, detail('shift'))
    checker.check(
        'pin: ratio 4/3 attained at n = 1, t = 1',
        ratio_max == FOUR_THIRDS and ratio_arg == (1, 1),
    )

    # empirical constants: Cp[A] = max lambda_t(n)/(n+1)^A over n <= N and
    # all t; Cl[A] = max lambda_u(m)/(m+1)^A over every orbit value m and
    # every live time u of m; Cx[g] = max (x_t + 1)/(n+1)^g
    Cp, Cl, Cx = {}, {}, {}
    Cl_args: dict[int, list[tuple[int, int]]] = {}
    for A in (1, 2, 3):
        Cp[A] = max(Fraction(a, b * (n + 1) ** A) for n, (a, b) in lam_max.items())
        Cx[A] = max(Fraction(top[n], (n + 1) ** A) for n in lam_max)
    for A in (1, 2):
        Cl[A] = Fraction(0)
        for m in starts_seen:
            counts = live.counts(m)
            for u in range(len(counts) - 1):
                ratio = Fraction(3 ** counts[u], 2**u * (m + 1) ** A)
                if ratio > Cl[A]:
                    Cl[A], Cl_args[A] = ratio, []
                if ratio == Cl[A]:
                    Cl_args[A].append((m, u))
    witness = Fraction(3**33, 2**45 * 28)
    checker.check('pin: max lambda_t(n)/(n+1) = 3^33/(2^45*28)', Cp[1] == witness)
    checker.check('pin: attained at n = 27, t = 45', lam_max[27] == (3**33, 2**45))
    checker.check('pin: max live lambda_u(m)/(m+1) is the same', Cl[1] == witness)
    checker.check('pin: only at m = 27, u = 45', Cl_args[1] == [(27, 45)])

    for A in (1, 2):
        # (i) => (ii) on the data, with 4/3 in place of C_1
        checker.check(f'A={A}: Cp <= Cl (4/3)^A', Cp[A] <= Cl[A] * FOUR_THIRDS**A)
        # (ii) => (iii): lambda_t <= 2^(M (1 + b(n))), 2^M = max(Cp, 2^A)
        base = max(Cp[A], Fraction(2**A))
        floor_ok = all(
            Fraction(a, b) <= base ** (1 + n.bit_length())
            for n, (a, b) in lam_max.items()
        )
        checker.check(f'A={A}: floor at c_0 with B = max(log2 Cp, A)/alpha', floor_ok)
        # (ii) => (iv): x_t + 1 <= ((4/3) Cp + 1)(n + 1)^(A + 1)
        checker.check(
            f'A={A}: excursion exponent A + 1', Cx[A + 1] <= FOUR_THIRDS * Cp[A] + 1
        )
        # control: exponent A alone does not suffice on the data
        checker.check(
            f'A={A}: control, exponent A fails', Cx[A] > FOUR_THIRDS * Cp[A] + 1
        )
    for M in (1, 2):
        # (iii) => (ii) at alpha B = M, where 9^B = 4^M:
        # 2^(M (1 + b(n))) <= 4^M (n + 1)^M
        power_ok = all(
            2 ** (M * (1 + n.bit_length())) <= 4**M * (n + 1) ** M for n in lam_max
        )
        checker.check(f'alpha B={M}: 2^(M(1+b(n))) <= 9^B (n+1)^M', power_ok)
        # control: 2^M in place of 9^B = 4^M does not suffice
        power_bad = any(
            2 ** (M * (1 + n.bit_length())) > 2**M * (n + 1) ** M for n in lam_max
        )
        checker.check(f'alpha B={M}: control, 2^M in place of 9^B fails', power_bad)
    # at alpha B = 2 the floor holds on the data, and so does the price
    floor_ok = all(a <= b * 4 ** (1 + n.bit_length()) for n, (a, b) in lam_max.items())
    checker.check('alpha B=2: the floor holds on the data', floor_ok)
    checker.check('alpha B=2: Cp(2) <= 9^B = 16', Cp[2] <= 16)
    for g in (2, 3):
        # (iv) => (ii): Cp at exponent g - 1 is at most Cx at exponent g
        checker.check(f'gamma={g}: Cp(gamma - 1) <= Cx(gamma)', Cp[g - 1] <= Cx[g])

    print(f'starts {n_max}, orbit values {len(starts_seen)}')
    print(f'Cp(1) and Cl(1), rounded: {float(Cp[1]):.4f}, {float(Cl[1]):.4f}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())

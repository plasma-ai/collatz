"""TIF* on the eventually-periodic word class -- the lead's checker.

For a PURELY periodic word of period p with k ones, the 2-adic seed nu is a
periodic point: 2^p nu = 3^k nu + C_p, so

    nu = C_p / (2^p - 3^k) = -C_p / D,   D := 3^k - 2^p.

DIV*(w) holds iff 3^k > 2^p (checked numerically below), and then D > 0 and
C_p > 0, so nu < 0.  A 2-adic integer has finitely many nonzero binary digits
iff it is a NON-NEGATIVE rational integer (L601's card).  A negative rational
is not.  Hence nu(w) has infinitely many nonzero bits: TIF* holds outright.

For an eventually periodic word (prefix of length L, then the period), the
cylinder identity 2^L x_L = 3^{O_L} nu + C_L with x_L = -C_p/D gives

    nu = -(2^L C_p + D C_L) / (D 3^{O_L})  <  0,

again negative.  Same conclusion.  Every check is exit-determining.
"""

from __future__ import annotations

import sys
from fractions import Fraction


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


def cyl(bits, N: int, modulus: int | None = None) -> tuple[int, int]:
    c, o = 0, 0
    for n in range(N):
        if bits(n):
            c = 3 * c + (1 << n)
            o += 1
        if modulus is not None:
            c %= modulus
    return o, c


def residue(bits, N: int) -> int:
    mod = 1 << N
    o, c = cyl(bits, N, mod)
    return (-c * pow(pow(3, o, mod), -1, mod)) % mod


def div_star_value(bits, N: int) -> Fraction:
    """P_N (1 + S_N) exactly."""
    S, O = Fraction(0), 0
    for k in range(N):
        if bits(k):
            O += 1
            S += Fraction(1 << k, 3**O)
    return Fraction(3**O, 1 << N) * (1 + S)


# --- N1(i): the periodic-point formula, verified as a 2-adic identity --------

PERIODIC_CASES = []
for p, mask in [(11, 0b11111111000), (11, 0b10101011111), (5, 0b11111),
                (7, 0b1111110), (3, 0b111), (13, 0b1111111110000)]:
    k = bin(mask).count("1")
    PERIODIC_CASES.append((p, mask, k))

bad = None
rows = []
for (p, mask, k) in PERIODIC_CASES:
    bits = lambda n, m=mask, per=p: (m >> (n % per)) & 1
    o_p, C_p = cyl(bits, p)
    assert o_p == k
    divergent = 3**k > (1 << p)
    D = 3**k - (1 << p)
    for A in (p, 2 * p, 3 * p, 60):
        mod = 1 << A
        want = (-C_p * pow(D % mod, -1, mod)) % mod if D % 2 else None
        got = residue(bits, A)
        if want is None or want != got:
            bad = (p, mask, A, want, got)
            break
    rows.append(f"p={p} k={k} div={divergent} D={D} C_p={C_p}")
    if bad:
        break
check(bad is None,
      "N1(i) purely periodic: nu(w) = -C_p/D exactly, D = 3^k - 2^p",
      "; ".join(rows) if bad is None else str(bad))

# --- N1(ii): DIV* <=> 3^k > 2^p on periodic words ---------------------------

bad = None
detail = []
for (p, mask, k) in PERIODIC_CASES:
    bits = lambda n, m=mask, per=p: (m >> (n % per)) & 1
    vals = [div_star_value(bits, N) for N in (10 * p, 20 * p, 30 * p)]
    growing = vals[0] < vals[1] < vals[2] and vals[2] > 10**6
    bounded = vals[2] < 100
    divergent = 3**k > (1 << p)
    detail.append(f"p={p},k={k}: 3^k>2^p={divergent} "
                  f"P(1+S)@30p={float(vals[2]):.3e}")
    if divergent and not growing:
        bad = ("expected growth", p, mask)
    if (not divergent) and not bounded:
        bad = ("expected boundedness", p, mask, float(vals[2]))
check(bad is None,
      "N1(ii) DIV* holds iff 3^k > 2^p on purely periodic words",
      "; ".join(detail) if bad is None else str(bad))

# --- N1(iii): nu < 0 in the divergent regime, hence infinitely many bits ----

bad = None
detail = []
for (p, mask, k) in PERIODIC_CASES:
    if 3**k <= (1 << p):
        continue
    bits = lambda n, m=mask, per=p: (m >> (n % per)) & 1
    _, C_p = cyl(bits, p)
    D = 3**k - (1 << p)
    nu = Fraction(-C_p, D)
    # a negative 2-adic integer's expansion never terminates: check the first
    # 300 bits of -C_p/D are not eventually all zero
    mod = 1 << 300
    r = (-C_p * pow(D % mod, -1, mod)) % mod
    ones_high = bin(r >> 250).count("1")
    detail.append(f"p={p},k={k}: nu={float(nu):.6f} <0, ones in bits[250,300)"
                  f"={ones_high}")
    if not (nu < 0 and ones_high > 0):
        bad = (p, mask, float(nu), ones_high)
check(bad is None,
      "N1(iii) divergent-regime periodic words have nu < 0 and a nonzero bit "
      "in every high band checked",
      "; ".join(detail) if bad is None else str(bad))

# --- N1(iv): eventually periodic, prefix + divergent period -----------------

bad = None
detail = []
for L in (1, 4, 7, 13):
    for (p, mask, k) in PERIODIC_CASES:
        if 3**k <= (1 << p):
            continue
        pre = tuple((0b1011010 >> (i % 7)) & 1 for i in range(L))
        bits = lambda n, pr=pre, m=mask, per=p, ll=L: (
            pr[n] if n < ll else (m >> ((n - ll) % per)) & 1)
        O_L, C_L = cyl(bits, L)
        _, C_p = cyl(lambda n, m=mask, per=p: (m >> (n % per)) & 1, p)
        D = 3**k - (1 << p)
        nu = Fraction(-((1 << L) * C_p + D * C_L), D * 3**O_L)
        # verify against the raw residue at several depths
        ok = True
        for A in (L + p, L + 2 * p, 80):
            mod = 1 << A
            want = (nu.numerator * pow(nu.denominator % mod, -1, mod)) % mod
            if want != residue(bits, A):
                ok = False
        if not ok or nu >= 0:
            bad = (L, p, mask, float(nu), ok)
        detail.append(f"L={L},p={p},k={k}: nu={float(nu):.6f}")
check(bad is None,
      "N1(iv) eventually periodic: nu = -(2^L C_p + D C_L)/(D 3^{O_L}) < 0, "
      "matching the raw residue at every depth checked",
      f"{len(detail)} cases, all nu < 0" if bad is None else str(bad))

# --- N1(v): the bridge lead's gcd-23 witness is OUT of the DIV* class -------

w23 = lambda n: (12 >> (n % 11)) & 1
k23 = bin(12).count("1")
v23 = [float(div_star_value(w23, N)) for N in (110, 220, 330)]
check(3**k23 < (1 << 11) and max(v23) < 100,
      "N1(v) the gcd-23 witness word fails DIV* (2 ones per 11 letters)",
      f"3^{k23} = {3**k23} < 2^11 = 2048; P(1+S) at N=110,220,330 = "
      f"{[f'{x:.4f}' for x in v23]}")


print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("RESULT PASS")

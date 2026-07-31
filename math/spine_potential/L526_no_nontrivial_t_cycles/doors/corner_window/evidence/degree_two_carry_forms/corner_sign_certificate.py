"""RESOLVE 2.14: certified corner-cell sign and window certificate,
by exact rational interval arithmetic (no floating point, no Decimal).

At the corner cell
    K = 205632218873398596256, A = 325919355854421968365
(source: the corner_window door's evidence profile,
`evidence/carry_collapse/profile.json`), certify with EXACT rational
enclosures:

  1. eps := A - K*log2(3) > 0, hence Delta = 2^A - 3^K > 0
     (the corner sign);
  2. 2^(A-74) < Delta < 2^(A-73)
     (reproduces the door's certified F4 lower bound and adds the
     matching upper bound), via Delta/2^A = 1 - exp(-eps*ln2) and the
     elementary enclosure t - t^2/2 <= 1 - e^(-t) <= t for t >= 0.

Method: ln 3 = 2*artanh(1/2), ln 2 = 2*artanh(1/3);
artanh(x) = sum_{n>=0} x^(2n+1)/(2n+1) with the exact geometric tail
bound  0 < tail_T(x) < x^(2T+3) / ((2T+3)(1-x^2)).  All bounds are
Fractions; every comparison is exact integer arithmetic.

This is method-independent of the door's certified brackets and of
CONVERGE's 80-digit Decimal computation, which it reproduces.

Controls: the truncated surrogate log2(3) ~ 1.585 REVERSES the sign
verdict (the corner margin is ~1e-22, far below the surrogate's error);
a low-precision run (T=5) leaves an enclosure too wide to decide and
the certificate must return UNDECIDED rather than a verdict.

Usage: python corner_sign_certificate.py [OUTPUT_DIR]
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

CHECKS = []


def check(name, ok, detail=None):
    CHECKS.append({"name": name, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name)


K = 205632218873398596256
A = 325919355854421968365


def artanh_interval(x, T):
    """Exact enclosure [lo, hi] of artanh(x) from T+1 series terms."""
    s = Fraction(0)
    for n in range(T + 1):
        s += x ** (2 * n + 1) / (2 * n + 1)
    tail = x ** (2 * T + 3) / ((2 * T + 3) * (1 - x * x))
    return s, s + tail


def log2_3_interval(T):
    ln3_lo, ln3_hi = (2 * v for v in artanh_interval(Fraction(1, 2), T))
    ln2_lo, ln2_hi = (2 * v for v in artanh_interval(Fraction(1, 3), T))
    return ln3_lo / ln2_hi, ln3_hi / ln2_lo, (ln2_lo, ln2_hi)


def certify(T):
    l23_lo, l23_hi, (ln2_lo, ln2_hi) = log2_3_interval(T)
    eps_lo = A - K * l23_hi
    eps_hi = A - K * l23_lo
    if eps_lo <= 0 < eps_hi:
        return {"verdict": "UNDECIDED", "eps_lo": eps_lo, "eps_hi": eps_hi}
    sign = "positive" if eps_lo > 0 else "negative"
    t_lo = eps_lo * ln2_lo
    t_hi = eps_hi * ln2_hi
    # Delta/2^A = 1 - e^(-t) with eps in [eps_lo, eps_hi], t = eps*ln2
    ratio_lo = t_lo - t_lo * t_lo / 2
    ratio_hi = t_hi
    f4_lower = ratio_lo > Fraction(1, 2 ** 74)   # Delta > 2^(A-74)
    f4_upper = ratio_hi < Fraction(1, 2 ** 73)   # Delta < 2^(A-73)
    return {
        "verdict": sign,
        "eps_lo": eps_lo,
        "eps_hi": eps_hi,
        "f4_lower": f4_lower,
        "f4_upper": f4_upper,
    }


def approx(fr, digits=6):
    """Exact-integer scientific-notation rendering of a Fraction."""
    if fr == 0:
        return "0"
    sgn = "-" if fr < 0 else ""
    fr = abs(fr)
    e = 0
    while fr >= 10:
        fr /= 10
        e += 1
    while fr < 1:
        fr *= 10
        e -= 1
    scaled = int(fr * 10 ** digits)
    return f"{sgn}{scaled / 10**digits:.{digits}f}e{e:+d}"


res = certify(T=100)
check(
    "corner sign certified: eps = A - K*log2(3) > 0, so Delta > 0",
    res["verdict"] == "positive",
    {"eps_lo": approx(res["eps_lo"]), "eps_hi": approx(res["eps_hi"]),
     "terms": 101},
)
check(
    "enclosure sharp: eps in [1.284107e-22, 1.284108e-22]",
    Fraction(1284107, 10 ** 28) < res["eps_lo"]
    and res["eps_hi"] < Fraction(1284108, 10 ** 28),
    {"eps_lo": approx(res["eps_lo"], 8), "eps_hi": approx(res["eps_hi"], 8)},
)
check(
    "F4 reproduced and sharpened: 2^(A-74) < Delta < 2^(A-73)",
    res.get("f4_lower") and res.get("f4_upper"),
    {"f4_lower": res.get("f4_lower"), "f4_upper": res.get("f4_upper")},
)

# CONTROL 1: the truncated surrogate reverses the sign verdict
surrogate = Fraction(1585, 1000)
eps_surrogate = A - K * surrogate
check(
    "CONTROL: log2(3) ~ 1.585 surrogate reverses the corner sign",
    eps_surrogate < 0 and res["verdict"] == "positive",
    {"eps_surrogate": approx(Fraction(eps_surrogate))},
)

# CONTROL 2: too few terms -> the certificate refuses (UNDECIDED), not lies
res_low = certify(T=5)
check(
    "CONTROL: T=5 precision is insufficient and the certificate says so",
    res_low["verdict"] == "UNDECIDED",
    {"eps_lo": approx(res_low["eps_lo"]), "eps_hi": approx(res_low["eps_hi"])},
)

out = Path(sys.argv[1] if len(sys.argv) > 1 else "corner_sign_out")
out.mkdir(parents=True, exist_ok=True)
failures = sum(1 for c in CHECKS if not c["pass"])
report = {"checks": CHECKS, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
(out / "report.json").write_text(json.dumps(report, indent=1, sort_keys=True))
print(f"report={out / 'report.json'}")
print(f"checks={len(CHECKS)} failures={failures}")
print(f"status={report['status']}")
sys.exit(0 if failures == 0 else 1)

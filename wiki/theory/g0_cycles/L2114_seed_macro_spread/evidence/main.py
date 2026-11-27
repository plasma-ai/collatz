"""L2114 exact constants and controls; full scope in evidence/_index.md."""

from fractions import Fraction as F
from math import comb, gcd
import json
from pathlib import Path

from tools import Checker, evidence_parser

P, Q, S, R, K = 3**12, 2**17, 3**10, 2**16, 111031013
CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def affine(word):
    p, c, q = 1, 0, 1
    for letter in word:
        a, b, d = (P, 607537, Q) if letter == "A" else (S, 70025, R)
        p, c, q = a*p, a*c+b*q, d*q
    return p, c, q


def log_bounds(x):
    z = F(x-1, x+1)
    lower = 2 * sum((z**(2*j+1) / (2*j+1) for j in range(240)), F(0))
    tail = 2*z**481 / (481*(1-z*z))
    return lower, lower + tail


def values(word):
    p, c, q = affine(word)
    start = F(c, q-p)
    result = []
    y = start
    for letter in word:
        result.append(y)
        a, b, d = affine(letter)
        y = (a*y+b)/d
    need(y == start, "rational macro closure")
    return result


def paired_macro_controls():
    words = {
        "A": ((2, 1, 2, 1, 2, 3, 1, 3, 1, 1, 2, 1),
              (1, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1)),
        "B": ((2, 1, 2, 1, 3, 1, 1, 3, 4, 1),
              (1, 1, 1, 1, 2, 2, 1, 2, 1, 1)),
    }
    for label, (first, second) in words.items():
        x, y, h = (F(8), F(1)), (F(1), F(0)), 3
        for e, f in zip(first, second):
            left, right = F(2)**max(-h, 0), F(2)**max(h, 0)
            slope = left*x[0]-right*y[0]
            offset = left*x[1]-right*y[1]
            need(slope == 0 and offset.denominator == 1,
                 "unit difference is an integer independent of light value")
            x = 3*x[0]/2**e, (3*x[1]+1)/2**e
            y = 3*y[0]/2**f, (3*y[1]+1)/2**f
            h += f-e
        p, c, q = affine(label)
        need(x == (F(p, q), F(c, q)) and y == (8*x[0], 8*x[1]+1) and h == -3,
             "paired macro returns with exchanged physical orientation")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    minimum_count = 52993280844451350647418443999010
    need((-607537*pow(P, -1, Q)) % Q == 703, "A input residue")
    need((-70025*pow(S, -1, R)) % R == 31, "B input residue")
    need(703 % R != 31, "A and B ordinary domains are disjoint")
    need(3**142 > 2**225, "positive closure forces n > 13m")
    need(7**7 < 18*6**6, "sparse-context exponential bound")
    for k in range(1, 101):
        need(sum(comb(7*k, j) for j in range(k+1)) < 18**k,
             "exact sparse context counts")
    constant = F(720*K*11**14, 14*P)
    need(constant < 2**64, "minimum upper constant")
    need((6487-288)*3**140 > 70025, "ordinary Y minimum below W minimum")
    need(14*minimum_count > 2*18**25, "spacing exponent starts at k >= 25")
    need(3**70 > 18**24, "spacing tail induction")
    need(3**(70*25) > 2**64*(2*18**26)**24, "spacing tail base")
    paired_macro_controls()

    # A real unit-forcing rational orbit is not an ordinary control.  Clear
    # its common denominator and explicitly record the changed forcing.
    word = "A"+"B"*12+"A"+"B"*14+"A"+"B"*16
    ys = values(word)
    need(len(set(ys)) == len(word), "primitive rational boundary values")
    forcing = ys[0].denominator
    integral = [forcing*y for y in ys]
    need(all(y.denominator == 1 for y in integral), "ordinary scaled control")
    r = 7
    groups = {}
    for i in range(len(word)):
        context = "".join(word[(i-r+j) % len(word)] for j in range(r))
        if context.count("A") <= 1:
            groups.setdefault(context, []).append(i)
    need(2*sum(map(len, groups.values())) > len(word),
         "more than half of windows are sparse")
    pairs = violations = 0
    for context, indices in groups.items():
        p, c, q = affine(context)
        for pos, i in enumerate(indices):
            for j in indices[pos+1:]:
                pairs += 1
                difference = integral[i]-integral[j]
                need(difference != 0 and (difference/p).denominator == 1,
                     "ordinary common-past spacing")
                need(q*difference == p*(integral[(i-r) % len(word)]-integral[(j-r) % len(word)]),
                     "same actual predecessor block")
                violations += abs(ys[i]-ys[j]) < p
    need(pairs == 297 and violations == 297, "rational unit control cannot replace integrality")
    need(max(integral)-min(integral) >= 3**70, "finite ordinary range lower bound")

    # The floor word l_i = floor((i+1)n/m)-floor(i*n/m) has the same totals
    # as the retained grouped control, but a uniformly bounded oscillation.
    asset = Path(__file__).parent / "assets/balanced_control.json"
    data = json.loads(asset.read_text())
    need(data["log_series_terms"] == 240, "declared exact logarithm precision")
    k, ell = int(data["k"]), int(data["ell"])
    m, n = k+ell, 13*k+14*ell
    total = m+n
    need(gcd(m, n) == 1 and total % 2 == 1, "primitive odd macro count")
    need(13*m < n < 14*m, "balanced runs are 13 or 14")
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    al, au = 12*l3-17*u2, 12*u3-17*l2
    bl, bu = 16*l2-10*u3, 16*u2-10*l3
    dl, du = n*bl-m*au, n*bu-m*al
    need(0 < dl < du < F(1, 100), "positive tiny total logarithmic drift")
    lower_w = F(K*S*m, 4*P*R) / du
    need(lower_w > 3**140, "balanced control exceeds ordinary minimum floor")
    need(F(R, S) / (1-2*du) < 2, "pre-A relative spread below two")
    need(F(P, Q)+F(K, Q*3**140) < 5, "intermediate A peak factor below five")
    need(10 < total**9, "balanced rational control violates the ordinary spread conclusion")
    context_k = 0
    while 2*18**(context_k+1) < total:
        context_k += 1
    need(context_k >= 1, "compressed control has repeated sparse contexts")
    upper_w = F(40*K*m, P)/dl
    need(upper_w < 3**(70*context_k),
         "balanced control is nonordinary by exact absolute spacing")
    expanding_low = 142*l3-225*u2
    need(k*expanding_low > 9*total.bit_length(),
         "grouped control exceeds the N^9 relative spread threshold")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())

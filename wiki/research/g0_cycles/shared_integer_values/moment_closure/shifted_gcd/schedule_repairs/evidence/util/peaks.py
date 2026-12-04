from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from math import gcd
from pathlib import Path
import json
rows = []
first_algebraic = None
first_ordinary = None

def physical_block(u, word, d, H):
    out = [u]
    for e in word:
        value = 3 * u + d * ((2 ** (e - 1) - 1) // (2 ** H - 1))
        require(value % 2 ** e == 0, 'value % 2 ** e == 0')
        u = value // 2 ** e
        require(u > 0, 'u > 0')
        out.append(u)
    return out
for H in range(2, 15):
    count = algebraic = ordinary = 0
    M = 2 ** H - 1
    k = H + 1
    while 3 ** k < 2 ** (k + H):
        A, B = (3 ** k, 2 ** (k + H))
        D = B - A
        inv = pow(A, -1, B)
        coeff = [3 ** (k - 1 - r) * 2 ** r for r in range(k)]
        for r in range(k):
            for s in range(r + 1, k):
                diff = coeff[r] - coeff[s]
                residue = diff * inv % B
                for d in range(1, M, 2):
                    if d % 3 == 0:
                        continue
                    count += 1
                    target = d * diff
                    a = d * residue % B
                    if a == 0 or target <= A * a:
                        continue
                    b, rem = divmod(target - A * a, B)
                    require(rem == 0, 'rem == 0')
                    if b < 1:
                        continue
                    algebraic += 1
                    require(target // A < B, 'target // A < B')
                    rec = dict(H=H, k=k, d=d, r=r, s=s, A=A, B=B, c_in=coeff[r], c_out=coeff[s], rise=a, fall=b)
                    if first_algebraic is None:
                        first_algebraic = rec.copy()
                    peak, rem = divmod(d * coeff[s] + B * b, D)
                    if rem or peak <= max(a, b):
                        continue
                    ordinary += 1
                    rec['u'] = [peak - a, peak, peak - b]

                    def word(pos):
                        return (1,) * pos + (H + 1,) + (1,) * (k - pos - 1)
                    path1 = physical_block(peak - a, word(r), d, H)
                    path2 = physical_block(peak, word(s), d, H)
                    require(path1[-1] == peak and path2[-1] == peak - b, 'path1[-1] == peak and path2[-1] == peak - b')
                    rec['words'] = [word(r), word(s)]
                    rec['physical_u'] = path1 + path2[1:]
                    rec['center_interval'] = [str(d * min(coeff)) + '/' + str(D), str(d * max(coeff)) + '/' + str(D)]
                    require(d * min(coeff) <= D * peak <= d * max(coeff), 'd * min(coeff) <= D * peak <= d * max(coeff)')
                    require(all((d * min(coeff) <= D * u <= d * max(coeff) for u in rec['u'])), "all((d * min(coeff) <= D * u <= d * max(coeff) for u in rec['u']))")
                    first_ordinary = rec
                    break
                if first_ordinary:
                    break
            if first_ordinary:
                break
        if first_ordinary:
            break
        k += 1
    row = dict(H=H, candidate_equations=count, algebraic_peaks=algebraic, ordinary_peaks=ordinary)
    rows.append(row)
    print(json.dumps(row), flush=True)
    if first_ordinary:
        break
A, B = (729, 1024)
ci, co = (1909, 156)
a = b = 1
require(ci - co == A * a + B * b, 'ci - co == A * a + B * b')
require((co + B * b) % (B - A) == 0 and (co + B * b) // (B - A) == 4, '(co + B * b) % (B - A) == 0 and (co + B * b) // (B - A) == 4')
out = dict(first_algebraic=first_algebraic, first_ordinary=first_ordinary, coverage=rows)
(Path(__file__).resolve().parents[1] / 'output' / 'peaks.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2), flush=True)

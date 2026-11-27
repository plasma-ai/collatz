"""Complete finite exceptional check for the pure-power mixed head subclass.
The retained terminal-boundary proof reduces every remaining case to this finite box.
"""
from .common import require
from .progression_return import A_TO_C, A_TO_B, WORDS, end, val
from .common import normalize
from .common import orbit, pword

def source_at_head_end(b):
    if b % 2 == 0:
        return 3 ** (b // 2 + 2) + 2
    return 3 ** ((b + 3) // 2) + 1

def main():
    exceptions = []
    rows = []
    for a in A_TO_C:
        for branch, eps, maxr in (('EE', 0, 4), ('EO', 1, 3)):
            for r in range(maxr + 1):
                for b in range(4 * r + 20):
                    den = 3 ** (r + eps)
                    num = (1 << b + 2) + 1
                    if num % den:
                        continue
                    w = num // den
                    if w % 2 == 0:
                        continue
                    m = (1 << r) * w - 1
                    if m <= 0 or m % 243 != A_TO_B[a]:
                        continue
                    n = (256 * m - A_TO_C[a]) // 243
                    if n <= 0:
                        continue
                    R = normalize(m)
                    require(R['r'] == r and R['W'][-2:] == branch and (R['u'] == 1 << b), "R['r'] == r and R['W'][-2:] == branch and (R['u'] == 1 << b)")
                    x = source_at_head_end(b)
                    require(end(9 * (1 << b) + 2, 'EO' * (b // 2) + ('E' if b % 2 else '')) == x, "end(9 * (1 << b) + 2, 'EO' * (b // 2) + ('E' if b % 2 else '')) == x")
                    rec = {'a': a, 'r': r, 'branch': branch, 'b': b, 'n': n, 'm': m, 'u': 1 << b, 'at_head_end': x, 'paid_by_end': x < n, 'below_paid_original': x < m}
                    if not x < n:
                        xs = orbit(n)
                        i = next((i for i, v in enumerate(xs) if v < n))
                        rec.update({'descent_clock': i, 'descent_value': xs[i], 'descent_word': pword(xs, i)})
                        exceptions.append(rec)
                    rows.append(rec)
    require(3 ** 26 < 2 ** 42, '3 ** 26 < 2 ** 42')
    for r in range(5, 50):
        require(3 ** (r - 1) - 2 >= 4 * r + 20, '3 ** (r - 1) - 2 >= 4 * r + 20')
    for r in range(4, 50):
        require(3 ** r - 2 >= 4 * r + 20, '3 ** r - 2 >= 4 * r + 20')
    return {'finite_box_valid_cases': len(rows), 'cases': rows, 'unpaid_at_head_end': exceptions, 'comparison_3pow26': 3 ** 26, 'comparison_2pow42': 2 ** 42}

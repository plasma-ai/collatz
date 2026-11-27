"""Binary full-contact rank with BOTH unflipped windows retained."""
from common import *

def binary_rank(rows):
    basis = {}
    for x in rows:
        while x:
            lead = x.bit_length() - 1
            if lead in basis:
                x ^= basis[lead]
            else:
                basis[lead] = x
                break
    return len(basis)

def run(k):
    T, r, c, b, h = params(k)
    mod = M.MODULI[r]
    powers = [1]
    for j in range(1, T):
        powers.append(M.mul(powers[-1], 2, mod, r))
    clean = M.signs(r, flip=False)
    trace = [(1 - x) // 2 for x in clean]

    def tr(x):
        total = 0
        for _ in range(r):
            total ^= x
            x = M.mul(x, x, mod, r)
        require(total in (0, 1), 'two_windows: total in (0, 1)')
        return total
    mask = [sum((tr(M.mul(1 << a, powers[i], mod, r)) << a for a in range(r))) for i in range(T)]
    result = []
    for s in range(0, k + 3):
        n = c - s
        early = list(range(n, c))
        late = list(range(T - s, T))
        doubled = sorted((2 * i % T for i in early + late))
        require(doubled == list(range(T - 2 * s - 1, T - 1)) if s else not doubled, 'two_windows: doubled == list(range(T - 2 * s - 1, T - 1)) if s else not doubled')
        outside = [mask[i] | 1 << r for i in early + late]
        qrows = [mask[(c + j) % T] | 1 << r for j in range(n + 1)]
        consistency = [1 << a for a in range(r)]
        parity = 0
        for j, row in enumerate(qrows):
            parity ^= row
            value = powers[-j % T]
            for a in range(r):
                if value >> a & 1:
                    consistency[a] ^= row
        small = outside + consistency + [parity]
        nullity = r + 1 - binary_rank(small)
        if s >= k + 1:
            require(binary_rank(outside) == r + 1, 'two_windows: binary_rank(outside) == r + 1')
            require(nullity == 0, 'two_windows: nullity == 0')
        full = None
        if k <= 4:
            eps = M.signs(r)
            rows = [sum(((1 - eps[i - j]) // 2 << j for j in range(n + 1))) | 1 << n + 1 for i in range(n, T)]
            rows.append((1 << n + 1) - 1)
            full = n + 2 - binary_rank(rows)
            require(full == nullity, 'two_windows: full == nullity')
        result.append({'deficit': s, 'grade': n, 'outside_rank': binary_rank(outside), 'full_binary_contact_nullity': nullity, 'direct_full_check': full})
    ans = {'k': k, 'T': T, 'minimum_grade_lower_bound': c - k, 'tests': result}
    (OUTPUT / f'press_two_windows_{k}.json').write_text(json.dumps(ans))
    print(json.dumps(ans), flush=True)

"""Exact three-residue masked zero-run chains with carry-zero steering."""
from support_checks_common import require, output_file, CHECKER
import json
import carry_chain as cc
import cyclic_support as cs

def solve_columns(columns, rhs, p):
    n = len(rhs)
    rows = [[columns[j][i] % p for j in range(n)] + [rhs[i] % p] for i in range(n)]
    for c in range(n):
        pivot = next((r for r in range(c, n) if rows[r][c]))
        rows[c], rows[pivot] = (rows[pivot], rows[c])
        inv = pow(rows[c][c], -1, p)
        rows[c] = [x * inv % p for x in rows[c]]
        for r in range(n):
            if r != c:
                scale = rows[r][c]
                rows[r] = [(x - scale * y) % p for x, y in zip(rows[r], rows[c])]
    answer = [rows[i][-1] for i in range(n)]
    require(all((sum((columns[j][i] * answer[j] for j in range(n))) % p == rhs[i] % p for i in range(n))), 'all((sum((columns[j][i] * answer[j] for j in range(n))) % p == rhs[i] % p for i in range(n)))')
    return answer

def matrix_value(word, modulus=3, accepted=1):
    a = [1] + [0] * (modulus - 1)
    h = [0] * modulus
    b = [0] * modulus
    for bit in word:
        if bit == '0':
            a = a[-1:] + a[:-1]
            h = [2 * x for x in h[-1:] + h[:-1]]
            b = b[-1:] + b[:-1]
        else:
            a, h, b = (a, a.copy(), [x + y for x, y in zip(b, h)])
    return sum(a) + b[accepted]

def build(L, N):
    Q = 9 ** L
    periods = [2 * 3 ** (2 * i - 1) for i in range(1, L + 1)]
    loops = [cc.lsb_word(((1 << P) - 1) // 9 ** i, P) for i, P in enumerate(periods, start=1)]
    counts = [(i * N + P - 1) // P for i, P in enumerate(periods, start=1)]
    initial = '1' + cc.separator(Q, (Q - 1) // 2, 0)
    pads = []
    current = 0
    for i in range(1, L + 1):
        target = 9 ** (L - i)
        pads.append(cc.separator(Q, current, target))
        current = target
    final = '1' * (Q.bit_length() + 2)

    def assemble(steering):
        parts = [initial, steering]
        for pad, loop, k in zip(pads, loops, counts):
            parts.extend([pad, loop * k])
        parts.append(final)
        return ''.join(parts)
    baseline = int(assemble('')[::-1], 2)
    rhs = [-bin(9 ** j * baseline - 1)[2:].count('0') % 3 for j in range(L + 1)]
    basis = cs.basis(L, 3, 2000)
    require(basis['rank'] == L + 1, "basis['rank'] == L + 1")
    vectors = [w['vector'] for w in basis['basis']]
    coeffs = solve_columns(vectors, rhs, 3)
    steering = ''.join((cc.lsb_word(w['u'], w['width']) * c for w, c in zip(basis['basis'], coeffs)))
    require(cc.run_word(0, Q, steering)[0] == 0, 'cc.run_word(0, Q, steering)[0] == 0')
    original = counts[0]
    for delta in (0, 1, 2):
        counts[0] = original + delta
        t = int(assemble(steering)[::-1], 2)
        if t % 3 == 0:
            break
    require(t % 3 == 0 and t & 1, 't % 3 == 0 and t & 1')
    xs = [(9 ** j * t << 9 + 3 * (L - j)) - 5 for j in range(L + 1)]
    vals = []
    for x in xs:
        word = bin(x)[2:]
        require(word.count('0') % 3 == 1, "word.count('0') % 3 == 1")
        value = 1 + sum((1 << len(r) for r in word.split('1')[1:-1]))
        if L <= 3:
            require(value == matrix_value(word), 'value == matrix_value(word)')
        vals.append(value)
    require(all((a < b for a, b in zip(vals, vals[1:]))), 'all((a < b for a, b in zip(vals, vals[1:])))')
    n = xs[0]
    for j in range(L):
        for bit in (1, 1, 0):
            require(n & 1 == bit and n % 3 != 0 and cc.guarded(n), 'n & 1 == bit and n % 3 != 0 and cc.guarded(n)')
            n = cc.T(n)
        require(n == xs[j + 1], 'n == xs[j + 1]')
    require(cc.guarded(xs[-1]) and xs[-1] % 3 != 0, 'cc.guarded(xs[-1]) and xs[-1] % 3 != 0')
    return {'L': L, 'N': N, 't_bit_length': t.bit_length(), 'periods': periods, 'loop_counts': counts, 'steering_basis': basis['basis'], 'steering_coefficients': coeffs, 'Y_log2_floor': [cc.log2_floor(v) for v in vals], 'full_matrix_replay': L <= 3}
if __name__ == '__main__':
    results = []
    for L in range(1, 5):
        result = build(L, max(500, 4 * (2 * 3 ** (2 * L - 1))))
        results.append(result)
        print(json.dumps({k: v for k, v in result.items() if k not in {'steering_basis'}}), flush=True)
    output_file('mod3_chain_results.json').write_text(json.dumps(results, indent=2) + '\n')
    raise SystemExit(CHECKER.finish())

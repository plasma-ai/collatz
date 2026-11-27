"""Exact finite kernel tests with complete source and endpoint checks; no asymptotic inference from samples."""
from kernel_common import require, original

def run():
    rows = []
    for L in (13, 17, 29):
        chi = [0] + [1 if pow(i, (L - 1) // 2, L) == 1 else -1 for i in range(1, L)]
        a = next((i for i in range(1, L) if chi[i] == -1))
        ell = [chi[i] + int(i == 0) + 2 * int(i == a) for i in range(L)]
        tape = [(1 + (-1) ** n * ell[n % L]) // 2 for n in range(3 * L - 1)]
        c = [0] * (2 * L)
        c[1] = c[L + 1] = 1
        c[0] = c[L] = -1
        require(all((sum((c[j] * tape[i + j] for j in range(2 * L))) == 0 for i in range(L))), 'all((sum((c[j] * tape[i + j] for j in range(2 * L))) == 0 for i in range(L)))')
        for p, q, r in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
            v, Z = original(p, q, r, tape)
            S = sum((c[j] * Z[j] for j in range(2 * L)))
            require(S > 0 and S % q ** L == 0, 'S > 0 and S % q ** L == 0')
            bound = (Z[0] + 1) * sum((abs(c[j]) * p ** j * q ** (2 * L - 1 - j) for j in range(2 * L)))
            require(bound > q ** (L + 2 * L - 1), 'bound > q ** (L + 2 * L - 1)')
            rows.append({'prime': L, 'row': [p, q, r], 'v0': str(v), 'digits': len(tape), 'S': str(S), 'source_bits': v.bit_length(), 'qM_divides_positive_S': True})
    transfer = []
    for H in (8, 16, 32):
        for label, m, expected in [('even', 2 ** H, 1), ('odd', 2 ** H - 1, 81)]:
            x = m
            blocks = []
            for _ in range(H // 4):
                o = 0
                for _ in range(4):
                    o += x % 2
                    x = (3 * x + 1) // 2 if x % 2 else x // 2
                blocks.append(3 ** o)
            require(all((v == expected for v in blocks)), 'all((v == expected for v in blocks))')
            transfer.append({'H': H, 'source': m, 'record': label, 'multipliers': blocks})
    res = {'paid_antiperiodic_controls': rows, 'finite_scalar_transfer_control': transfer}
    return res

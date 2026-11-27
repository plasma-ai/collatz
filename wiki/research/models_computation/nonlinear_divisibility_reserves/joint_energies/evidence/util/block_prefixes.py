"""Exact finite native block-prefix minima; no uniform conclusion."""

from __future__ import annotations


def check() -> dict[str, object]:
    """Replay every declared exact obligation for this component."""
    WORDS = ('1101110', '1110110')
    blocks = []
    for word in WORDS:
        A, B, D, r = (1, 0, 1, 0)
        for bit in map(int, word):
            if (A * r + B) // D % 2 != bit:
                r += D
            if bit:
                A, B = (3 * A, 3 * B + D)
            D *= 2
        if (A, D) != (243, 128):
            raise ArithmeticError('incorrect block multiplier')
        blocks.append({'word': word, 'A': A, 'B': B, 'D': D, 'residue': r})
    rows = [(0, 0, '')]
    A, D = (1, 1)
    levels = []
    for depth in range(1, 13):
        children = []
        inv = pow(A, -1, 128)
        for r, B, word in rows:
            if (A * r + B) % D:
                raise ArithmeticError('nonintegral prefix output')
            y = (A * r + B) // D
            for block in blocks:
                digit = (block['residue'] - y) * inv % 128
                rr = r + D * digit
                BB = 243 * B + block['B'] * D
                children.append((rr, BB, word + block['word']))
        rows = children
        A *= 243
        D *= 128
        if len({r for r, _, _ in rows}) != 2**depth:
            raise ArithmeticError('distinct parity words must give distinct residues')
        least = min(rows, key=lambda row: row[0] or D)
        r, B, word = least
        n = r or D
        x = n
        maxv = 0
        for bit in map(int, word):
            if x <= 1 or x % 2 != bit:
                raise ArithmeticError('native parity or halt guard')
            maxv = max(maxv, (x + 1 & -(x + 1)).bit_length() - 1)
            x = (3 * x + 1) // 2 if bit else x // 2
        if x != (A * n + B) // D or maxv > 3:
            raise ArithmeticError('affine block or bounded run identity')
        levels.append(
            {
                'blocks': depth,
                'prefixes': len(rows),
                'minimum_positive': n,
                'least_word': word,
                'final': x,
                'max_b1_inside_prefix': maxv,
            }
        )
    out = {
        'blocks': blocks,
        'levels': levels,
        'scope': 'Finite compatible prefixes only; GE_bin remains open.',
    }
    if [r['minimum_positive'] for r in levels[:4]] != [
        39,
        4699,
        244391,
        16339547,
    ] or levels[-1]['minimum_positive'] != 4303799675737232407719:
        raise ArithmeticError('stated finite-prefix minima')
    return out

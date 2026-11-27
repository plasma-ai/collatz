"""Finite window and prefix-residue rewrite constraints."""

from collections import Counter
from itertools import product
from .rewrites import rules, need, counts


def residue_constraints(modulus, base=3, offset=1):
    digits, all_rules = rules(base, offset)

    def scan(word, q):
        c = Counter()
        for symbol in word:
            c[(q, symbol)] += 1
            q = (
                (2 * q + (symbol == 't')) if symbol in 'ft' else base * q + int(symbol)
            ) % modulus
        return c, q

    result = []
    for rule_id, (kind, lhs, rhs) in enumerate(all_rules):
        for q in (1 % modulus,) if kind == 'B' else range(modulus):
            a, qa = scan(lhs, q)
            b, qb = scan(rhs, q)
            if kind != 'D':
                need(qa == qb, 'value-preserving contexts have the same ending state')
            else:
                a[(qa, '>')] += 1
                b[(qb, '>')] += 1
            a.subtract(b)
            result.append(
                (
                    rule_id,
                    {str(s): v for s, v in a.items() if v},
                    {'state': q, 'rule': all_rules[rule_id]},
                )
            )
    return all_rules, result


def strategy_constraints(k, base=3, offset=1, partial=False, guarded=False):
    """Normalize completely between dynamic steps: at most one nonbinary digit."""
    _, all_rules = rules(base, offset)
    if partial:
        need(base == 3 and offset == 1, 'partial model is ternary positive')
        all_rules[9] = ('D', 'ttf', 'tt')
    contexts = [''.join(p) for length in range(k) for p in product('ft', repeat=length)]
    result = []
    for r, (kind, lhs, rhs) in enumerate(all_rules):
        for left in [''] if kind == 'B' else contexts:
            for right in [''] if kind == 'D' else contexts:
                tail = right
                if guarded and kind != 'D':
                    state = int(lhs[-1])
                    for bit in right:
                        state = (2 * state + (bit == 't')) % base
                    required = (base + offset) // 2
                    if len(right) < k - 1 and state != required:
                        continue
                    if state != required:
                        # A full window admits a longer unseen suffix. Supply
                        # one explicitly, so every retained row has a genuine
                        # reachable carry configuration as its witness.
                        length = base.bit_length()
                        extension = next(
                            t
                            for t in range(1 << length)
                            if ((1 << length) * state + t) % base == required
                        )
                        tail += ''.join(
                            't' if bit == '1' else 'f'
                            for bit in f'{extension:0{length}b}'
                        )
                difference = counts(left + lhs + tail, k)
                difference.subtract(counts(left + rhs + tail, k))
                result.append(
                    (
                        r,
                        {s: v for s, v in difference.items() if v},
                        (left + lhs + tail, left + rhs + tail),
                    )
                )
    return all_rules, result

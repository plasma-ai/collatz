"""Replay literal mixed-sign images, retaining original sources and prices.

The inputs are witnesses, not cached successes or search transcripts.
The finite budget frontiers make no optimum or cofinal supply claim.
"""

from fractions import Fraction as F

from .checks import require as need
from .nested_support import CASES, bank, dot, load, setup, witness
from .words import valuation


def v3(value):
    value = F(value)
    need(value != 0, 'nonzero ternary valuation')

    def exponent(z):
        z, result = abs(z), 0
        while z % 3 == 0:
            z //= 3
            result += 1
        return result

    return exponent(value.numerator) - exponent(value.denominator)


def run():
    rows = load('integer_direction_witnesses')
    traces = {
        label: setup(label, max(row['L'] for row in rows if row['label'] == label))
        for label in {row['label'] for row in rows}
    }
    older = {
        (row['label'], row['S']): row
        for name in ('nested_positive_images', 'stage_positive_images')
        for row in load(name)
    }
    count, content_count, summaries = 0, 0, []
    for row in rows:
        label, n, T, S, L = (row[key] for key in ('label', 'n', 'T', 'S', 'L'))
        need(n == CASES[label][0] and L == T + S + 2, 'original source and endpoint')
        formal = label.startswith('L49')
        ctx = bank(traces[label], T, S, row['columns'])
        prefix = traces[label][1][L]
        residue = -prefix[1] * pow(prefix[0], -1, 2**L) % 2**L
        need(residue == row['residue'], 'tape residue')
        retained = {}
        budgets = {str(C): None for C in (4, 16, 64, 256)}
        for w in row['witnesses']:
            (A, B), price = witness(n, ctx, w)
            need(A > 0 and (B >= 0 or A > 1), 'no positive integer root')
            g = w['full_content']
            M = max(0, L - valuation(g))
            quality = F(2**M, abs(A) + abs(B))
            need(M == w['guaranteed_precision'] and quality == F(w['quality']),
                 'primitive tape precision and signed height')
            need((A * residue + B) % 2**M == 0, 'primitive tape congruence')
            need(F(price, 2**S) == F(w['normalized_price']), 'normalized literal price')
            selected = dot(ctx[1], w['q'])
            need(selected == F(w['selected']), 'selected rational value')
            need(g * (A * n + B) == 2**L * selected, 'original-source identity')
            value = A * n + B
            need(value == w['original_source_value'], 'original-source value')
            need(bool(value) == w['nonzero_at_original_source'], 'source nonvanishing flag')
            if not formal and n > 0:
                need(value != 0 and value % 2**M == 0 and quality <= n,
                     'ordinary positive integer cap')
            if selected and v3(g * A) > v3(selected):
                need(v3(g) == v3(selected) and A % 3 == 0, 'retained ternary factor')
                content_count += 1
            retained[(A, B, M)] = price
            for C in budgets:
                if price <= int(C) * 2**S:
                    budgets[C] = max(budgets[C] or F(0), quality)
            count += 1
        old = older[(label, S)]
        need(old['columns'] == row['columns'], 'same anchored support')
        for w in old['witnesses']:
            key = (*w['primitive'], w['guaranteed_precision'])
            need(key in retained and retained[key] <= w['price'], 'earlier witness retained')
        summaries.append(dict(label=label, S=S, finite_budget_best={
            C: str(q) if q is not None else None for C, q in budgets.items()
        }))
    need(len(rows) == 30 and count == 408, 'declared mixed-sign witness domain')
    return dict(banks=len(rows), witnesses=count, content_checks=content_count,
                finite_frontiers=summaries)

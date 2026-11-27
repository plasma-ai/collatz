"""Test source absorption and pay every common factor in bounded groups."""

from paths import OUT, SLOW_PATH
from checks import require
import json
import math
from fractions import Fraction

from partition_prices import actual_control, log2, outside, replay, set_partitions


def valuation2(n):
    return (n & -n).bit_length() - 1


def grouped(row, groups):
    terms = [row['first']] + row['tolls']
    values = [sum(terms[i] for i in group) for group in groups]
    content = math.gcd(*values)
    primitive = [v // content for v in values]
    coefficients = [outside(v) for v in primitive]
    point = [v // c for v, c in zip(primitive, coefficients)]
    require(math.gcd(*coefficients) == math.gcd(*point) == 1, 'primitive_repair: math.gcd(*coefficients) == math.gcd(*point) == 1')
    require(sum(c*x for c, x in zip(coefficients, point)) == row['total'] // content, "primitive_repair: sum((c * x for c, x in zip(coefficients, point))) == row['total'] // content")
    q = valuation2(content)
    clock = row['clocks'][-1] - q
    require(valuation2(sum(primitive)) == clock, 'primitive_repair: valuation2(sum(primitive)) == clock')
    source_index = next(i for i, group in enumerate(groups) if 0 in group)
    source_group = groups[source_index]
    end = max(source_group)
    gstar = outside(content)
    prefix_total = (1 << row['clocks'][end]) * row['banks'][end]
    require(gstar <= prefix_total, 'primitive_repair: gstar <= prefix_total')
    is_prefix = set(source_group) == set(range(end + 1))
    if is_prefix and end < len(row['edges']):
        require(q == row['clocks'][end], "primitive_repair: q == row['clocks'][end]")
        bank_gcd = math.gcd(outside(row['banks'][end]), outside(row['banks'][-1]))
        require(bank_gcd % gstar == 0, 'primitive_repair: bank_gcd % gstar == 0')
    unit_tolls = all(math.gcd(c, 6) == 1 for _, _, c in row['edges'])
    if unit_tolls and end < len(row['edges']):
        gaps = sorted((d for d, _, _ in row['edges'][end+1:]), reverse=True)
        cover = sum(gaps) - sum(gaps[:max(0, len(groups)-2)])
        remaining_product = math.prod(c for i, c in enumerate(coefficients) if i != source_index)
        require(remaining_product * gstar**(len(groups)-1) >= 3**cover, 'primitive_repair: remaining_product * gstar ** (len(groups) - 1) >= 3 ** cover')
    ratio = Fraction(1 << clock, math.prod(coefficients))
    report = dict(groups=groups, source_last_toll_count=end, source_is_prefix=is_prefix,
                  binary_content=q, outside_content=str(gstar), outside_content_log=log2(gstar),
                  residual_clock=clock, coefficient_height=log2(max(coefficients)),
                  point_height=log2(max(point)), primitive_precision=log2(ratio.numerator)-log2(ratio.denominator))
    return ratio, report


def all_groups(row, counts):
    out = []
    for count in counts:
        best = None
        number = 0
        maximum_content = 1
        maximum_content_witness = None
        for groups in set_partitions(list(range(len(row['edges'])+1)), count):
            result = grouped(row, groups)
            number += 1
            if maximum_content_witness is None or int(result[1]['outside_content']) > maximum_content:
                maximum_content = int(result[1]['outside_content'])
                maximum_content_witness = result[1]
            if best is None or result[0] > best[0]:
                best = result
        require(number == {2: 255, 3: 3025}[count],
                'all partitions of nine leaves into the stated number of groups')
        out.append(dict(group_count=count, tested=number, maximum_outside_content=str(maximum_content),
                        maximum_content_witness=maximum_content_witness, best=best[1]))
    return out


def cut_bound(row, cut, group_count):
    """Uniform over every partition of the tail after one prefix source group."""
    require(all(math.gcd(c, 6) == 1 for _, _, c in row['edges']), "primitive_repair: all((math.gcd(c, 6) == 1 for _, _, c in row['edges']))")
    gaps = sorted((d for d, _, _ in row['edges'][cut+1:]), reverse=True)
    covered = sum(gaps) - sum(gaps[:group_count-2])
    bank_gcd = math.gcd(outside(row['banks'][cut]), outside(row['banks'][-1]))
    remaining = row['clocks'][-1] - row['clocks'][cut]
    # Every such grouping has profit <= log2 of this exact rational.
    ratio_bound = Fraction((1 << remaining) * bank_gcd**(group_count-1), 3**covered)
    return dict(cut=cut, residual_clock=remaining, covered_ternary_clock=covered,
                bank_gcd_bits=bank_gcd.bit_length(),
                upper_is_negative=ratio_bound < 1,
                precision_upper=log2(ratio_bound.numerator)-log2(ratio_bound.denominator))


def main():
    saved = json.loads(SLOW_PATH.read_text())
    edges = [(e['D'],e['K'],int(e['C'])) for e in saved['sequence']]
    examples = [('fixed_source_floor', replay(1, edges[:8])),
                ('regular', actual_control('regular', 8)),
                ('burst', actual_control('burst', 8))]
    exhaustive = []
    for kind, row in examples:
        exhaustive.append(dict(kind=kind, N=row['clocks'][-1],
                               source_bits=row['source'].bit_length(),
                               tests=all_groups(row, (2,3))))
    profiles = []
    for size in (32,64,128,256):
        row = replay(1, edges[:size])
        for groups in (2,3,4):
            bounds = [cut_bound(row, cut, groups) for cut in range(size)]
            macroscopic = [b for b in bounds if b['residual_clock'] * 4 >= row['clocks'][-1]]
            if size >= 128:
                require(all(b['upper_is_negative'] for b in macroscopic), "primitive_repair: all((b['upper_is_negative'] for b in macroscopic))")
            profiles.append(dict(kind='fixed_source_floor', edges=size, groups=groups,
                                 N=row['clocks'][-1],
                                 max_bank_gcd_bits=max(b['bank_gcd_bits'] for b in bounds),
                                 best_bound=max(bounds,key=lambda b:b['precision_upper']),
                                 best_with_quarter_clock=max(macroscopic,key=lambda b:b['precision_upper'])))
    # The very large finite sources are charged and never identified across sizes.
    for kind in ('regular','burst'):
        row = actual_control(kind, 32)
        max_gcd_bits = max(math.gcd(outside(m),outside(row['banks'][-1])).bit_length()
                           for m in row['banks'][:-1])
        profiles.append(dict(kind=kind, edges=32, N=row['clocks'][-1],
                             source_bits=row['source'].bit_length(), max_bank_gcd_bits=max_gcd_bits))
    report = dict(exhaustive_primitive_groups=exhaustive, prefix_content_profiles=profiles)
    (OUT/'primitive_results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)


if __name__ == '__main__':
    main()

"""Two signed aggregates: bounded integer matrix, complete primitive prices."""

from paths import OUT, SLOW_PATH
from checks import require
import itertools
import json
import math
from fractions import Fraction

from partition_prices import actual_control, outside, replay, log2
from primitive_repair import valuation2


def check(row):
    terms = [row['first']] + row['tolls']
    total = row['total']
    clock = row['clocks'][-1]
    best = None
    useful_best = None
    tests = zeros = 0
    maximum_gstar = 1
    useful_maximum_gstar = 1
    for source_coefficient in (-1,0):
        for tail in itertools.product((-1,0,1,2), repeat=len(row['edges'])):
            matrix_row = (source_coefficient,) + tail
            y = sum(c*t for c,t in zip(matrix_row,terms))
            z = total-y
            # The other matrix row is 1-c, so each original leaf is retained.
            if y == 0 or z == 0:
                zeros += 1
                continue
            tests += 1
            require(abs(y) <= 2*total and abs(z) <= 2*total, 'signed_repair: abs(y) <= 2 * total and abs(z) <= 2 * total')
            content = math.gcd(y,z)
            p0,p1 = y//content,z//content
            a0,a1 = outside(p0),outside(p1)
            q = valuation2(content)
            residual = clock-q
            require(residual >= 0 and valuation2(p0+p1) == residual, 'signed_repair: residual >= 0 and valuation2(p0 + p1) == residual')
            require(math.gcd(a0,a1) == 1, 'signed_repair: math.gcd(a0, a1) == 1')
            gstar = outside(content)
            maximum_gstar = max(maximum_gstar,gstar)
            useful = 4*residual >= clock
            if useful:
                useful_maximum_gstar = max(useful_maximum_gstar,gstar)
            score = Fraction(1 << residual, a0*a1)
            improves_any = best is None or score > best[0]
            improves_useful = useful and (useful_best is None or score > useful_best[0])
            if improves_any or improves_useful:
                x0,x1 = abs(p0)//a0,abs(p1)//a1
                require(math.gcd(x0,x1) == 1, 'signed_repair: math.gcd(x0, x1) == 1')
                require((a0 if p0>0 else -a0)*x0+(a1 if p1>0 else -a1)*x1 == total//content, 'signed_repair: (a0 if p0 > 0 else -a0) * x0 + (a1 if p1 > 0 else -a1) * x1 == total // content')
                report = dict(matrix_row=matrix_row, binary_content=q,
                              outside_content=str(gstar),residual_clock=residual,
                              coefficient_height=log2(max(a0,a1)),
                              point_height=log2(max(x0,x1)),
                              normalized_integer_height=log2(max(abs(p0),abs(p1))),
                              primitive_precision=log2(score.numerator)-log2(score.denominator))
                if improves_any:
                    best = score,report
                if improves_useful:
                    useful_best = score,report
    require(tests + zeros == 2 * 4 ** len(row['edges']),
            'complete signed two-row matrix box modulo swapping rows')
    require(tests == 131071 and zeros == 1,
            'nine-leaf control has one excluded zero image in the matrix box')
    require(useful_best[0] < 1, 'signed_repair: useful_best[0] < 1')
    return dict(N=clock,source_bits=row['source'].bit_length(),tested=tests,
                excluded_zero_images=zeros,input_matrix_height_upper=1,
                maximum_outside_content=str(maximum_gstar),best=best[1],
                maximum_content_with_quarter_clock=str(useful_maximum_gstar),
                best_with_quarter_clock=useful_best[1])


saved = json.loads(SLOW_PATH.read_text())
edges = [(e['D'],e['K'],int(e['C'])) for e in saved['sequence'][:8]]
rows=[]
for kind,row in [('fixed_source_floor',replay(1,edges)),
                 ('regular',actual_control('regular',8)),
                 ('burst',actual_control('burst',8))]:
    result=dict(kind=kind,**check(row))
    rows.append(result)
    print(json.dumps(result),flush=True)
(OUT/'signed_results.json').write_text(json.dumps(rows,indent=2)+'\n')

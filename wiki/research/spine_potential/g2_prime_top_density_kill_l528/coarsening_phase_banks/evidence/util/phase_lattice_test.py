"""First test of smooth target amplification in the exact adjacent phase model.

Interior and one-unit even-boundary initial profiles are distinguished. These
are exact finite phase matrices, not realized divergent ordinary histories.
"""

import json
from collections import Counter
from fractions import Fraction as Q
from .common import output_path

from flint import fmpz_mat

from .multithreshold_test import kernel, phase_rows, rational_level
from .multijump_test import need


def profile(palette,z,even_boundary=False):
    previous=2*z-1 if even_boundary else 2*z
    return {a:dict(Op=[-rational_level(previous,a),-rational_level(z,a)]) for a in palette}


def coverage(cuts):
    minimum=min(right/left for left,right in zip(cuts,cuts[1:]))
    points=[Q(1)]
    current=Q(1)
    for size in range(2,8193):
        current *= 2
        if current >= 3:
            current /= 3
        points.append(current)
        if size & (size-1):
            continue
        ordered=sorted(points)
        gap=max([b/a for a,b in zip(ordered,ordered[1:])]+[3*ordered[0]/ordered[-1]])
        if gap**3 < minimum:
            return dict(rotation_points=size,maximum_ratio_gap=str(gap),
                        minimum_cell_ratio=str(minimum),criterion='maximum_gap^3 < minimum_cell_ratio')
    return dict(rotation_points=None,minimum_cell_ratio=str(minimum))


def test_palette(palette):
    data=profile(palette,Q(5,2))
    cuts,_=phase_rows(data,palette,1)
    tests=[('interior',(a+b)/2,False) for a,b in zip(cuts,cuts[1:])]
    scale=1
    while scale < 10*max(palette):
        scale *= 3
    for cut in cuts[:-1]:
        while (cut*scale).denominator != 1:
            scale *= 3
        tests.append(('even_boundary',cut*scale,True))
    signatures=Counter()
    failures=[]
    pair_kernels=0
    for kind,z,boundary in tests:
        data=profile(palette,z,boundary)
        _,rows=phase_rows(data,palette,1)
        mat=fmpz_mat(rows)
        snf=mat.snf()
        diag=[int(snf[i,i]) for i in range(min(snf.nrows(),snf.ncols()))]
        signatures[(kind,tuple(diag))] += 1
        expected=[1]*(len(palette)+1)+[2]*(len(palette)-1)
        kk=kernel(rows,2*len(palette)+1)
        pair=False
        if len(kk) == 1:
            vec=kk[0]
            if vec[-1] == 1:
                vec=[-x for x in vec]
            pair=(vec[-1] == -1 and sum(x != 0 for x in vec[:-1]) == 2
                  and any(vec[j] == vec[j+len(palette)] == 1 for j in range(len(palette))))
        pair_kernels += pair
        need(all(0 <= x <= 81 for row in rows for x in row), 'bounded exact phase alphabet')
        if diag != expected or not pair:
            failures.append(dict(kind=kind,normalized_source=str(z),smith=diag,kernel=kk))
    return dict(palette=palette,profiles=len(tests),pair_kernels=pair_kernels,
                signatures=[dict(kind=kind,diagonal=list(diag),count=count)
                            for (kind,diag),count in signatures.items()],
                conjectured_formula_failures=failures,coverage=coverage(cuts))


def main():
    palettes=[[1],[1,5],[1,5,7],[1,5,7,11,13,17,19],
              [5**j for j in range(7)],[5**j for j in range(13)],
              [a for a in range(1,44,2) if a%3]]
    results=[test_palette(p) for p in palettes]
    out=dict(scope='exact finite phase profiles; no ordinary cofinal occurrence claim',results=results)
    output_path(__file__).write_text(json.dumps(out,indent=2)+'\n')
    for r in results:
        print(dict(width=len(r['palette']),profiles=r['profiles'],pair_kernels=r['pair_kernels'],
                   failures=len(r['conjectured_formula_failures']),signatures=r['signatures'],
                   coverage=r['coverage']['rotation_points']))


if __name__ == '__main__':
    main()

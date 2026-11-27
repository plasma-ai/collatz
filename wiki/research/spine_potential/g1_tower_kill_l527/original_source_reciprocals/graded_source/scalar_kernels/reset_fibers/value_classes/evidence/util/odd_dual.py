"""Full odd dual coset for a binary-value class, in its intrinsic metric."""
from fractions import Fraction
from functools import reduce
from math import lcm, log2
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
spec=importlib.util.spec_from_file_location('window_coset',HERE/'binary_cosets.py')
w=importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
x,c,b,t,p=w.x,w.c,w.b,w.t,w.p


def dual_class(offset, lattice):
    B=x.fmpz_mat(lattice)
    inv=(B*B.transpose()).inv()
    rows=[[sum(x.frac(inv[i,j])*lattice[j][k] for j in range(len(lattice)))
           for k in range(len(offset))] for i in range(len(lattice))]
    w.need(all(x.dot(a,v)==int(i==j)
               for i,a in enumerate(rows) for j,v in enumerate(lattice)),
           'entire intrinsic dual basis')
    pairing=[2*x.dot(v,offset) for v in rows]
    w.need(all(q.denominator==1 for q in pairing),
           'target is genuinely two-torsion in the full lattice quotient')
    chars=[int(q)%2 for q in pairing]
    w.need(any(chars),'odd dual class is nonempty for a nonzero primal class')
    pivot=chars.index(1)
    n=len(rows)
    even_coords=[]
    for i in range(n):
        row=[int(i==j) for j in range(n)]
        if i==pivot:
            row[pivot]=2
        else:
            row[pivot]=-chars[i]
        even_coords.append(row)
    w.need(abs(int(x.fmpz_mat(even_coords).det()))==2,
           'full even dual class has exact index two')
    denominator=reduce(lcm,(v.denominator for row in rows for v in row),1)
    integer_rows=[[int(denominator*v) for v in row] for row in rows]
    even=[c.combine(v,integer_rows) for v in even_coords]
    even=c.lll_basis(even)
    shift=integer_rows[pivot]
    record=w.exact_cvp(shift,even)
    selected=[Fraction(v,denominator) for v in record['witness']]
    w.need(all(x.dot(selected,v).denominator==1 for v in lattice),
           'selected vector lies in the entire intrinsic dual')
    odd_pair=2*x.dot(selected,offset)
    w.need(odd_pair.denominator==1 and int(odd_pair)%2,
           'selected dual detects this exact primal coset')
    squared=Fraction(record['squared'],denominator**2)
    w.need(squared==x.dot(selected,selected),'dual price retains every denominator')
    return dict(dual_squared=str(squared),dual_vector=[str(v) for v in selected],
                denominator=str(denominator),paired_twice=str(odd_pair),
                integer_search=record)


def trial(kind,seed,d,s,N):
    data=w.full_data(kind,seed,d,s,N)
    h=max(0,data['width']-1)
    offset,lattice,modulus,_=w.class_lattice(data['K'],data['values'],data['nu']+h)
    primal=w.exact_cvp(offset,lattice)
    dual=dual_class(offset,lattice)
    rank=len(lattice)
    product=Fraction(primal['squared'])*Fraction(dual['dual_squared'])
    w.need(4*product>=1,'Cauchy lower bound on the two full coset minima')
    w.need(product<=(rank+2)**2,'dimension-only transference upper bound in the proved metric')
    gram_det=int((x.fmpz_mat(lattice)*x.fmpz_mat(lattice).transpose()).det())
    w.need(gram_det*Fraction(dual['dual_squared'])>=1,
           'unconditional integral-Gram determinant lower bound for the odd dual minimum')
    # The ordinary evaluation row is a concrete odd dual certificate.
    # Project it into the full real contact span; do not add a second lift cost.
    a=[p.eval_poly(t.image_row([int(i==j) for i in range(len(data['variables']))],
                              data['variables'],d,s),data['C'])
       for j in range(len(data['variables']))]
    G=x.fmpz_mat(data['K'])*x.fmpz_mat(data['K']).transpose()
    inv=G.inv()
    coords=[sum(x.frac(inv[i,j])*data['values'][j]
                for j in range(len(data['K']))) for i in range(len(data['K']))]
    projected=c.combine(coords,data['K'])
    w.need(all(x.dot(projected,v)==f for v,f in zip(data['K'],data['values'])),
           'full projected source evaluation functional')
    source_dual=[v/modulus for v in projected]
    w.need(all(x.dot(source_dual,v).denominator==1 for v in lattice),
           'scaled ordinary evaluation is a valid full dual')
    pair=2*x.dot(source_dual,offset)
    w.need(pair.denominator==1 and int(pair)%2,
           'scaled ordinary evaluation lies in the SAME odd dual class')
    source_squared=x.dot(source_dual,source_dual)
    w.need(Fraction(dual['dual_squared'])<=source_squared,
           'unrestricted odd dual minimum does not exceed the explicit source vector')
    w.need(source_squared<=Fraction(x.dot(a,a),modulus**2),
           'orthogonal projection cannot enlarge the source functional')
    record={k:data[k] for k in ['kind','seed','d','s','N','nu','oldnu','width']}
    record.update(layer=h,modulus=str(modulus),rank=rank,primal=primal,dual=dual,
                  product_squared=str(product),source_dual_squared=str(source_squared),
                  source_dual_ratio_squared=str(source_squared/Fraction(dual['dual_squared'])),
                  gram_determinant=str(gram_det),
                  determinant_price_excess_bits=log2(rank+2)+0.5*log2(gram_det)
                                               -0.5*log2(primal['squared']))
    ratio=source_squared/Fraction(dual['dual_squared'])
    ratio_log=0.5*(log2(ratio.numerator)-log2(ratio.denominator))
    print('DUAL',kind,seed,d,s,N,'rank',rank,'primal2',primal['squared'],
          'product',round(float(product)**0.5,6),
          'source ratio bits',round(ratio_log,6),
          'nodes',dual['integer_search']['nodes'],flush=True)
    return record


def main():
    OUT.mkdir(exist_ok=True)
    reports=[]
    for args in [('actual',62,5,4,29),('actual',27,7,6,62),
                 ('ramp',1,4,3,15),('half',1,4,3,15)]:
        reports.append(trial(*args))
        (OUT/'odd_dual.json').write_text(json.dumps(dict(cases=reports,
            checks=w.CHECKS,helper_checks=x.CHECKS+c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS),indent=2)+'\n')
    print('PASS',w.CHECKS,'direct checks',flush=True)


if __name__=='__main__':
    main()

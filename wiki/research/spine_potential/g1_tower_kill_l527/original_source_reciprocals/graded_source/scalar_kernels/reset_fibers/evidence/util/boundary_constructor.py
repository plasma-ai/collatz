"""Complete degree-boundary constructors before polynomial image selection.

Author-recorded calculation; finite actual orbits and formal tapes are controls,
never an asserted infinite integer H1 orbit. All kernels are integral and full.
"""
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import importlib.util
import json
import time

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'output'
spec = importlib.util.spec_from_file_location('previous_attack', HERE/'reset_transport.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
b, t, p = a.b, a.t, a.p
CHECKS = 0
from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def combine(v, rows):
    return [sum(c*r[j] for c, r in zip(v, rows)) for j in range(len(rows[0]))]


def transformed_hnf(rows, lifts):
    h, u = fmpz_mat(rows).hnf(transform=True)
    need(u*fmpz_mat(rows) == h and abs(int(u.det())) == 1, 'full unimodular HNF with tracked lifts')
    nonzero, zero = [], []
    for i in range(h.nrows()):
        row = [int(h[i,j]) for j in range(h.ncols())]
        lift = combine([int(u[i,j]) for j in range(u.ncols())], lifts)
        (nonzero if any(row) else zero).append((row, lift))
    return nonzero, zero


def reduced_rows(rows, lifts):
    red, u = fmpz_mat(rows).lll(transform=True)
    need(u*fmpz_mat(rows) == red and abs(int(u.det())) == 1, 'full unimodular LLL with tracked lifts')
    return [([int(red[i,j]) for j in range(red.ncols())],
             combine([int(u[i,j]) for j in range(u.ncols())], lifts))
            for i in range(red.nrows())]


def lll_basis(rows):
    red,u=fmpz_mat(rows).lll(transform=True)
    need(u*fmpz_mat(rows)==red and abs(int(u.det()))==1,
         'coefficient reduction preserves the entire integral lattice')
    return t.rows(red)


def gram_schmidt(rows):
    orth, norms = [], []
    for row in rows:
        v = list(map(Fraction, row))
        for u, n in zip(orth, norms):
            q = sum(x*y for x,y in zip(v,u))/n
            v = [x-q*y for x,y in zip(v,u)]
        n = sum(x*x for x in v)
        need(n > 0, 'independent integer reduction directions')
        orth.append(v)
        norms.append(n)
    return orth, norms


def nearest_integer(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def balance(v, rows, gram=None):
    if not rows:
        return list(v), []
    orth, norms = gram or gram_schmidt(rows)
    out, coefficients = list(v), [0]*len(rows)
    for j in reversed(range(len(rows))):
        q = nearest_integer(sum(x*y for x,y in zip(out,orth[j]))/norms[j])
        coefficients[j] = q
        out = [x-q*y for x,y in zip(out,rows[j])]
    need([x+y for x,y in zip(out,combine(coefficients,rows))] == list(v), 'complete paid integer correction')
    return out, coefficients


def row_coordinates(v, rows):
    rest = list(map(Fraction,v))
    cs = []
    for row in rows:
        pivot = next(i for i,x in enumerate(row) if x)
        q = rest[pivot]/row[pivot]
        cs.append(q)
        rest = [x-q*y for x,y in zip(rest,row)]
    need(not any(rest), 'target lies in full rational image span')
    return cs


def image_lift(poly, kernel, variables, D, s):
    images = [t.image_row(v,variables,D,s) for v in kernel]
    hb, zeros = transformed_hnf(images,kernel)
    hrows, hlifts = zip(*hb)
    coordinates = row_coordinates(poly,hrows)
    multiplier = lcm(*(v.denominator for v in coordinates))
    lift = combine([int(multiplier*v) for v in coordinates],hlifts)
    need(t.image_row(lift,variables,D,s) == [multiplier*x for x in poly], 'entire odd-cleared image lift')
    zerobasis = [v for _,v in zeros]
    if zerobasis:
        zero_red = lll_basis(zerobasis)
        lift, _ = balance(lift,zero_red)
    need(t.image_row(lift,variables,D,s) == [multiplier*x for x in poly], 'image-preserving full-kernel correction')
    return dict(multiplier=str(multiplier),multiplier_odd=bool(multiplier%2),
                lift=list(map(str,lift)),lift_l1=str(sum(map(abs,lift))),
                lift_bits=sum(map(abs,lift)).bit_length(),zero_image_rank=len(zerobasis))


def fixture(kind, seed, d, s, N, target=None):
    start = time.monotonic()
    fs, gs, variables, columns = b.blocks(d+1,s,N+2,kind,seed)
    columns = [v[:N] for v in columns]
    oldcount = sum(s+j+1 for j in range(d+1))
    old_variables, old_columns = variables[:oldcount], columns[:oldcount]
    oldkernel = b.kernel(old_columns,N)
    kernel = b.kernel(columns,N)
    oldimages = [t.image_row(v,old_variables,d,s) for v in oldkernel]
    oldimage = b.hnf(oldimages,d+1)
    image = b.hnf([t.image_row(v,variables,d+1,s) for v in kernel],d+2)
    oldodd, newodd = b.odd_image(oldimage,d+1), b.odd_image(image,d+2)
    if oldodd is None or newodd is None:
        return dict(source=kind,seed=seed,d=d,s=s,N=N,skipped='rank deficient')
    precision = max(256, p.v2(abs(int(fmpz_mat(oldodd).det())))+32)
    C = seed+1 if kind == 'actual' else p.source_residue(precision,kind)
    old_values = [p.eval_poly(v,C) for v in oldimages]
    old_delta = gcd(*old_values)
    need(old_delta != 0, 'finite full-rank original image has nonzero value ideal')
    nu = p.v2(old_delta)
    # Project the ENTIRE new contact kernel onto the newly added top row.
    # Zero projection is exactly the old complete contact kernel.
    projected = [v[oldcount:] for v in kernel]
    ph, pzero = transformed_hnf(projected,kernel)
    prows, plifts = zip(*ph)
    need(b.hnf([v[:oldcount] for _,v in pzero],oldcount) == b.hnf(oldkernel,oldcount),
         'boundary projection kernel equals the complete old contact kernel')
    need(all(not any(v[oldcount:]) for _,v in pzero),'no new coordinates in boundary kernel')
    pr = reduced_rows(prows,plifts)
    old_red = lll_basis(oldkernel)
    padded_old = [v+[0]*(len(variables)-oldcount) for v in old_red]
    gram = gram_schmidt(padded_old)
    records = []
    for top,lift in pr:
        unbalanced_bits = sum(map(abs,lift)).bit_length()
        lift, corrections = balance(lift,padded_old,gram)
        need(lift[oldcount:] == top,'old-kernel correction preserves the prescribed new boundary row')
        need(all(sum(v*c[k] for v,c in zip(lift,columns)) == 0 for k in range(N)),
             'every complete head/contact equation retained after boundary construction')
        poly = t.image_row(lift,variables,d+1,s)
        value = p.eval_poly(poly,C)
        order = p.v2(value) if value else None
        residue = value % (1 << nu)
        primitive,content = p.primitive(poly)
        new_class = residue != 0
        norm = sum(map(abs,primitive))
        primitive_order = order-p.v2(content) if order is not None else None
        records.append(dict(top=list(map(str,top)),top_l1=str(sum(map(abs,top))),
                            top_bits=sum(map(abs,top)).bit_length(),
                            lift=list(map(str,lift)),lift_l1=str(sum(map(abs,lift))),
                            lift_bits=sum(map(abs,lift)).bit_length(),unbalanced_bits=unbalanced_bits,
                            old_corrections=list(map(str,corrections)),
                            image=list(map(str,poly)),image_content=str(content),
                            primitive=list(map(str,primitive)),primitive_norm=str(norm),
                            raw_order=order,primitive_order=primitive_order,
                            value_residue=str(residue),new_value_class=new_class,
                            gain=str(Fraction(primitive_order-norm.bit_length(),max(1,len(primitive)-1)))
                                if primitive_order is not None else None))
    new_delta = gcd(*[p.eval_poly(t.image_row(v,variables,d+1,s),C) for v in kernel])
    nu_new = p.v2(new_delta)
    boundary_min = min([nu]+[v['raw_order'] for v in records if v['raw_order'] is not None])
    need(boundary_min == nu_new,'boundary functional generates the full binary value quotient')
    need(all(v['new_value_class'] == (v['raw_order'] is not None and v['raw_order'] < nu) for v in records),
         'strict boundary quotient is an actual nonzero-value guard before saturation')
    report=dict(source=kind,seed=seed,d=d,s=s,N=N,old_variables=oldcount,new_variables=len(variables),
                projected_rank=len(prows),old_kernel_rank=len(oldkernel),new_kernel_rank=len(kernel),
                old_value_order=nu,new_value_order=nu_new,value_quotient_bits=nu-nu_new,
                boundary_hnf=[list(map(str,v)) for v in prows],boundary_rows=records)
    if len(prows)==len(prows[0]):
        determinant=abs(int(fmpz_mat(prows).det()))
        report['projection_index_bits']=determinant.bit_length()
        report['projection_binary_index']=p.v2(determinant)
        oldcolumns_hnf=b.hnf(old_columns,N)
        newcolumns_hnf=b.hnf(columns,N)
        if len(oldcolumns_hnf)==N:
            oldindex=abs(int(fmpz_mat(oldcolumns_hnf).det()))
            newindex=abs(int(fmpz_mat(newcolumns_hnf).det()))
            need(oldindex==newindex*determinant,
                 'boundary projection index equals the whole contact column-lattice index drop')
            report['column_index_identity']=True
    if target is not None:
        need(b.member(target,newodd),'retained target belongs to the full odd-saturated image')
        target_lift=image_lift(target,kernel,variables,d+1,s)
        need(target_lift['multiplier_odd'],'odd saturation witness uses only odd division')
        lifted=list(map(int,target_lift['lift']))
        need(all(sum(v*c[k] for v,c in zip(lifted,columns)) == 0 for k in range(N)),
             'target lift satisfies every original contact row')
        report['target']=dict(polynomial=target,**target_lift)
    report['seconds']=round(time.monotonic()-start,3)
    return report


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    cases=[('actual',62,4,4,29,[16,17,-28,-26,20,17]),
           ('actual',62,6,6,54,None),('ramp',None,6,6,54,None),
           ('half',None,4,4,29,None),('actual',27,6,6,62,None)]
    answers=[]
    for args in cases:
        result=fixture(*args)
        answers.append(result)
        selected=[r for r in result.get('boundary_rows',[]) if r['new_value_class']]
        best=min(selected,key=lambda r:r['lift_bits']) if selected else None
        print(json.dumps({k:result.get(k) for k in ('source','seed','d','s','N','value_quotient_bits','projection_index_bits','seconds')} |
                         {'selected_classes':len(selected),'best_lift_bits':best['lift_bits'] if best else None,
                          'best_lift_gain':best['gain'] if best else None}),flush=True)
        (OUT/'boundary_constructor.json').write_text(json.dumps(dict(cases=answers,checks=CHECKS),indent=2)+'\n')
    print('PASS',CHECKS,'direct checks;',b.CHECKS+t.CHECKS+p.CHECKS,'helper checks',flush=True)


if __name__ == '__main__':
    main()

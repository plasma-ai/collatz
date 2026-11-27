"""First test of a minimax repair after exact mean-energy filtering.

Floating point proposes coefficients only. A rational grid and exact integer
matrices decide every accepted move, rank, determinant and endpoint payer.
No global minimum or uniform source theorem is asserted.
"""
import json
import math
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from flint import fmpz_mat, fmpq_mat
from rational_filter import fam,need,selection

HERE=Path(__file__).resolve().parent


def filtered(c,f,den):
    k=c.nrows()
    u=fmpz_mat([[f[r-a] if r>=a else 0 for a in range(k)] for r in range(k)])
    return u*c


def trial(case):
    e,j=case['word'],case['J'];c,*_=fam.matrices(e,j);k=c.nrows()
    grid=10**8
    start=[float(Fraction(v)) for v in case['filter']]
    f=[grid]+[round(grid*x) for x in start[1:]]
    current=filtered(c,f,grid)
    selected,radius,_=selection(c,current)
    steps=[]
    for iteration in range(3):
        # Each unit Toeplitz column is a linear map of the filter coefficients.
        operators=np.array([[[float(c[r-a,col]) if r>=a else 0 for a in range(k)]
                             for r in range(k)] for col in selected])
        grams=np.einsum('jri,jra->jia',operators,operators)
        def vals(x):
            fv=np.r_[1.0,x[:-1]]
            return np.einsum('i,jia,a->j',fv,grams,fv)
        def cons(x):return x[-1]-vals(x)
        def jac(x):
            fv=np.r_[1.0,x[:-1]]
            return np.c_[-2*np.einsum('jia,a->ji',grams,fv)[:,1:],np.ones(k)]
        initial=np.r_[np.array(f[1:],dtype=float)/grid,radius/grid**2]
        opt=minimize(lambda x:x[-1],initial,jac=lambda x:np.r_[np.zeros(k-1),1.0],
                     constraints=[dict(type='ineq',fun=cons,jac=jac)],method='SLSQP',
                     options=dict(maxiter=300,ftol=1e-10))
        candidate=[grid]+[round(grid*x) for x in opt.x[:-1]]
        candmatrix=filtered(c,candidate,grid)
        newsel,newradius,_=selection(c,candmatrix)
        accepted=newradius<radius
        steps.append(dict(optimizer_success=bool(opt.success),iterations=int(opt.nit),
            before_radius2=str(radius),candidate_radius2=str(newradius),accepted=accepted))
        if not accepted:break
        f,current,selected,radius=candidate,candmatrix,newsel,newradius
    cs=fmpz_mat([[c[r,col] for col in selected] for r in range(k)])
    delta=abs(int(cs.det()));a=fmpq_mat(cs).inv()*delta
    need(all(x.denominator==1 for row in a.tolist() for x in row),'integer adjugate')
    a=fmpz_mat([[int(x) for x in row] for row in a.tolist()])
    s=fmpz_mat([[int(r==i+1) for i in range(k)] for r in range(k)])
    cross=a*s*cs
    bound=4*(delta+max(fam.norm(col) for col in cross.transpose().tolist()))
    need(bound**2*grid**(2*k)<=16*(k+1)**2*radius**k,'entire integer payer bound')
    return dict(label=case['label'],J=j,word=e,source=case['price']['source'],
        mean_radius=case['filtered_radius'],
        accepted_radius=math.sqrt(radius)/grid,filter_numerators=f,filter_denominator=grid,
        selected_columns=selected,steps=steps,minor_scalar=str(delta),family_bound=str(bound),
        native_threshold_pass=radius*243**2<grid**2*128**4)


OUT = HERE.parent / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    cases=json.loads((OUT/'rational_filter.json').read_text())
    chosen=[c for c in cases if (c['label'] in ['native','control'] and c['J']==24)
            or (c['label']=='native' and ''.join(map(str,c['word']))=='0111011110')]
    out=[]
    for c in chosen:
        ans=trial(c);out.append(ans)
        print({k:v for k,v in ans.items() if k not in ['filter_numerators','selected_columns','steps']},flush=True)
        (OUT/'minimax_filter.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()

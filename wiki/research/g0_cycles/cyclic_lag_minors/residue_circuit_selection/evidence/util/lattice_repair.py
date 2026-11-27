"""Exact two-dimensional image of a residue graph's integral cycle lattice.

The basis repair pays the expanded integer coefficients and every dyadic
denominator. It is tested on the two controls missed by the first circuit basis.
No uniform selection statement is inferred from a successful finite repair.
"""
from checks import require
import circuit_paths
import json
import math
from fractions import Fraction as F
from pathlib import Path
from residue_circuits import data_source,precision_graph,ASSET

HERE=circuit_paths.OUTPUT


def egcd(a,b):
    aa,bb=abs(a),abs(b);s0,s1,t0,t1=1,0,0,1
    while bb:
        q,rr=divmod(aa,bb);aa,bb=bb,rr
        s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
    return aa,s0 if a>=0 else -s0,t0 if b>=0 else -t0


def combine(a,x,b,y):
    z={j:a*c for j,c in x.items() if a*c}
    for j,c in y.items():
        z[j]=z.get(j,0)+b*c
        if not z[j]:del z[j]
    return z


def test(name,w,h=2,t=1):
    wr,bits,D,ns,alphas,lo,hi,cut=data_source(w)
    N=len(bits);scale=1<<N;M=(1<<h)*3**t
    edges,extra,pot,cycle,verts=precision_graph(ns,D,h,t)
    g=beta=step=0;gv={};ev={};changes=0
    for u,v,i in extra:
        coeff=dict(cycle(u,v,i))
        C=sum(c*alphas[j] for j,c in coeff.items())
        val=ns[i]+pot[u]-pot[v]
        E=(scale*val-C*ns[0])//D
        require(E * D == scale * val - C * ns[0], 'lattice_repair.py: E * D == scale * val - C * ns[0]')
        if not C and not E:continue
        if g and step and C%g==0 and (E-(C//g)*beta)%step==0:continue
        changes+=1
        if not g:
            if not C:
                ee,s,t0=egcd(step,E)
                ev=combine(s,ev,t0,coeff);step=ee
            else:
                sign=1 if C>0 else -1
                g,beta=abs(C),sign*E;gv={j:sign*c for j,c in coeff.items()}
        elif not C:
            ee,s,t0=egcd(step,E)
            ev=combine(s,ev,t0,coeff);step=ee
        else:
            gg,s,t0=egcd(g,C)
            newbeta=s*beta+t0*E
            vv=(C//gg)*beta-(g//gg)*E
            vvvec=combine(C//gg,gv,-g//gg,coeff)
            newgvec=combine(s,gv,t0,coeff)
            ee,p,q=egcd(step,vv)
            ev=combine(p,ev,q,vvvec)
            g,beta,step,gv=gg,newbeta,ee,newgvec
        if step:
            k,beta=divmod(beta,step)
            gv=combine(1,gv,-k,ev)
    require(g > 0 and step > 0, 'lattice_repair.py: g > 0 and step > 0')
    require(sum((c * alphas[j] for j, c in gv.items())) == g, 'lattice_repair.py: sum((c * alphas[j] for j, c in gv.items())) == g')
    require(sum((c * alphas[j] for j, c in ev.items())) == 0, 'lattice_repair.py: sum((c * alphas[j] for j, c in ev.items())) == 0')
    require(scale * sum((c * ns[j] for j, c in gv.items())) == g * ns[0] + beta * D, 'lattice_repair.py: scale * sum((c * ns[j] for j, c in gv.items())) == g * ns[0] + beta * D')
    require(scale * sum((c * ns[j] for j, c in ev.items())) == step * D, 'lattice_repair.py: scale * sum((c * ns[j] for j, c in ev.items())) == step * D')
    # Pick the actual lattice element nearest zero at the root interval midpoint.
    mid=(lo+hi)/2
    k=int((-g*mid-beta)//step)
    picks=[]
    for kk in [k,k+1]:
        b=beta+kk*step;wv=combine(1,gv,kk,ev)
        bound=max(abs(g*lo+b),abs(g*hi+b))/(scale*M)
        nonzero=(b%g!=0) or ((g*lo+b)*(g*hi+b)>0)
        # Every coefficient is explicit; valuation is certified by both balances.
        left={};right={};U,V=1<<h,3**t;iU,iV=pow(D,-1,U),pow(D,-1,V)
        for j,c in wv.items():
            ru,rv=ns[j]*iU%U,ns[j]*iV%V
            left[ru]=left.get(ru,0)+c;right[rv]=right.get(rv,0)+c
        require(not any(left.values()) and (not any(right.values())), 'lattice_repair.py: not any(left.values()) and (not any(right.values()))')
        value=F(sum(c*ns[j] for j,c in wv.items()),D)
        require(value == F(g, scale) * F(ns[0], D) + F(b, scale), 'lattice_repair.py: value == F(g, scale) * F(ns[0], D) + F(b, scale)')
        q=D//math.gcd(D,ns[0]);clear=q*value
        if clear:
            require(clear.denominator == 1, 'lattice_repair.py: clear.denominator == 1')
            z=abs(clear.numerator)
            for p in [2,3]:
                while z%p==0:z//=p
            require(z >= 1, 'lattice_repair.py: z >= 1')
        divisor=math.gcd(math.gcd(g,b),scale)
        picks.append({'bound':str(bound),'bound_float':float(bound),'strict':bound<1 and nonzero,
                      'support_count':len(wv),'largest_coefficient_bits':max(abs(c).bit_length() for c in wv.values()),
                      'coefficient_l1_bits':sum(abs(c) for c in wv.values()).bit_length(),
                      'support_phase_span':[min(wv),max(wv)],
                      'a':str(g//divisor),'b':str(b//divisor),'den':str(scale//divisor),
                      'root_noninteger':b%g!=0,'actual_ratio':float(abs(value)/M),
                      'coefficients':[[j,str(c)] for j,c in sorted(wv.items())]})
    # The congruence obtained from the basis is a fully paid source-residue class.
    gg=math.gcd(g,scale*M)
    require(beta % gg == 0, 'lattice_repair.py: beta % gg == 0')
    modulus=scale*M//gg
    residue=(-beta//gg)*pow(g//gg,-1,modulus)%modulus
    # An integer in this class and the root interval would survive every
    # generated form, so a successful finite guard cannot exclude such a source.
    possible=F(residue)>=lo and F(residue)<=hi
    lower,upper=(lo-residue)/modulus,(hi-residue)/modulus
    first=-((-lower.numerator)//lower.denominator)
    last=upper.numerator//upper.denominator
    require(first > last, 'full image class misses the paid interval')
    best=min(picks,key=lambda z:F(z['bound']))
    require(g == 2 and step == scale*M and best['strict'], 'full image basis and strict certificate')
    result={'name':name,'h':h,'t':t,'A':N,'K':len(w),'rank':len(extra),
            'basis_updates':changes,'g_bits':g.bit_length(),'vertical_step_over_scale_M':str(F(step,scale*M)),
            'least_residue_bits':residue.bit_length(),'source_class_modulus_bits':modulus.bit_length(),
            'least_representative_in_height_interval':possible,'best':best}
    print(json.dumps({k:v for k,v in result.items() if k!='best'}),flush=True)
    print('certificate', {k:v for k,v in best.items() if k not in ['coefficients','a','b','den']},flush=True)
    return result


def main():
    data=json.loads(ASSET.read_text())
    src=[(name,w) for name,w,mu,c in data['sources'] if name=='modified 306']
    src += [('long trial '+str(rec['trial']),rec['word']) for rec in data['long'] if rec['trial']==3]
    out=[]
    for name,w in src:
        out.append(test(name,w))
        (HERE/'lattice_repair.json').write_text(json.dumps(out,indent=2))
    require(len(out) == 2, 'two declared unrestricted image tests')
    expected = [(8, 1934, [0, 484], 488, 118807),
                (9, 98764, [0, 24726], 24729, 445349)]
    for row,(support,coefficient_bits,span,residue_bits,upper) in zip(out,expected,strict=True):
        best=row['best']
        require(best['support_count'] == support and best['largest_coefficient_bits'] == coefficient_bits
                and best['support_phase_span'] == span and row['least_residue_bits'] == residue_bits,
                'unrestricted image full-cost witness pin')
        require(F(best['bound']) < F(upper,10**6), 'unrestricted image rational upper bound')


if __name__=='__main__':
    main()

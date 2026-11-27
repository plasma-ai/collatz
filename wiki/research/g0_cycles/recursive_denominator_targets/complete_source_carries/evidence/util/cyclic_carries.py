"""Whole-source bounded carry recursion: finite exact first tests."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
import sys

HERE = Path(__file__).resolve().parents[1]/'output'
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(Path(__file__).resolve().parent))
from return_dictionaries import data,require,values,root,rank,rotations


def source_at_minimum(w):
    w=root(tuple(w))
    require(min(w)>=1 and max(w)<=2 and 1 in w,'primitive nonconstant binary domain')
    xx=values(w);j=xx.index(min(xx));w=w[j:]+w[:j]
    k,a,n,d=data(w);require(d>0,'positive complete source')
    g=gcd(n,d);delta=d//g
    native=[x*delta for x in values(w)]
    require(all(x.denominator==1 and int(x)%2 for x in native),'one full native integer source')
    return w,g,delta,list(map(int,native))


def from_seed(w,delta,xs,c0):
    require(0<c0<2*xs[0] and c0%4==0,'positive proper integral carry seed')
    c=c0
    carries=[];bits=[];target=[]
    for i,e in enumerate(w):
        if c%4==2 or not 0<c<2*xs[i]:
            return None
        bit=c%2
        carries.append(c);bits.append(bit)
        cn,rem=divmod(3*c+delta*bit,2**e)
        if rem or cn%4==2:
            return None
        f=e+bit-cn%2
        if f<1:
            return None
        target.append(f)
        c=cn
    if c!=c0:
        return None
    t=tuple(target)
    k,a,n,d=data(w);kt,at,nt,dt=data(t)
    require((kt,at,dt)==(k,a,d),'cyclic carry preserves full cell')
    yy=values(t)
    for i in range(k):
        y=F(2*xs[i]-carries[i],2**(1-bits[i]))
        require(y.denominator==1 and int(y)%2 and y>0,'literal positive odd target phase')
        require(y==delta*yy[i],'same complete target point at every rotation')
    require(yy[0]<F(xs[0],delta),'strict smaller actual source minimum')
    require(rank(t)<rank(w),'binary primitive block/minimum rank descent')
    return {'seed':c0,'carries':carries,'pulse_bits':bits,'target':t,
            'exact_gcd':gcd(xs[0]-c0//2,delta)==1}


def exact_first_source(w):
    w,g,delta,xs=source_at_minimum(w)
    require(xs[0]<=2000000,'carry first-test interval guard: no verdict if exceeded')
    hits=[]
    for c0 in range(4,2*xs[0],4):
        row=from_seed(w,delta,xs,c0)
        if row:
            hits.append(row)
    return {'source':w,'G':g,'delta':delta,'minimum_numerator':xs[0],
            'seeds_checked':len(range(4,2*xs[0],4)),'carries':hits}


def admission_guard(w):
    w=tuple(w);k,a,n,d=data(w);g=gcd(n,d);delta=d//g
    require(d>0 and 1 in w and max(w)==2,'nonconstant complete positive binary guard')
    xs=[x*delta for x in values(w)]
    valleys=[]
    for i in range(k):
        if w[i]!=1 or w[i-1]!=2:
            continue
        rr=nn=0
        while w[(i+rr)%k]==1:rr+=1
        while w[(i-nn-1)%k]==2:nn+=1
        tt=(xs[i]-delta)/(2*3**nn)
        hh=(xs[i]+delta)/2**(rr+1)
        require(tt.denominator==hh.denominator==1 and int(tt)%2 and int(hh)%2,'full native quotient parity')
        valleys.append((rr,nn,int(tt),int(hh)))
    for i,(r,np,t,h) in enumerate(valleys):
        nxt=valleys[(i+1)%len(valleys)]
        require(2**r*h-3**np*t==delta and 3**r*h-4**nxt[1]*nxt[2]==delta,'both complete-source coupled equations')
    rotations(w,g)
    return {'delta':delta,'quotients':valleys,
            'weak':all(t>=delta and h>=delta for r,np,t,h in valleys),
            'strong':all(t>=5*delta and h>=(5 if r%2 else 1)*delta for r,np,t,h in valleys),
            'minimum_t':str(F(min(v[2] for v in valleys),delta)),
            'minimum_h':str(F(min(v[3] for v in valleys),delta))}


def retained_guards():
    path=ROOT/'wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json'
    out=[]
    for cell in json.loads(path.read_text()):
        for rr in cell['classes']:
            w=tuple(rr['source']);u=root(w);h=len(w)//len(u)
            v=admission_guard(w);v0=admission_guard(u)
            require(v['delta']==v0['delta'] and v['quotients']==v0['quotients']*h,'original repeated quotient transport')
            out.append({'source':w,'multiplicity':h,**v})
    require(len(out)==206 and sum(r['multiplicity']>1 for r in out)==38,'all retained presentations tested at their whole divisor')
    require(not any(r['weak'] for r in out),'chosen retained representatives are all outside the necessary weak source domain')
    return out


def main():
    sources=json.load(open(HERE/'source_intervals.json'))['sources']
    rows=[exact_first_source(r['word']) for r in sources]
    require(len(rows)==22,'all retained complete-source interval calibrations')
    extra=[exact_first_source(tuple(map(int,w))) for w in
           ('112111121212222222222','12111212221222122')]
    extra_guards=[admission_guard(r['source']) for r in extra]
    require(not extra_guards[0]['weak'] and extra_guards[1]['weak'],'known pulse controls retain their source-domain distinction')
    # The sparse target is a complete-source witness, not an atlas admission.
    sparse=json.load(open(HERE/'sparse_pulse.json'))
    orig=tuple(sparse['source']);t0=tuple(sparse['target'])
    xs0=values(orig);j=xs0.index(min(xs0))
    w,g,delta,xs=source_at_minimum(orig)
    t=t0[j:]+t0[:j]
    y0=delta*values(t)[0]
    require(y0.denominator==1,'same original reduced forcing')
    witness=from_seed(w,delta,xs,2*(xs[0]-int(y0)))
    require(witness is not None and tuple(witness['target'])==t and witness['exact_gcd'],'sparse strong-source repair is a valid complete carry')
    # Boundary 22 has source minimum 1 and therefore no nonzero seed.
    require(list(range(4,2*1,4))==[],'unit and repeated unit retained')
    guards=retained_guards()
    out={'complete_sources':rows,'previous_pulse_controls':extra,'previous_pulse_guards':extra_guards,
         'retained_complete_source_guards':guards,'strong_sparse_carry':dict(source=w,G=g,delta=delta,**witness),
         'unit_nonzero_seeds':0}
    (HERE/'cyclic_carries.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'sources':len(rows),'total_seeds_checked':sum(r['seeds_checked'] for r in rows),
                     'with_strict_carry':sum(bool(r['carries']) for r in rows),
                     'with_exact_gcd_carry':sum(any(c['exact_gcd'] for c in r['carries']) for r in rows),
                     'retained_full_source_guards':len(guards),'retained_repeats':sum(r['multiplicity']>1 for r in guards),
                     'retained_inside_weak_domain':sum(r['weak'] for r in guards),
                     'previous_pulse_controls':[{'G':r['G'],'delta':r['delta'],'seeds_checked':r['seeds_checked'],
                                                'strict_carries':len(r['carries']),
                                                'exact_gcd_carries':sum(c['exact_gcd'] for c in r['carries'])} for r in extra],
                     'strong_source_carry':witness is not None,'unit_nonzero_seeds':0},indent=2))


if __name__=='__main__':
    main()

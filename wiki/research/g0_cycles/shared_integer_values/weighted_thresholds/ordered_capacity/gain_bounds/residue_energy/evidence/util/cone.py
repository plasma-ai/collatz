"""Check every possible counterexample tuple to R3 with 1<=a<=32.

The proved necessary cone is L10329; the finite conclusion is L10330.
The maximum reported here is over the cone, not the discarded infinite region.
"""
from fractions import Fraction as Q


def need(test, message):
    if not test:
        raise ValueError(message)


def residue(a,b,c,e,f):
    modulus=1 << (b+c+e+f)
    constant=3**(b+1)*((1 << (e-1))-1)+((1 << (f-1))-1)*(1 << (b+e))
    return -constant*pow(3**(a+b+2),-1,modulus) % modulus


def check():
    limit=32
    by_a=[]; maximum=Q(0); arg=None; transformed=0; examples=[]
    powers=[3**i for i in range(12*limit+100)]
    for a in range(1,limit+1):
        count=0; rows=0; amax=Q(0); aarg=None
        bmax=(50*a-1)//11
        cmax=(80*a-1)//11
        smax=(16*a+27)//7  # largest integer s < 16a/7+4
        for b in range(1,bmax+1):
            for c in range(1,cmax+1):
                d=b+c-2*a
                if d<=0 or 7*b-3*c>=10*a or 7*c-9*b>=10*a:
                    continue
                for e in range(2,smax-1):
                    if 10*e>=10*a-7*b+3*c+20:
                        continue
                    for f in range(2,smax-e+1):
                        if 10*(e+f)>=10*a+9*b-7*c+40:
                            continue
                        count+=1
                        v=residue(a,b,c,e,f)
                        vp,rem=divmod(powers[a+1]*v+(1 << (e-1))-1,1 << (b+e))
                        w,rem2=divmod(powers[b+1]*vp+(1 << (f-1))-1,1 << (c+f))
                        need(rem==rem2==0 and v>0 and vp>0 and w>0 and v%2 and vp%2,
                             'literal positive cofactor equations')
                        # Strict, improved occupancy estimates used in the reduction.
                        need(v*powers[a] > (1 << (b+e-2))*vp,'first strict bound')
                        need(vp*powers[b] > (1 << (c+f-2))*w,'second strict bound')
                        num=powers[d]; den=(1 << d)*v*v
                        need(num<=den, f'R3 failure: {(a,b,c,e,f,v)}')
                        ratio=Q(num,den)
                        if ratio>amax:
                            amax=ratio; aarg=[a,b,c,e,f,v]
                        if ratio>maximum:
                            maximum=ratio;arg=[a,b,c,e,f,v]
                        h=0; vv=v
                        while vv%3==0:
                            h+=1;vv//=3
                        if h and d>2*h:
                            aa=a+h;dd=d-2*h
                            need(residue(aa,b,c,e,f)==vv,'exact three-factor stripping')
                            new_ratio=Q(powers[dd],(1 << dd)*vv*vv)
                            need(new_ratio==ratio*(4**h),'ratio increases by 4^h')
                            n=(v << (a+1))-1; nn=(vv << (aa+1))-1
                            need(nn<n and powers[a]*v==powers[aa]*vv,'same first summit')
                            transformed+=1
                            if len(examples)<6:
                                examples.append(dict(old=[a,b,c,e,f,v],new=[aa,b,c,e,f,vv],
                                                     source=n,new_source=nn,old_ratio=str(ratio),
                                                     new_ratio=str(new_ratio)))
        by_a.append(dict(a=a,remaining_tuples=count,maximum=str(amax),argmax=aarg))
    out=dict(scope=f'all positive b,c and all e,f>=2, for 1<=a<={limit}',
             remaining_tuples=sum(r['remaining_tuples'] for r in by_a),
             maximum=str(maximum),argmax=arg,slices=by_a,
             normalization_checks=transformed,normalization_examples=examples,
             maximum_rises=[dict(a=right['a'],before=left['maximum'],after=right['maximum'])
                            for left,right in zip(by_a,by_a[1:])
                            if Q(right['maximum'])>Q(left['maximum'])])
    need(out['remaining_tuples'] == 8005940, 'complete declared cone domain')
    need(maximum == Q(27, 4232), 'cone maximum')
    need(arg == [1,2,3,2,2,23], 'cone maximizing tuple')
    need(transformed == 2547564, 'normalization coverage')
    need(by_a[11]['maximum'] == '27/2580395960588552', 'first slice maximum')
    need(by_a[12]['maximum'] == '3/87315918823778', 'next slice maximum')
    return out

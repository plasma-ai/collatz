"""Literal initial-energy counterexamples, controls and rising finite-slice maxima.
"""
from fractions import Fraction as F


def need(test,message):
    if not test:
        raise ValueError(message)


def data(a,b,c,e,f,offset=1):
    q=3**(a+b+2)
    C=offset*(3**(b+1)*((1 << (e-1))-1)+((1 << (f-1))-1)*(1 << (b+e)))
    M=1 << (b+c+e+f)
    v=-C*pow(q,-1,M) % M
    w,rem=divmod(q*v+C,M)
    need(v>0 and w>0 and rem==0,'positive exact solution')
    d=b+c-2*a
    R=F(3,2)**d/(v*v)
    J=R**5*w**3
    n=(v << (a+1))-offset
    return dict(parameters=[a,b,c,e,f],offset=offset,v=v,w=w,n=n,R=str(R),J=str(J))


def check():
    old=data(1,1,2,2,2)
    new=data(2,1,4,2,2)
    need(old['v']==3*new['v'] and old['w']==4*new['w'],'zero-carry a lift')
    need(F(new['J'])/F(old['J'])==F(59049,64),'energy increase in a')
    offset=data(2,3,2,2,3,5)
    need(offset['n']==3 and offset['v']==1 and offset['w']==3,'offset-five source')
    need(F(offset['R'])==F(3,2) and F(offset['J'])==F(6561,32),'offset-five failure')
    word=[1,1,2,1,1,1,3,1,1]
    values=[offset['n']]
    for e in word:
        z=3*values[-1]+5
        need((z & -z).bit_length()-1==e,'exact native exponent')
        values.append(z >> e)
    need(values==[3,7,13,11,19,31,49,19,31,49],'native path into the 19 cycle')
    # Fixed tuples witnessing the failure of decreasing maximum by first-run length.
    a12=data(12,12,15,3,2)
    a13=data(13,9,18,5,3)
    need(F(a13['R'])>F(a12['R']),'finite-slice maximum rises')
    out=dict(a_lift_old=old,a_lift_new=new,a_lift_ratio='59049/64',
             offset_five=offset,offset_five_path=values,
             same_word_unit=data(2,3,2,2,3),
             slice_maxima=[a12,a13])
    return out

"""Native signs, native multiplier five, and literal degree-one clearings."""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json
import random
import affine_guard as ag

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT


def norm(x,mu):
    if not x:
        return None
    n,d=abs(x.numerator),x.denominator
    return F(n,d)*F(2)**(ag.valuation(d,2)-ag.valuation(n,2))*F(mu)**(ag.valuation(d,mu)-ag.valuation(n,mu))


def from_bits(b,mu,c):
    a,t=F(1),F(0)
    for odd in b:
        p=mu if odd else 1
        a,t=p*a/2,(p*t+odd*c)/2
    x=t/(1-a)
    out=[]
    for odd in b:
        out.append(x)
        ag.require(x.denominator%2==1 and x.numerator%2==odd,'native parity')
        x=(mu*x+c)/2 if odd else x/2
    ag.require(x==out[0],'native closing seam')
    return out


def main():
    data=json.loads((ag.ASSETS/'sources.json').read_text())
    guards=json.loads((HERE/'refined_and_signed.json').read_text())['signed_guards']
    ab=[(r['guard']['a'],r['guard']['b']) for r in guards]
    out=[]
    def check(name,xs,mu,c):
        zeros=0; checked=0; smallest=None
        ag.require(all(x.denominator==1 for x in xs),'ordinary control')
        for a,b in ab:
            for x in xs:
                y=a*x+b*c
                if not y:
                    zeros+=1
                    continue
                value=norm(y,mu)
                ag.require(value>=1,'native ordinary floor')
                smallest=value if smallest is None else min(smallest,value)
                checked+=1
        out.append({'name':name,'mu':mu,'c':c,'forms_checked':checked,
                    'zero_forms':zeros,'minimum_norm':str(smallest)})
    for name,w,mu,c in data['sources']:
        if len(w)>10:
            continue
        ns,bits,D=ag.source(w,mu,c)
        xs=[F(y,D) for y in ns]
        q=lcm(*(x.denominator for x in xs))
        if q==1:
            check(name,xs,mu,c)
        else:
            check(name+' literal clearing',[q*x for x in xs],mu,q*c)
    ctrl=data['controls']
    for j,s in enumerate(ctrl['short_interleaved_words']):
        b=list(map(int,s)); xs=from_bits(b,3,1)
        q=lcm(*(x.denominator for x in xs))
        check('interleaving '+str(j+1),[q*x for x in xs],3,q)
    hc=ctrl['high_control']; b=list(map(int,hc['word']))
    check('native offset 5077565',from_bits(b,3,hc['c']),3,hc['c'])
    ag.require(len(ctrl['short_interleaved_words'])==18,'complete interleaving control list')
    ag.require(len(out)==31 and sum(r['forms_checked'] for r in out)==1770,
               'declared native control and nonzero-form coverage')
    (HERE/'controls.json').write_text(json.dumps(out,indent=2))
    print('PASS',len(out),'native/cleared sources',sum(r['forms_checked'] for r in out),'nonzero forms',flush=True)
    for row in json.loads((HERE/'refined_and_signed.json').read_text())['binomial']:
        print('binomial degree',row['degree'],'norm',row['norm'],
              'homogeneous clearing integral',row['homogeneous_clearing_integral'],flush=True)


if __name__=='__main__':
    main()

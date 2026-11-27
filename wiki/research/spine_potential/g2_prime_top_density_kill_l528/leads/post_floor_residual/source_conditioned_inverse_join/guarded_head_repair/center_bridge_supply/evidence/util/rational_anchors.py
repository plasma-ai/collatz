"""Complete dyadic ancestry into the three known negative cycles.

For a noninteger dyadic endpoint of denominator 2^d, the final d
letters after the first illegal forward letter are forced in length.
An inverse odd edge introducing a factor 3 cannot be repaired farther
back. Thus this finite tree is complete for the stated cycle class.
"""
from fractions import Fraction as F
import json
from util.center_math import check, value


def cycle(c):
    out=[];z=c
    while z not in out:
        out.append(z);z=(3*z+1)//2 if z%2 else z//2
    check(z==c,'closed negative cycle')
    return out


def isdyadic(q):
    return q.denominator & (q.denominator-1)==0


def ancestors(q):
    check(isdyadic(q),'dyadic endpoint required')
    d=q.denominator.bit_length()-1
    layer=[(q,'')]
    for i in range(d):
        nxt=[]
        for z,w in layer:
            for bit,yy in (('0',2*z),('1',(2*z-1)/3)):
                if isdyadic(yy):
                    check(yy.denominator==2**(d-i-1),'denominator level')
                    nxt.append((yy,bit+w))
        layer=nxt
    known=set(sum((cycle(c) for c in (-1,-5,-17)),[]))
    accepted=[]
    for c,w in layer:
        check(c.denominator==1 and value(c,w)==q,'ancestry replay')
        if c.numerator in known:
            accepted.append({'center':c.numerator,'suffix':w,'odds':w.count('1')})
    return {'endpoint':str(q),'d':d,'all_integer_roots':len(layer),
            'cycle_roots':accepted}


def deep_height():
    n=1567;t=7;O=6
    rows=[]
    for m,M,P in ((703,74,49),(937,76,50),(1055,73,48),(1249,78,51),(1406,75,49)):
        D=M-t
        gamma=F(3**(P-O),2**D)
        c2=m-F(n+1)/gamma
        check(c2<0 and c2.denominator==3**(P-O),'small real, large arithmetic center')
        a,b=c2.numerator,c2.denominator
        check((b*m-a)%(2**D)==0 and b*m-a==2**D*(n+1),'arithmetic height equality')
        rows.append({'m':m,'gain':str(gamma),'binary_clock_denominator_exponent':D,
                     'integer_center_min_abs':2**D-m,
                     'rational_center':str(c2),'rational_center_abs_lt':5,
                     'denominator':b})
        check(abs(c2)<5,'bounded real center')
    return rows


def paired_fractional_replay():
    # The actual donor is retained evidence, while the formal anchor is
    # permitted to leave the dyadic negative-center tree.
    from util.complete_sources import closed_path
    ys,v=closed_path(703);V=v[:ys.index(8930)]
    n=1567
    x=8930;c=F(-1,4)
    gamma=F(128,729)
    odd=0;first=None
    for h,bit in enumerate(V[::-1],1):
        if bit=='0':x*=2;c*=2;gamma/=2
        else:
            check((2*x-1)%3==0,'actual full guard')
            x=(2*x-1)//3;c=(2*c-1)/3;gamma*=F(3,2);odd+=1
        check(x%3 and F(x)-c==F(n+1)/gamma,'paired source-anchor identity')
        e=max(odd-6,0)
        den=c.denominator
        v3=0
        while den%3==0:den//=3;v3+=1
        check(v3==e,'exact excess conductor in rational anchor')
        if e and first is None:
            first={'inverse_length':h,'inverse_odds':odd,'actual_state':x,
                   'anchor':str(c),'relative_clock':str(gamma)}
    check(x==703 and c==F(-631309582253049899323,328256967394537077627),
          'final paired cancellation')
    return {'first_fractional_anchor':first,'final_source':x,'final_anchor':str(c),
            'final_excess_odd_count':odd-6}


if __name__=='__main__':
    rows=[ancestors(F(-7,8)),ancestors(F(-7,64)),
          ancestors(value(F(-5),'10'*6+'1')),
          ancestors(value(F(-1),'1111101'))]
    check(any(r['center']==-7 and r['suffix']=='000101' for r in rows[1]['cycle_roots']),
          'first-illegal repair tail present')
    print(json.dumps({'ancestry':rows,'deep_height':deep_height(),
                      'paired_replay':paired_fractional_replay()},indent=2))

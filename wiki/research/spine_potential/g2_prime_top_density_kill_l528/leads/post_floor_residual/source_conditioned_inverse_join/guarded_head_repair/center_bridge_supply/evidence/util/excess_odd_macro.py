"""Check the displayed seven-extra-odd family and its exact unit guard.

No claim that these residue classes cover all fixed sources is made.
"""
from fractions import Fraction as F
import json
from util.center_math import check, literal, value, clock


def residue(word):
    r=0
    for h,bit in enumerate(word):
        if value(F(r),word[:h]).numerator%2!=int(bit):r+=2**h
    return r


rows=[]
for j in (1,2,7,31):
    W='110'*j+'10'*6+'1'
    V='1'*7+'0010010'+'110'*(j-1)+'10'*6+'1'
    r=residue(W);B=2**len(W)
    for cell in (2050,4237,6424):
        k=((cell-r)*pow(B,-1,6561))%6561
        n=r+B*k
        check(n>0 and n%6561==cell,'ordinary coherent CRT source')
        m=F(2048*n-1547,2187)
        check(m.denominator==1,'full incoming guard')
        m=m.numerator
        xs,w=literal(n,len(W));ys,v=literal(m,len(V))
        check(w==W and v==V and xs[-1]==ys[-1],'literal full pair')
        check(xs[3]==ys[14],'the join already occurs at original time three')
        check(clock(V)/clock(W)==F(2187,2048),'gain')
        check(0<m<n,'source order')
        check((m%3!=0)==(cell!=6424),'exact unit-cell distinction')
        c2=F(-3929,729)
        check(m-c2==F(n+5)/F(2187,2048),'paired rational anchor')
        rows.append({'j':j,'cell':cell,'n':n,'m':m,'unit':bool(m%3),
                     'M':len(V),'P':V.count('1')})

# Whole-prefix identity, independent of the unchanged suffix.
for n in (F(0),F(1),F(17)):
    m=(2048*n-1547)/2187
    check(value(m,'1'*7)==16*n+4,'seven-odd bank')
    check(value(16*n+4,'0010010')==value(n,'110'),'bank bridge')

prefix='1'*7+'0010010'
check(value(F(0),prefix)*2**14==24163,'complete prefix carry')
xx,ww=literal(8611,3);yy,vv=literal(8063,14)
check(ww=='110' and vv==prefix and xx[-1]==yy[-1]==9688,'smallest unit example')
for n in (2050,4237,6424,8611,43603):
    m=F(2048*n-1547,2187)
    check(m.denominator==1 and m.numerator%4==3,'five-map leading-11 failure')
for n in (5,7,10):
    check(F(2048*n+1547,2187).denominator!=1,'minus-cycle full guard fails')

check(2055%3==0 and 2055%9!=0,'macro input has exact ternary center depth one')
for n in range(3,1000,8):
    xs,w=literal(n,3)
    check(w=='110' and (xs[-1]+5)%9==0,'a completed minus-five period cannot trigger this cell')

print(json.dumps({'exact_integrality_cell_mod2187':2050,
                  'unit_cells_mod6561':[2050,4237],
                  'nonunit_cell_mod6561':6424,
                  'fixed_original_anchor':-5,'source_anchor':'-3929/729',
                  'tests':rows},indent=2))

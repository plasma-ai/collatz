"""Exact conductor and binary-packet checks; no universal census claim.

Run from the repository root with python -O. No imports execute exploratory searches.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json

EVIDENCE = Path(__file__).resolve().parents[1]
HERE = EVIDENCE / 'output'
ASSETS = EVIDENCE / 'assets'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def aff(w, m=3):
    out = [(F(1), F(0))]
    for e in w:
        a, c = out[-1]
        out.append((m*a / 2**e, (m*c+1) / 2**e))
    return out


def comp(f, g):
    return f[0]*g[0], f[0]*g[1]+f[1]


def inverse(f):
    return 1/f[0], -f[1]/f[0]


def data(w, m=3):
    a, c = aff(w, m)[-1]
    D = 2**sum(w)-m**len(w)
    N = int(c * 2**sum(w))
    x = F(N, D)
    vals = [u*x+v for u, v in aff(w, m)[:-1]]
    check(a*x+c == x, "fixed point")
    return D, N, vals


def orbit(start, m, b):
    x = start
    vals, w = [], []
    while x not in vals:
        check(len(vals) < 1000, "control did not close")
        vals.append(x)
        z = m*x+b
        check(z != 0, "zero control")
        e = 0
        while z % 2 == 0:
            z //= 2
            e += 1
        check(e > 0, "odd row")
        w.append(e)
        x = z
    check(x == start, "control transient")
    return tuple(w), vals


def smooth(x, primes=(2,3)):
    d = x.denominator
    for p in primes:
        while d % p == 0:
            d //= p
    return d == 1


def choose_chart(x, y):
    """An actual dyadic affine witness iff the target conductor divides source's."""
    q = x.denominator
    check(q % y.denominator == 0, "incompatible conductor")
    ny = (y*q).numerator
    s = 1
    while s <= q:
        s *= 2
    a = (s*ny*pow(x.numerator, -1, q)) % q if q > 1 else 1
    if a == 0:
        a = q
    T = F(a,s), y-F(a,s)*x
    check(0 < T[0] < 1 and all(smooth(z, (2,)) for z in T), "chart ring")
    return T


def paired(w, v, m, b):
    D, N, xs = data(w,m)
    Dt, Nt, ys = data(v,m)
    check((len(w),sum(w)) == (len(v),sum(v)), "same counts")
    T = choose_chart(xs[0], ys[0])
    check(comp(T, aff(w,m)[-1]) == comp(aff(v,m)[-1],T), "whole conjugacy")
    rows=[]
    for i in range(len(w)+1):
        Ti = comp(comp(aff(v,m)[i],T), inverse(aff(w,m)[i]))
        check(all(smooth(z,(2,m)) for z in Ti), "interface ring")
        check(Ti[0]*xs[i%len(w)]+Ti[1] == ys[i%len(v)], "phase image")
        rows.append(Ti)
    check(rows[-1] == T, "full chart seam")
    for i in range(len(w)):
        check(comp(rows[i+1],aff((w[i],),m)[-1])==comp(aff((v[i],),m)[-1],rows[i]),'both incident row maps')
    check(all(x.numerator%2 and x.denominator%2 for x in xs+ys),'exact accelerated valuations')
    return dict(source=w,target=v,m=m,b=b,T=list(map(str,T)),
                source_values=[str(b*x) for x in xs], target_values=[str(b*y) for y in ys],
                rank_decreases=max(b*y for y in ys)<max(b*x for x in xs),
                interfaces=[list(map(str,t)) for t in rows])


def parses(word, blocks):
    for s in range(len(word)):
        w = word[s:]+word[:s]
        reach = {0}
        for i in range(len(word)):
            if i in reach:
                for u in blocks:
                    if w[i:i+len(u)] == u:
                        reach.add(i+len(u))
        if len(word) in reach:
            return True
    return False


def main():
    states = json.loads((ASSETS/'seed_charts.json').read_text())['states']
    controls = json.loads((ASSETS/'controls.json').read_text())
    for c in controls:
        w, values = orbit(c['values'][0], c['m'], c['b'])
        check(list(w) == c['word'] and values == c['values'], 'literal control replay')
        c['covered_by'] = [i for i, st in enumerate(states)
                           if parses(w,[tuple(map(int,u)) for u,v in st['loops']])]
    audit=[]
    for si,st in enumerate(states):
        T=F(st['alpha']),F(st['gamma'])
        z=F(st['z'])
        defs5=[]
        for sw,tv in st['loops']:
            w,v=tuple(map(int,sw)),tuple(map(int,tv))
            check(comp(T,aff(w)[-1]) == comp(aff(v)[-1],T),f'identity {si}')
            check(aff(w)[-1][0]*z+aff(w)[-1][1] >= z,f'halfline {si}')
            check(T[0]*z+T[1] < z and T[0] <= 1,f'descent {si}')
            for tvp in aff(v)[:-1]:
                target=comp(tvp,T)
                check(any(sa>=target[0] and (sa-target[0])*z+sc-target[1]>0
                          for sa,sc in aff(w)[:-1]),f'phase domination {si}')
            l,r=comp(T,aff(w,5)[-1]),comp(aff(v,5)[-1],T)
            defs5.append([str(l[0]-r[0]),str(l[1]-r[1])])
        audit.append(dict(state=si,m5_defects=defs5,all_m5_identities=all(d==['0','0'] for d in defs5)))
    w5,_=orbit(347,3,5); v5,_=orbit(187,3,5)
    p5=paired(w5,v5,3,5)
    # The particularly short unit-slope witness for the proposed count-guard test.
    T=F(3,8),F(91,8)
    check(comp(T,aff(w5)[-1])==comp(aff(v5)[-1],T),'native5 explicit exact identity')
    p5['short_T']=list(map(str,T))
    raw_transport=comp(aff(v5)[-1],inverse(aff(w5)[-1]))
    D5=data(w5)[0]
    check(raw_transport==(F(1),F(-D5,2**22)),'native5 modular-only closing defect')
    p5['identity_start_end_chart']=list(map(str,raw_transport))
    p5['identity_start_native_defect']=str(5*raw_transport[1])
    raw59=controls[6]['word']; least59=controls[7]['word']
    cases=[p5,paired(raw59,least59,3,59),paired(controls[4]['word'],controls[5]['word'],5,1),
           paired((1,)*12+(2,3,7),tuple(map(int,'111311111212125')),3,1)]
    # A uniform, positive-slope conductor cancellation, disproving an overstatement.
    cancel=paired((1,3),(2,2),3,1)
    check(data((1,3))[2][0].denominator==7 and data((2,2))[2][0].denominator==1,'cancellation')
    # Modulo D is not a point seam. T=x+Db commutes with F only mod D.
    Fw=aff((1,3))[-1]; T=(F(1),F(7))
    l,r=comp(T,Fw),comp(Fw,T)
    check(l[0]==r[0] and l[1]-r[1]==F(49,16),'mod-only defect')
    # Four actual source phases with mass one for the worked P/Q chart.
    T=F(697,1024),F(-1305,1024)
    coeff=tuple(F(n,2048) for n in (2861,-489,2940,-3264))
    pf=aff((2,2,1))
    check(sum(coeff)==1 and tuple(sum(c*p[j] for c,p in zip(coeff,pf)) for j in (0,1))==T,'four-phase law')
    # The two blocks both close and lower maximum on every contracting concatenation.
    P=(2,2,1,1); Q=(2,2,1,1,2); Pv=(2,1,2,1); Qv=(1,2,1,2,2)
    dominance=[]
    for w,v,dom in ((P,Pv,(0,0,0,0)),(Q,Qv,(0,4,0,4,0))):
        sp,tp=aff(w),aff(v)
        for j,i in enumerate(dom):
            a,c=comp(tp[j],T)
            da,dc=sp[i][0]-a,sp[i][1]-c
            check(da>0 and dc>0,'whole-positive-ray phase comparison')
            dominance.append(dict(source=w,target=v,phase=j,source_phase=i,difference=[str(da),str(dc)]))
    fixture_w=P+5*Q; fixture_v=Pv+5*Qv
    fixture=paired(fixture_w,fixture_v,3,1)
    check(fixture['rank_decreases'],'P Q^5 rank')
    d,n,x=data(fixture_w)
    fixture['native_forcing']=x[0].denominator
    fixture['four_phase_coefficients']=list(map(str,coeff))
    fixture['worked_chart']=list(map(str,T))
    check(T[0]*x[0]+T[1]==data(fixture_v)[2][0],'worked chart at fixture')
    fixture['positive_ray_domination']=dominance
    dw,nw,xw=data((1,2,2)*4)
    check((dw,nw,gcd(dw,nw))==(517135,2378821,103427),'balanced repetition conductor')
    out=dict(controls=controls,chart_audit=audit,count_guard_cases=cases,
             conductor_cancellation=cancel,mod_only_defect='49/16',binary_fixture=fixture,
             balanced_repetition=dict(word=(1,2,2)*4,D=dw,N=nw,gcd=gcd(dw,nw),conductor=xw[0].denominator))
    (HERE/'reach.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Checked',len(states),'charts; multiplier-5 compatible entire charts:',sum(r['all_m5_identities'] for r in audit))
    print('Controls:',[(c['name'],''.join(map(str,c['word'])),c['covered_by']) for c in controls])
    print('Whole-word exact charts:',[(c['b'],c['m'],c['T'],c['rank_decreases']) for c in cases])
    print('Native5 simpler exact chart:',p5['short_T'])
    print('P Q^5 primitive counts:',len(fixture_w),sum(fixture_w),'minimum',min(x),'conductor',x[0].denominator)
    print('P Q^5 maxima:',max(x),max(data(fixture_v)[2]))
    print('All exact checks passed.')


if __name__ == '__main__':
    main()

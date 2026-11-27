"""First tests of a single rise followed by unrestricted decreasing steps."""

from fractions import Fraction as F
import json

from burst_native import check, orbit, word_source



def single_rise():
    cases = 0
    prefixes = 0
    max_carry = F(0)
    for r in range(0,129):
        for tail_pattern in ((2,), (3,), (2,3), (5,2,2), (12,2,3,2)):
            tail = tuple(tail_pattern[i % len(tail_pattern)] for i in range(3*r+7))
            word = (1,)*r+tail
            p0,A,C,base = word_source(word)
            for lift in (0,1):
                p = p0 + lift*(1 << (A+1))
                if p == 1:
                    continue
                rows = orbit(p,cap=len(word))
                t,n,a,c,b,v = rows[-1]
                check(n < p, 'unimodal tail not long enough')
                check(all(row[-1] == word[i-1] for i,row in enumerate(rows) if i),
                      'unimodal source did not realize word')
                e = F(c,b)
                check(e < 3, 'unimodal carry bound failed')
                check(p**3*b-(1 << a)*n**3 >= p*t*b, 'unimodal CP failed')
                max_carry = max(max_carry,e)
                cases += 1
                prefixes += len(rows)-1
    out = {'unimodal_sources':cases,'native_prefixes':prefixes,
           'max_carry':str(max_carry),
           'source_scope':'Separate parameterized sources, not successive exchanges.'}
    small_sources=[]
    for p in range(3,63,2):
        rows=orbit(p)
        t,q,A,C,b,a=rows[-1]
        check(q<p,'small native first descent did not occur')
        seen_fall=False
        unimodal=True
        for row in rows[1:]:
            if row[-1]>=2:
                seen_fall=True
            elif seen_fall:
                unimodal=False
        if unimodal:
            check(F(C,b)<3,'small unimodal carry')
            check(p**3*b-(1 << A)*q**3>=p*t*b,'small unimodal price')
            small_sources.append(p)
    out['small_native_unimodal_sources']=small_sources
    p=71
    rows=orbit(p)
    t,q,A,C,b,a=rows[-1]
    check(F(C,b)>3,'constant carry counterexample failed')
    check(F(C,b)<=2*(p-q)-1,'weighted carry repair failed at 71')
    out['constant_carry_counterexample']={'p':p,'q':q,'t':t,'A':A,
                                         'E':str(F(C,b)),
                                         'weighted_cap':2*(p-q)-1}

    # An entire expanding 12-repeat family exceeds the constant carry cap.
    k=8
    p=2**(3*k+1)-5
    rows=orbit(p,cap=2*k,stop_descent=False)
    t,n,A,C,b,a=rows[-1]
    check(all(row[-1]==(1,2)[(i-1)%2] for i,row in enumerate(rows) if i),
          '12-repeat source failed')
    check(all(row[1]>p for row in rows[1:]),'12-repeat first-descent assertion')
    check(F(C,b)==5*(1-F(8,9)**k) and F(C,b)>3,'12-repeat carry')
    out['repeat_carry_counterexample']=[p,k,t,n,str(F(C,b))]

    controls=[]
    for mult,sign,p in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        rows=orbit(p,mult,sign,cap=300,stop_descent=False)
        fail=next(row for row in rows[1:]
                  if p**3*row[4]-(1 << row[2])*min(p,row[1])**3 < p*row[0]*row[4])
        controls.append([mult,sign,p,fail[0],fail[1],fail[2]])
    out['first_control_CCP_failures']=controls
    check(cases == 1289 and prefixes == 133333, 'single-rise coverage')
    return out

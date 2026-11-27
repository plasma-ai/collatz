"""Exact paired-guard regressions; called by the owning evidence entry point."""


def run(check):
    from fractions import Fraction as F
    import json
    from pathlib import Path

    OUT=Path(__file__).resolve().parents[1]/"output"
    OUT.mkdir(exist_ok=True)
    checks=0


    def ck(ok, label):
        nonlocal checks
        checks+=1
        check(bool(ok),str(label))


    def aff(w,a=1,b=0):
        den=1
        for c in w:
            if c=='O':a,b=3*a,3*b+den
            den*=2
        return F(a,den),F(b,den)


    def native(x,w):
        for c in w:
            ck((x&1)==(c=='O'),('native',x,c,w))
            x=(3*x+1)//2 if c=='O' else x//2
        return x


    def v2(x):
        ck(x!=0,'valuation not infinite')
        return (abs(x)&-abs(x)).bit_length()-1


    def v3(x):
        ck(x!=0,'finite ternary valuation')
        v=0
        while x%3==0:
            x//=3;v+=1
        return v


    def prefix(q):
        return 'EOEEEEEEOOEEEEEO'+'OEE'*(q-3)


    def source_guard(word,target,modulus):
        a,b=aff(word,1,-7)
        den=max(a.denominator,b.denominator)
        aa,bb=int(a*den),int(b*den)
        mod=den*modulus
        return (target*den-bb)*pow(aa,-1,mod)%mod,mod.bit_length()-1


    def original_lift(y,bits):
        ck(y%16==11,'original power coset')
        a=3
        for k in range(4,bits):
            if pow(3,a,1<<(k+1))!=y%(1<<(k+1)):a+=1<<(k-2)
        mod=1<<(bits-2)
        ck(pow(3,a,1<<bits)==y,'power-three lift')
        a0,step=3431988929960215,12353467925678940
        ck((a-a0)%4==0,'original exponent compatibility')
        j=((a-a0)//4)*pow(step//4,-1,mod//4)%(mod//4)
        A=a0+step*j;B=3*(A-3)//2
        ck(A%mod==a and A+4<B,'actual original and companion eligibility')
        return {'j_residue':j,'j_modulus':mod//4,'A_residue':a,'A_modulus':mod,'B':B}


    G8=('EEOEEOEO','OOEEOEEE','EEEEEOOO')
    G10A=('EEOEEOOEEO','OOEEOEOEEE','EEEEEOEOOO')
    G10B=('EEOOEEEOEO','OOEOEEOEEE','EEEOEEEOOO')
    GTOF3=('EEOEEOEEE','OOEEOEEOO','EEEEEOOEO')
    FTOG=('OOOOEE','EEOEEE','EEEOOO')
    G15=tuple(a+b for a,b in zip(GTOF3,FTOG))
    F6=('OOEEEE','EEEEOO','EEOOEE')
    FTERM=('OOEEOOEE','EEEEEEEO','EEOOOOOE')


    def test_return(words,residue,forms,result):
        n=len(words[0]);den=1<<n
        ck(all(len(w)==n for w in words),'equal clocks')
        for (a,b),(c,d),w in zip(forms,result,words):
            ck(aff(w,a,b)==(F(c,den),F(d,den)),('affine',words,w))
            for k in (0,1,7):native(residue+k*den,w) if (a,b)==(1,0) else native(a*(residue+k*den)+b,w)


    for words,residue,a,b in ((G8,179,27,31),(G10A,883,81,157),(G10B,11,81,133),(G15,15411,729,4805)):
        den=1<<len(words[0])
        test_return(words,residue,((1,1),(1,0),(27,-1)),((a,b+den),(a,b),(27*a,27*b-den)))
        ck(b<den-a,'strict return for every positive parameter')
        for j in (0,1,7,19):
            d=residue+j*den;dp=(a*d+b)//den
            expected=3+v3(5*d+1) if words==G8 else {157:1,133:2,4805:3}[b]
            ck(v3(10*dp-1)==expected,'literal ternary successor valuation')

    ck(native(884,G10A[0])==71 and native(883,G10A[1])==70,'ternary guard change source/old')
    ck(native(27*883-1,G10A[2])==27*70-1,'ternary guard change new')
    ck(883%9==1 and 70%9==7,'mod-nine condition is not invariant')

    # Complete J/K odd-source exit tables, including the unbounded g case.
    for x in range(1,2048,2):
        v=v2(5*x-1)
        for typ,c,b in (('J',9,-2),('K',27,-5)):
            vals=(x,9*x-1,c*x+b)
            if v>=4:
                words=('OEE','EEO','OOE' if typ=='J' else 'EOE')
                y=(3*x+1)//8;want=(y,9*y-1,27*y-5)
            elif v==1:
                words=('O','E','O' if typ=='J' else 'E')
                y=(3*x+1)//2;want=(y,3*y-2,9*y-7)
            elif v==2:
                words=('OEO','EEE','OOO' if typ=='J' else 'EOO')
                y=(9*x-1)//8;want=(y+1,y,27*y-1)
            else:
                g=v2(3*x+1)-1;h,s=divmod(g,3)
                negword=('OEO'*(h+1))[:g]
                words=('O'+'E'*g,'EE'+'O'*(g-1),('O' if typ=='J' else 'E')+negword)
                y=(3*x+1)//(1<<(g+1))
                want=(y,3**g*y-1,3**(2*h+2+(s>0))*y+(-7,-10,-5)[s])
            ck(tuple(native(a,w) for a,w in zip(vals,words))==want,('complete exit',typ,x,v))

    # Every g is represented by its exact native negative-cycle prefix.
    for g in range(3,61):
        h,s=divmod(g,3);a=3**g;b=3**(2*h+2+(s>0));c=(-7,-10,-5)[s]
        for u in ((1,7) if g%2 else (5,11)):
            x=((1<<(g+1))*u-1)//3
            ck(v2(3*x+1)==g+1,'exact unbounded g input')
            w=('OEO'*(h+1))[:g]
            for typ,coef,offset in (('J',9,-2),('K',27,-5)):
                words=('O'+'E'*g,'EE'+'O'*(g-1),('O' if typ=='J' else 'E')+w)
                ck(tuple(native(vv,ww) for vv,ww in zip((x,9*x-1,coef*x+offset),words))==(u,a*u-1,b*u+c),'unbounded g native exit')
        for u in (2,6,14,38):
            nh,ns=divmod(g+1,3)
            want=(u//2,3**(g+1)*(u//2)-1,3**(2*nh+2+(ns>0))*(u//2)+(-7,-10,-5)[ns])
            words=('E','O','O' if c&1 else 'E')
            ck(tuple(native(v,w) for v,w in zip((u,a*u-1,b*u+c),words))==want,'even F fold')

    test_return(F6,35,((1,0),(27,-1),(81,-7)),((9,5),(243,71),(729,-43)))
    test_return(FTERM,147,((1,0),(27,-1),(81,-7)),((81,125),(81,125),(19683,-857)))

    # Full T exits, allowing the returned source to be even.
    for u in range(2,1024):
        vals=(u,3*u-2,9*u-7)
        if u%4==1:
            words=('OE','OE','EO');y=(3*u+1)//4;want=(y,3*y-2,9*y-7)
        elif u%4==2:
            words=('EO','EE','OO');d=(3*u-2)//4;want=(d+1,d,27*d-1)
        elif u%4==0:
            words=('EE','EO','OE');x=u//4;want=(x,9*x-1,27*x-5)
        else:
            words=('OO','OO','EE');d=(9*u-7)//4;want=(d+3,3*d+2,d)
        ck(tuple(native(v,w) for v,w in zip(vals,words))==want,'complete T exit')

    # The gap-three repair is a literal return to G, with the same companion labels.
    HTOG=('EEEEEOOOOEE','OEEOOEEOEEE','OEOOEEOEEOO')
    test_return(HTOG,477,((1,3),(1,0),(3,2)),((81,2323),(81,275),(2187,5377)))

    # Failure of domination by both current companions on a whole native cylinder.
    u=66559
    sx=native(u,'O'*9);lo=native(3*u-1,'EE'+'O'*7);hi=native(27*u-10,'OOEOOOEEE')
    ck(sx==(19683*u+19171)//512 and lo==(6561*u+6049)//512 and hi==(6561*u-2143)//512,'joint counterexample identities')
    ck(sx>max(lo,hi) and u%3==1,'joint counterexample order and ternary guard')

    # Full actual-original families, including both q and repeated-return parameters.
    families=[]
    for kind in ('G8_terminal','F6_terminal'):
        for q in range(3,12):
            sw0='EEOEEOEEO'+'OEE'*q+'OEO'
            ow0='EOEEOOEOO'+'EEO'*q+'EEE'
            nw0=prefix(q)+'OEEOO'
            sa,sb=aff(sw0,1,-7);oa,ob=aff(ow0,1,-1);na,nb=aff(nw0,81,-1)
            ck((sa,sb)==(oa,ob+1) and (na,nb)==(27*oa,27*ob-1),'original G entry')
            for k in range(13):
                if kind=='G8_terminal':
                    pre=sw0+G8[0]*k
                    sw=pre+'OEE';ow=ow0+G8[1]*k+'EEO';nw=nw0+G8[2]*k+'OOE'
                    target,modulus=13,16;L=3*q+8*k+15
                else:
                    pre=sw0+GTOF3[0]+F6[0]*k
                    sw=pre+FTERM[0];ow=ow0+GTOF3[1]+F6[1]*k+FTERM[1]
                    nw=nw0+GTOF3[2]+F6[2]*k+FTERM[2]
                    target,modulus=147,512;L=3*q+6*k+29
                ck(len(sw)==len(ow)==len(nw)==L,'original family clocks')
                ck(aff(sw,1,-7)==aff(ow,1,-1),'original affine merger')
                yr,bits=source_guard(pre,target,modulus)
                Y=yr+(1<<(bits+3))
                s=native(Y-7,sw);o=native(Y-1,ow);native(81*Y-1,nw)
                ck(s==o and s%2==1,'literal odd source/old merger')
                Z=native(Y-7,'EEOEEOEEO');z=native(Z,'OEE'*q)
                d=native(Y-1,ow0)
                ck(v2(5*Z-1)==3*q+2 and d==(9*z-1)//8 and d%9==1,'maximal q and integer D')
                ck(3**(q+2)*(135*Y+483)==2**(3*q+11)*(10*d-1),'both-prime entry equation')
                ck(v3(10*d-1)==q+3,'exact original ternary valuation')
                # This small binary representative is not a power of three;
                # the actual original is supplied by the independent exponent lift.
                lift=original_lift(yr,bits)
                ck(lift['B']>=72*(L+1),'retained early rank height guard')
                if kind=='G8_terminal':ck(v2(229*d-31)==8*k,'maximal G return count')
                else:
                    u0=native(d+1,GTOF3[0])
                    ck(v2(11*u0-1)==6*k+4,'maximal F return count')
                if q==3 and k<2:families.append({'kind':kind,'q':q,'k':k,'Y_residue':yr,'Y_bits':bits,'lift':lift,'L':L})

    # Original lifts of both finite counterexample cylinders.
    for q in range(3,12):
        for pre,target,mod in (('EEOEEOEEO'+'OEE'*q+'OE',1023,1024),
                               ('EEOEEOEEO'+'OEE'*q+'OEO',884,1024)):
            yr,bits=source_guard(pre,target,mod)
            lifted=original_lift(yr,bits)
            ck(lifted['B']>=72*(len(pre)+11),'counterexample lifts before original payment')

    # Control cycles are native and fail the original plus-three OO entry.
    cycles=[(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
            (5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]
    for a,c,cy in cycles:
        for i,x in enumerate(cy):ck(((a*x+c)//2 if x&1 else x//2)==cy[(i+1)%len(cy)],'native control cycle')
        for n in (3,7,11,15):ck(((a*n+c)//2)%2==0,'native control fails OO source guard')

    report={'checks':checks,'families':families,'joint_envelope_counterexample':[u,sx,lo,hi],
            'scope':'exact finite regression; universal identities and guard arguments require the proof'}
    (OUT/'paired_exact.json').write_text(json.dumps(report,indent=2)+'\n')

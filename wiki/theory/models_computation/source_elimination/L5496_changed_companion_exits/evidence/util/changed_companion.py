"""Exact finite regression helper; invoked by the owning evidence main."""


def run(check):
    """Exact finite regressions for the A+4 adapter at the L5495 maximal return.
    No convergence claim. Native words, affine coefficients, original exponent
    lifts and four control cycles are checked without constructing giant originals.
    """
    from fractions import Fraction as F
    from pathlib import Path
    import json
    OUT=Path(__file__).resolve().parents[1]/'output'
    OUT.mkdir(parents=True,exist_ok=True)
    checks=0

    def ck(ok,msg):
     nonlocal checks
     checks+=1
     check(ok,str(msg))

    def aff(w,a,b):
     den=1
     for c in w:
      if c=='O':a*=3;b=3*b+den
      den*=2
     return F(a,den),F(b,den)

    def native(x,w):
     for c in w:
      ck((x&1)==(c=='O'),('native',x,c,w))
      x=(3*x+1)//2 if c=='O' else x//2
     return x

    def v2(x):
     ck(x!=0,'nonzero valuation')
     return (abs(x)&-abs(x)).bit_length()-1

    def pword(q):
     if q==0:return 'EOEEEEE'
     if q==1:return 'EOEEEEEEOO'
     if q==2:return 'EOEEEEEEOOEEE'
     return 'EOEEEEEEOOEEEEEO'+'OEE'*(q-3)

    def linear(q):
     return [(36,-14),(108,-28),(36,-8)][q] if q<3 else (36,-7)

    def y_guard(q,r,odd):
     v=3*q+r;bits=v+10
     y=((1<<(v+9))*odd-483)*pow(135,-1,1<<bits)%(1<<bits)
     return y,bits

    def lift3(y,bits):
     ck(y%16==11,'correct base power coset')
     a=3
     for k in range(4,bits):
      if pow(3,a,1<<(k+1))!=y%(1<<(k+1)):a+=1<<(k-2)
     ck(pow(3,a,1<<bits)==y%(1<<bits),'power-three lift')
     return a,1<<(bits-2)

    def original_lift(a,mod):
     a0=3431988929960215; da=12353467925678940
     ck((a-a0)%4==0,'original compatible')
     j=((a-a0)//4)*pow(da//4,-1,mod//4)%(mod//4)
     A=a0+da*j;B=(3*(A-3))//2
     ck(A%mod==a%mod and 2*B//3+3==A,'actual original exponent')
     ck(A+4<B,'original eligibility A+4 below B')
     return j,A,B

    rows=[]
    for q in range(25):
     sw='EEOEEOEEO'+'OEE'*q;kw=pword(q)
     sa,sb=aff(sw,1,-7);ka,kb=aff(kw,81,-1)
     c,b=linear(q)
     ck((ka,kb)==(c*sa,c*sb+b),('affine adapter',q))
     ck(len(kw)==3*q+7 and len(sw)==3*q+9,'clocks')
     for r in (1,2,3):
      for odd in (1,3,5,7,19):
       yr,bits=y_guard(q,r,odd);Y=yr+(1<<(bits+3))
       z=native(Y-7,sw);K=native(81*Y-1,kw)
       ck(K==c*z+b and z%2==1,('adapter point',q,r))
       ck(v2(5*z-1)==r,'maximal return exit')
       aa,mod=lift3(yr,bits);original_lift(aa,mod)
       if r==2:
        U=native(z,'OE')
        ex=['E','EEEE','EE'][q] if q<3 else 'OEE'
        C,D=[(24,-13),(9,-4),(12,-5)][q] if q<3 else (18,-7)
        P=native(K,ex)
        ck(U%2==1 and P==C*U+D and P%2==1 and P>=U,'fractional repair protected')
     if q<6:rows.append({'q':q,'source_word':sw,'new_kappa_word':kw,'pair':[c,b]})

    # A genuine two-parameter merger through the valuation-one exit.
    # q>=3, then k positive-centre returns, then a new finite terminal.
    mergers=[]
    for q in range(3,12):
     for k in range(10):
      sw='EEOEEOEEO'+'OEE'*q+'O'+'OE'*k+'OOEEEOOEE'
      kw=pword(q)+'OEE'+'EO'*k+'EEOEEEEEO'
      sa,sb=aff(sw,1,-7);ka,kb=aff(kw,81,-1)
      ck((sa,sb)==(ka,kb),'two parameter affine merger')
      ck(len(sw)==len(kw)==3*q+2*k+19,'two parameter clocks')
      # V, the source before the final nine letters, is 67 mod1024.
      pre=sw[:-9];a,b=aff(pre,1,-7);D=a.denominator
      # Both fractions have a common power-of-two denominator.
      D=max(a.denominator,b.denominator);aa=int(a*D);bb=int(b*D)
      mod=1024*D
      yr=((67*D-bb)*pow(aa,-1,mod))%mod
      bits=mod.bit_length()-1
      Y=yr+(1<<(bits+2))
      z0=native(Y-7,'EEOEEOEEO');z=native(z0,'OEE'*q)
      U=native(z,'O');V=native(U,'OE'*k)
      ck(v2(5*z0-1)==3*q+1,'q is maximal')
      ck(v2(U-1)==2*k+1 and V%1024==67,'k is maximal')
      s=native(Y-7,sw);p=native(81*Y-1,kw)
      ck(s==p==(81*V+205)//512 and s%2==1,'literal odd merger')
      aexp,amod=lift3(yr,bits);j,A,B=original_lift(aexp,amod)
      ck(B>=72*(len(sw)+1),'early-rank size guard')
      # Every odd-prefix numerator has nonzero constant after adding denominator.
      x=Y-7;ap=1;bp=-7;den=1
      for letter in sw:
       if x&1:ck(bp+den!=0,'no hidden pure ternary rank payment')
       if letter=='O':ap*=3;bp=3*bp+den;x=(3*x+1)//2
       else:x//=2
       den*=2
      ck(bp+den!=0,'endpoint rank constant nonzero')
      if q==3 and k<3:
       mergers.append({'q':q,'k':k,'Y_residue':yr,'Y_bits':bits,'A_residue':aexp,'A_modulus':amod,'original_j_residue':j,'source_word':sw,'new_kappa_word':kw})

    # Four native cycles and the literal OO guard distinguishing the source entry.
    cycles=[(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),(5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]
    for a,c,cy in cycles:
     for i,x in enumerate(cy):ck(((a*x+c)//2 if x&1 else x//2)==cy[(i+1)%len(cy)],'control cycle')
     for n in (3,7,11,15):ck(((a*n+c)//2)%2==0,'control forbids OO entry')
    report={'scope':'finite exact finite regressions plus symbolic identities; no global coverage','checks':checks,'adapter_rows':rows,'merger_rows':mergers}
    (OUT/'changed_companion.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'checks':checks,'adapter_q':25,'exit_classes':3,'two_parameter_mergers':90,'sample_mergers':mergers[:1]},indent=2))

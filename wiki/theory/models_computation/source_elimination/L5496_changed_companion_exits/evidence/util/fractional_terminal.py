"""Exact finite regression helper; invoked by the owning evidence main."""


def run(check):
    """Same-companion unbounded terminal in the repaired valuation-two exit."""
    from fractions import Fraction as F
    from pathlib import Path
    import json
    OUT=Path(__file__).resolve().parents[1]/'output'
    OUT.mkdir(parents=True,exist_ok=True)

    def ck(p,m):
     check(p,str(m))

    def aff(w,a,b):
     d=1
     for c in w:
      if c=='O':a*=3;b=3*b+d
      d*=2
     return F(a,d),F(b,d)

    def native(x,w):
     for c in w:
      ck((x&1)==(c=='O'),('native',x,c,w))
      x=(3*x+1)//2 if c=='O' else x//2
     return x

    def v2(x):return (abs(x)&-abs(x)).bit_length()-1

    def lift3(y,bits):
     ck(y%16==11,'base coset');a=3
     for b in range(4,bits):
      if pow(3,a,1<<(b+1))!=y%(1<<(b+1)):a+=1<<(b-2)
     ck(pow(3,a,1<<bits)==y,'power lift')
     return a,1<<(bits-2)
    rows=[];num=0
    for q in range(12):
     for h in range(3,19):
      pre='EEOEEOEEO'+'OEE'*q+'OE'
      sw=pre+'O'*h+'EE'
      kw='EOEEOOEOO'+'EEO'*q+'EEEE'+'O'*(h-2)+'EO'
      ck(aff(sw,1,-7)==aff(kw,1,-1),'affine merger')
      ck(len(sw)==len(kw)==13+3*q+h,'clocks')
      a,b=aff(pre,1,-7);D=max(a.denominator,b.denominator);aa=int(a*D);bb=int(b*D)
      ur=(1<<h)*((5*pow(3,h,8))%8)-1;M=(1<<(h+3))*D
      yr=((ur*D-bb)*pow(aa,-1,M))%M;bits=M.bit_length()-1
      Y=yr+4*M
      Z=native(Y-7,'EEOEEOEEO');z=native(Z,'OEE'*q);U=native(z,'OE')
      ck(v2(5*Z-1)==3*q+2 and v2(5*z-1)==2,'correct return and exit')
      ck(v2(U+1)==h,'actual odd run')
      w=(U+1)//(1<<h)
      ck(w%8==(5*pow(3,h,8))%8,'odd meeting guard')
      meeting=native(Y-7,sw)
      ck(meeting==native(Y-1,kw)==(3**h*w-1)//4 and meeting%2==1,'literal odd meeting')
      ar,am=lift3(yr,bits)
      a0=3431988929960215;da=12353467925678940
      j=((ar-a0)//4)*pow(da//4,-1,am//4)%(am//4)
      A=a0+da*j;B=3*(A-3)//2
      ck(A%am==ar and B>=72*(len(sw)+1),'actual original and early-rank size guard')
      num+=1
      if q==0 and h<6:rows.append({'q':q,'h':h,'Y_residue':yr,'Y_bits':bits,'A_residue':ar,'A_modulus':am,'j_residue':j,'source_word':sw,'kappa_word':kw})
    report={'checked_parameter_pairs':num,'samples':rows,'scope':'symbolic and native finite regressions; universal deduction in the owning proof'}
    (OUT/'fractional_terminal.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

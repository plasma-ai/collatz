"""Literal affine guards, precision traps, and sparse-deletion first tests."""
from fractions import Fraction

def need(p,m):
    if not p:raise ValueError(m)
def T(n,a=3,b=1):return n//2 if n%2==0 else (a*n+b)//2
def val(n,p):
    need(n!=0,'valuation of zero')
    k=0
    while n%p==0:n//=p;k+=1
    return k
def rank(n):
    n//=2**val(n,2)
    return Fraction(2,3)**val(n+1,3)*(n+1)
def affine_path(base,slope,word):
    rows=[(base,slope)]
    for d in word:
        need(base>1 and slope>=0,'positive halted guard')
        need(base%2==(d=='O') and slope%2==0,'all-parameter literal parity')
        base,slope=((3*base+1)//2,3*slope//2) if d=='O' else (base//2,slope//2)
        rows.append((base,slope))
    return rows
def primitive(a,b):
    for i,(x,dx) in enumerate(a):
        for j,(y,dy) in enumerate(b):
            if i==len(a)-1 and j==len(b)-1:continue
            if dx==dy:need(x!=y,'earlier identical affine row')
            else:
                z=Fraction(y-x,dx-dy)
                need(z<0 or z.denominator!=1,'earlier nonnegative parameter meeting')
def families():
    inputs=[(1317690363,103079215104,950880807,74384733888,'OOEOOEOOEOEOOEOOEOOEOOEOOEOEOOOOEE','OOOEO'),
            (48127,25165824,48125,25165824,'OOOOOOOOOOEOOEEEOEEEO','OEEOOOOOOOEOOOEOEOOEE')]
    result=[]
    for i,(n,dn,p,dp,wn,wp) in enumerate(inputs):
        a=affine_path(n,dn,wn);b=affine_path(p,dp,wp)
        need(a[-1]==b[-1],'all-parameter meeting')
        primitive(a,b)
        for x,dx in a:
            h=val(x,2);nu=val(x//2**h+1,3)
            need(dx%2**(h+1)==0,'fixed binary valuation')
            need((dx//2**h)%3**(nu+1)==0,'fixed ternary valuation')
            need(rank(x)>=n+1,'base original nonpayment')
            need(Fraction(dx//2**h)*Fraction(2,3)**nu>=dn,'slope original nonpayment')
        if i==0:
            need(n%3==p%3==dn%3==dp%3==0,'canonical ranks in family A')
            need(9*(p+1)<8*(n+1) and 9*dp<8*dn,'family A contraction')
        else:
            need(n%3==1 and dn%3==0 and p==n-2,'family B rank gain')
            need(val(n+5,2)==2 and dn%8==0,'nonpacket guard')
        for aa,bb in ((3,-1),(5,1)):
            need(T(n,aa,bb)%2==0,'native cousin must fail second O')
        result.append({'name':'AB'[i],'source':[n,dn],'incoming':[p,dp],'words':[wn,wp],'meeting':a[-1],'clocks':[len(wn),len(wp)],'symbolic_rows_checked':len(a)+len(b)})
    return result
def traps():
    out=[]
    for M in range(1,5):
        P=2*3**M;s=2*P+M+2;mod=3**(s+3)
        z=((3**(s+2)-1)*pow(2,-(P+3),mod))%mod
        if z%2==0:z+=mod
        I=lambda n,a:(2**a*n-1)//3
        need(z>0 and z%2==1 and z%9==1,'trap meeting')
        x=I(z,2);y=I(z,P+2)
        need(x<y and val(y-x,3)==M,'same residue precision')
        x1=I(x,2);y1=I(y,2)
        need(val(x1+1,3)==M-1 and val(y1+1,3)==s,'valuation reversal')
        need(rank(y1)<rank(x1),'rank reversal')
        p=y1
        for _ in range(s):
            need(p%3==2,'legal long tail');p=I(p,1);need(p>0,'positive long tail')
        q=x1
        for _ in range(M-1):need(q%3==2,'short tail legal');q=I(q,1)
        need(q%3!=2,'same tail must fail')
        need(p<x and val(p+1,3)==0,'canonical smaller endpoint')
        out.append({'M':M,'P':P,'s':s,'z':z,'x':x,'y':y,'canonical_endpoint':p})
    return out
def sparse_avoidance():
    out=[]
    for k in (2,8,32,128,512):
        M=3*k+3
        for offset in range(1,65):
            t=2**M+offset;x0=2**M*t-10;x=x0
            least=x.bit_count();good=least>2
            for j in range(k):
                need(x==9**j*2**(M-3*j)*t-10,'same-source block formula')
                for d in (0,1,1):
                    need(x>1 and x%2==d,'literal EOO guard')
                    x=T(x);least=min(least,x.bit_count());good &= x.bit_count()>2
            if good:break
        else:raise ValueError('no sparse-avoidance witness in test')
        need(x>x0 and val(x0+10,2)>=3*k,'expansion and finite original budget')
        out.append({'blocks':k,'precision':M,'free_parameter':t,'source':x0,'target':x,'min_one_bits_all_native_values':least,'bitlength_gain':x.bit_length()-x0.bit_length(),'actual_steps':3*k})
    return out

def main():
    a, b, c = families(), traps(), sparse_avoidance()
    need([r['clocks'] for r in a] == [[34, 5], [21, 21]], 'literal clocks')
    need([r['M'] for r in b] == [1, 2, 3, 4], 'precision coverage')
    need(c[-1]['actual_steps'] == 1536 and c[-1]['bitlength_gain'] == 87,
         'long same-integer avoidance witness')
    return {'families': a, 'precision_traps': b, 'sparse_avoidance': c}

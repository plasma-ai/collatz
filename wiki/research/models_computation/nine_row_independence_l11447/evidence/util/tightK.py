import signK
from signK import chi
import inspect
exec(inspect.getsource(signK.tables).replace('360','560').replace('679000','649000').replace('12100','19000').replace('720*','1120*'),signK.__dict__)
tables=signK.tables
from math import gcd
import orders9 as old
from signK import A
base={}
for n in range(2,95001):
    if n%8==0:continue
    m=n;phi=n;r=1;p=2
    while m>1:
        if p*p>m:p=m
        if m%p==0:
            phi=phi//p*(p-1);r*=2
            while m%p==0:m//=p
        p+=1
    if phi>=280*r:continue
    base[n]=(sum(A[80000*i//n] for i in range(1,n//2+1) if gcd(i,n)==1)*(2 if n>2 else 1)+phi-1)//phi
assert __debug__
src=inspect.getsource(old.explore)
assert src.count("T=685000")==1
exec(src.replace("T=685000","T=649000"),old.__dict__)
U=tables()
print("conditional orders",len(U),"maxima",[max((v[s],n) for n,v in U.items()) for s in range(2)])
def run(upper):
    W=old.V[0]
    W.clear()
    W.update({n:v for n,v in base.items() if n%8})
    for n,v in U.items():
        W[n]=max([0]+[u for u in v if u<=upper])
    # J's combination with P=0 still reads the unused second entry.
    old.V[1]={n:0 for n in W}
    assert all(v[1]<=upper for v in U.values())
    orders=[n for n,v in U.items() if v[0]>upper]
    print("threshold",upper,"orders",len(orders),orders)
    for M in [4,12]:
        for s in [0,1]:
            gaps=[(u,n) for n in orders for u in range(1,n//(2*M)+1) if gcd(u,n)==1 and chi(u)==s]
            print('mf',M,'side',s,'gaps',len(gaps))
    z=old.explore(0)
    print("survivors",len(z))
    return z
if __name__=='__main__':
    try:
        run(930000)
    except AssertionError as exc:
        # This trial is a negative result. Check which test actually failed.
        tb=exc.__traceback__
        while tb.tb_next:tb=tb.tb_next
        ctx=tb.tb_frame.f_locals
        assert tb.tb_frame.f_code.co_name=='explore' and ctx['k']==5 and ctx['slack']==-123112
        print("INCONCLUSIVE 0.930 at size 5, extension argument unavailable")
    else:
        raise AssertionError('expected extension failure')

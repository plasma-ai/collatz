from signK import tables,chi
from math import gcd
import orders9 as old
import inspect
import replayK
assert __debug__
src=inspect.getsource(old.explore)
assert src.count("T=685000")==1
exec(src.replace("T=685000","T=679000"),old.__dict__)
U=tables()
print("conditional orders",len(U),"maxima",[max((v[s],n) for n,v in U.items()) for s in range(2)])
def run(upper):
    W=old.V[0]
    W.clear()
    W.update({n:v for n,v in replayK.vals.items() if n%8})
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
    assert not run(900000)
    print("PASS 0.900")

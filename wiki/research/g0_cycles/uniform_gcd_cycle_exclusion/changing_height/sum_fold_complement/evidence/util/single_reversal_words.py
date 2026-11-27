import itertools
def rho(word):
    out=0;E=0
    for e in word: out=3*out+2**E; E+=e
    return out
surv=[(1,2,1),(2,4,2),(3,5,1),(3,5,2),(5,8,1),(5,8,2),(5,8,3)]
found=[];n=0
for t,a,H in surv:
    D=2**a-3**t; M=2**a+3**t
    for vl in itertools.product(range(1,a+1),repeat=t-1):
        X=a+H-sum(vl)
        if X<2*H+1: continue
        w=list(vl)+[X]+list(vl)+[X-2*H]
        n+=1
        if rho(w)%(D*M)==0: found.append((t,a,H,w))
print('words checked',n,'integral cycles found',found)

if n != 27 or found:
    raise RuntimeError("single-reversal enumeration failed")

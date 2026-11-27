"""First-departure identities and the complete residual root list."""
from .boundary import need

def minus(a):return (3*a-1)//2 if a%2 else a//2

def first_tests():
    paths=[]
    for anchor,minimum in [(14,9),(20,20)]:
        for a in range(1,minimum):
            x=a;seen=set();path=[]
            while x not in seen:
                need(x!=anchor,'complete small-ancestor exclusion')
                seen.add(x);path.append(x);x=minus(x)
                need(len(path)<1000,'finite test path closes')
            paths.append(dict(anchor=anchor,start=a,path=path,repeat=x))
    need(3**16*19**9>2**16*39**9,'anchor20 efficiency')
    need(3**15*8**8>2**15*17**8,'anchor14 efficiency')
    need(3**16>2**25 and 3**15>2**23 and 3**10<2**16,'binary comparisons')
    cases=[]
    for N in [6,12,18,24,30,60,120]:
        A=2*N//3+2;H=3**A-9
        for k in range(N//3+1):
            F=A-2*k
            need(H==2**(3*k)*3**F-9,'cycle identity')
            need(H>2**N,'cycle phase10 price')
            need(2*H-1==2**(3*k+1)*3**F-19,'exit20 identity')
            need(H%3==0,'first critical O native');H=2*H//3
            need(H>2**N,'cycle phase7 price')
            need(2*H-1==2**(3*k+2)*3**(F-1)-13,'exit14 identity')
            need(H%3==0,'second critical O native');H=2*H//3
            need(H>2**N,'cycle phase5 price')
            if k<N//3:
                need(H%3==2,'no alternative O before exhaustion');H=2*H-1
        need(H==2**(N+2)-4,'complete native boundary')
        cases.append(dict(N=N,phases=N//3+1))
    return dict(ancestry_paths=paths,literal_cycle_tests=cases)

def roots(N,A,e):
    yield dict(kind='boundary',f=0,delta=2,z=4,k=N//3,prefix_length=N+2,prefix_odds=A)
    for f in range(2,min(A,10*e)+1,2):
        if 5*f+240>=48*e:continue
        k=(A-f)//2
        yield dict(kind='exit20',f=f,delta=4-3*f//2,z=19,k=k,prefix_length=3*k+1,prefix_odds=A-f)
    for f in range(1,min(A-1,18*e)+1,2):
        if f+45>=18*e:continue
        k=(A-f-1)//2
        yield dict(kind='exit14',f=f,delta=(7-3*f)//2,z=13,k=k,prefix_length=3*k+2,prefix_odds=A-f)

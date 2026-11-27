"""Direct LSB comparator and controls for the omega-squared example."""

def A(n):
    parity=((n&-n).bit_length()-1)%2
    value=0;i=0;n>>=parity
    while n:
        value|=(n&1)<<i;n>>=2;i+=1
    return value

def dfa_compare(x,y):
    px=py=None;core=ordinary=0
    for i in range(0,max(x.bit_length(),y.bit_length()),2):
        x0,x1=(x>>i)&1,(x>>(i+1))&1
        y0,y1=(y>>i)&1,(y>>(i+1))&1
        if px is None:
            if x0:px=0
            elif x1:px=1
        if py is None:
            if y0:py=0
            elif y1:py=1
        ax=0 if px is None else (x0,x1)[px]
        ay=0 if py is None else (y0,y1)[py]
        if ax!=ay:core=(ax>ay)-(ax<ay)
        for bx,by in ((x0,y0),(x1,y1)):
            if bx!=by:ordinary=(bx>by)-(bx<by)
    return core>0 or (core==0 and ordinary>0)

def require(ok,msg):
    if not ok:raise ValueError(msg)

def main():
    pairs=0
    for x in range(1,257):
        for y in range(1,257):
            require(dfa_compare(x,y)==((A(x),x)>(A(y),y)),f'pair {x},{y}')
            pairs+=1
    for n in range(2,10001,2):
        require(dfa_compare(n,n//2),f'halving {n}')
        parity=((n&-n).bit_length()-1)%2
        require(A(n//2)==(A(n) if parity else A(n)//2),'halving identity')
    counts=[]
    for k in (1,2,4,8):
        for h in (8,12,16):
            bound=2**h;actual=sum(A(n)<=k for n in range(1,bound+1))
            require(actual**2<=16*k*k*bound,'count bound')
            counts.append([k,h,actual])
    failures=[]
    for n in range(2,101):
        t=n//2 if n%2==0 else (3*n+1)//2
        if not dfa_compare(n,t):failures.append([n,t])
    require(failures[0]==[3,5],'first odd failure')
    controls=[]
    for c in ([5,7,10,5],[13,33,83,208,104,52,26,13]):
        bad=[[a,b] for a,b in zip(c,c[1:]) if not dfa_compare(a,b)]
        require(bool(bad),'cycle not strictly descending');controls.append(bad)
    data={'pair_checks':pairs,'even_edges':5000,'counts':counts,'first_collatz_failures':failures[:8],'control_failures':controls}
    return data

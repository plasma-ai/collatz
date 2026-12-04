"""First test of finite-source compactness, not an all-horizon certificate.

a_h: least positive source with first h blocks in {110,101}, first three
blocks 110 (when h>=3). b_h: least positive source with h blocks in
{110,101,011}. In the plus map a_h>=b_h+6 eventually would exclude a
global completion minimum from the input code, via finite-source compactness.
The minus cycle is retained as a negative control.
"""
from arithmetic import require,T,source,replay


def extend(states,scale3,allowed,sign):
    ans=[]
    # At depth h, state=(source residue, actual endpoint), scale3=9**h.
    # 9**h=1 mod8, so the next source lift is explicit.
    modulus=8**extend.depth
    for n,x in states:
        for carry in allowed:
            residue=(-sign*carry)%8
            k=(residue-x)%8
            nn=n+k*modulus
            xx=x+scale3*k
            require((9*xx+sign*carry)%8==0,"full block integrality")
            ans.append((nn,(9*xx+sign*carry)//8))
    return ans


def minima(sign,H):
    inp=out=[(0,0)]
    scale3=1;rows=[]
    for h in range(1,H+1):
        extend.depth=h-1
        inp=extend(inp,scale3,(5,) if h<=3 else (5,7),sign)
        out=extend(out,scale3,(5,7,10),sign)
        a=min(n for n,_ in inp if n>0)
        b=min(n for n,_ in out if n>0)
        rows.append(dict(h=h,a=a,b=b,gap=a-b,source_cells=len(out)))
        scale3*=9
    return rows


def one_sided_witness():
    # Same fixed source as the bounded the bounded-macro failure, no CRT change of source.
    W="000000010110"
    n=source(W+"00")
    m=1783422971
    require(n==4012569001979 and 0<m<n//2,"same fixed positive source")
    x=n;y=m;O=P=0;rows=[]
    for j,c in enumerate(W):
        x=replay(x,"110" if c=="0" else "101")
        for _ in range(3):
            P+=y%2;y=T(y)
        O+=2
        require(P==O and 2*y<x,"same clock, strict one-sided shadow")
        rows.append(dict(block=j+1,x=x,y=y,integer_offset=2*y-x))
    return dict(original=n,donor=m,slope="1/2",blocks=W,
                normalized_offset="negative; NOT assumed to tend to zero",
                states=rows,scope="12 finite blocks; no infinite donor asserted")

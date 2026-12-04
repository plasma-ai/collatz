"""Finite exact-ratio macro and inherited-head tests; no infinite coverage claim."""
from arithmetic import F, product, require, source, T, replay, word_info
def R1(max_macro, only_word=None):
    """Allow unequal counts inside each 110(101)^r macro, r<max_macro.

    This includes all L6077 shadows when max_macro>=2. A bound on the
    maximum chunk size is explicit; no finite test closes unbounded chunks.
    """
    slopes=[(a,D) for D in (2,4,8,16,32,64) for a in range(1,D,2)]
    amin=min(F(9**r-4**r,9**r-8**r) for r in range(1,max_macro+1))
    amax=max(F(2**r*(9**r-4**r),9**r-8**r) for r in range(1,max_macro+1))
    first_fail={}; all_fail=[]; first_passes={}; tested=0; candidates=0
    def ceil(q):
        return -(-q.numerator//q.denominator)
    for bits in product("01",repeat=11):
        W="0"+"".join(bits)
        if only_word is not None and W!=only_word:
            continue
        if "011" not in W or "1"*max_macro in W:
            continue
        chunks=[]; j=0
        while j<len(W):
            require(W[j]=="0","canonical macro start")
            k=j+1
            while k<len(W) and W[k]=="1":
                k+=1
            chunks.append(k-j); j=k
        n=source(W+"00"); x=n; xs=[]
        for r in chunks:
            x=replay(x,"110"+"101"*(r-1)); xs.append(x)
        successes=[]
        for a,D in slopes:
            p=F(a,D)
            low=5*p-amax; high=7*p-amin
            lo=ceil(p*n+low); hi=(p*n+high).__floor__()
            low_num=(low*D).__ceil__(); high_num=(high*D).__floor__()
            for m in range(max(1,lo),min(n-1,hi)+1):
                candidates+=1; y=m
                for r,xnext in zip(chunks,xs):
                    odd=0
                    for _ in range(3*r):
                        odd+=y%2; y=T(y)
                    if odd!=2*r or not low_num<=D*y-a*xnext<=high_num:
                        break
                else:
                    successes.append(str(p)); break
            else:
                first_fail.setdefault(str(p),dict(word=W,source=n,chunks=chunks))
        tested+=1
        if not successes:
            all_fail.append(dict(word=W,source=n,chunks=chunks))
        if len(first_passes)<8:
            first_passes[W]=successes
    # A positive control: all four L6077 maps must pass literal A/B tests.
    for a,D,q in ((1,4,F(-15,4)),(3,8,F(-41,8)),
                  (11,16,F(-57,16)),(9,16,F(-115,16))):
        W="010010100100"; n=source(W+"00"); y=F(a,D)*n+q
        require(y.denominator==1 and 0<y<n,"known shadow initial guard")
        y=int(y); x=n; j=0
        while j<len(W):
            r=2 if j+1<len(W) and W[j+1]=="1" else 1
            x=replay(x,"110"+"101"*(r-1)); odd=0
            for _ in range(3*r):
                odd+=y%2; y=T(y)
            require(odd==2*r and y==F(a,D)*x+q,"known macro shadow passes")
            j+=r
    return dict(maximum_macro_blocks=max_macro,output_carry_range=[str(amin),str(amax)],
                tested_words=tested,slopes=len(slopes),candidates=candidates,
                slopes_with_a_failure=len(first_fail),first_fail=first_fail,
                all_slopes_fail_count=len(all_fail),first_all_fail=all_fail[:8],
                first_word_passes=first_passes,known_L6077_controls="PASS")


def R2():
    starts=[]
    for bits in product("01",repeat=13):
        W="0"+"".join(bits)
        if "11" in W:
            continue
        n=source(W)
        if n<2**40:
            starts.append(n)
    starts=sorted(set(starts))
    records=[]
    total=0
    for n in starts:
        x=n; blocks=""
        while True:
            if x%8==3:
                c="0"
            elif x%8==1 and blocks and blocks[-1]=="0":
                c="1"
            else:
                break
            blocks+=c
            x=(9*x+(5 if c=="0" else 7))//8
            require(len(blocks)<200,"finite-screen safety horizon")
        require(len(blocks)>=14,"minimum prefix")
        x=n; v=""; j=0; pts=[]
        donor=(n-15)//4
        require(n%16==11 and 0<donor<n,"initial positive shadow")
        while j+1<len(blocks):
            require(blocks[j]=="0","licensed macro beginning")
            if blocks[j+1]=="1":
                inp,out="110101","111001"; step=2
            else:
                inp,out="110","110"; step=1
            b=(x-15)//4
            require(4*b==x-15 and b>0,"endpoint licensed")
            M,P,C=word_info(v)
            require(replay(donor,v)==b,"transported original head")
            require(2**M*b-C==3**P*donor,"complete incoming divisor")
            require(M==3*j and P==2*j,"equal original clock")
            price=F(2**M*3**(2*j),2**(3*j+2)*3**P)
            require(price==F(1,4),"constant price")
            pts.append(dict(t=3*j,endpoint=b,head_M=M,head_P=P,
                            residue_ratio=str(F(x,3**(2*j)))))
            total+=1
            x=replay(x,inp); v+=out; j+=step
        records.append(dict(n=n,blocks=len(blocks),word=blocks,
                            donor=donor,licensed_endpoints=pts))
    records.sort(key=lambda r:(-r["blocks"],r["n"]))
    return dict(sources=len(starts),endpoint_hits=total,
                all_prices="1/4 by transported head from time zero",
                longest=records[:12], maximum_blocks=records[0]["blocks"])

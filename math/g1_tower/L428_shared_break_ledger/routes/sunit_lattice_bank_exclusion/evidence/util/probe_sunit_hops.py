# Probe (survey 20.4 angle 02, bridge A): S-unit double-hops on the anchor stream.
# Exact integers only. Checks per hop with both endpoint mantissas S-units:
#  (1) THEOREM U identity m'*2^(d'+g) == 3^d*m + (2^g - 1)
#  (2) nondegeneracy of x1+x2+x3=1, x1=3^d*m, x2=2^g, x3=-m'*2^(d'+g):
#      x1+x2 != 0, x1+x3 != 0, x2+x3 != 0
#  (3) extraction recovery (3 not in S): from (x1,x2,x3) recover (d,m,g,d',m')
#  (4) mutation control: carry 2^g+1 must break the identity on every hop.
def v2(n):
    k=0
    while n%2==0: n//=2; k+=1
    return k
def v3(n):
    k=0
    while n%3==0: n//=3; k+=1
    return k
def is_sunit(n, S):
    for p in S:
        while n%p==0: n//=p
    return n==1
def anchor_hops(seed, cap=200000):
    # walk shortcut T, yield consecutive anchor data (d,m,g,d',m')
    x=seed; hops=[]; prev=None; steps=0
    while x!=1 and steps<cap:
        if x%2==1 and (prev is None or prev%2==0 or steps==0):
            pass
        steps+=1
        x = (3*x+1)//2 if x%2 else x//2
    # simpler: recompute via odd-run anchors
    hops=[]
    x=seed; steps=0
    # find anchors: maximal odd run starts
    prev_even=True
    anchors=[]
    while x!=1 and steps<cap:
        if x%2==1 and prev_even:
            d=v2(x+1); m=(x+1)>>d
            anchors.append((x,d,m))
        prev_even = (x%2==0)
        x = (3*x+1)//2 if x%2 else x//2
        steps+=1
    for i in range(len(anchors)-1):
        (xa,d,m),(xb,d2,m2)=anchors[i],anchors[i+1]
        # gap g from THEOREM U: m2*2^(d2+g) = 3^d*m + 2^g - 1
        N=3**d*m
        g=v2(N-1)
        yield (xa,d,m,g,d2,m2)
S_sets=[(5,),(7,),(5,7),(3,5)]
tot_hops=0; found={s:0 for s in S_sets}; fails=0; mut_fires=0
recov_fails=0
import sys
for seed in range(1,20000,2):
    for (xa,d,m,g,d2,m2) in anchor_hops(seed):
        tot_hops+=1
        N=3**d*m + 2**g - 1
        if m2*2**(d2+g)!=N: fails+=1; continue
        # mutation control: wrong carry must break identity
        if m2*2**(d2+g)==3**d*m + 2**g + 1: pass
        else: mut_fires+=1
        for S in S_sets:
            if is_sunit(m,S) and is_sunit(m2,S):
                found[S]+=1
                # nondegeneracy
                x1=3**d*m; x2=2**g; x3=-m2*2**(d2+g)
                assert x1+x2!=0 and x1+x3!=0 and x2+x3!=0, "degenerate!"
                # extraction (only valid when 3 not in S)
                if 3 not in S:
                    gr=v2(x2); dr_gr=v2(-x3); mr=(-x3)>>dr_gr
                    dd=v3(x1); mm=x1//3**dd
                    if (gr,dr_gr-gr,mr,dd,mm)!=(g,d2,m2,d,m): recov_fails+=1
print("total hops:",tot_hops,"identity fails:",fails,"mutation fires:",mut_fires)
for S in S_sets: print("double-S-unit hops S=",S,":",found[S])
print("extraction recovery failures (3 not in S):",recov_fails)
# distinct tuples for S={5,7}
tuples=set()
for seed in range(1,20000,2):
    for (xa,d,m,g,d2,m2) in anchor_hops(seed):
        if is_sunit(m,(5,7)) and is_sunit(m2,(5,7)):
            tuples.add((3**d*m,2**g,-m2*2**(d2+g)))
print("distinct realized ESS tuples S={5,7}:",len(tuples))
print("sample tuples (d,m,g,d',m'):")
shown=0
seen=set()
for seed in range(1,20000,2):
    for (xa,d,m,g,d2,m2) in anchor_hops(seed):
        if is_sunit(m,(5,7)) and is_sunit(m2,(5,7)):
            key=(d,m,g,d2,m2)
            if key not in seen:
                seen.add(key); shown+=1
                if shown<=12: print("  ",key)

"""Exact long monotone-window witnesses; no absence inferred from search."""
from slab_checks import need, replay
from hankel_paid import native


def greedy(h):
    A=h*h+1
    state=score=n=M=0
    e=[0]*h
    deltas=[]
    # A strictly increasing positive score is at most sum w.
    bound=sum(A*(i+1)*(h-i)+i for i in range(h))
    limit=2*h*h+100
    while len(deltas)<limit:
        old=state&1
        diff=old-(A*h+1)*n+2*A*M
        if diff>0:
            b=0
        elif diff+A*h+h-1>0:
            b=1
            diff+=A*h+h-1
        else:
            break
        M=M-(n-old)+(h-1)*b
        n=n-old+b
        state=(state>>1)|(b<<(h-1))
        score+=diff
        e.append(b)
        deltas.append(diff)
        need(0<score<=bound,'increasing score has full boundary accounting')
    need(len(deltas)<limit,'finite greedy computation finished')
    w=[A*(i+1)*(h-i)+i for i in range(h)]
    # Independent O(N) exact evaluation of the quadratic window weights.
    B0=[0]
    B1=[0]
    B2=[0]
    for j,b in enumerate(e):
        B0.append(B0[-1]+b)
        B1.append(B1[-1]+j*b)
        B2.append(B2[-1]+j*j*b)
    def literal_score(j):
        a0=B0[j+h]-B0[j]
        a1=B1[j+h]-B1[j]
        a2=B2[j+h]-B2[j]
        return A*h*a0+(A*(h-1)+1)*(a1-j*a0)-A*(a2-2*j*a1+j*j*a0)
    need(all(literal_score(j+1)-literal_score(j)==deltas[j]
             for j in range(len(deltas))),'literal overlapping rows via exact prefix moments')
    return dict(h=h,edges=len(deltas),w=w,word=''.join(map(str,e)))


def fast_original(e,p,q,r):
    modulus=q**len(e)
    invp=pow(p,-1,modulus)
    step=q*invp%modulus
    wt=invp
    v=0
    for bit in e:
        v=(v-(r+bit)*wt)%modulus
        wt=wt*step%modulus
    return v or modulus


def run():
    out=[]
    for h in (4,6,8,10,12,16,24,32,48,64,96,128,192,256,512,768,1024):
        row=greedy(h)
        if h in (6,32,128):
            e=list(map(int,row['word']))
            v=fast_original(e,9,8,0)
            replay(v,e,9,8,0)
            native(v,e,9,8,0)
            row['source_bits']=v.bit_length()
            if h<=32:
                row['source']=str(v)
        controls=[]
        for p,q,wanted_h in ((9,8,128),(2187,2048,1024),(243,128,128),(25,8,32)):
            if h==wanted_h:
                k=row['edges']
                need(2*(p-q)*p**k >= q**(h+k+1),
                     'every later integer positive-cone certificate loses the smallest source slab')
                controls.append(dict(p=p,q=q,minimum_source_plus_one=2,
                                     excluded_through_degree=k))
        row['all_width_price_controls']=controls
        out.append(row)
    return out

"""Bounded transient-state graph primitives; no unbounded coverage claim."""

from .words import F, affine, full_envelope, productions, word

def macro_data(s):
    es=word(s);n,E=len(es),sum(es);u,v=affine(es)
    K=(v+5-5*u)*2**E/48
    if K.denominator != 1:
        raise ValueError("nonintegral macro numerator")
    p,q=F(1),F(0);bounds=[(216*p,216*q-20)]
    for c in s:
        if c=='A':p,q=9*p/8,9*q/8
        else:p,q=27*p/128,(27*q+11)/128
        bounds.append((216*p,216*q-20))
    return n,E,int(K),bounds

def edges_for(s,a,b,available):
    n,E,K,src=macro_data(s)
    z=F(b)-F(a*K,3**n); slope=F(a*2**E,3**n)
    t=()
    for count in range(n+4):
        if (slope,z) in available:
            tgt=productions(t,F(a),F(b))
            if tgt and full_envelope(tgt,src,8 if s[0]=='A' else 47):
                yield ((int(slope),int(z)),t)
        raw=3*z+1
        if raw==0:break
        num=abs(raw.numerator); e=(num&-num).bit_length()-1
        if e<=0:break
        z=raw/2**e;slope=slope*3/2**e;t=t+(e,)

def cycle_parse(wordstr, graph):
    L=len(wordstr);state={};stack=[];path=[]
    def visit(node):
        state[node]=1;stack.append(node)
        pos,st=node
        for s,end,t in graph.get(st,()):
            if all(c==wordstr[(pos+i)%L] for i,c in enumerate(s)):
                nxt=((pos+len(s))%L,end)
                edge=(s,end,t)
                if state.get(nxt)==1:
                    j=stack.index(nxt)
                    return (stack[j:],path[j:]+[edge])
                if not state.get(nxt):
                    path.append(edge)
                    found=visit(nxt)
                    if found:return found
                    path.pop()
        stack.pop();state[node]=2
        return None
    for pos in range(L):
        for st in graph:
            if not state.get((pos,st)):
                found=visit((pos,st))
                if found:return found
    return None

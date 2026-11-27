"""Unseeded guarded first-return search with an explicitly expanding cap.

A failed finite stage means only that its restricted graph has no gain.
The next stage doubles the cap. No proof of eventual success is claimed.
"""
from collections import deque
from fractions import Fraction as F
import json
from util.center_math import check, literal, clock


def search(n,t,H,q=3,b=1):
    xs,w=literal(n,t,q=q,b=b)
    x=xs[-1]; A=clock(w,q=q)
    check(x<=H and x%q,'starting unit endpoint in graph')
    states={x:(F(1),0,0,None,None)}
    todo=deque([x]);cuts=0
    while todo:
        z=todo.popleft()
        K,M,P,_,_=states[z]
        gamma=K/A
        if gamma>1 or (gamma==1 and z<n):
            word=[];u=z
            while states[u][3] is not None:
                _,_,_,v,bit=states[u]
                word.append(str(bit));u=v
            vv=''.join(word)
            yy,actual=literal(z,len(vv),q=q,b=b)
            check(actual==vv and yy[-1]==x,'unseeded head replay')
            check(clock(vv,q=q)/A==gamma,'unseeded clock')
            if b>0:check(gamma*z<=F(x)/A,'actual physical source bound')
            return {'n':n,'t':t,'H':H,'q':q,'b':b,'states':len(states),'cut_edges':cuts,
                    'm':z,'M':M,'P':P,'word':vv,'gain':str(gamma)}
        edges=[(2*z,0)]
        if (2*z-b)%q==0:
            y=(2*z-b)//q
            if y>0 and y%q:edges.append((y,1))
        for y,bit in edges:
            kk=K*F(q if bit else 1,2)
            if y>H:cuts+=1;continue
            if y in states:
                # For positive-offset maps a return cycle attenuates its
                # clock. The minus-cycle control explicitly detects the
                # reverse inequality rather than silently pruning it.
                if kk>states[y][0]:
                    check(b<0,'a positive plus-map cycle cannot gain')
                    return {'n':n,'t':t,'H':H,'q':q,'b':b,
                            'gain_cycle_source':y,'gain_cycle_ratio':str(kk/states[y][0]),
                            'states':len(states),'cut_edges':cuts}
                continue
            states[y]=(kk,M+1,P+bit,z,bit);todo.append(y)
    return {'n':n,'t':t,'H':H,'q':q,'b':b,'states':len(states),'cut_edges':cuts,
            'restricted_graph_no_gain':True}


def adaptive(n,t,maxH=262144,q=3,b=1):
    xs,_=literal(n,t,q=q,b=b)
    H=1 << (max(n,xs[-1])-1).bit_length()
    rows=[]
    while H<=maxH:
        row=search(n,t,H,q,b);rows.append(row)
        if 'm' in row or 'gain_cycle_source' in row:break
        H*=2
    return rows


if __name__=='__main__':
    below=search(1567,7,125251)
    at=search(1567,7,125252)
    check(below.get('restricted_graph_no_gain') and at.get('m')==1055,
          'sharp minimum peak across all unit improving heads')
    print(json.dumps({'sharp_peak_1567':[below,at]}),flush=True)
    cases=[(1567,7,3,1),(8191,0,3,1),(31,55,3,1),(31,56,3,1),
           (7,12,5,1),(5,0,3,-1)]
    for n,t,q,b in cases:
        rows=adaptive(n,t,q=q,b=b)
        if (n,t)==(1567,7):
            check(rows[-1].get('m')==1055,'deep head found without its word')
            found=rows[-1]
            mm=(2*found['m']-1)//3
            check(3*mm==2*found['m']-1 and mm%3,'one more actual unit odd edge')
            vv='1'+found['word']
            yy,actual=literal(mm,len(vv))
            xx,original=literal(n,t)
            check(mm==703 and actual==vv and yy[-1]==xx[-1],'recovered early-change head')
            check(vv[5]!=original[5],'an original early source bit changes')
            found['unit_odd_extension']={'m':mm,'M':len(vv),'P':vv.count('1'),
                                         'gain':str(F(found['gain'])*F(3,2)),
                                         'first_changed_bit':5}
        if (n,t)==(31,55):check(all(r.get('restricted_graph_no_gain') for r in rows),'no premature 31 gain')
        if (n,t)==(31,56):check(rows[-1].get('m')==23,'31 empty donor')
        if q==5:check(all(r.get('restricted_graph_no_gain') for r in rows),'five control stage')
        if b<0:check(rows[-1].get('gain_cycle_ratio')=='9/8','minus cycle not pruned as positive')
        print(json.dumps({'n':n,'t':t,'stages':rows}),flush=True)

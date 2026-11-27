"""Exact synthesis and first ordinary test of the 103-guard phase graph.

Edges are obtained by matching negative rational orbit phases, not by
increasing a binary word-length census.  The accepted input language is
proper; the script records an immediate uncovered guarded state.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .paid_chain import trajectory
from .arithmetic import data, need, residue, step
from .phase_change import prefix_word
from .cycle_payment import U, full_depth

HERE = Path(__file__).resolve().parents[1] / 'output'


def rational_step(x):
    return (3*x+1)/2 if x.numerator&1 else x/2


def match(d, b, count):
    a=F(3**d,206)
    x,y=F(-17)+F(b+17)/a,F(b)
    start=x
    u,v='', ''
    for _ in range(count):
        u+=str(x.numerator&1);v+=str(y.numerator&1)
        x,y=rational_step(x),rational_step(y)
    need(x == y == -61, 'chosen rational phases meet')
    while x != -17:
        need(x==y, 'common rotation')
        u+=str(x.numerator&1);v+=str(y.numerator&1)
        x,y=rational_step(x),rational_step(y)
    nd=d+v.count('1')-u.count('1')
    aa=F(3**nd,206)
    # Affine polynomials, checked coefficient by coefficient.
    L,oi,ci=data(u);_,oo,co=data(v)
    A_in,A_out=F(3**oi,2**L),F(3**oo,2**L)
    B_in,B_out=F(ci,2**L),F(co,2**L)
    need(A_out*a == aa*A_in, 'edge slope')
    need(A_out*(17*a-17)+B_out == aa*B_in+17*aa-17, 'edge intercept')
    return dict(start_power=d,end_power=nd,input=u,output=v,
                input_rational=str(start),output_integer=b,length=L,
                input_odd=oi,output_odd=oo)


def minimum_multiplier(w):
    p,lo=F(1),F(1)
    for e in w:
        p*=F(3,2) if e=='1' else F(1,2)
        lo=min(lo,p)
    return lo,p


def main():
    entry=match(2,-91,65)
    loop=match(5,-41,23)
    need(entry['length']==70 and entry['end_power']==5,
         'entry reaches the recurrent bank')
    need(loop['length']==28 and loop['end_power']==5,
         'nonperiodic recurrent-bank excursion')
    mu=F(2187,2048)
    pre=prefix_word();q,op,cp=data(pre);P0=F(3**op,2**q)
    emin,_=minimum_multiplier(entry['input'])
    lmin,lmul=minimum_multiplier(loop['input'])
    pe=0
    while P0*mu**pe*emin < 1:pe+=1
    pl=0
    while mu**pl*lmin < 1 or mu**pl*lmul < 1:pl+=1
    # Different padding lengths exercise a genuinely nonperiodic word.
    input_word=U*pe+entry['input']
    output_word=U*pe+entry['output']
    anchors=[len(input_word)]
    for j in range(8):
        input_word+=U*(pl+j)+loop['input']
        output_word+=U*(pl+j)+loop['output']
        anchors.append(len(input_word))
    # The final odd guard supplies all terminal bank divisions.
    word=pre+input_word+'11111'
    base,unit=residue(word),1<<len(word)
    xbase=(3**op*base+cp)//2**q
    xstep=3**op*(unit//2**q)
    lift=(-(xbase+17)*pow(xstep,-1,103))%103 or 103
    n=base+lift*unit
    x=n
    for b in pre:
        need(x&1==int(b), 'original prefix');x=step(x)
    need((x+17)%206==0,'original odd-prime entry guard')
    m=-17+9*((x+17)//206)
    need(0<m<n,'one original smaller source')
    x0=x;y=m
    for e,f in zip(input_word,output_word):
        need(x&1==int(e) and y&1==int(f),'literal paired whole history')
        x,y=step(x),step(y)
    need(y == -17+243*((x+17)//206),'recurrent terminal bank')
    run=maxrun=0
    for f in output_word:
        run=run+1 if f=='1' else 0
        maxrun=max(maxrun,run)
    need(maxrun<=4,'output block grammar depth bound')
    p3=1
    for t,e in enumerate(pre+input_word,1):
        if e=='1':p3*=3
        need(p3.bit_length()>t,'original input prefix cost')
    xs,Dx,ix=trajectory(n,[q+t for t in anchors])
    ys,Dy,iy=trajectory(m,anchors)
    checks=[]
    for a in anchors:
        xx,yy=xs[q+a][0],ys[a][0]
        need((xx+17)%206==0 and yy==-17+243*((xx+17)//206),
             'same original companion at every recurrent cut')
        cost=F(yy+1,xx+1)*F(3)**(xs[q+a][1]-ys[a][1])*F(1,2)**q
        need(cost<F(9,10),'whole original completion budget')
        checks.append(dict(input_time=q+a,output_time=a,input_D=Dx[q+a],
                           input_depth=xs[q+a][2],input_pd=Dx[q+a]==3*xs[q+a][2],
                           output_D=Dy[a],normalized_cost=str(cost)))
    missing_x=189
    need((missing_x+17)%206==0,'uncovered state is integral')
    missing_y=-17+243*((missing_x+17)//206)
    need(missing_y==226 and ((missing_x+1)&-(missing_x+1))==2,
         'uncovered state has input depth one')
    need(loop['input'].startswith('11111110') and U.startswith('11110'),
         'only depth-four and depth-seven next tokens')
    md,_,_=full_depth(missing_x)
    out=dict(entry=entry,loop=loop,entry_padding=pe,loop_padding=pl,
             original_source=str(n),original_companion=str(m),lift=lift,
             input_word=pre+input_word,output_word=output_word,
             full_terminal_guard='11111',input_trajectory=ix,output_trajectory=iy,
             recurrent_cuts=checks,maximum_output_word_run=maxrun,
             uncovered_guarded_state=dict(input=missing_x,output=missing_y,input_full_D=md),
             scope='One finite ordinary test. Proper guarded language, no actual-source coverage theorem.')
    (HERE/'phase_graph.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(entry_length=entry['length'],loop_length=loop['length'],
                          entry_padding=pe,loop_padding=pl,source_bits=n.bit_length(),
                          paired_steps=len(input_word),cuts=len(checks),
                          maximum_full_output_D=max(a['output_D'] for a in checks),
                          uncovered_input_D=md)),flush=True)


if __name__ == '__main__':
    main()

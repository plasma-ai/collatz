"""Small exact tests for the quantifier/guard corrections and phase controls."""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = HERE / "assets"
from .arithmetic import data, need, step, residue, runs
from .arithmetic import general_data, prefix_word
from .half_phase import shadow, U, min_product
from .arithmetic import trajectory


def follow(n,w):
    x=n
    for e in w:
        need(x%2==int(e),"literal common prefix")
        x=step(x)
    return x


def main():
    # The actual past only fixes 3-adic precision up to its odd count.
    x,y=follow(3,"11"),follow(11,"11")
    need((x,y)==(8,26),"explicit endpoints")
    need(x%9==y%9 and x%27!=y%27,"excess ternary guard depends on original source")

    # A paid merge at a particular source is an operation, not a refuted
    # mechanism. Minimality would exclude source 41, exactly as desired.
    need(step(27)==41,"ordinary paid one-step merge")
    merge_ratio=F(2,3)
    need(F(42,1)/F(3,2)==28,"whole normalized merge cost")

    # This concrete phase translation defeats all eleven half-phase maps.
    centers=(-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34)
    R=-111415
    input_shadow=shadow(R)
    need(input_shadow["cycle_min"]=="-136","input avoids the negative pole")
    # Two repeats expose both boundary joins and every possible cycle run.
    guarded_word = prefix_word()+U+input_shadow['pre']+input_shadow['cycle']*2+'11111'
    need(max(runs(guarded_word, '1')) <= 12,
         "uniform input odd-run bound including every terminal join")
    output_shadows=[]
    for c in centers:
        z=c+F(R+17,2)
        sh=shadow(z)
        need(sh["cycle_min"]=="-1","all half-phase output shadows reach pole")
        output_shadows.append(dict(center=c,shadow=str(z),history=sh))

    B=prefix_word()
    q=len(B)
    P0=F(3**B.count("1"),2**q)
    mu=F(2187,2048)
    padding=1
    while P0*mu**padding*min_product(input_shadow["pre"]+input_shadow["cycle"])<1:
        padding+=1
    phase_fixtures=[]
    for repeat in (32,64):
        w=B+U*padding+input_shadow["pre"]+input_shadow["cycle"]*repeat+"11111"
        n=residue(w)+(1<<len(w))
        t=q+11*(padding-1)
        s=t-q
        xs,dx,xi=trajectory(n,[q,t])
        need(dx[t]<=36,"uniform full input depth in palette test")
        phase_rows=[]
        for c in centers:
            m=c+(xs[q][0]+17)//2
            need(0<m<n,"original phase companion paid")
            ys,dy,yi=trajectory(m,[s])
            need(ys[s][0]==c+(xs[t][0]+17)//2,"phase intertwiner on actual U prefix")
            px=F(3**xs[t][1],2**t)
            py=F(3**ys[s][1],2**s)
            need(F(ys[s][0]+1)/py==P0/2*F(xs[t][0]+1)/px+(c+9)/py,
                 "whole original phase cost")
            need(dy[s]>=33*repeat-316,"all-phase burst lower bound")
            phase_rows.append(dict(center=c,m=str(m),D=dy[s],output_info=yi))
        phase_fixtures.append(dict(r=repeat,word=w,n=str(n),t=t,s=s,
                                   input_D=dx[t],input_info=xi,outputs=phase_rows))

    controls=[]
    for q,c in ((3,1),(3,-1),(5,1)):
        a,b,C=general_data(U,q,c)
        residual=F(C+17*(b-a),2*b)
        controls.append(dict(multiplier=q,additive=c,
                             T_U_H_minus_H_T_U=str(residual)))
    need(controls[0]["T_U_H_minus_H_T_U"]=="0","actual half-phase identity")
    need(all(a["T_U_H_minus_H_T_U"]!="0" for a in controls[1:]),"unchanged identities fail in cousins")

    # Haar statement: rational unit affine maps permute every binary residue
    # ring. Then parity coding also permutes it. This is not biased B+.
    haar=[]
    for N in (4,7,10):
        M=1<<N
        for p,q,r in ((1,2,1),(3,-26,7),(-1,-1,1),(81,272,103)):
            seen=set()
            for x in range(M):
                y=(p*x+q)*pow(r,-1,M)%M
                code=0
                for k in range(N):
                    code|=(y&1)<<k
                    y=step(y)
                seen.add(code)
            need(len(seen)==M,"uniform Haar parity image")
            haar.append(dict(N=N,p=p,q=q,r=r,images=len(seen)))
    out=dict(ternary_example=dict(sources=[3,11],word="11",endpoints=[8,26],
                                  past_odds=2,new_guard_exponent=3),
             merge_example=dict(source=41,companion=27,cost_ratio=str(merge_ratio)),
             phase_input=input_shadow,phase_outputs=output_shadows,
             phase_padding=padding,phase_fixtures=phase_fixtures,
             controls=controls,haar=haar)
    (OUT / "phase_palette.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(dict(ternary_example=out["ternary_example"],
                         phase_input=R,input_preperiod=len(input_shadow["pre"]),
                         output_preperiods=[len(a["history"]["pre"]) for a in output_shadows],
                         phase_padding=padding,
                         phase_fixtures=[dict(r=a["r"],input_D=a["input_D"],
                                              minimum_output_D=min(z["D"] for z in a["outputs"]))
                                         for a in phase_fixtures],
                         controls=controls,haar_cases=len(haar)),indent=2))


if __name__=="__main__":
    main()

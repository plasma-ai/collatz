"""Exact limits and native forcing checks for the chart repairs."""
from shared import ROOT, OUT
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from borrowed_cuts import P,comp,need
from adaptive_transport import CHARTS,source_values,trace
from height_certificate import valuation
from coupled_exact import segment_bits


def prefix_control(pads):
    k,E,C=comp(map(P,pads))
    X=(2**E-C)*pow(3**k,-1,2**(E+1))%2**(E+1)
    if X<131:
        X+=2**(E+1)
    initial=X;anchors=[X];tracks=[X,2*X+1];paths=[[],[]]
    for block,a in enumerate(pads):
        l,s,c=P(a);new=F(3**l*X+c,2**s)
        need(new.denominator==1 and int(new)%2==1,'canonical integral odd next anchor')
        for strand in (0,1):
            word=[1]*a+([3,1,2,1] if (block+strand)%2==0 else [1,2,1,5])
            z=tracks[strand]
            for e in word:
                y=3*z+1
                need(valuation(y,2)==e,'literal full-forcing-one physical prefix')
                z=y>>e;paths[strand].append(z)
            tracks[strand]=z
        X=int(new);anchors.append(X)
        need(sorted(tracks)==[X,2*X+1],'same canonical pair after the prefix block')
    h=CHARTS['G'];z=h[0]*initial+h[1]
    target=trace(z,10000,0,0,h,F(initial),0)
    need(target['status']=='recurrent','finite prefix chart reaches a cycle')
    return dict(padding=pads,initial_integer=initial,canonical_anchors=anchors,
                physical_tracks_end=tracks,physical_path_values=paths,
                target_transient=target['transient'],target_word=target['target_word'],
                target_cycle_value=target['cycle_value'])


def main():
    data=json.loads((OUT/'height_certificate.json').read_text())
    rows=[]
    for s in data['sources']:
        for r in s['results']:
            if r['outcome']!='subunit':
                continue
            i=r['phase'];pads=s['padding'][i:]+s['padding'][:i]
            k,E,C,D,_=source_values(pads);X=F(C,D)
            B=r['shortcut_steps']+r['dyadic_order']
            M=2**B
            residue=C*pow(D,-1,M)%M
            least=residue if residue>=5 else residue+((5-residue+M-1)//M)*M
            need(X<least,'ordinary source cylinder already excludes this height')
            first=None
            for b in range(1,B+1):
                mod=2**b;rr=C*pow(D,-1,mod)%mod
                candidate=rr if rr>=5 else rr+((5-rr+mod-1)//mod)*mod
                if X<candidate:
                    first=b;break
            # Clear only for the native changed-forcing control, explicitly
            # retaining q in every target update and in the height threshold.
            q=X.denominator
            native=F(r['target_value'])*q
            need(native.denominator==1 and 1<=native<q,'same-forcing integer control survives')
            rows.append(dict(name=s['name'],phase=i,chart=r['chart_name'],target_precision=B,
                             first_ordinary_source_cylinder=first,
                             native_forcing=str(q),native_target=str(native),
                             native_positive_integer=True))
    partial=json.loads((OUT/'partial_segment.json').read_text())
    old=json.loads((OUT/'coupled_exact.json').read_text())
    gauges=[]
    for name in ('run_zeros_39','square_free_179'):
        for hit in old[name]['failed_complements']:
            rp=F(hit['P_rho']);d=valuation(rp.denominator,2)-valuation(abs(rp.numerator),2)
            # For z1=P(z0), z0=Q(z1), rescale yi=3^ui 2^ti zi.
            # R'_P=3^u1 2^t0 R_P and R'_Q=3^u0 2^t1 R_Q.
            # Ternary scaling belongs to the output coordinate, whereas
            # dyadic scaling in the normalized numerator belongs to the input.
            def rho(word):
                c=S=0
                for e in word:c=3*c+2**S;S+=e
                return c
            rq=rho(hit['Q'])
            vp3=valuation(abs(rp.numerator),3)-valuation(rp.denominator,3)
            need(rq%3!=0,'Q numerator is a ternary unit')
            spare=hit['Q'][-1]-1
            q_odds=len(hit['Q'])+vp3
            q_max_time=sum(hit['Q'])-d
            need(segment_bits(rq,q_odds,q_max_time) is None,
                 'maximum-time Q fails after the forced smooth normalization')
            if vp3==0:
                need(d>spare,'dyadic normalization cannot leave the original literal Q')
            gauges.append(dict(name=name,cuts=[hit['i'],hit['j']],
                               necessary_start_shift=d,maximum_shift_preserving_Q=spare,
                               forced_ternary_shifts=[0,-vp3],
                               normalized_Q_counts=[q_odds,q_max_time],normalized_Q_literal=False))
    controls=[prefix_control([0,4]),prefix_control([1,4]),prefix_control([3,0,4])]
    need(all(r['target_word']==[2] for r in controls),'local integral paths may give the trivial target')
    out=dict(cylinder_dominance=rows,dyadic_retiming=gauges,integral_prefix_controls=controls)
    (OUT/'certificate_limits.json').write_text(json.dumps(out,indent=2))
    print('height certificates dominated by source cylinders:',len(rows))
    print('all native cleared-forcing integer controls survive')
    print('all four smooth retiming repairs fail at the exact leading/trailing bound')
    print('integer transient controls:',[(r['padding'],r['initial_integer'],r['target_transient'],r['target_word']) for r in controls])


if __name__=='__main__':
    main()

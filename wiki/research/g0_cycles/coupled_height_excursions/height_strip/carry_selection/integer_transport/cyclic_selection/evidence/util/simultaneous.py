"""Simultaneous-residue repair of positive carry normalization.

Enumerate the exact entire stable-power sublanguage q_i<=alpha_i.  Every
integer entrance is considered, including every homogeneous residue class
modulo the actual forcing; no accepted target is supplied as a search goal.
"""
from fractions import Fraction as F
import json
from pathlib import Path
from cycle_cells import need
from affine_roots import profile
from normalization import normalize, classify

from paths import OUT, ROOT, EV, ASSETS, half_sources


def stable_targets(p,f):
    t=p['t'];alpha=p['alpha'];H=p['H'][:t]
    top=f*sum(c*2**e for c,e in zip(p['c'],alpha,strict=True))
    bound=top//p['D']
    inv=[pow(f,-1,2**e) for e in alpha]
    targets=[];closed=0;reasons={}
    for start in range(1,bound+1):
        R=[start];G=[]
        for i,e in enumerate(alpha):
            modulus=2**e;g=(-3*R[-1]*inv[i])%modulus or modulus
            value=3*R[-1]+f*g
            need(value%modulus==0,'simultaneous integral transition')
            R.append(value//modulus);G.append(g)
        if R[-1]!=start:continue
        closed+=1
        z=dict(R=R[:-1],G=G);z.update(classify(z,alpha,H,f))
        if not z['target']:
            reasons[z['reason']]=reasons.get(z['reason'],0)+1
            continue
        need(all(0<x<f*s for x,s in zip(R[:-1],p['S'][:t],strict=True)),
             'literal strip target has a positive complement')
        need(p['D']*start==f*sum(c*g for c,g in zip(p['c'],G,strict=True)),
             'same full target conductor')
        targets.append(dict(start=start,R=R,q=z['q'],word=z['word']))
    return dict(bound=bound,closed_positive_states=closed,targets=targets,rejection_counts=reasons)


def main():
    rows=json.loads((OUT/'literal_composition.json').read_text());results={}
    for name,z in rows.items():
        p=profile(z['source_word']);f=z['f'];t=p['t']
        r=stable_targets(p,f)
        expected={v['start'] for v in z['fixes'] if all(q<=e for q,e in zip(v['q'][:-1],p['alpha'],strict=True))}
        need({v['start'] for v in r['targets']}==expected,'complete independent stable sublanguage')
        B=[int(f*(p['S'][i]-abs(p['U'][i]))/2) for i in range(t)]
        terminal=normalize(B,p['alpha'],f)['R']
        same=[v for v in r['targets'] if all((x-b)%f==0 for x,b in zip(v['R'][:-1],B,strict=True))]
        same_full=[v for v in z['fixes'] if all((x-b)%f==0 for x,b in zip(v['R'][:-1],B,strict=True))]
        below=[v for v in r['targets'] if all(x<=b for x,b in zip(v['R'][:-1],terminal,strict=True))]
        r.update(f=f,full_strip_count=len(z['fixes']),same_source_residue_count=len(same),
                 full_strip_source_residue_count=len(same_full),
                 dominated_by_minimum_normalization_count=len(below))
        results[name]=r
        print(json.dumps({k:v for k,v in r.items() if k!='targets'}|dict(name=name,stable_targets=len(r['targets']))),flush=True)
    # Test the independent repair on the failed ordinary unit operation.
    # Source anchoring f=1 has one residue class, so this is an actual
    # simultaneous integer correction, not an unavailable residue change.
    R=[4,7];delta=[2,3];new=[x-d for x,d in zip(R,delta,strict=True)]
    need(new==[2,4],'ordinary simultaneous decrement')
    oldG=[2,11];alpha=[1,3]
    newG=[oldG[i]-2**alpha[i]*delta[(i+1)%2]+3*delta[i] for i in range(2)]
    good=classify(dict(R=new,G=newG),alpha,[3,4],1)
    need(good['target'],'simultaneous correction recovers literal unit target')
    # Forcing one controls use the same arithmetic operation; they make no
    # claim that the rational profiles supply an ordinary source seed.
    unit={}
    for name,z in rows.items():
        if name not in ('forcing47','projection233','empty125','empty251'):continue
        p=profile(z['source_word']);u=stable_targets(p,1)
        need(not u['targets'],'named unit stable sublanguage is empty')
        unit[name]={k:v for k,v in u.items() if k!='targets'}
    # A source-anchored correction by f at one coordinate is not the full
    # integer correction lattice.  All its missing residue classes must be
    # admitted together; the local step alone cannot change any of them.
    # These algebraic comparison checks retain their actual sign/multiplier.
    signed_R=[20,28];signed_alpha=[1,2];signed_f=-1
    signed_G=[(2**signed_alpha[i]*signed_R[(i+1)%2]-3*signed_R[i])//signed_f for i in range(2)]
    need(signed_G==[4,4],'scaled literal 3x-1 cycle')
    signed_new=[20,29];signed_new_G=[2,7]
    need(sum(signed_new)>sum(signed_R),'positive-forcing descent is unavailable at negative forcing')
    need(all(2**signed_alpha[i]*signed_new[(i+1)%2]-3*signed_new[i]==signed_f*signed_new_G[i] for i in range(2)),
         'signed correction has the actual sign')
    five_R=[4,12];five_alpha=[1,4];five_new=[4,11];five_G=[2,9]
    need(all(2**five_alpha[i]*five_R[(i+1)%2]-5*five_R[i]==4 for i in range(2)),
         'scaled literal 5x+1 comparison cycle')
    need(all(2**five_alpha[i]*five_new[(i+1)%2]-5*five_new[i]==five_G[i] for i in range(2)),
         'positive correction transports to multiplier five')
    comparisons=dict(negative_forcing=dict(R=signed_R,G=signed_G,new_R=signed_new,new_G=signed_new_G),
                     multiplier_five=dict(R=five_R,new_R=five_new,new_G=five_G))
    (OUT/'simultaneous.json').write_text(json.dumps(dict(sources=results,unit_controls=unit,
        comparisons=comparisons,simultaneous_unit_repair=dict(old_R=R,delta=delta,R=new,old_G=oldG,G=newG,consumer=good)),indent=2)+'\n')


if __name__=='__main__':main()

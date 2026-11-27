"""Source-conditioned literal transport with variable numbers of odd steps.

The source is one complete P_a cycle. Its rational value determines its
necessary 2-adic residue under an ordinary integer-source hypothesis. At each
shortcut time the target parity is read from that residue, not guessed from
an affine numerator. The target thus always decodes. A bounded first test
asks for recurrence or a one-circuit return of the transported affine chart.
"""
from shared import ROOT, OUT
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from borrowed_cuts import P, comp, need, serialize
from coupled_exact import bit_rho, odd_word


CHARTS = {
    'identity': (F(1),F(0)),
    'centered': (F(59,24),F(35,24)),
    'G': (F(3230,2187),F(419,2187)),
    'H': (F(4031,1536),F(911,1536)),
    '0123': (F(278,81),F(-49,81)),
    '0124': (F(155,81),F(26,81)),
    '123': (F(65,27),F(44,27)),
}


def two_val(n):
    return (abs(n)&-abs(n)).bit_length()-1


def trace(x, budget, E, k, chart, source_x, source_C, multiplier=3, forcing=1):
    need(x>0 and x.denominator%2==1,'positive 2-adic initial target')
    n,d=x.numerator,x.denominator
    seen={}; bits=[]; prefix=[]; circuits=[]; min_value=x
    odd_total=0
    for t in range(budget+1):
        if n in seen:
            begin=seen[n]; B=bits[begin:]
            need(B and sum(B)>0,'nonempty cycle with odd step')
            word=odd_word(B)
            cyc_value=F(n,d)
            # Direct return with native forcing, no denominator clearing.
            num=0
            for i,b in enumerate(B):
                num=(multiplier if b else 1)*num+b*forcing*(1<<i)
            need((2**len(B)-multiplier**sum(B))*cyc_value==num,'native cycle closure')
            return dict(status='recurrent',transient=begin,period=len(B),odd_period=sum(B),
                        target_word=word,cycle_value=str(cyc_value),
                        cycle_denominator_bits=cyc_value.denominator.bit_length(),
                        cycle_numerator=str(num),cycle_denominator=str(2**len(B)-multiplier**sum(B)),
                        smaller_nontrivial=sum(B)<2*k and any(e!=2 for e in word),
                        circuits=circuits,maximum_numerator_bits=max(v.bit_length() for v in seen),
                        target_prefix=bits[:min(begin,100)],
                        minimum_seen=str(min_value))
        if t==budget:
            break
        if E and t in (E,2*E,4*E):
            lam=chart[0]*F(3)**(odd_total-(t//E)*k)
            mu=F(n,d)-lam*source_x
            # The first complete source circuit gives a closed exact formula.
            if t==E:
                need(mu==F(3**odd_total*chart[1]+bit_rho(bits)-lam*source_C,2**E),
                     'affine transport at the original source closure')
            circuits.append(dict(source_laps=t//E,target_odds=odd_total,
                                 odd_difference=odd_total-(t//E)*k,
                                 chart_returns=(lam,mu)==chart,
                                 lambda_numerator_bits=lam.numerator.bit_length(),
                                 mu_numerator_bits=abs(mu.numerator).bit_length(),
                                 mu_denominator_bits=mu.denominator.bit_length()))
        seen[n]=t
        bit=n&1;bits.append(bit);odd_total+=bit
        n=(multiplier*n+forcing*d)//2 if bit else n//2
        need(n>0,'positive target trajectory')
        min_value=min(min_value,F(n,d))
    return dict(status='no recurrence within first test',steps=budget,odds=odd_total,
                circuits=circuits,maximum_numerator_bits=max(v.bit_length() for v in seen),
                final_value_bits=[n.bit_length(),d.bit_length()],minimum_seen=str(min_value))


def source_values(pads):
    k,E,C=comp(map(P,pads));D=2**E-3**k
    need(D>0,'positive complete source')
    x=first=F(C,D);values=[]
    for a in pads:
        values.append(x)
        l,s,c=P(a)
        x=F(3**l*x+c,2**s)
    need(x==first,'source closes')
    return k,E,C,D,values


def controls():
    out=[]
    for a,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,5,19),
                  (3,5,23),(3,5,187),(3,59,133),(3,59,217),(3,47,65),(3,1,1)]:
        ans=trace(F(x),5000,0,0,(F(1),F(0)),F(x),0,a,c)
        need(ans['status']=='recurrent' and ans['transient']==0,'native control survives')
        out.append(dict(multiplier=a,forcing=c,start=x,period=ans['period'],word=ans['target_word']))
    return out


def main():
    base=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure'
    words=json.loads((base/'matched_paths/evidence/assets/words.json').read_text())
    fixtures=json.loads((base/'evidence/assets/fixtures.json').read_text())
    sources=[('run_zeros_39',words['run_zeros_39']),
             ('coprime_contents_61',words['coprime_contents_61']),
             ('square_free_179',list(map(int,fixtures['anchor_counterexample']))),
             ('known_grouped_61',[3,0,4,3,1,4]+[3]*41+[3,2]*7)]
    output=dict(controls=controls(),sources=[])
    for name,pads in sources:
        k,E,C,D,values=source_values(pads)
        min_phase=min(range(len(pads)),key=lambda i:values[i])
        phases=sorted(set((0,min_phase)))
        records=[]
        for i in phases:
            rot=pads[i:]+pads[:i]
            kk,EE,CC,DD,_=source_values(rot)
            need((kk,EE,DD)==(k,E,D),'rotated complete source counts')
            X=F(CC,D)
            for chart_name,h in CHARTS.items():
                y=h[0]*X+h[1]
                need(y>0,'positive initial chart at actual source')
                clearing=two_val(y.denominator)
                h=tuple(v*2**clearing for v in h)
                y*=2**clearing
                # The 40-source-circuit budget is a finite first test only.
                ans=trace(y,40*E,E,k,h,X,CC)
                rec=dict(chart_name=chart_name,phase=i,dyadic_initial_shift=clearing,
                         initial_chart=serialize(h),initial_value=str(y),**ans)
                records.append(rec)
                print(name,i,chart_name,ans['status'],ans.get('odd_period'),
                      'strict',ans.get('smaller_nontrivial'),flush=True)
        output['sources'].append(dict(name=name,padding=pads,k=k,E=E,phases=phases,records=records))
        (OUT/'adaptive_transport.json').write_text(json.dumps(output,indent=2))
    print('complete',Counter(r['status'] for s in output['sources'] for r in s['records']),flush=True)


if __name__=='__main__':
    main()

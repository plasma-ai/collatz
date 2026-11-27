"""Exact three-edge activation test for the initial numerator."""
from fractions import Fraction as F
import support_bank as chain


def run():
    hs=chain.history(chain.N0,149)
    cuts,idx=chain.build(chain.CUTS,hs)
    initial=F(chain.INIT[0]*chain.N0+chain.INIT[1],chain.INIT[0])
    layer={initial:[]}
    report=[]
    for t,nxt in ((71,104),(104,109),(109,112)):
        new={}
        active=[]
        for q,path in layer.items():
            for r in chain.outgoing(cuts[t],q,idx[t],('plant',) if t==71 else ('exchange',)):
                if not cuts[nxt].body(r['q']):
                    continue
                new.setdefault(r['q'],path+[dict(t=t,ratio=str(r['ratio']),q=str(r['q']))])
        for q,path in new.items():
            core=chain.unit((q/initial).denominator)
            if core>1:
                active.append(dict(cumulative_denominator_core=core,path=path))
        item=dict(cut=t,distinct_paid_outputs=len(new),uses_original_numerator=len(active),
                  first_original_factor_path=active[0] if active else None)
        report.append(item)
        layer=new
    return report

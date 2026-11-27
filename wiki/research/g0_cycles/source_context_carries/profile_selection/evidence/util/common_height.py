"""Halve a common positive height before selecting further ceiling charges."""
from collections import Counter
from pathlib import Path
import json
from triple_spans import source,charge,require,power_height,fixtures
from integer_closure import close,legalize

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def construct(word,xs,c,g,q,policy,limit=1000):
    hs,_=legalize(word,[1]+[0]*(len(word)-1))
    u=None
    seen={}
    trace=[]
    normalization_count=0
    for step in range(limit):
        residue=[q*x%c for x in xs]
        u,cs,sweeps,updates=close(word,g,c,residue,[(1<<h)-1 for h in hs],u)
        key=(tuple(u),tuple(hs),q)
        if key in seen:
            return {'outcome':'periodic','preperiod':seen[key],'period':step-seen[key],
                    'normalizations':normalization_count,'trace':trace}
        seen[key]=step
        powers=[power_height(a+1) for a in cs]
        row={'round':step,'class_multiplier':q,'height':hs.copy(),
             'charge':cs,'carry':u.copy(),'sweeps':sweeps,'updates':updates}
        if None not in powers:
            f=[e+powers[(i+1)%len(word)]-powers[i] for i,e in enumerate(word)]
            if min(f)>=1:
                zs=[x+v for x,v in zip(xs,u)]
                require(all(z%(1<<h)==0 for z,h in zip(zs,powers)),'dyadic target admission')
                ys=[z>>h for z,h in zip(zs,powers)]
                require(all(y>0 and y%2 for y in ys),'positive odd target')
                require(charge(f,ys,g)==[c]*len(word),'native target')
                row['target_minimum']=min(ys)
                if min(ys)<min(xs):
                    trace.append(row)
                    return {'outcome':'strict','height':powers,'target_word':f,'target_states':ys,
                            'normalizations':normalization_count,'trace':trace}
                row['nonstrict_candidate']=True
        if min(hs)>=1:
            # Mu>=c makes u>=X by the positive cyclic inverse.
            require(all(v>=x for v,x in zip(u,xs)),'common-height comparison')
            eps=[(v-x)%2 for v,x in zip(u,xs)]
            u=[(v-x+c*b)//2 for v,x,b in zip(u,xs,eps)]
            q=(q-1)*pow(2,-1,c)%c
            require(all((v-q*x)%c==0 for v,x in zip(u,xs)),'new closed residue class')
            hs=[h-1 for h in hs]
            normalization_count+=1
            row['normalization_parity']=eps
        else:
            promotions=[(i,a.bit_length()) for i,a in enumerate(cs) if a.bit_length()>hs[i]]
            if policy=='one' and promotions:
                promotions=promotions[:1]
            elif policy=='smallest' and promotions:
                promotions=[min(promotions,key=lambda p:(p[1]-hs[p[0]],p[0]))]
            for i,h in promotions:
                hs[i]=h
            if not promotions and row.get('nonstrict_candidate'):
                hs[0]+=1
                row['source_escape']=True
            row['promotions']=promotions
        if not any(hs):
            hs[0]=1
        hs,changes=legalize(word,hs)
        row['legal_raises']=changes
        trace.append(row)
        require(max(hs)<=80,'unexpected height growth beyond exploratory safety cap')
    return {'outcome':'round_cap','normalizations':normalization_count,'trace':trace}


def main():
    result=[]
    for name,word,g,sign in fixtures():
        word,xs,c,d=source(word,g,sign)
        classes={0,1%c,(-1)%c,2%c,(-2)%c,pow(2,-1,c),pow(3,-1,c)}
        counts,trials=Counter(),[]
        for q in sorted(classes):
            for policy in ('all','one','smallest'):
                row=construct(word,xs,c,g,q,policy)
                counts[row['outcome']]+=1
                trace = row.pop('trace')
                row['trace_length'] = len(trace)
                row['trace_boundary'] = trace[:2] + trace[-2:]
                trials.append({'initial_class':q,'policy':policy,**row})
        record={'name':name,'word':word,'forcing':c,'multiplier':g,'source_minimum':min(xs),
                'counts':dict(counts),'trials':trials}
        result.append(record)
        print(json.dumps({k:v for k,v in record.items() if k not in ('word','trials')}),flush=True)
        (HERE/'common_height.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()

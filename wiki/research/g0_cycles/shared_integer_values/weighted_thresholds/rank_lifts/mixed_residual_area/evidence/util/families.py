"""Structured-source test of mixed-prime forcing rank and phase sign rules."""

from fractions import Fraction as F
import json
from pathlib import Path
from .ledger import ROWS, need, rho, source
from .word_search import dependent

OUTPUT = Path(__file__).resolve().parents[1] / 'output'


def trial(word, label):
    K=len(word)
    n,q=ROWS.reduced(*ROWS.cycle(word))
    if min(n)<=3*q or len(set(n))!=K:
        return None,0
    need(q>1,'unexpected nontrivial integer source: retain and examine')
    order=sorted(range(K),key=n.__getitem__)
    a=[F(n[order[0]]-3*q,2*q)]
    a += [F(n[j]-n[i]-2*q,2*q) for i,j in zip(order,order[1:])]
    if min(a)<0: return None,0
    count=0
    for d in (1,2,3,4,6,8,12,16,24,32,48,64,96,128):
        if any(any(x<rho(x,p*d) for x in a) for p in (1,2,3,6)):
            continue
        count+=1
        b=[(x-rho(x,d))/d for x in a]
        b2=[(x-rho(x,2))/2 for x in b]
        b3=[(x-rho(x,3))/3 for x in b]
        if dependent(b2,b3):
            record={'word':word,'name':label,'q':q,'d':d,'order':order,
                    'numerators':n,'a':a,'b':b,'b2':b2,'b3':b3,
                    'rho6':[rho(x,6) for x in b]}
            return record,count
    return None,count


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    trials=states=0
    for K in range(2,301):
        E=(3**K).bit_length()
        mechanical=[((j+1)*E)//K-(j*E)//K for j in range(K)]
        variants=[('mechanical',mechanical), ('one_run',[1]*(K-1)+[E-K+1])]
        # Two unequal runs retain a different global order from mechanical words.
        for split in sorted(set((1,K//3,K//2))):
            extra=E-K
            if split<K-1 and extra>=2:
                w=[1]*K
                w[split-1]+=extra//2
                w[-1]+=extra-extra//2
                variants.append((f'two_run_{split}',w))
        for name,word in variants:
            record,count=trial(word,f'{name}_{K}_{E}')
            trials+=1; states+=count
            if record:
                record['trials']=trials; record['surviving_states']=states
                (OUTPUT/'mixed_families.json').write_text(json.dumps(record,default=str,indent=2)+'\n')
                print('COUNTEREXAMPLE',record['name'],'word',record['word'],'q',record['q'],'d',record['d'])
                print('rho6',record['rho6'],'b',list(map(str,record['b'])))
                print('trials',trials,'surviving_states',states)
                raise ValueError('dependent pair in the stated finite test')
        if K%50==0: print('through K',K,'trials',trials,'states',states,flush=True)
    need((trials, states) == (1489, 193), 'structured family domain and coverage')
    print('NO WITNESS',trials,states)


if __name__=='__main__':
    main()

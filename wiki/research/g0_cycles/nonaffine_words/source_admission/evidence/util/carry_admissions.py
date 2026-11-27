"""Replay the entire admitted carry-fold subbank, without cached verdicts."""
from collections import Counter
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from carry_folds import transduce,classify,halves,need


def main():
    bank=json.loads((HERE.parents[2]/'native_traces/evidence/assets/plus_sources.json').read_text())
    cc=Counter()
    examples=[]
    for src in bank:
        for h in halves(src['word']):
            if not h['plus']:
                continue
            for row in transduce(src['word'],2,h['cut'],1):
                target=classify(row['word'],src['d'])
                if target['kind']!='integer':
                    continue
                cc['nontrivial' if target['nontrivial'] else 'trivial']+=1
                need(target['K']<len(src['word']),'actual primitive period drop')
                t,R=len(src['word'])//2,sum(src['word'])//2
                full=src['d']%(2**R-3**t)==0
                cc['full_Dh' if full else 'proper_factor']+=1
                if len(examples)<2 or not full:
                    examples.append(dict(d=src['d'],cut=h['cut'],full=full,**target))
    need(dict(cc)==dict(nontrivial=28,full_Dh=28),'complete admitted subbank')
    return dict(counts=dict(cc),examples=examples)


if __name__=='__main__':
    out=main()
    (OUT/'carry_admission.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))

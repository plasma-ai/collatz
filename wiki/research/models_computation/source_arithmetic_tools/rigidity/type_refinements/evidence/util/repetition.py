"""Exact necessary ordinary-source prices of repeated word factors.

These tests distinguish finite word calibration from source realizability.
They do not assert that satisfying the necessary inequalities is sufficient.
"""
from common import OUT, require
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('local',HERE/'local_words.py')
local=importlib.util.module_from_spec(spec)
spec.loader.exec_module(local)
sys.set_int_max_str_digits(100000)

def case(name,word,n,k):
    require(len(word)>=n+k-1, 'repetition: len(word) >= n + k - 1')
    best_at=[]
    for b in range(1,n):
        length=0
        start=0
        for a in range(b):
            j=0
            while j<k and word[a+j]==word[b+j]:
                j+=1
            if j>length:
                length,start=j,a
        best_at.append((start,b,length))
    output=dict(name=name,n=n,k=k,max_repeat=max(t[2] for t in best_at),ratios=[])
    for p,q,chart in local.core.NATIVE+((3,2,(1,0,1)),):
        value,a,b,length=max((F(q**(length+b),p**b),a,b,length)
            for a,b,length in best_at if length)
        # q^length <= y_b-y_a < (s+1)(p/q)^b implies s >= floor(value).
        floor=value.numerator//value.denominator
        output['ratios'].append(dict(p=p,q=q,a=a,b=b,length=length,
            necessary_source_lower_bound=floor,source_bound_bits=floor.bit_length()))
    print(name,n,k,'maxrepeat',output['max_repeat'],
          [(r['q'],r['source_bound_bits'],r['a'],r['b'],r['length']) for r in output['ratios']],flush=True)
    return output

def main():
    out=[]
    fixture=json.loads((local.BASE/'geometric_rows/evidence/assets/dense_direction.json').read_text())
    out.append(case('norm26',list(map(int,fixture['word'])),65,32))
    inter=json.loads((local.BASE/'useful_rows/evidence/assets/interleaved_word.json').read_text())
    word=list(map(int,inter['word']))+[1]+[0]*429
    out.append(case('interleaved',word,862,431))
    for n in (128,256,512,1024):
        word,_=local.core.word('signed_quartic',n+n//2)
        out.append(case('signed_quartic',word,n,n//2))
    (OUT / 'repetition.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()

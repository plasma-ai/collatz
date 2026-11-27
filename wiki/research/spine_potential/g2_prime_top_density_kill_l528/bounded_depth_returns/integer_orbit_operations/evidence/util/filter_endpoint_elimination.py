"""Exact endpoint-sign elimination after the all-degree span reduction."""

from itertools import product
from fractions import Fraction
from math import lcm
from pathlib import Path
import json

from flint import fmpz_mat
from graph_words import output_words

BASE=Path(__file__).resolve().parents[1]
HERE=BASE/'output'
ASSETS=BASE/'assets'


def main():
    source=json.loads((ASSETS/'filter_graph.json').read_text())
    graph={int(k):v for k,v in source['core_edges'].items()}
    lengths=json.loads((HERE/'filter_bispecial.json').read_text())['rejected_lengths']
    results=[]
    for degree in [n+1 for n in lengths]:
        words=output_words(graph,degree+1)
        by_left={}
        by_right={}
        for word in words:
            by_left.setdefault(word[1:],set()).add(word[0])
            by_right.setdefault(word[:-1],set()).add(word[-1])
        left=sorted(k for k,v in by_left.items() if len(v)==2)
        right=sorted(k for k,v in by_right.items() if len(v)==2)
        if not left or not right:
            raise RuntimeError('both endpoint-special contexts are required')
        rows=[[1]+[0]*degree,[0]*degree+[1],[1]*(degree+1)]
        rows += [[0]+list(word) for word in left]
        rows += [list(word)+[0] for word in right]
        rank=fmpz_mat(rows).rank()
        # Keep an independent basis of endpoint equations, then add binary
        # word values until the real coefficient vector is determined.
        independent=[]
        selected=[]
        for i,row in enumerate(rows):
            if fmpz_mat(independent+[row]).rank()>len(independent):
                independent.append(row)
                selected.append(i)
        extra=[]
        for i,word in enumerate(words):
            if fmpz_mat(independent+[list(word)]).rank()>len(independent):
                independent.append(list(word))
                extra.append(i)
            if len(independent)==degree+1:
                break
        if len(independent)!=degree+1:
            raise RuntimeError('full language rank missing')
        inverse=fmpz_mat(independent).inv()
        fractions=[[Fraction(str(inverse[i,j])) for j in range(degree+1)]
                   for i in range(degree+1)]
        denominator=lcm(*(x.denominator for row in fractions for x in row))
        columns=[[int(fractions[i][j]*denominator) for i in range(degree+1)]
                 for j in range(degree+1)]
        changes=[[sum(c*b for c,b in zip(columns[j],word)) for word in words]
                 for j in range(rank,degree+1)]
        cases=[]
        for a,b in product((-1,1),repeat=2):
            rhs=[a,b,1]+[(1-a)//2]*len(left)+[(1-b)//2]*len(right)
            augmented=fmpz_mat([row+[value] for row,value in zip(rows,rhs)])
            aug_rank=augmented.rank()
            case=dict(left=a,right=b,consistent=rank==aug_rank,rank=rank,augmented_rank=aug_rank)
            if rank==aug_rank:
                case['dimension']=degree+1-rank
                base=[rhs[i] for i in selected]
                coefficients=[sum(col[i]*v for col,v in zip(columns,base))
                              for i in range(degree+1)]
                values=[sum(c*b for c,b in zip(coefficients,word)) for word in words]
                valid=[]
                previous=0
                for t in range(1<<len(extra)):
                    gray=t^(t>>1)
                    if t:
                        flip=gray^previous
                        j=flip.bit_length()-1
                        sign=1 if gray&flip else -1
                        coefficients=[x+sign*y for x,y in zip(coefficients,columns[rank+j])]
                        values=[x+sign*y for x,y in zip(values,changes[j])]
                    previous=gray
                    if any(x not in (0,denominator) for x in values):
                        continue
                    cs=[Fraction(c,denominator) for c in coefficients]
                    if not (cs[0]==a and cs[-1]==b and sum(cs)==1 and
                            all(sum(c*b for c,b in zip(cs,w)) in (0,1) for w in words)):
                        raise RuntimeError('candidate verification failed')
                    valid.append(list(map(str,cs)))
                case['assignments']=1<<len(extra)
                case['admissible_filters']=valid
            cases.append(case)
        result=dict(degree=degree,words=len(words),left_special=len(left),right_special=len(right),
                    selected_endpoint_rows=selected,extra_word_rows=extra,
                    inverse_denominator=denominator,cases=cases)
        results.append(result)
        if any(c.get('admissible_filters',[]) for c in cases):
            raise RuntimeError('nonprojection binary filter exists at this span')
        print(json.dumps(dict(degree=degree,words=len(words),rank=rank,
                              max_dimension=max([c.get('dimension',0) for c in cases]),
                              admissible=sum(len(c.get('admissible_filters',[])) for c in cases))),flush=True)
    (HERE/'filter_endpoint_elimination.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()

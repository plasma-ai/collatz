"""Find an exact positive rational guard for unfinished uniform firing."""
from pathlib import Path
from itertools import combinations
import json
from integer_neighbors import fire_to_target
from stable_carries import require

from locations import ASSETS, OUTPUT as HERE
def compositions(a,k):
    for cuts in combinations(range(1,a),k-1):
        points=(0,)+cuts+(a,)
        yield tuple(points[i+1]-points[i] for i in range(k))


def numerator(word):
    n,p=0,1
    for e in word:
        n=3*n+p
        p*=2**e
    return n


def main():
    cells=[]
    found=[]
    for k in range(2,11):
        for a in range(k+1,2*k):
            d=2**a-3**k
            if d<=0:
                continue
            least={}
            anchors=[]
            count=0
            for word in compositions(a,k):
                count+=1
                n=numerator(word)
                residue=n%d
                if residue not in least or n<least[residue][0]:
                    least[residue]=(n,word)
                p=n
                is_min=True
                for e in word[:-1]:
                    p=(3*p+d)//2**e
                    if p<n:
                        is_min=False
                        break
                if is_min:
                    anchors.append((n,word))
            cellhits=0
            for n,word in anchors:
                m,target=least[n%d]
                if m<n:
                    gap=(n-m)//d
                    item={'K':k,'A':a,'D':d,'word':word,'target':target,
                          'source_numerator':n,'target_numerator':m,'integer_gap':gap}
                    try:
                        item['burn']=fire_to_target(word,target)
                    except RuntimeError as ex:
                        item['burn_failure']=str(ex)
                    found.append(item)
                    cellhits+=1
            cells.append({'K':k,'A':a,'words':count,'anchored_presentations':len(anchors),
                          'integer_neighbor_sources':cellhits})
    result={'cells':cells,'witnesses':found}
    (HERE/'neighbor_catalog.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'cells':len(cells),'words':sum(x['words'] for x in cells),
                      'integer_neighbor_sources':len(found),'burn_witnesses':sum('burn' in x for x in found)}))
    for x in found[:3]:
        print(json.dumps(x))


if __name__=='__main__':
    main()

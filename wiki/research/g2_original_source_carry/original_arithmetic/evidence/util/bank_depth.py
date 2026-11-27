"""Same original representatives: whole D and crossing-burst boundary scores."""
from pathlib import Path
import json
import sys

from common import need
from arithmetic import full_depth, step


def check_depth(data):
    output=[]
    for row in data['representatives']:
        y=int(row['original_z'])
        word=[]
        values=[y]
        for _ in range(data['final_source_clock']):
            word.append('1' if y%2==0 else '0')
            y=step(y)
            values.append(y)
        scores=[]
        boundary_bursts=[]
        for cut in row['deposits']:
            b=cut['clock']
            need(values[b]==int(cut['source_z']),'same original boundary value')
            l=0
            while l<b and word[b-l-1]=='1':
                l+=1
            h=0
            while b+h<len(word) and word[b+h]=='1':
                h+=1
            # A burst crossing the observed end is not certified closed.
            closed=b+h<len(word) and word[b+h]=='0'
            if l+h and closed:
                origin_score=5*l+3*h-2*b
                direct=3*(l+h)-2*(b-l)
                need(origin_score==direct,'closed burst score identity')
                boundary_bursts.append(dict(clock=b,left=l,right=h,score_from_origin=origin_score))
            scores.append(dict(run=cut['run'],clock=b,full_D=full_depth(values[b])))
        output.append(dict(c=row['c'],complete_depths=scores,closed_boundary_bursts=boundary_bursts))
    result=dict(representatives=output,
                scope='Complete D evaluated at 80 finite cuts of each unchanged representative; no cofinal boundedness is inferred.')
    depths = [t['full_D'] for r in output for t in r['complete_depths']]
    need(len(depths) == 1040 and min(depths) == 0 and max(depths) == 33,
         'same original representatives and complete depth domain')
    return result

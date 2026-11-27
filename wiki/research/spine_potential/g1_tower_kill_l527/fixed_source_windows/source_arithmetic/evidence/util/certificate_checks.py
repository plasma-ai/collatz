"""Integer power-of-two certificates for the reported positive gains.

main.py reconstructs all inputs before this check. The check awards no
standing to cached output and replaces no source or kernel reconstruction.
"""
from fractions import Fraction as F
import json
from q_repair import HERE, need


def main():
    selected={}
    for filename in ['image_repair.json','image_saturated.json','image_margin.json']:
        records=json.loads((HERE/filename).read_text())
        for r in records:
            for f in r['forms']:
                height=max(abs(int(f['A'])),abs(int(f['B'])))
                lower=f['precision']-height.bit_length()
                need(F(2)**f['precision']>=F(2)**lower*height,'integer certified height gain')
                f['gain_lower']=lower
            if filename!='image_repair.json':
                selected[r['r']]=max((f['gain_lower'] for f in r['forms'] if f['ternary_guard']),default=None)
        (HERE/filename).write_text(json.dumps(records,indent=2))
    need({r:selected[r] for r in [3,4,6,8]}=={3:98,4:174,6:355,8:543},'reported conservative integer gains')
    print('Certified guarded gains:',{r:selected[r] for r in [3,4,6,8]})


if __name__=='__main__':main()

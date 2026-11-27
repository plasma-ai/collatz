"""Check the finite account against freshly rebuilt exact outputs.

These are expected mathematical values, not cached success certificates.
main.py completes every relevant reconstruction before this module runs.
"""
import json
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)
OUT=Path(__file__).resolve().parents[1]/'output'

def run(checker,quick):
    def read(name):
        return json.loads((OUT/f'{name}.json').read_text())
    def check(name,condition):
        if not checker.check(name,condition):
            raise ArithmeticError(name)
    data=read('affine_hankel')
    expected=[[4,9,19,39,80],[15,21,30,51,91],[23,28,37,58,99],
              [26,29,41,61,99],[22,28,35,61,98]]
    check('balanced determinant domain',[(x['c'],x['h']) for x in data]==[(c,c+1) for c in range(5)])
    for item,prices in zip(data,expected):
        check('balanced stage domain',[r['j'] for r in item['rows']]==[10,20,40,80,160])
        check('balanced complete joint price',[r['joint_guaranteed'] for r in item['rows']]==prices)
    data=read('shallow_hankel')['rows']
    check('shallow determinant domain',[(r['j'],r['h']) for r in data]==
          [(j,h) for j in (10,20,40,80) for h in (2,3,4,6,8,12)])
    check('full odd-content primitive prices',[r['primitive_margin'] for r in data]==
          [-48,-33,-28,-82,-245,-1109,-303,-268,-242,-255,-372,-1155,
           -1391,-1314,-1247,-1176,-1214,-1829,-5876,-5716,-5566,-5329,-5202,-5487])
    data=read('formal_truncations')
    check('truncation family domain',[x['kind'] for x in data]==['contracting','critical','expanding'])
    check('full weighted truncation prices',[[r['joint_guaranteed_margin'] for r in item['rows']
          if r['i'] in (20,40,60,80,100)] for item in data]==
          [[26,46,66,86,106],[15,25,36,45,56],[-3,-14,-23,-33,-43]])
    if quick:
        return
    data=read('grade_extensions')
    check('complete grade domain',[r['n'] for r in data]==[59,60,61,62])
    check('complete grade prices',[(r['guaranteed'],r['margin']) for r in data]==
          [(-18,-12),(27,32),(46,51),(56,58)])
    check('literal grade quotient rows',all(r['quotient_hnf']==[[2**11,0],[0,2**8]] for r in data[1:]))
    check('moving-grade domain',[r['n'] for r in read('moving_grade')]==[59,60,61,62])
    data=read('order_restriction')
    check('same valuation pure-order guarantees',[(r['n'],r['t'],r['guaranteed_old'],r['guaranteed_new'])
          for r in data['source']]==[(59,136,-16,-72),(60,136,27,11),(61,136,46,38),(62,136,57,52)])
    rows=data['source']+data['reset']
    check('exact pure-order logarithmic enclosures',[(r['floor_log2_kappa_over_old'],r['floor_log2_ratio'])
          for r in rows]==[(221,-113),(136,-34),(100,-16),(78,-11),(99,-11),(109,-13),(122,-16)])
    data=read('block_restriction')
    check('entire block domain',[(r['N'],r['N1'],r['t']) for r in data]==[(116,119,138),(146,149,173)])
    check('exact block enclosures',[(r['floor_log2_cover_over_old'],r['floor_log2_phase_over_old'],r['floor_log2_dual_ratio'])
          for r in data]==[(80,79,-41),(102,100,-38)])
    data=read('narrow_windows')['anchors']
    check('full narrow-window domain',[(x['k'],x['d']) for x in data]==[(14,15),(32,19),(55,23),(83,27),(116,31)])
    check('narrow rank counterexamples',[[r['rank'] for r in x['narrow']] for x in data]==
          [[2,4,6,8,10,12],[0]*6,[0]*6,[0]*6,[0]*6])
    check('adaptive first image acquisition',[x['first_rank_two'] for x in data]==[16,28,41,57,75])
    check('thirty completed narrow minima',sum(len(x['weighted']) for x in data)==30 and
          all(r['exact'] for x in data for r in x['weighted']))
    check('narrow unit-weight guarantees',[[r['guaranteed'] for r in x['weighted'] if r['wbits']==0]
          for x in data]==[[9,13],[23,27],[11,39],[0,46],[-124,18]])
    data=read('formal_contacts')['rows']
    check('nontruncation complete classes',[(r['n'],r['N'],r['t'],r['rank'],r['guaranteed'],r['margin']) for r in data]==
          [(79,154,218,5,-15,-9),(82,154,218,11,49,50),(134,264,382,5,-90,-88),(137,264,382,11,61,70)])
    data=read('image_kernel')
    rows=data['ordinary']+data['formal']
    check('all twelve minima retain a nonzero kernel restriction',len(rows)==12 and
          all(not r['selected_vanishes'] and not r['image_cutoff_proves_minimum'] for r in rows))
    check('image-kernel exact ratio enclosures',[(r['floor_log2_image_over_full'],r['floor_log2_cutoff_over_full'])
          for r in rows]==[(157,-313),(71,-50),(36,-16),(18,-6),(26,-9),(56,-29),(2,-1),(39,-15),
                            (235,-156),(108,-26),(545,-363),(242,-55)])

"""Pinned exact mathematical witnesses, reconstructed from their sources."""
from .common import require, cycle
from . import splice_cost, parameter, half_blocks

def main():
    src=cycle(1663,233)
    r,b,tgt=splice_cost.construct(src,233)
    require((r,b,min(tgt),max(tgt))==(3,[1,2,1,2,2,2,1,2],1907,6418), 'source-only midpoint witness')
    rows=splice_cost.certificates(src,tgt,233)
    cost,y,lr,e,rec=rows[0]
    require(len(rows)==95, 'all 95 matching odd-start proper-arc certificates')
    require((cost,y,lr,e,rec['U'],rec['R'],rec['h'],rec['t'])==(4354,2825,6,18,'1010110','110110',5,3), 'exact smallest canonical prefix cost')
    a=parameter.first_target([1]*11+[3,3,1,3,1,5])
    require((a['shift'],a['theta'],a['S'],a['target_min'],a['target_max'])==(2,'5/8',205545923,2895013,170993438), 'weighted repair of midpoint factor failure')
    b=parameter.first_target([1]*7+[2]*10)
    require((b['shift'],b['theta'],b['S'],b['target_min'],b['target_max'])==(1,'1/2',316919363,3927961,87182486), 'rounded escape from binary-gap convex hull')
    for g,d,m in [([1,3,3],1,5),([1,2],-1,3),([1,1,1,2,1,1,4],-1,3),([2],1,3)]:
        require(parameter.first_target(g,d,m).get('no_output',False), 'complete parameter family control')
    require(not half_blocks.run(233,647), 'half-block endpoint restriction fails')
    h=half_blocks.run(233,647,interior=True)
    require(sorted(v['minimum'] for v in h.values())==[983,1079,1111,1159,1223,1439,1535,1555,1651,1663,1907], 'all eleven interval repair necklaces')
    require(not half_blocks.run(149,667,interior=True), 'missing complementary factor control')

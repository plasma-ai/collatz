"""Check the exact published finite values against fresh reconstruction."""
import json
from fractions import Fraction as F
from common import OUT,check

def run():
    data=json.loads((OUT/'transport.json').read_text())
    bodies={r['label']:r for r in data['bodies']}
    expected={
        'native_12':('58280863/2048',[2074967,26925],648,34,37),
        'native_18':('21227076129/76546048',[585859399,29],47304,52,55),
        'native_18_old_support':('261043907071/536870912',[747475785,37],4096,43,55),
        'control_12':('67/64',[2533,1],56,9,12),
        'control_18':('4165/3904',[161581,1],122,17,18),
        'nonmonotone_6':('557615/32',[217,3047],9,19,19),
        'nonmonotone_8':('742127/32',[12393,2719],1,25,25)}
    check(set(bodies)==set(expected),'all seven published quotient cases')
    for name,(price,image,g,guaranteed,actual) in expected.items():
        r=bodies[name]['minimum']
        check(F(r['price'])==F(price) and r['image']==image,'published complete minimum '+name)
        check((r['full_gcd'],r['guaranteed_K'],r['actual_K'])==(g,guaranteed,actual),'published full refund '+name)
    meta=bodies['native_18']['metadata']
    check(meta['endpoint']==7429674132 and -meta['endpoint']%8==4,'unchanged native terminal and next forbidden residue')
    check(''.join(map(str,meta['word']))=='000010001001010100','full unchanged native word')
    group=json.loads((OUT/'grouped_transport.json').read_text())
    native=[r for r in group['bodies'] if r['label'].startswith('native')]
    check([F(r['minimum']['price']) for r in native]==list(map(F,['1678083/4','58280863/2048','1383706263/1048576','21227076129/76546048'])),'published four native cuts')
    paley=json.loads((OUT/'paley_ceiling.json').read_text())
    check([r['ell'] for r in paley]==[19,43,67,103,263,503],'six declared deterministic primes')
    native=paley[4]['native_completion']
    check(len(native['word'])==631 and native['actual_K']==1735 and native['native_ambient_K']==1732,'full endpoint and distinct native/actual precision')

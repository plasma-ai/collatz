"""Full actual future amplification at certified defects and retained sources."""
from fractions import Fraction as Q
import json
import math
from support import OUTPUT
from ownership import step


def run():
    base=OUTPUT
    data=json.loads((base/'packets.json').read_text())
    labels={}
    def add(n,label):
        labels.setdefault(n,[]).append(label)
    for r in data['defect_sources']:
        add(r['edge'][1],'certified defect')
    for row in json.loads((base/'flights.json').read_text()):
        for r in row['defects']:
            add(r['edge'][1],'certified defect on '+str(row['source']))
    for r in data['control_first_exits']:
        add(r['edge'][1],'first exit of '+str(r['source']))
    for n in (13,20,27,31,63728127,193750432677795965819):
        add(n,'original retained control')
    for j in (3,5,9,22,55,128):
        add(2**j-1,'moving all-odd control')
    rows=[]
    if not (3 ** 13 < 2 ** 30):
        raise AssertionError('3 ** 13 < 2 ** 30')
    if not (Q(7, 20) - Q(39, 125) == Q(19, 500)):
        raise AssertionError('Q(7, 20) - Q(39, 125) == Q(19, 500)')
    for n in sorted(labels):
        x,t,o=n,0,0
        end=n
        head_time=0
        for _ in range(2):
            length=max(1,end.bit_length()-1)
            for _ in range(length):
                end=step(end)
            head_time+=length
        seen=set()
        gain5=Q(1)
        maxx=n
        maxt=0
        maxo=0
        while x not in seen:
            if not (t < 20000 and x.bit_length() < 1024):
                raise AssertionError('t < 20000 and x.bit_length() < 1024')
            seen.add(x)
            g=Q(3**(5*o)*(n+1)**4,2**(5*t)*(x+1)**4)
            if t<=head_time:
                if not (g ** 25 <= 4 ** 125 * n ** 39):
                    raise AssertionError('g ** 25 <= 4 ** 125 * n ** 39')
            if g>gain5:
                gain5,maxx,maxt,maxo=g,x,t,o
            o+=x&1
            x=step(x)
            t+=1
        if not (x in (1, 2)):
            raise AssertionError('x in (1, 2)')
        paid40=gain5**8/Q((n+1)**5)
        if not (paid40 <= 4 ** 40):
            raise AssertionError('paid40 <= 4 ** 40')
        packet20=gain5**4/Q((n+1)**7)
        if not (packet20 <= 1):
            raise AssertionError('packet20 <= 1')
        lg=(math.log2(paid40.numerator)-math.log2(paid40.denominator))/40
        rows.append(dict(source=n,labels=labels[n],distinct_points=t,
                         max_at=maxx,max_time=maxt,max_odd=maxo,
                         first_two_renewal_times=head_time,
                         normalized_fortieth_formula='3^(40*max_odd)*(source+1)^27/(2^(40*max_time)*(max_at+1)^32)',
                         constant_one_pass=paid40<=1,
                         packet_gain_constant_one_pass=packet20<=1,
                         packet_log2_normalized=(math.log2(packet20.numerator)-math.log2(packet20.denominator))/20,
                         log2_normalized=lg))
    # The declared homogeneous all-odd segment itself pays eta=1/8 in native plus.
    if not (3 ** 8 < 2 ** 13):
        raise AssertionError('3 ** 8 < 2 ** 13')
    # The corresponding native-five family n=(2^J-1)/3, J even, loses this margin.
    if not (5 ** 8 > 2 ** 13):
        raise AssertionError('5 ** 8 > 2 ** 13')
    result=dict(scope='complete declared actual trajectories, including all later cycle terms by the 3/4 factor',
                proposed_bound='A(z) <= C*(z+1)^(7/20), only required globally on positive-defect targets',
                rows=rows,constant_four_pass=True,
                packet_gain_constant_one_pass=True,
                constant_one_failures=[r['source'] for r in rows if not r['constant_one_pass']],
                largest_normalized=max(rows,key=lambda r:r['log2_normalized']))
    (base/'gains.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(tested=len(rows),constant_four_pass=True,
                          packet_gain_constant_one_pass=True,
                          constant_one_failures=result['constant_one_failures'],
                          largest_normalized=result['largest_normalized'])),flush=True)

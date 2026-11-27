"""Exact size-forcing certificates and finite adaptive-depth counterexamples."""
from .common import core_words, m, need, CONTROLS


def forced_rows(data, depth):
    word = data['word']
    hn, hd = data['height_num'], data['height_den']
    out = []
    for i, (a, _, s) in enumerate(data['rows']):
        total = sum(word[(i+j) % len(word)] for j in range(depth))
        modulus = (1 << (total+1))*3**depth
        if i < len(word)-1:
            forced = 3*a*(hn-hd) <= modulus*(1 << s)*hd
        else:
            forced = (1 << word[-1])*(hn-hd) <= modulus*hd
        out.append(forced)
    return out


def classification():
    inputs = core_words(big=True, bridges=True)
    need(len(inputs) == 86, 'eleven core words and seventy-five bridges')
    flat = steep = 0
    below_next_power = False
    for label, word in inputs:
        data = m.prepare(word)
        depth = data['budget']-1
        forced = forced_rows(data, depth)
        need(forced[-1], 'height-depth closing row is forced')
        if all(forced):
            need(data['numerators'][0] % data['denominator'] != 0,
                 'flat rejection has a noninteger fixed point')
            flat += 1
        else:
            a, c = forced.index(False), len(word)
            while forced[c-1]:
                c -= 1
            future, past = a+depth, len(word)-c+depth
            residue, modulus = m.residue(data['word'], 0, future, 0)
            hn, hd = data['height_num'], data['height_den']
            need(0 < residue < modulus and residue*hd >= hn,
                 'literal forward pattern has no positive representative below H')
            joint_residue, joint_modulus = m.residue(data['word'], 0, future, past)
            need(joint_modulus*hd > (1 << 164)*hn,
                 'record-zone modulus exceeds height by the stated factor')
            below_next_power |= joint_modulus*hd < (1 << 165)*hn
            need(joint_residue*hd >= hn, 'two-sided record-zone exclusion')
            steep += 1
    need((flat,steep) == (7,79), 'exact classification coverage')
    need(below_next_power, 'minimum modulus-height ratio is below the next power')


def adaptive_depths():
    no_forcing, inhabited = {}, {}
    pure_rank = {}
    for label,word in core_words():
        data = m.prepare(word)
        rows = []
        for depth in range(1,data['budget']):
            forced = forced_rows(data,depth)
            cells = [m.cylinder(data,i,depth,depth) for i in range(len(word))]
            empty = sum(cell['count'] == 0 for cell in cells)
            scan = m.scan(data,depth,depth)
            rows.append((depth,any(forced),empty,scan['feasible']))
        candidates = [row for row in rows if not row[1]]
        if candidates and candidates[-1][3]:
            no_forcing[label] = candidates[-1][0]
        candidates = [row for row in rows if not row[2]]
        if candidates and candidates[-1][3]:
            inhabited[label] = candidates[-1][0]
        pure_rank[label] = [row[0] for row in rows if not row[2] and not row[3]]
        if label == 'bridge1277':
            need(rows[5][0] == 6 and rows[5][1] and rows[5][3],
                 'first-forced-row rule also admits a shadow')
    need(no_forcing == dict(coarse37=1,bridge1277=5,pack2=3,pack3=3),
         'largest depth with no forced row admits four specified shadows')
    need(inhabited == dict(coarse37=1,pack1=2,pack2=3,pack3=3,pack4=4,two306=4),
         'largest independently inhabited depth admits six specified shadows')
    for label,depths in [('patch306',[5,6,7]),('bridge1277',[10]),('pack0',[3]),('pack5',[5])]:
        need(all(depth in pure_rank[label] for depth in depths), 'specified pure rank rejections')


def positive_controls():
    for seed,multiplier,offset in CONTROLS:
        values,word = m.actual_cycle(seed,multiplier,offset)
        if offset < 0:
            need(multiplier**len(word) > 1 << sum(word), 'negative forcing expands')
            continue
        data = m.prepare(word,multiplier,offset)
        depth = data['budget']-1
        need(m.scan(data,depth,depth)['feasible'], 'integer control is ordered feasible')
        for i,numerator in enumerate(data['numerators']):
            cell = m.cylinder(data,i,depth,depth)
            need(numerator % data['denominator'] == 0, 'literal integer control')
            value = numerator//data['denominator']
            need(value == cell['residue'], 'control value is its least positive window residue')

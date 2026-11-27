"""Exact paired-block source comparisons, generalizing the denominator-17 rule.

Full finite native inputs and outputs are checked at unchanged ordinary roots.
No all-source coverage or infinite integer survivor is asserted.
"""
from itertools import product
from .check_support import output_path
import json


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def numerator(word):
    value, power = 0, 1
    for e in word:
        value = 9*value + e*power
        power *= 8
    return value


def follow(source, word):
    states = [source]
    for e in word:
        need(e in (0,1) and (9*states[-1]+e) % 8 == 0, 'full native guard')
        states.append((9*states[-1]+e)//8)
    return states


def fixture(j, blocks):
    u, v, b = 9**j-8**j, 9**j+8**j, 8**j
    word, output = [], []
    for block in blocks:
        need(len(block) == j, 'block length')
        word.extend(block+block)
        output.extend(block+tuple(1-e for e in block))
    modulus = 8**len(word)
    root = (-numerator(word)*pow(9**len(word),-1,modulus)) % modulus
    # Fix one ordinary source satisfying BOTH the complete word and initial
    # comparison residue. The source is not varied while checking its path.
    k = (((v-1)//2-root)*pow(modulus,-1,v)) % v
    source = root+modulus*k
    if source == 0:
        source += modulus*v
    donor = (u*source-b)//v
    need(v*donor == u*source-b and 0 < donor < source, 'original positive price')
    g, a = follow(source, word), follow(donor, output)
    carries = [v*x-u*y for x,y in zip(a,g)]
    need(all(-v <= c <= u for c in carries), 'full bounded carry interval')
    need(all(carries[t] == -b for t in range(0,len(word)+1,2*j)), 'block carry returns')
    need(all(8*carries[t+1] == 9*carries[t]+v*output[t]-u*word[t]
             for t in range(len(word))), 'each individual carry edge')
    need((2*source+1) % v == 0, 'input odd-factor guard')
    factor = (2*source+1)//v
    need(2*donor+1 == u*factor and factor % 2 == 1, 'exact odd-factor output')
    need(u <= 2*source-1, 'source-sized scale cut')
    return dict(j=j,u=u,v=v,source=source,donor=donor,
                input=''.join(map(str,word)),output=''.join(map(str,output)),
                carry=carries)


def main():
    identities = 0
    for j in range(1,7):
        u,v,b = 9**j-8**j,9**j+8**j,8**j
        for block in product((0,1),repeat=j):
            k = numerator(block)
            need(numerator(block+block) == v*k, 'repeated input numerator')
            need(numerator(block+tuple(1-e for e in block)) == u*(k+b),
                 'complemented output numerator')
            identities += 1
    rows = []
    for j in range(1,6):
        blocks = list(product((0,1),repeat=j))
        if j == 2:
            blocks = [(0,0),(1,1),(1,0),(0,1)]
        rows.append(fixture(j,blocks))
    special = rows[1]
    e = special['input']
    need('00011' in e and '01001' in e, 'outside the two scale-one input languages')
    for target, affine in (('00011',False),('01001',True)):
        for eta in product((0,1), repeat=7):
            test = [eta[t]+eta[t+1]+eta[t+2]-1 if affine
                    else eta[t]-eta[t+1]+eta[t+2] for t in range(5)]
            need(test != list(map(int,target)), 'exact missing-input-word check')
    need(any(e[t:t+2] not in ('00','11') for t in range(0,len(e),2)),
         'outside aligned denominator-17 paired symbols')
    need('0111110' in e, 'an interior odd one-run defeats 0/11 tiling')
    # Counterexample check for the later-start price: test every positive
    # predecessor, preserving the SAME donor and the original source.
    later = []
    for row in rows:
        original, s = row['source'], 0
        while True:
            if row['donor'] < original:
                u,v,j = row['u'],row['v'],row['j']
                need(u <= 2*original-1, 'later-start scale cut')
                need(u*9**s < v*8**s, 'original-time slope strictly below one')
                need(s <= 24, 'uniform start bound')
                later.append(dict(j=j,original=original,donor=row['donor'],start=s))
            residue = 8*original % 9
            if residue not in (0,1):
                break
            original = (8*original-residue)//9
            s += 1
            if original <= 0:
                break
    need(9**24 < 17*8**24 and 9**25 > 17*8**25, 'exact universal start bound')
    fixed_originals = []
    for source in (56,1927,891711488,434769975929407,special['source']):
        g, word, states = source, [], [source]
        while g % 8 in (0,7):
            e = (-g) % 8
            word.append(e)
            g = (9*g+e)//8
            states.append(g)
            need(len(word) < 1000, 'declared finite source lifetime cap')
        candidates, j = [], 1
        while 9**j-8**j <= 2*source-1:
            u,v,b = 9**j-8**j,9**j+8**j,8**j
            for s in range(min(24,len(word))+1):
                if (2*states[s]+1) % v:
                    continue
                a = (u*states[s]-b)//v
                if not (0 < a < source):
                    continue
                tail = word[s:]
                bad = next((t for t in range(len(tail)-j)
                            if t%(2*j) < j and tail[t] != tail[t+j]), None)
                candidates.append(dict(j=j,start=s,donor=a,
                    first_known_tiling_failure=bad,complete_tiles=len(tail)//(2*j)))
            j += 1
        fixed_originals.append(dict(source=source,lifetime=len(word),max_scale=j-1,
                                    residue_and_price_candidates=candidates))
    result = dict(block_identities=identities,fixtures=rows,eligible_starts=later,
                  fixed_originals=fixed_originals)
    output_path(__file__).write_text(json.dumps(result,indent=2)+'\n')
    print('Exact paired-block checks passed:',identities,'blocks;',len(rows),
          'fixed ordinary sources;',len(later),'eligible original starts.')
    print('Complementary j=2 fixture:',json.dumps(special))
    print('Unchanged-source banks:',json.dumps(fixed_originals))


if __name__ == '__main__':
    main()

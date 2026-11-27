"""Check exact source domains independently of norm decisions."""
import json
from paths import EVIDENCE, require
from pairs import source, core


def gap_free(a,k):
    pk=3**k
    require(a==pk.bit_length(), 'nearest upper exponent')
    power=1
    for t in range(1,k):
        power*=3
        b=power.bit_length()
        require((pk<<b) >= (power<<a), 'no smaller positive logarithmic gap')


def main():
    data=json.loads((EVIDENCE/'assets/inputs.json').read_text())
    words=list(data['large_words'].values())+[r['word'] for r in data['defect_profiles']]
    for word in words:
        n,bits,d=source(word)
        require(n[0]==min(n)>33*d, 'positive nontrivial minimum root')
        require(len(set(n))==len(n), 'primitive complete source')
        gap_free(sum(word),len(word))
    pair_data=[('1',(24238,24157),[(24237,24156),(24236,24155),(24235,24154)]),
               ('3',(2,24678),[(2,24678)]*3)]
    for trial, actual, scaled in pair_data:
        n,bits,d=source(data['large_words'][trial])
        value=core(n[actual[0]]-n[actual[1]])[0]
        require(value>5*d, 'known pair strictly exceeds five')
        for pair in scaled:
            require(core(n[pair[0]]-n[pair[1]])[0]==value, 'scaled winning pairs have exactly the same core')
    for word in data['two_ended_words']:
        n,bits,d=source(word)
        require(n[0]==min(n)>33*d and len(set(n))==len(n), 'two-ended primitive source')

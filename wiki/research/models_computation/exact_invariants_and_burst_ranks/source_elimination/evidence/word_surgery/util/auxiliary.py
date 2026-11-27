"""Retained directed graft, reserve-ceiling test, and literal cycle controls."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from three_runs import search, trace, require
from incoming import one_even_run, two_even_runs

def controlled(n, word, a, b):
    states = [n]
    for letter in word:
        if (n % 2 == 0) != (letter == 'E'):
            return {'native': False, 'states': states}
        n = n // 2 if letter == 'E' else (a * n + b) // 2
        require(n > 0, 'control lost positivity')
        states.append(n)
    return {'native': True, 'states': states}

def main():
    R = 494130268160
    y = 28882792964114
    one = one_even_run(y, R)
    two = two_even_runs(y, R)
    three = search(y, R)
    require(not one['hits'] and (not two['hits']) and (not three['hits']), 'graft paid')
    require((one['native_candidates'], two['native_candidates'], three['native_candidates_in_bounds']) == (101, 388, 1269), 'graft counts')
    reserve_R = 2 ** 14 * 50912252195
    states, W = trace(3 ** 14 * 50912252195 - 1, 40)
    rows = []
    for clock in [0, 6, 19, 20, 25, 28, 32, 36]:
        n = states[clock]
        a = one_even_run(n, reserve_R)
        b = two_even_runs(n, reserve_R)
        c = search(n, reserve_R)
        require(not a['hits'] and (not b['hits']) and (not c['hits']), 'reserve14 selected window paid')
        rows.append({'clock': clock, 'y': n, 'one': a, 'two': b, 'three': c})
    cycles = [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for a, b, cycle in cycles:
        for n, m in zip(cycle, cycle[1:] + cycle[:1]):
            require((n // 2 if n % 2 == 0 else (a * n + b) // 2) == m, 'control cycle failure')
    fixtures = [('EtoO', 512, 'E' * 8, 128, 'E' * 7 + 'O'), ('OtoE', 16252928, 'E' * 19 + 'O', 49283072, 'E' * 20), ('half', 1700, 'EE', 566, 'EO')]
    controls = []
    for label, n, W, n2, V in fixtures:
        plus = controlled(n, W, 3, 1)
        other = controlled(n2, V, 3, 1)
        require(plus['native'] and other['native'] and (plus['states'][-1] == other['states'][-1]), 'plus calibration failed')
        for a, b in [(3, -1), (5, 1)]:
            left = controlled(n, W, a, b)
            right = controlled(n2, V, a, b)
            require(not (left['native'] and right['native'] and (left['states'][-1] == right['states'][-1])), 'control inherited plus identity')
            controls.append({'fixture': label, 'a': a, 'b': b, 'left': left, 'right': right})
    result = {'graft': {'R': R, 'y': y, 'one': one, 'two': two, 'three': three}, 'reserve14': {'R': reserve_R, 'rows': rows}, 'cycles': cycles, 'identity_controls': controls}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'graft_counts': [101, 388, 1269], 'reserve14_meetings': len(rows), 'literal_cycles': len(cycles), 'identity_controls': len(controls)}))
if __name__ == '__main__':
    main()

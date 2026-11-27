"""Exact original-rank bounded three-even-run construction test."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
from pathlib import Path
import sys
import time
sys.dont_write_bytecode = True
from arithmetic import vp, replay, rho, require
from incoming import one_even_run, two_even_runs

def bounds(R):
    B = R - 1
    out = []
    for _ in range(3):
        h = B.bit_length() - 1
        H = 3 ** h * B // 2 ** h
        out.append({'B': B, 'h': h, 'H': H})
        B = (H - 1) // 2 + 1
    return out

def cutoff(z, cap):
    require(z > 0, 'nonpositive state')
    return (cap // z).bit_length() - 1

def search(y, R):
    b = bounds(R)
    caps = [row['H'] - 1 for row in b]
    count = 0
    hits = []
    best = None
    branches = [0, 0, 0]
    for u in range(vp(y + 1, 3) + 1):
        z0 = 2 ** u * ((y + 1) // 3 ** u) - 1
        for g in range(1, cutoff(z0, caps[2]) + 1):
            A2 = (z0 << g) + 1
            for r in range(1, vp(A2, 3) + 1):
                z1 = 2 ** r * (A2 // 3 ** r) - 1
                branches[0] += 1
                for f in range(1, cutoff(z1, caps[1]) + 1):
                    A1 = (z1 << f) + 1
                    for t in range(1, vp(A1, 3) + 1):
                        z2 = 2 ** t * (A1 // 3 ** t) - 1
                        branches[1] += 1
                        for e in range(1, cutoff(z2, caps[0]) + 1):
                            A0 = (z2 << e) + 1
                            s = vp(A0, 3)
                            if not s:
                                continue
                            branches[2] += 1
                            Q = 2 ** s * (A0 // 3 ** s)
                            count += 1
                            exponents = [s, e, t, f, r, g, u]
                            if best is None or Q < best['Q']:
                                best = {'Q': Q, 'exponents': exponents}
                            if Q < R:
                                word = 'O' * s + 'E' * e + 'O' * t + 'E' * f + 'O' * r + 'E' * g + 'O' * u
                                require(replay(Q - 1, word)[-1] == y, 'non-native proposed merger')
                                require(Q % 2 == 0 and Q % 3 and (rho(Q - 1) == Q), 'noncanonical source')
                                hits.append({'Q': Q, 'exponents': exponents, 'word': word})
    if best:
        s, e, t, f, r, g, u = best['exponents']
        word = 'O' * s + 'E' * e + 'O' * t + 'E' * f + 'O' * r + 'E' * g + 'O' * u
        require(replay(best['Q'] - 1, word)[-1] == y, 'minimum decoder failure')
        best['word'] = word
    return {'y': y, 'native_candidates_in_bounds': count, 'branches': branches, 'hits': hits, 'bounded_minimum': best}

def trace(n, steps):
    out = [n]
    word = ''
    for _ in range(steps):
        word += 'O' if n % 2 else 'E'
        n = (3 * n + 1) // 2 if n % 2 else n // 2
        out.append(n)
    return (out, word)

def main():
    begin = time.monotonic()
    R = 494130268160
    U = 42741061823115
    require(R == 2 ** 11 * 241274545 and U == 3 ** 11 * 241274545, 'wrong original')
    states, word = trace(U - 1, 36)
    require(states[36] == 240961716509, 'clock36 endpoint')
    control = one_even_run(states[36], R)
    require(replay(160641144339, 'O')[-1] == states[36], 'known odd-only donor')
    rows = []
    for clock, y in enumerate(states[:29]):
        row = search(y, R)
        row.update({'clock': clock, 'forward_rank': rho(y)})
        rows.append(row)
        print(json.dumps({'clock': clock, 'candidates': row['native_candidates_in_bounds'], 'hits': len(row['hits']), 'minimum': row['bounded_minimum']}, sort_keys=True), flush=True)
    early_R = 191439588352
    early_U = 3 ** 10 * 186952723
    early_states, _ = trace(early_U - 1, 20)
    early = one_even_run(early_states[20], early_R)
    require(any((h['Q'] == 129367632896 for h in early['hits'])), 'known early source not recovered')
    two_counts = 0
    one_counts = 0
    for y in states[:29]:
        one = one_even_run(y, R)
        two = two_even_runs(y, R)
        require(not one['hits'] and (not two['hits']), 'prior two-run exclusion fails')
        one_counts += one['native_candidates']
        two_counts += two['native_candidates']
    require((one_counts, two_counts) == (930, 4705), 'prior exact counts differ')
    result = {'R': R, 'U': U, 'physical_word36': word, 'bounds': bounds(R), 'rows': rows, 'one_run_count': one_counts, 'two_run_count': two_counts, 'total_three_run_candidates': sum((r['native_candidates_in_bounds'] for r in rows)), 'elapsed_seconds': time.monotonic() - begin}
    target = OUT / (Path(__file__).stem + '.json')
    target.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(target), 'total_candidates': result['total_three_run_candidates'], 'total_hits': sum((len(r['hits']) for r in rows)), 'seconds': result['elapsed_seconds']}), flush=True)
if __name__ == '__main__':
    main()

"""Complete fixed-clock flag minimization; changed-forcing controls only."""
from fractions import Fraction
from itertools import combinations
from math import gcd
import particle_checks as probe
from particle_checks import need

class Surgery:

    def __init__(self, source):
        self.source = source
        self.word = source['word']
        self.H = source['H']
        self.f = source['f']
        self.B = 1 << self.H
        self.c = self.B - 1
        self.C = self.B + 1
        self.t = len(self.word)
        self.X = 1 << sum(self.word)
        self.Y = 3 ** self.t
        self.M = self.X + self.Y
        self.q = self.M // gcd(self.M, self.f * self.c)
        self.eligible = [i for i, e in enumerate(self.word) if e > self.H]
        self.sums = [self.C * (p + q) // source['delta'] for p, q in zip(source['P'], source['Q'])]
        self.cache = {}

    def rank(self, fs, verify=False):
        fs = frozenset(fs)
        if fs in self.cache and (not verify):
            return self.cache[fs]
        need(len(fs) % 2 and fs <= set(self.eligible), 'len(fs) % 2 and fs <= set(self.eligible)')
        K = probe.signed_num(self.word, fs)
        if K % self.q:
            self.cache[fs] = None
            return None
        W = W0 = self.f * self.c * K // self.M
        pairs = []
        for i, e in enumerate(self.word):
            l, lr = divmod(self.sums[i] + W, 2)
            s, sr = divmod(self.sums[i] - W, 2 * self.B)
            need(lr == sr == 0 and l > s > 0 and l % 2 and s % 2, 'lr == sr == 0 and l > s > 0 and l % 2 and s % 2')
            pairs.append((l, s))
            W, rem = divmod((-1 if i in fs else 1) * (3 * W - self.f * self.c), 1 << e)
            need(rem == 0, 'rem == 0')
        need(W == W0, 'W == W0')
        if verify:
            for i, pair in enumerate(pairs):
                probe.lp.check_step(pair, pairs[(i + 1) % self.t], self.word[i], self.H, i in fs, self.f)
        per = probe.period(probe.literal_word(self.H, self.word, fs))
        maximum = max((l for l, s in pairs))
        answer = dict(rank=(per, maximum), minimum=min((s for l, s in pairs)), peak=[i for i, (l, s) in enumerate(pairs) if l == maximum], flags=sorted(fs), K=K)
        self.cache[fs] = answer
        return answer

    def descend(self, original, toggle_count=2):
        fs = frozenset(original)
        path = []
        while True:
            old = self.rank(fs, verify=True)
            best = old
            n_ok = n_lower = 0
            for changes in combinations(self.eligible, toggle_count):
                row = self.rank(fs ^ set(changes))
                if row is None:
                    continue
                n_ok += 1
                if row['rank'][0] > 1 and row['rank'] < old['rank']:
                    n_lower += 1
                    if row['rank'] < best['rank']:
                        best = row
            path.append(dict(**old, integral_neighbors=n_ok, lower_neighbors=n_lower, max_over_f=str(Fraction(old['rank'][1], self.f))))
            if best is old:
                break
            fs = frozenset(best['flags'])
        return path

    def phase_minimum(self, phase):
        """Minimize the full signed numerator at one phase, at fixed forcing.

        Independent signs belong to the blocks between eligible positions.
        One minimum exact integer per residue suffices; no rank assertion
        is made unless the completed candidate attains the phase bound.
        """
        word = self.word[phase:] + self.word[:phase]
        eligible = [i for i, e in enumerate(word) if e > self.H]
        prefix = 0
        weights = []
        for i, e in enumerate(word):
            weights.append(3 ** (self.t - 1 - i) * (1 << prefix))
            prefix += e
        cumulative = [0]
        for w in weights:
            cumulative.append(cumulative[-1] + w)
        fixed = cumulative[eligible[0] + 1] - (cumulative[-1] - cumulative[eligible[-1] + 1])
        blocks = [cumulative[j + 1] - cumulative[i + 1] for i, j in zip(eligible, eligible[1:])]
        states = {fixed % self.q: (fixed, ())}
        state_counts = [1]
        for b in blocks:
            new = {}
            for value, signs in states.values():
                for s in (-1, 1):
                    v = value + s * b
                    residue = v % self.q
                    if residue not in new or v < new[residue][0]:
                        new[residue] = (v, signs + (s,))
            states = new
            state_counts.append(len(states))
        if 0 not in states:
            return dict(phase=phase, feasible=False, state_counts=state_counts)
        K, signs = states[0]
        before = (1,) + signs
        after = signs + (-1,)
        fs = {(e + phase) % self.t for e, u, v in zip(eligible, before, after) if u != v}
        need(probe.signed_num(word, {(i - phase) % self.t for i in fs}) == K, 'probe.signed_num(word, {(i - phase) % self.t for i in fs}) == K')
        candidate = self.rank(fs, verify=True)
        lower = (self.sums[phase] + self.f * self.c * K // self.M) // 2
        need(candidate['rank'][1] >= lower, "candidate['rank'][1] >= lower")
        return dict(phase=phase, feasible=True, K=K, lower_bound=lower, attained=candidate['rank'][1] == lower, candidate=candidate, state_counts=state_counts, normalized_word_period=probe.period(self.word))

def run(sources):
    out = []
    for source in sources:
        sg = Surgery(source)
        two = sg.descend(source['flags'])
        last = two[-1]
        print(source['name'], 'two path', [(len(r['flags']), r['rank'][1] // sg.f, r['lower_neighbors']) for r in two], flush=True)
        four = sg.descend(last['flags'], 4)
        print(source['name'], 'four path', [(len(r['flags']), r['rank'][1] // sg.f, r['lower_neighbors']) for r in four], flush=True)
        record = dict(name=source['name'], qM=sg.q, two=two, four=four)
        q_unit = sg.M // gcd(sg.M, sg.c)
        m = len(sg.eligible)
        need(sum(sg.word) >= sg.t + m * sg.H, 'sum(sg.word) >= sg.t + m * sg.H')
        need(q_unit > 1 << sg.t + (m - 1) * sg.H > 1 << m - 1, 'q_unit > 1 << sg.t + (m - 1) * sg.H > 1 << m - 1')
        record['unit_residual_check'] = dict(qM=q_unit, eligible=m, odd_flag_patterns=1 << m - 1, lower_bound_power=sg.t + (m - 1) * sg.H)
        phase = max(range(sg.t), key=lambda i: sg.sums[i])
        certificate = sg.phase_minimum(phase)
        record['phase_certificate'] = certificate
        print(source['name'], 'phase certificate', phase, 'attained', certificate['attained'], 'flags', certificate['candidate']['flags'], 'lower/f floor', certificate['lower_bound'] // sg.f, flush=True)
        if len(sg.eligible) <= 8:
            allrows = []
            for count in range(1, len(sg.eligible) + 1, 2):
                for fs in combinations(sg.eligible, count):
                    row = sg.rank(fs, verify=True)
                    if row:
                        allrows.append(row)
            allrows.sort(key=lambda x: x['rank'])
            record['all'] = allrows
            print(source['name'], 'global count', len(allrows), 'best', allrows[0]['flags'], allrows[0]['rank'][1] // sg.f, flush=True)
        out.append(record)
    return out

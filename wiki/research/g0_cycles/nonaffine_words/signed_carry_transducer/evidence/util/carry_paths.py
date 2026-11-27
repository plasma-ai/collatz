"""Complete finite signed-state path search at explicitly bounded coefficients."""
from words import need, orbit, period


def search(records, radius, bound):
    states = []
    for r in range(-radius, radius+1):
        for c in range(-bound, bound+1):
            if (r == 0 and c % 2 == 0 and c != 0) or (r != 0 and c % 2 != 0):
                states.append((max(0,-r),max(0,r),c))
    ids = {s:i for i,s in enumerate(states)}
    cache = {}

    def transitions(e, multiplier):
        key = (e, multiplier)
        if key not in cache:
            rows = []
            for a,b,c in states:
                r = b-a
                n = multiplier*c+(1 << a)-(1 << b)
                row = []
                for rr in range(-radius, radius+1):
                    f = e+rr-r
                    if f < 1:
                        continue
                    t = min(a+e,b+f)
                    if n % (1 << t):
                        continue
                    st = (a+e-t,b+f-t,n >> t)
                    if st in ids:
                        row.append((ids[st],f))
                rows.append(row)
            cache[key] = rows
        return cache[key]

    answers = []
    for record in records:
        word, d, m = record['word'], record['forcing'], record['multiplier']
        X = orbit(word,d,m)
        K = len(word)
        maximum = max(X)
        candidates = []
        for x in X:
            values = {}
            for i,(a,b,c) in enumerate(states):
                n = (1 << a)*x-c*d
                if n % (1 << b):
                    continue
                y = n >> b
                if 0 < y < maximum and y % 2:
                    values[i] = y
            candidates.append(values)
        reach = {i:1 << i for i in candidates[0]}
        history = [reach]
        for j,e in enumerate(word):
            nxt = {}
            for i,mask in reach.items():
                for ii,f in transitions(e,m)[i]:
                    if ii not in candidates[(j+1) % K]:
                        continue
                    need(m*candidates[j][i]+d ==
                         (1 << f)*candidates[(j+1) % K][ii], 'path literal edge')
                    nxt[ii] = nxt.get(ii,0)|mask
            reach = nxt
            history.append(reach)
        ends = [i for i,mask in reach.items() if mask & (1 << i)]
        hit = None
        if ends:
            start = curr = ends[0]
            path, target = [curr], []
            for j in range(K-1,-1,-1):
                found = None
                for i,mask in history[j].items():
                    if not mask & (1 << start):
                        continue
                    for ii,f in transitions(word[j],m)[i]:
                        if ii == curr:
                            found = (i,f)
                            break
                    if found:
                        break
                need(found is not None, 'reconstruct closed path')
                curr,f = found
                path.append(curr)
                target.append(f)
            path.reverse()
            target.reverse()
            Y = [candidates[j][path[j]] for j in range(K)]
            p = period(target)
            need(sum(target) == sum(word), 'closed coefficient clock')
            need(orbit(target,d,m) == Y, 'independent whole target replay')
            need(max(Y) < maximum and p <= period(word), 'original rank')
            hit = {'word':target[:p],'phases':Y[:p],'nonconstant':p > 1}
        answers.append(hit)
    return len(states), answers

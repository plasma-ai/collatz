"""Exact finite checks supporting the stated mathematical proofs."""
from fractions import Fraction
from .boundary import need
from .acyclic_corrector import multiplier,qmin

def minus(a):return (3*a-1)//2 if a%2 else a//2

def small_paths(anchor,M):
    paths={};unresolved=[]
    for a in range(1,M):
        x=a;path=[];seen=set()
        while x not in seen and x!=anchor and len(path)<10000:
            seen.add(x);path.append(x);x=minus(x)
        if x==anchor:path.append(x);paths[a]=tuple(path)
        elif x in seen:paths[a]=()
        else:paths[a]=None;unresolved.append(a)
    return paths,unresolved

def dynamic_constants(current,old,minimum,M,paths):
    # Only endpoints/low even steps that can still be an ancestor are retained.
    # An unresolved small orbit is always retained conservatively.
    forbidden=set(old)
    possible=[]
    for b in range(minimum,M):
        path=paths[b]
        if path is not None and current not in path:continue
        if b in forbidden:continue
        possible.append(b)
    m=min(possible+[M])
    rho=Fraction(M-1,2*M-1);kappa=Fraction(1)
    for b in possible:
        if 2*b in forbidden or 2*b==current:continue
        kappa*=Fraction(b-1,2*b-1)/rho
    C=Fraction(current-1,m-1)/kappa
    return rho,kappa,C,m,possible

def run_checks():
    results = []
    for anchor, minimum in [(14, 9), (20, 20)]:
        M = 128
        paths, unresolved = small_paths(anchor, M)
        rho0, kappa0, C0 = multiplier(anchor, minimum, M)
        stack = [(anchor, 0, 0, (), ())]
        checks = 0
        strict = 0
        examples = []
        visited = 0
        while stack:
            a, p, q, history, edges = stack.pop()
            visited += 1
            need(a not in history and a >= minimum, 'native transient ancestry')
            states = history + (a,)
            for cut in range(len(history) + 1):
                current = states[cut]
                old = states[:cut]
                rp = sum((x == 'O' for x in edges[cut:]))
                rq = len(edges) - cut - rp
                rho, kappa, C, m, possible = dynamic_constants(current, old, minimum, M, paths)
                need(a >= m, 'certified lower endpoint height')
                need(Fraction(3, 2) ** rp * rho ** rq <= C, 'prefix-dependent acyclic price')
                checks += 1
            if len(edges) == 15:
                continue
            nxt = history + (a,)
            stack.append((2 * a, p, q + 1, nxt, edges + ('E',)))
            if a % 3 == 1:
                stack.append(((2 * a + 1) // 3, p + 1, q, nxt, edges + ('O',)))
        stack = [(anchor, 0, 0, (), ())]
        while stack:
            a, p, q, history, edges = stack.pop()
            rho, kappa, C, m, possible = dynamic_constants(a, history, minimum, M, paths)
            oldbound = qmin(53, rho0, C0)
            newbound = q + qmin(53 - p, rho, C)
            if newbound > oldbound:
                strict += 1
                if len(examples) < 8:
                    examples.append(dict(word=''.join(edges), current=a, minimum=m, old_total_E=oldbound, new_total_E=newbound, remaining_low=len(possible)))
            if len(edges) == 12:
                continue
            nxt = history + (a,)
            stack.append((2 * a, p, q + 1, nxt, edges + ('E',)))
            if a % 3 == 1:
                stack.append(((2 * a + 1) // 3, p + 1, q, nxt, edges + ('O',)))
        results.append(dict(anchor=anchor, minimum=minimum, M=M, small_paths={str(k): v for k, v in paths.items()}, unresolved=unresolved, prefixes=visited, checks=checks, strict_improvements=strict, examples=examples))
    out = dict(results=results, all_passed=True, scope='Necessary ordinary-shadow continuation inequality only, not carry existence or universal termination.')
    return out

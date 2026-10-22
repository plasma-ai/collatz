#!/usr/bin/env python3
"""Independent finite checks for the frozen L797 examination.

Standard library only; exact integers and Fractions. No infinite conclusion
is inferred from these samples. Run: python -I independent.py
Use --control NAME for a deliberately failing input (exit 1), or --leg NAME.
All required author-function inputs are retained under assets/subject/.
No author entry point or repository package is imported or executed here.
"""

import sys
from pathlib import Path

# An editable installation may add the checkout even under -I.
_here = Path(__file__).resolve()
_excluded = {Path.cwd().resolve(), *_here.parents}
sys.path[:] = [
    value for value in sys.path
    if value and Path(value).resolve() not in _excluded
]
sys.dont_write_bytecode = True

import argparse
import ast
import bisect
import itertools
import json
import random
import re
from fractions import Fraction
from functools import lru_cache

ALPHA = Fraction(128, 243)
ASSETS = _here.parent.parent / "assets/verification_2026_10_20/assets/frozen_review/assets"
INPUTS = json.loads((ASSETS / "inputs.json").read_text())
COUNTS = {}


class Failure(Exception):
    pass


def require(condition, label):
    if not condition:
        raise Failure(label)
    COUNTS[label.split(":")[0]] = COUNTS.get(label.split(":")[0], 0) + 1


def valuation(n):
    if not n:
        return None
    n = abs(n)
    return (n & -n).bit_length() - 1


def words(alphabet, lengths):
    for length in lengths:
        yield from itertools.product(alphabet, repeat=length)


@lru_cache(maxsize=None)
def cyclic_tails(period):
    """Solve all periodic tail equations simultaneously by Gaussian elimination."""
    size = len(period)
    rows = []
    for j, letter in enumerate(period):
        row = [Fraction(int(j == k)) for k in range(size)]
        row[(j + 1) % size] -= ALPHA
        rows.append(row + [Fraction(letter)])
    for col in range(size):
        pivot = next((j for j in range(col, size) if rows[j][col]), None)
        require(pivot is not None, "rational:cyclic matrix nonsingular")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [value / divisor for value in rows[col]]
        for j in range(size):
            if j == col:
                continue
            coefficient = rows[j][col]
            rows[j] = [
                left - coefficient * right
                for left, right in zip(rows[j], rows[col])
            ]
    return tuple(row[-1] for row in rows)


def tails(head, period, horizon):
    cycle = cyclic_tails(tuple(period))
    finite = list(cycle[:1])
    for letter in reversed(head):
        finite.insert(0, letter + ALPHA * finite[0])
    return [
        finite[j] if j < len(head) else cycle[(j - len(head)) % len(period)]
        for j in range(horizon)
    ]


def sign_at(head, period, index):
    return head[index] if index < len(head) else period[(index-len(head)) % len(period)]


def all_right_runs(signs, sigma):
    """Reverse endpoint traversal; includes every suffix start and R=0."""
    for shift in range(1, len(signs)):
        end = None
        for start in range(len(signs) - shift - 1, -1, -1):
            if signs[start + shift] != sigma * signs[start]:
                end = start
            if end is not None:
                yield shift, start, end - start


def validate_run(signs, sigma, shift, start, length):
    require(shift >= 1 and start >= 0 and length >= 0, "endpoint:domain")
    require(start + shift + length < len(signs), "endpoint:breaking letter exists")
    require(all(signs[j+shift] == sigma*signs[j]
                for j in range(start, start+length)), "endpoint:relation interval")
    require(signs[start+length+shift] != sigma*signs[start+length],
            "endpoint:actual mismatch")


def check_relation(value, tail_values, positions, weights, length, coefficient, scale):
    u, v = value.numerator * scale, value.denominator * scale
    peel_values = [v * tail_values[index] for index in positions]
    require(all(x.denominator == 1 for x in peel_values), "rational:integral tails")
    combo = sum(e*x.numerator for e, x in zip(weights, peel_values))
    extra = valuation(coefficient)
    require(extra is not None and extra <= 6, "rational:tested valuation domain")
    require(valuation(combo) == valuation(v) + 7*length + extra,
            "rational:leading valuation")
    lhs = 115 * (1 << (7*length+extra)) * 128**positions[-1]
    rhs = sum(map(abs, weights)) * 243**positions[-1] * (115*abs(u)+243*abs(v))
    require(lhs < rhs, "rational:strict inequality")


def rational_leg():
    cfg = INPUTS["rational"]
    horizon = cfg["horizon"]
    case_count = run_count = relation_count = excluded = infinite = 0
    relation_specs = []
    for size in (1, 2, 3):
        for positions in itertools.combinations(cfg["relation_positions"], size):
            for eps in itertools.product(cfg["weights"], repeat=size):
                relation_specs.append((positions, eps))
    relation_specs.extend(
        (tuple(item["positions"]), tuple(item["weights"]))
        for item in cfg["additional_relations"]
    )
    for head in words((-1, 1), range(cfg["max_head_length"] + 1)):
        for period in words((-1, 1), range(1, cfg["max_period_length"] + 1)):
            case_count += 1
            ts = tails(head, period, horizon+1)
            value = ts[0]
            signs = [sign_at(head, period, j) for j in range(horizon)]
            for scale in cfg["scales"]:
                u, v = value.numerator*scale, value.denominator*scale
                ws = [v*t for t in ts]
                require(all(w.denominator == 1 for w in ws), "rational:all peel integers")
                require(all(128*ws[j+1] == 243*(ws[j]-v*signs[j])
                            for j in range(horizon)), "rational:peel equation")
                for sigma in (-1, 1):
                    for shift, start, length in all_right_runs(signs, sigma):
                        coefficient = signs[start+length] - sigma*signs[start+length+shift]
                        check_relation(value, ts, (start, start+shift), (1,-sigma),
                                       length, coefficient, scale)
                        run_count += 1
            for positions, eps in relation_specs:
                # After the head all coefficients are periodic with this period.
                stop = max(0, len(head)-positions[0]) + len(period)
                first = next((
                    (m, sum(e*sign_at(head, period, p+m) for e, p in zip(eps, positions)))
                    for m in range(stop)
                    if sum(e*sign_at(head, period, p+m) for e, p in zip(eps, positions))
                ), None)
                if first is None:
                    infinite += 1
                    require(sum(e*ts[p] for e, p in zip(eps, positions)) == 0,
                            "rational:identically vanishing relation")
                    continue
                length, coefficient = first
                if valuation(coefficient) > 6:
                    excluded += 1
                    continue
                for scale in cfg["scales"]:
                    check_relation(value, ts, positions, eps, length, coefficient, scale)
                    relation_count += 1
    return dict(cases=case_count, right_runs=run_count,
                relation_checks=relation_count, infinite_relations=infinite,
                excluded_valuation_relations=excluded)


def parity_word(depths):
    return tuple(bit for depth in depths for bit in (*([1]*depth), 0))


def inverse_affine(word):
    """Compose inverse shortcut branches from terminal state to initial state."""
    slope, offset = Fraction(1), Fraction(0)
    for bit in reversed(word):
        divisor = 3 if bit else 1
        slope = 2*slope/divisor
        offset = (2*offset-bit)/divisor
    return slope, offset


def inverse_seed_mod(word, bits):
    require(len(word) >= bits, "seed:sufficient parity input")
    modulus = 1 << bits
    third = pow(3, -1, modulus)
    result = 0
    for bit in reversed(word[:bits]):
        result = (2*result-bit) * (third if bit else 1) % modulus
    return result


def rational_mod(value, bits):
    modulus = 1 << bits
    require(value.denominator % 2 == 1, "seed:odd denominator")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def deposit_period(depths):
    total_steps = total_odd = 0
    deposit = Fraction(0)
    for depth in depths:
        total_odd += depth
        deposit += Fraction(2**(total_steps+depth), 3**total_odd)
        total_steps += depth + 1
    ratio = Fraction(2**total_steps, 3**total_odd)
    return -1 - deposit/(1-ratio)


def deposit_mod(depths, bits):
    modulus, steps, odd, total = 1 << bits, 0, 0, 0
    for depth in depths:
        odd += depth
        position = steps + depth
        if position >= bits:
            break
        total += (1 << position)*pow(pow(3, odd, modulus), -1, modulus)
        steps += depth + 1
    return (-1-total) % modulus


def paired_depths(source, doubled=False):
    return tuple(2+letter for bit in source
                 for letter in ((bit,bit) if doubled else (bit,1-bit)))


def closed_mod(source, bits, numerator=128, constant=Fraction(-269,115)):
    modulus = 1 << bits
    alpha = numerator * pow(243, -1, modulus) % modulus
    polynomial = 0
    for bit in reversed(source):
        polynomial = ((1 if bit == 0 else -1) + alpha*polynomial) % modulus
    return (rational_mod(constant,bits)
            - 2*pow(27,-1,modulus)*polynomial) % modulus


def nonperiodic_samples(length):
    tm = tuple(j.bit_count() % 2 for j in range(length))
    pf = []
    for j in range(length):
        odd = j+1
        while odd % 2 == 0:
            odd //= 2
        pf.append(int(odd % 4 == 3))
    result = [tm, tuple(1-b for b in tm), tuple(pf), (0,)*length,
              (1,)*length, tuple(j%2 for j in range(length))]
    state = INPUTS["seed"]["lcg_seed"]
    for _ in range(INPUTS["seed"]["lcg_words"]):
        word = []
        for _ in range(length):
            state = (6364136223846793005*state + 1442695040888963407) % (1 << 64)
            word.append((state >> 63) & 1)
        result.append(tuple(word))
    return result


def seed_leg():
    cfg = INPUTS["seed"]
    code_count = source_count = modular_count = 0
    for code in words((0,1), range(1,cfg["max_period_length"]+1)):
        depths = tuple(2+b for b in code)
        slope, offset = inverse_affine(parity_word(depths))
        actual = offset/(1-slope)
        require(actual == deposit_period(depths), "seed:periodic I.1")
        code_count += 1
        source = code
        slope, offset = inverse_affine(parity_word(paired_depths(source)))
        actual = offset/(1-slope)
        expected = Fraction(-269,115) - Fraction(2,27)*cyclic_tails(
            tuple(1-2*b for b in source))[0]
        require(actual == expected, "seed:periodic U")
        source_count += 1
    for source in nonperiodic_samples(cfg["source_length"]):
        depths = paired_depths(source)
        word = parity_word(depths)
        for bits in cfg["precisions"]:
            actual = inverse_seed_mod(word,bits)
            require(actual == deposit_mod(depths,bits), "seed:modular I.1")
            require(actual == closed_mod(source,bits), "seed:modular U")
            state = actual
            for bit in word[:bits]:
                require(state % 2 == bit, "seed:finite actual shortcut parity")
                state = (3*state+1)//2 if bit else state//2
            modular_count += 1
    for depths, expected in [
        ((2,),Fraction(-5)), ((2,3),Fraction(-287,115)),
        ((3,2),Fraction(-251,115))
    ]:
        slope, offset = inverse_affine(parity_word(depths))
        require(offset/(1-slope) == expected, "seed:absolute rational control")
    return dict(periodic_codes=code_count, periodic_sources=source_count,
                modular_instances=modular_count)


def frozen_functions(relative, names):
    """Compile only named pure function definitions; no module body or imports."""
    path = ASSETS / "subject/evidence" / relative
    tree = ast.parse(path.read_text(), filename=str(path))
    definitions = [
        node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name in names
    ]
    require({node.name for node in definitions} == set(names), "snapshot:function inventory")
    namespace = {"re":re}
    exec(compile(ast.Module(body=definitions,type_ignores=[]),str(path),"exec"),namespace)
    return namespace


def zero_position(n):
    return n*(n+3)//2 - 1


def make_addressed(family, length, choose):
    """Map output intervals to base coordinates, orientation and a possible flip.

    C letters are never obtained by slicing/copying the built output.
    Base bits are decided from their explicit zero-position formula.
    """
    zeros = [zero_position(n) for n in range(1, 4*length+201)
             if zero_position(n) <= 4*length+200]
    segments = [dict(out=0,size=64,base=0,orientation=0,flip=None)]
    previous = segments[0]
    stages = []
    cursor, position, eligible = 64,64,0
    while position < length:
        P = position
        L = (P+6)//7 if family == "ap" else (P+1)//2+1
        size = P if family == "ap" else 2*P
        require(L <= previous["size"], "splice:tail in preceding W")
        c = dict(out=P,size=L,base=previous["base"]+previous["size"]-L,
                 orientation=1,flip=previous["flip"])
        segments.append(c)
        half_end = cursor + size//2
        middle = None
        for n in range(21,len(zeros)+1):
            start = zero_position(n-1)+1
            end = zero_position(n)
            if start >= cursor and end <= half_end:
                middle = (start+end-1)//2
                break
            if end > half_end:
                break
        flipped = middle is not None and bool(choose(eligible))
        if middle is not None:
            eligible += 1
        w = dict(out=P+L,size=size,base=cursor,orientation=0,
                 flip=middle if flipped else None)
        segments.append(w)
        stages.append(dict(P=P,L=L,C=c,W=w,eligible=middle))
        previous = w
        cursor += size
        position = P+L+size
    result = []
    for segment in segments:
        for offset in range(min(segment["size"],length-segment["out"])):
            source_index = segment["base"]+offset
            at = bisect.bisect_left(zeros,source_index)
            bit = int(at == len(zeros) or zeros[at] != source_index)
            result.append(bit ^ segment["orientation"] ^ int(source_index == segment["flip"]))
    require(len(result) == length, "splice:address coverage")
    return result,stages


def validate_splice(bits, stage):
    P,L = stage["P"],stage["L"]
    require(P+L <= len(bits), "splice:complete C")
    require(all(bits[P+j] == 1-bits[P-L+j] for j in range(L)),
            "splice:actual anti-agreement")


def validate_no_copied_flip(stage):
    c = stage["C"]
    require(c["flip"] is None
            or not c["base"] <= c["flip"] < c["base"]+c["size"],
            "coverage:specified AC choice copies no flip")


def splice_leg():
    cfg = INPUTS["splice"]
    ap = frozen_functions("ap/main.py",{"xi_star","ap_word"})
    ac = frozen_functions("ac/main.py",{"base_word","eligible_middle","ac_word"})
    comparisons = anti_checks = finite_extensions = truncated = copied_flips = 0
    choice_copied_flips = 0
    ac_copy_geometry = []
    stage_rows = {}
    cases = [("none",lambda _:0),("all",lambda _:1),("alternating",lambda i:i%2)]
    for family in ("ap","ac"):
        for label,choice in cases:
            bits, stages = make_addressed(family,cfg["length"],choice)
            if family == "ac" or label != "alternating":
                author = ac["ac_word"](cfg["length"],choice)[0] if family == "ac" else (
                    ap["ap_word"](cfg["length"],label == "all")[0])
                require(bits == author,"splice:independent constructor equality")
                comparisons += 1
            rows = []
            for stage in stages:
                P,L = stage["P"],stage["L"]
                copied = stage["C"]["flip"]
                copied_flips += int(copied is not None
                                    and stage["C"]["base"] <= copied < stage["C"]["base"]+L)
                if P+L > len(bits):
                    continue
                validate_splice(bits,stage)
                anti_checks += 1
                # Strict log_2(243/128)<1 yields these exact lower bounds.
                require(7*L >= P if family == "ap" else 14*L >= 7*P,
                        "splice:score coefficient")
                R = next((r for r in range(L,len(bits)-P)
                          if bits[P-L+r] == bits[P+r]),None)
                if R is None:
                    truncated += 1
                else:
                    finite_extensions += 1
                    validate_run(tuple(1-2*b for b in bits),-1,L,P-L,R)
                rows.append([P,L,R])
            stage_rows[family+"_"+label] = rows
    for directives in itertools.product((0,1),repeat=3):
        choose = lambda index,d=directives: d[index] if index < len(d) else 0
        for family in ("ap","ac"):
            bits,stages = make_addressed(family,cfg["choice_length"],choose)
            if family == "ac":
                require(bits == ac["ac_word"](cfg["choice_length"],choose)[0],
                        "splice:all eight AC choices")
                comparisons += 1
                for stage in stages:
                    c = stage["C"]
                    copied = c["flip"]
                    included = copied is not None and c["base"] <= copied < c["base"]+c["size"]
                    validate_no_copied_flip(stage)
                    choice_copied_flips += int(included)
                    if directives == (1,1,1):
                        ac_copy_geometry.append(
                            [stage["P"],c["base"],c["base"]+c["size"],copied,bool(included)]
                        )
            for stage in stages:
                if stage["P"]+stage["L"] <= len(bits):
                    validate_splice(bits,stage)
                    anti_checks += 1
    return dict(constructor_comparisons=comparisons, anti_checks=anti_checks,
                finite_extensions=finite_extensions,truncated_extensions=truncated,
                copied_flips_in_three_streams=copied_flips,
                copied_flips_in_eight_AC_choices=choice_copied_flips,
                ac_all_flip_copy_geometry=ac_copy_geometry,stages=stage_rows)


def coverage_leg():
    l797 = frozen_functions("l797/main.py",{"runs"})
    ap = frozen_functions("ap/main.py",{"runs_by_shift"})
    signs = tuple(INPUTS["coverage"]["signs"])
    all_runs = set(all_right_runs(signs,1))
    author_runs = set(l797["runs"](signs,len(signs),1))
    ap_runs = set(ap["runs_by_shift"]([int(a == -1) for a in signs],1))
    witness = tuple(INPUTS["coverage"]["omitted_suffix"])
    require(witness in all_runs and witness not in author_runs and witness not in ap_runs,
            "coverage:literal exhaustive-enumeration defect")
    validate_run(signs,1,*witness)
    # Also identify an omission on the first actual seeded L797 input.
    rng = random.Random(0x797)
    head = tuple(rng.choice((-1,1)) for _ in range(rng.randrange(0,30)))
    period = tuple(rng.choice((-1,1)) for _ in range(rng.randrange(2,9)))
    actual = tuple(sign_at(head,period,j) for j in range(110))
    direct = set(all_right_runs(actual,1))
    emitted = set(l797["runs"](actual,110,1))
    positive_omitted = sorted(run for run in direct-emitted if run[2] > 0)
    require(bool(positive_omitted),"coverage:omission on declared seeded domain")
    # The same suffix omission occurs in the actual AP base prefix.
    bits,_ = make_addressed("ap",64,lambda _:0)
    ap_actual = set(ap["runs_by_shift"](bits,1))
    ap_witness = (1,6,1)
    validate_run(tuple(1-2*b for b in bits),1,*ap_witness)
    require(ap_witness not in ap_actual,"coverage:omission on AP domain")
    return dict(small_all=sorted(all_runs),small_author=sorted(author_runs),
                omitted_suffix=witness,seeded_head=head,seeded_period=period,
                seeded_positive_omission=positive_omitted[0],ap_omission=ap_witness)


def sample_slack_leg():
    """Audit the author's finite tightness assertion in exact ratio units."""
    rng = random.Random(0x797)
    best = None
    witness = None
    proxy = None
    tested = 0
    for case in range(24):
        head = tuple(rng.choice((-1,1)) for _ in range(rng.randrange(0,30)))
        period = tuple(rng.choice((-1,1)) for _ in range(rng.randrange(2,9)))
        value = tails(head,period,1)[0]
        u,v = value.numerator,value.denominator
        signs = tuple(sign_at(head,period,j) for j in range(110))
        numerators = [243**j*(115*abs(u)+243*abs(v)) for j in range(110)]
        denominators = [115*128**j for j in range(110)]
        for sigma in (-1,1):
            for k,i,R in all_right_runs(signs,sigma):
                if R == 0:
                    continue
                num,den = numerators[i+k],denominators[i+k] << (7*R)
                tested += 1
                delta = num.bit_length()-den.bit_length()
                proxy = delta if proxy is None else min(proxy,delta)
                if best is None or num*best[1] < best[0]*den:
                    best = (num,den)
                    witness = dict(case=case,head=head,period=period,
                                   sigma=sigma,k=k,i=i,R=R)
        # Preserve the declared RNG stream, including unused relation draws.
        for _ in range(40):
            size = rng.randrange(3,6)
            rng.sample(range(55),size)
            for _ in range(size):
                rng.choice((-3,-2,-1,1,2,3))
    require(best is not None,"slack:nonempty finite sample")
    ratio = Fraction(*best)
    require(1 < ratio < 2**16,"slack:exact near-tightness assertion")
    lower_power = ratio.numerator.bit_length()-ratio.denominator.bit_length()
    while Fraction(2)**lower_power > ratio:
        lower_power -= 1
    while Fraction(2)**(lower_power+1) <= ratio:
        lower_power += 1
    require(Fraction(2)**lower_power < ratio < Fraction(2)**(lower_power+1),
            "slack:strict exact logarithm bracket")
    return dict(ratio_numerator=ratio.numerator,ratio_denominator=ratio.denominator,
                strict_log2_bracket=[lower_power,lower_power+1],
                bit_length_proxy=proxy,witness=witness,positive_runs=tested)


def control(name):
    source = tuple(j%2 for j in range(100))
    word = parity_word(paired_depths(source))
    actual = inverse_seed_mod(word,96)
    if name == "value":
        t = cyclic_tails((1,))[0]
        u,v = t.numerator,t.denominator
        require(128*u == 243*((u+1)-v),"control:corrupted value breaks peel")
    elif name == "valuation":
        t = tails((1,),(-1,),2)
        combo = 243*t[0]-13*t[1]
        require(valuation(combo.numerator) == 8,"control:omitted valuation hypothesis")
    elif name == "seed_constant":
        require(actual == closed_mod(source,96,constant=Fraction(-154,115)),
                "control:z substituted for nu")
    elif name == "alpha":
        require(actual == closed_mod(source,96,numerator=64),"control:wrong alpha")
    elif name == "pairs":
        bad = inverse_seed_mod(parity_word(paired_depths(source,doubled=True)),96)
        require(bad == closed_mod(source,96),"control:broken pair balance")
    elif name == "splice":
        bits,stages = make_addressed("ac",225,lambda _:0)
        bits[stages[0]["P"]] ^= 1
        validate_splice(bits,stages[0])
    elif name == "endpoint":
        validate_run((1,1,1,1,1),1,1,0,3)
    elif name == "coverage":
        author = frozen_functions("l797/main.py",{"runs"})
        require((1,0,2) not in author["runs"]((1,1,1,-1),4,1),
                "control:false omission allegation")
    elif name == "copied_flip":
        validate_no_copied_flip({"C": INPUTS["coverage"]["copied_flip_control"]})
    elif name == "slack":
        result = sample_slack_leg()
        require(result["ratio_numerator"] < result["ratio_denominator"],
                "control:false ratio bound")
    else:
        raise Failure("unknown control")


def controls_leg():
    caught = []
    for name in INPUTS["controls"]:
        try:
            control(name)
        except Failure:
            caught.append(name)
        else:
            raise Failure("negative control did not fail: "+name)
    return caught


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--leg",choices=("all","rational","seed","splice","coverage","slack","controls"),
                        default="all")
    parser.add_argument("--control",choices=INPUTS["controls"])
    args = parser.parse_args()
    if args.control:
        control(args.control)
        print("CONTROL ACCEPTED unexpectedly:", args.control, file=sys.stderr)
        return
    result = {}
    for name,run in [
        ("rational",rational_leg),("seed",seed_leg),("splice",splice_leg),
        ("coverage",coverage_leg),("slack",sample_slack_leg),("controls",controls_leg)
    ]:
        if args.leg in ("all",name):
            result[name] = run()
    result["checks_by_family"] = COUNTS
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (Failure,ValueError,ZeroDivisionError) as error:
        print("FAILED:",error,file=sys.stderr)
        sys.exit(1)

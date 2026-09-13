"""Clipped binary refinement with an exact reserve for every unresolved support.

Each pending node is already budgeted as an empty-word residual. Replacing it
by a certificate, clipped piece plus remainder, or nonempty children is allowed
only if the resulting COMPLETE/PARTIAL manifest still fits both retained caps.
"""

from dataclasses import dataclass
import json

from .arithmetic import (
    CAP, CLASS_LIMIT, budget_passes, depth_violations, first_member, last_member,
    occupancy, orbit_object, require, sort_objects, update_totals,
)
from .h55_input import HEIGHT, MANIFEST_BYTE_LIMIT, OBJECT_LIMIT, geometry


def compact(value):
    return json.dumps(value, ensure_ascii=True, separators=(',', ':')).encode('utf-8')


@dataclass(frozen=True, slots=True)
class Node:
    a: int
    m: int
    lower: int
    upper: int

    def count(self):
        return occupancy(self.a, self.m, self.lower, self.upper)

    def residual(self):
        return orbit_object(self.a, self.m, (), self.lower, self.upper, 'residual')


class Capacity:
    """Exact encoded length, object count and occupancy of a valid completion.

    Empty D/B/R arrays and zero D/B/R totals form the fixed skeleton. For an
    array with k objects, add the sum of compact object lengths and k-1 commas.
    Decimal-total lengths and the true/false length difference are the only
    other changing bytes. All pending supports are represented as residuals.
    """

    def __init__(self, skeleton, roots, object_limit, byte_limit):
        self.base_bytes = len(compact(skeleton)) + 1  # final newline
        self.object_limit = object_limit
        self.byte_limit = byte_limit
        self.counts = dict.fromkeys(('dip', 'budget', 'residual'), 0)
        self.lengths = self.counts.copy()
        self.occupancies = self.counts.copy()
        for node in roots:
            obj = node.residual()
            self.counts['residual'] += 1
            self.lengths['residual'] += len(compact(obj))
            self.occupancies['residual'] += int(obj['occupancy'])
        require(not self.violations(self.counts, self.lengths, self.occupancies),
                'requested limits cannot hold the initial complete residual partition')

    def byte_count(self, counts=None, lengths=None, occupancies=None):
        if counts is None:
            counts, lengths, occupancies = self.counts, self.lengths, self.occupancies
        arrays = sum(lengths[kind] + max(0, counts[kind] - 1) for kind in counts)
        totals = sum(len(str(value)) - 1 for value in occupancies.values())
        residual = occupancies['residual']
        conclusion = len(str(residual)) - 1 + int(residual > 0)
        return self.base_bytes + arrays + totals + conclusion

    def violations(self, counts, lengths, occupancies):
        reasons = []
        if sum(counts.values()) > self.object_limit:
            reasons.append('objects')
        if self.byte_count(counts, lengths, occupancies) > self.byte_limit:
            reasons.append('bytes')
        return reasons

    def replace(self, node, objects):
        """Attempt one partition-preserving transaction; refusal changes nothing."""
        counts, lengths, occupancies = self.counts.copy(), self.lengths.copy(), self.occupancies.copy()
        old = node.residual()
        counts['residual'] -= 1
        lengths['residual'] -= len(compact(old))
        occupancies['residual'] -= int(old['occupancy'])
        for kind, obj in objects:
            counts[kind] += 1
            lengths[kind] += len(compact(obj))
            occupancies[kind] += int(obj['occupancy'])
        require(sum(occupancies.values()) == sum(self.occupancies.values()),
                'capacity transaction changed candidate occupancy')
        reasons = self.violations(counts, lengths, occupancies)
        if not reasons:
            self.counts, self.lengths, self.occupancies = counts, lengths, occupancies
        return reasons


def budget_cutoff(data, T220):
    """Largest integer x satisfying the original strict BUDGET inequality."""
    depth = len(data.word)
    Q = (data.W * (1 << 100)
         + ((1 << (data.c - depth)) - 1) * ((1 << 100) - 1) * (1 << (depth + 1)))
    D = 3 * data.power3 * (1 << 100)
    return -(-((Q + D) * T220) // (D << 220)) - 1


def construct_h55(context, binding, *, class_limit=CLASS_LIMIT, depth_cap=CAP,
                  object_limit=OBJECT_LIMIT, byte_limit=MANIFEST_BYTE_LIMIT, clip=True):
    """Construct a bounded partition; full input acceptance is a separate step."""
    from produce import forced_certificate, singleton_certificate

    for value, minimum, maximum, label in (
        (class_limit, 0, CLASS_LIMIT, 'class limit'), (depth_cap, 1, CAP, 'depth cap'),
        (object_limit, 1, OBJECT_LIMIT, 'orbit object limit'),
        (byte_limit, 1, MANIFEST_BYTE_LIMIT, 'manifest byte limit'),
    ):
        require(type(value) is int and minimum <= value <= maximum,
                f'{label} must be an integer from {minimum} through {maximum}')
    require(type(clip) is bool, 'clipping mode must be boolean')
    domain = geometry(context)
    upper = domain.upper
    manifest = {
        'format': 'symbolic_prefix_certificates/2',
        'slice': {'h': HEIGHT, 'lower_exclusive': str(context.F),
                  'upper_inclusive': str(upper), 'odd_integers': str(domain.odd)},
        'constants': context.wire(), 'dip': [], 'budget': [], 'pinch': [],
        'residual': [], 'totals': {}, 'conclusion': {}, 'input_binding': binding,
    }
    roots = []
    for z in range(1, (upper + 1).bit_length()):
        a, m, cutoff = (1 << z) - 1, z + 1, context.cutoff(z)
        manifest['pinch'].append({'z': z, 'cutoff': str(cutoff),
                                  'occupancy': str(occupancy(a, m, context.F,
                                                             min(upper, cutoff - 1)))})
        lower = max(context.F, cutoff - 1)
        if occupancy(a, m, lower, upper):
            roots.append(Node(a, m, lower, upper))
    # The skeleton has the fixed PINCH total and zero D/B/R totals.
    update_totals(manifest)
    capacity = Capacity(manifest, roots, object_limit, byte_limit)
    require(capacity.occupancies['residual'] == domain.candidates,
            'root forest differs from the exact h55 candidate count')
    stack = list(reversed(roots))
    stats = {
        'class_limit': class_limit, 'depth_cap': depth_cap, 'object_limit': object_limit,
        'manifest_byte_limit': byte_limit, 'budget_clipping': clip,
        'examined_nonempty_classes': 0, 'binary_splits': 0, 'discarded_empty_children': 0,
        'singleton_searches': 0, 'singleton_modulus_floors': 0, 'singleton_jump_bits': 0,
        'budget_clips': 0, 'initial_kept_classes': len(roots),
        'limit_hits': {'classes': 0, 'depth': 0, 'objects': 0, 'bytes': 0},
    }

    def keep_residual(node, reasons=()):
        for reason in reasons:
            stats['limit_hits'][reason] += 1
        manifest['residual'].append(node.residual())

    while stack:
        node = stack.pop()
        a, m, lower, right = node.a, node.m, node.lower, node.upper
        size = node.count()
        require(size > 0, 'only occupied supports may enter the refinement stack')
        if stats['examined_nonempty_classes'] == class_limit:
            keep_residual(node, ('classes',))
            for pending in stack:
                keep_residual(pending)
            stack.clear()
            break
        stats['examined_nonempty_classes'] += 1

        if size == 1:
            x = first_member(a, m, lower)
            stats['singleton_searches'] += 1
            kind, word, needed_m = singleton_certificate(x, context, depth_cap)
            if kind is None:
                keep_residual(node, ('depth',))
                continue
            stats['singleton_modulus_floors'] += int(needed_m < m)
            needed_m = max(m, needed_m)
            stats['singleton_jump_bits'] += needed_m - m
            residue = x % (1 << needed_m)
            # A finer class containing x is a subset of the old singleton.
            require(residue % (1 << m) == a
                    and occupancy(residue, needed_m, lower, right) == 1,
                    'singleton modulus jump did not preserve its one member')
            obj = orbit_object(residue, needed_m, word, lower, right, kind)
            reasons = capacity.replace(node, [(kind, obj)])
            if reasons:
                keep_residual(node, reasons)
            else:
                manifest[kind].append(obj)
            continue

        kind, word, data = forced_certificate(a, m, lower, right, context, depth_cap)
        if kind is not None:
            obj = orbit_object(a, m, word, lower, right, kind)
            reasons = capacity.replace(node, [(kind, obj)])
            if reasons:
                keep_residual(node, reasons)
            else:
                manifest[kind].append(obj)
            continue

        depth = len(data.word)
        if clip and not depth_violations('budget', depth, context.K):
            cutoff = budget_cutoff(data, context.T220)
            if first_member(a, m, lower) <= cutoff:
                piece_top = last_member(a, m, cutoff)
                require(piece_top < last_member(a, m, right), 'a whole BUDGET support was missed')
                require(budget_passes(piece_top, depth, data.c, data.W, data.power3, context.T220)
                        and not budget_passes(piece_top + (1 << m), depth, data.c, data.W,
                                              data.power3, context.T220),
                        'strict BUDGET clipping boundary disagrees with the original inequality')
                piece = orbit_object(a, m, data.word, lower, piece_top, 'budget')
                remainder = Node(a, m, piece_top, right)
                reasons = capacity.replace(node, [('budget', piece), ('residual', remainder.residual())])
                if reasons:
                    keep_residual(node, reasons)
                else:
                    manifest['budget'].append(piece)
                    stats['budget_clips'] += 1
                    stack.append(remainder)
                continue

        if depth == depth_cap:
            keep_residual(node, ('depth',))
            continue
        children = [Node(a, m + 1, lower, right), Node(a + (1 << m), m + 1, lower, right)]
        counts = [child.count() for child in children]
        require(sum(counts) == size, 'binary children do not partition their parent occupancy')
        nonempty = [child for child, count in zip(children, counts) if count]
        reasons = capacity.replace(node, [('residual', child.residual()) for child in nonempty])
        if reasons:
            keep_residual(node, reasons)
        else:
            stats['binary_splits'] += 1
            stats['discarded_empty_children'] += counts.count(0)
            stack.extend(reversed(nonempty))

    sort_objects(manifest)
    update_totals(manifest)
    for kind in capacity.counts:
        require(len(manifest[kind]) == capacity.counts[kind]
                and int(manifest['totals'][kind]) == capacity.occupancies[kind],
                'final object/occupancy accounting differs from the reserved partition')
    final_bytes = len(compact(manifest)) + 1
    require(final_bytes == capacity.byte_count() <= byte_limit,
            'final manifest size differs from the exact byte reserve')
    stats['manifest_bytes'] = final_bytes
    stats['cap_reached'] = any(stats['limit_hits'].values())
    stats['exact_candidates'] = domain.candidates
    return manifest, stats

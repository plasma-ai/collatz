"""Exact extraction of homogeneous integer linear edge costs."""
import z3

def coefficients(expr, parameters):
    lookup = {p.get_id(): i for i, p in enumerate(parameters)}
    result = {}

    def visit(term, scale=1):
        if term.get_id() in lookup:
            i = lookup[term.get_id()]
            result[i] = result.get(i, 0) + scale
        elif z3.is_int_value(term) or z3.is_rational_value(term):
            if not term.as_long() == 0:
                raise ValueError(('nonhomogeneous cost', term))
        elif z3.is_add(term):
            for child in term.children():
                visit(child, scale)
        elif z3.is_sub(term):
            visit(term.arg(0), scale)
            for child in term.children()[1:]:
                visit(child, -scale)
        elif z3.is_mul(term):
            factors = term.children()
            constants = [x for x in factors if z3.is_int_value(x)]
            other = [x for x in factors if not z3.is_int_value(x)]
            if not len(other) == 1:
                raise ValueError('Exact certificate obligation failed')
            for x in constants:
                scale *= x.as_long()
            visit(other[0], scale)
        elif z3.is_app_of(term, z3.Z3_OP_UMINUS):
            visit(term.arg(0), -scale)
        else:
            raise ValueError(('nonlinear cost', term))
    visit(z3.simplify(expr))
    return {i: c for i, c in result.items() if c}

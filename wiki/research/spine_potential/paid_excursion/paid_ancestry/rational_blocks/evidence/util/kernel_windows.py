"""All finite kernel constructions and controls. Every obligation is replayed, never loaded from a success log."""
from kernel_common import require
import kernel_dual
import kernel_admission
import kernel_codes
import kernel_paley
import kernel_product
import kernel_payment
import kernel_profile

def run():
    dual = kernel_dual.run()
    require(dual['KR_exact_cases'] == 1840, 'complete normal native kernel census')
    native = [r for r in dual['dual'] if r['q'] == 8]
    require(len(native) == 6 and all((r['remaining_dimension'] == 1 and r['dual_is_projected_Z'] for r in native)), 'full-alphabet projected-source controls')
    control = [r['remaining_dimension'] for r in dual['dual'] if r['q'] == 2]
    require(control == [7, 10, 12], 'three-halves remaining dimensions')
    paid = kernel_admission.run()
    require(len(paid['paid_antiperiodic_controls']) == 9 and len(paid['finite_scalar_transfer_control']) == 6, 'antiperiodic source payment and scalar-transfer witnesses')
    codes = kernel_codes.run()
    require([(r['M'], r['J'], r['kernel_basis_height']) for r in codes] == [(56, 112, 7), (116, 232, 20)], 'complete trace-code spanning constructions')
    paley = kernel_paley.run()
    require(len(paley) == 10, 'all character-matrix controls')
    product = kernel_product.run()
    require([r['D'] for r in product] == [39, 1479, 7475, 3723, 356235], 'all exact periodic-product windows')
    payment = kernel_payment.run()
    require([r['q'] for r in payment['parameters']] == [8, 128, 2048] and len(payment['admitted_controls']) == 6, 'large-cutoff parameters and all finite source controls')
    profile = kernel_profile.run()
    require(profile['sparse_checks'] == 4040 and len(profile['full_alphabet_controls']) == 3, 'complete sparse isolation and positive full-alphabet controls')
    return True

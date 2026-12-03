// Exact fixed-point enclosure of the first ternary information values.
// All probability truncations and rounding errors are bounded explicitly.
// No floating-point value is used in an acceptance test.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

#ifdef NDEBUG
#error "This certificate must be compiled with assertions enabled."
#endif

using u64 = std::uint64_t;
using u128 = unsigned __int128;
constexpr int SCALE_BITS = 48;
constexpr int GAP_CUTOFF = 64;
constexpr u64 SCALE = u64(1) << SCALE_BITS;

std::string decimal(u128 n) {
    if (!n) return "0";
    std::string out;
    while (n) { out.push_back(char('0' + n % 10)); n /= 10; }
    std::reverse(out.begin(), out.end());
    return out;
}

int main(int argc, char** argv) {
    const int final_level = argc > 1 ? std::atoi(argv[1]) : 14;
    assert(final_level >= 1 && final_level <= 17);
    const u64 reciprocal_coefficients[18] = {
        0, 3, 7, 9, 12, 16, 20, 24, 29, 34, 40, 46, 53, 61, 69, 79, 89, 100
    };
    std::vector<u64> lower(1, SCALE);
    u64 uniform_error = 0;
    u64 modulus = 1;
    for (int n = 1; n <= final_level; ++n) {
        const u64 coarse_modulus = modulus;
        modulus *= 3;
        std::vector<u64> next(modulus, 0);
        u64 inverse_two_power = 1;
        const u64 inverse_two = (modulus + 1) / 2;
        assert(*std::max_element(lower.begin(), lower.end()) <= UINT64_MAX / 3);
        for (int g = 1; g <= GAP_CUTOFF; ++g) {
            inverse_two_power = inverse_two_power * inverse_two % modulus;
            for (u64 x = 0; x < coarse_modulus; ++x) {
                if (!lower[x]) continue;
                const u64 y = (3 * x + 1) * inverse_two_power % modulus;
                const u64 numerator = 3 * lower[x];
                const u64 add = g < 64 ? numerator >> g : 0;
                assert(next[y] <= UINT64_MAX - add);
                next[y] += add;
            }
        }
        // The exact operator has sup norm at most two. Its omitted tail
        // is <=3*2^(n-1-GAP_CUTOFF), since ||rho_(n-1)||inf<=2^(n-1).
        // Each retained branch contributes less than one rounding unit.
        const int tail_exponent = SCALE_BITS + n - 1 - GAP_CUTOFF;
        const u64 tail_units = tail_exponent >= 0
            ? u64(3) << tail_exponent
            : (u64(3) + (u64(1) << (-tail_exponent)) - 1) >> (-tail_exponent);
        uniform_error = 2 * uniform_error + GAP_CUTOFF + tail_units;
        u128 information_sum = 0;
        for (u64 y = 0; y < modulus; ++y) {
            const u64 parent = y % coarse_modulus;
            // At levels >=2, a nonunit parent has exactly zero mass.
            if (n >= 2 && parent % 3 == 0) {
                assert(next[y] == 0);
                continue;
            }
            assert(lower[parent] > 0);
            const u128 upper = u128(next[y]) + uniform_error;
            assert(upper <= (u128(1) << 63));
            // ceil( SCALE * (rho_n upper)^2 / (rho_(n-1) lower) ).
            const u128 square = upper * upper;
            const u128 maximum = ~u128(0);
            assert(square <= maximum - (lower[parent] - 1));
            const u128 term = (square + lower[parent] - 1) / lower[parent];
            assert(information_sum <= maximum - term);
            information_sum += term;
        }
        const u128 denominator = u128(SCALE) * modulus;
        assert(information_sum >= denominator);
        const u128 numerator = information_sum - denominator;
        assert(numerator <= (u128(1) << 100));
        assert(denominator <= (u128(1) << 100));
        // J_1=2/3 and J_2=2/7 are proved analytically. For every
        // later seed value this exact enclosure proves J_n<2/p_n.
        if (n >= 3) assert(reciprocal_coefficients[n] * numerator < 2 * denominator);
        std::cout << "level=" << n
                  << " J_upper=" << decimal(numerator) << "/" << decimal(denominator)
                  << " density_error_units=" << uniform_error << "\n";
        if (n == 10) assert(20 * numerator < denominator);
        if (n == 12) assert(80 * numerator < 3 * denominator);
        if (n == 14) assert(1000 * numerator < 29 * denominator);
        if (n == 16) assert(40 * numerator < denominator);
        lower.swap(next);
    }
    std::cout << "PASS: exact interval kernel and information bounds.\n";
}

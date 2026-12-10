// Exhaustive halving-time sieve certifying that every integer in [2^25, 2^32)
// reaches <= x/2 in at most 471 shortcut steps.
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>

using U64 = std::uint64_t;
constexpr U64 low = U64{1} << 25;
constexpr U64 high = U64{1} << 32;  // exclusive
constexpr unsigned split_depth = 23;
constexpr unsigned jump_bits = 8;
constexpr unsigned jump_size = 1U << jump_bits;
std::array<U64, jump_size> multiplier, offset;
std::map<unsigned, U64> histogram;

U64 step(U64 x) {
    return (x & 1U) ? (3 * x + 1) / 2 : x / 2;
}

void check_class(U64 residue, U64 image, U64 slope, unsigned j) {
    // T^j(residue + q * 2^j) = image + q * slope across the full residue class.
    const U64 stride = U64{1} << j;
    const U64 first = low + residue;
    const U64 last = high - stride + residue;
    const U64 first_image = image + (low >> j) * slope;
    const U64 last_image = image + ((high >> j) - 1) * slope;
    if (first_image <= first / 2 && last_image <= last / 2) {
        histogram[j] += (high - low) >> j;
        return;
    }
    if (j < split_depth) {
        check_class(residue, step(image), slope * ((image & 1U) ? 3 : 1), j + 1);
        const U64 other = image + slope;
        check_class(residue + stride, step(other), slope * ((other & 1U) ? 3 : 1), j + 1);
        return;
    }
    for (U64 x = first, start = first_image; x <= last; x += stride, start += slope) {
        U64 z = start;
        unsigned t = j;
        while (z > x / 2) {
            const U64 r = z % jump_size;
            const U64 q = z >> jump_bits;
            if (q > (U64{1} << 50) &&
                q > (std::numeric_limits<U64>::max() - offset[r]) / multiplier[r])
                throw std::overflow_error("jump overflow");
            z = q * multiplier[r] + offset[r];
            t += jump_bits;
            if (t > 8192) throw std::runtime_error("unresolved halving");
        }
        ++histogram[t];
    }
}

int main() {
    for (U64 r = 0; r < jump_size; ++r) {
        U64 x = r;
        U64 p = 1;
        for (unsigned i = 0; i < jump_bits; ++i) {
            if (x & 1U) p *= 3;
            x = step(x);
        }
        multiplier[r] = p;
        offset[r] = x;
    }
    check_class(0, 0, 1, 0);
    U64 covered = 0;
    std::cout << "shortcut_steps\tintegers\n";
    for (const auto &entry : histogram) {
        std::cout << entry.first << '\t' << entry.second << '\n';
        covered += entry.second;
    }
    if (covered != high - low) throw std::runtime_error("incomplete sieve coverage");
    return 0;
}

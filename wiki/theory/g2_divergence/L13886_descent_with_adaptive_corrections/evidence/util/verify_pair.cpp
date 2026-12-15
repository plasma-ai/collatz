// Verify the eleventh moment transfer for pairs with tilt 839/500.
// Floating point iteration proposes a vector. GMP checks every strict inequality.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <exception>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

#include <gmpxx.h>

namespace {

constexpr int offsets = 4096;
constexpr int exponents = 2048;
constexpr int lift_bit = offsets / 2;
constexpr std::size_t row_count = 8388608;
constexpr int order = 11;
constexpr long tilt_num = 839;
constexpr long tilt_den = 500;
constexpr long bound_num = 381953330;
constexpr long bound_den = 100000000;

static_assert(std::numeric_limits<long>::digits >= 63);
static_assert(std::numeric_limits<std::size_t>::digits >= 64);
static_assert(std::numeric_limits<int>::digits >= 31);
static_assert(exponents * offsets == row_count);

struct Row {
    int even_child;
    int odd_child;
    bool same_parity;
};

std::vector<Row> make_rows() {
    // Three has order 2048 modulo 8192. Reduce exponents before halving.
    std::array<int, exponents> powers{};
    powers[0] = 1;
    for (int a = 1; a < exponents; ++a) {
        powers[a] = 3 * powers[a - 1] % (2 * offsets);
    }

    std::vector<Row> rows;
    rows.reserve(row_count);
    for (int a = 0; a < exponents; ++a) {
        for (int w = 0; w < offsets; ++w) {
            auto child = [&](int parity) {
                const int other = (parity + w) % 2;
                const int next = (a + other - parity + exponents) % exponents;
                const int numerator = (other ? 3 : 1) * w + other - powers[next] * parity;
                const int shift = ((numerator + 2 * offsets) / 2) % offsets;
                const int index = next * offsets + shift;
                // The second lift adds 2048 modulo 4096 for either parity.
                if (index < 0 || static_cast<std::size_t>(index) >= row_count ||
                    static_cast<std::size_t>(index ^ lift_bit) >= row_count) {
                    throw std::runtime_error("Child index out of range");
                }
                return index;
            };
            rows.push_back({child(0), child(1), w % 2 == 0});
        }
    }
    if (rows.size() != row_count) {
        throw std::runtime_error("Incomplete row table");
    }
    return rows;
}

std::vector<long> propose(const std::vector<Row>& rows) {
    constexpr double z = static_cast<double>(tilt_num) / tilt_den;
    std::vector<double> current(row_count, 1.0);
    std::vector<double> next(row_count);
    for (int step = 0; step < 300; ++step) {
        double scale = 0;
        for (std::size_t i = 0; i < row_count; ++i) {
            const Row& row = rows[i];
            const double s = row.same_parity ? 1.0 : z;
            const double t = row.same_parity ? z * z : z;
            const double x = s * current[row.even_child] + t * current[row.odd_child];
            const double y = s * current[row.even_child ^ lift_bit] +
                             t * current[row.odd_child ^ lift_bit];
            next[i] = std::pow(std::pow(x, order) + std::pow(y, order), 1.0 / order);
            scale = std::max(scale, next[i] / current[i]);
        }
        if (!std::isfinite(scale) || scale <= 0) {
            throw std::runtime_error("Invalid normalization factor");
        }
        for (double& value : next) {
            value /= scale;
            if (!std::isfinite(value) || value <= 0) {
                throw std::runtime_error("Invalid iterate");
            }
        }
        current.swap(next);
    }

    std::vector<long> candidate;
    candidate.reserve(row_count);
    for (double value : current) {
        const double scaled = value * 1e12;
        if (!std::isfinite(scaled) || scaled >= 0x1p63) {
            throw std::runtime_error("Candidate outside rounding range");
        }
        candidate.push_back(std::max(1L, std::lround(scaled)));
    }
    return candidate;
}

bool verify(const std::vector<Row>& rows, const std::vector<long>& candidate) {
    if (candidate.size() != row_count ||
        *std::min_element(candidate.begin(), candidate.end()) <= 0) {
        throw std::runtime_error("Expected a complete positive vector");
    }

    // Clear the common denominator 500^2 * 10^8 inside each eleventh power.
    const mpz_class right_scale = mpz_class(bound_num) * tilt_den * tilt_den;
    mpz_class left, right, term;
    for (std::size_t i = 0; i < row_count; ++i) {
        const Row& row = rows[i];
        const long s = row.same_parity ? tilt_den * tilt_den : tilt_num * tilt_den;
        const long t = row.same_parity ? tilt_num * tilt_num : tilt_num * tilt_den;
        left = 0;
        for (int bit : {0, lift_bit}) {
            term = (mpz_class(s) * candidate[row.even_child ^ bit] +
                    mpz_class(t) * candidate[row.odd_child ^ bit]) * bound_den;
            mpz_pow_ui(term.get_mpz_t(), term.get_mpz_t(), order);
            left += term;
        }
        right = right_scale * candidate[i];
        mpz_pow_ui(right.get_mpz_t(), right.get_mpz_t(), order);
        if (left >= right) {
            std::cerr << "Strict inequality failed at row " << i << '\n';
            return false;
        }
    }
    return true;
}

}  // namespace

int main(int argc, char**) {
    if (argc != 1) {
        std::cerr << "Expected no arguments\n";
        return 1;
    }
    try {
        const auto rows = make_rows();
        const auto candidate = propose(rows);
        if (!verify(rows, candidate)) {
            return 1;
        }
        std::cout << row_count << " rows at " << bound_num << '/' << bound_den << '\n';
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

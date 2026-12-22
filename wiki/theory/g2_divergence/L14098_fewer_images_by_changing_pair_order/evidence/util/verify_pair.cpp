// Certify two pair moments. Floating point only proposes the positive vectors.
#include <algorithm>
#include <cmath>
#include <cstddef>
#include <exception>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

#include <gmpxx.h>

namespace {

constexpr long tilt_den = 500;
constexpr long bound_den = 100000000;

struct Parameters {
    int order;
    int offsets;
    long tilt_num;
    long bound_num;
};

static_assert(std::numeric_limits<long>::digits >= 63);
static_assert(std::numeric_limits<std::size_t>::digits >= 64);
static_assert(std::numeric_limits<int>::digits >= 31);

struct Row {
    int even_child;
    int odd_child;
    bool same_parity;
};

std::vector<Row> make_rows(int offsets) {
    const int exponents = offsets / 2;
    const std::size_t row_count = exponents * offsets;
    std::vector<int> powers(exponents);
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
                // The second lift toggles the high offset bit for either parity.
                if (index < 0 || static_cast<std::size_t>(index) >= row_count ||
                    static_cast<std::size_t>(index ^ (offsets / 2)) >= row_count) {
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

double moment(double value, int order) {
    const double square = value * value;
    const double fourth = square * square;
    const double tenth = fourth * fourth * square;
    return order == 10 ? tenth : tenth * value;
}

// For order eleven, start on the smaller grids and lift by reduction
// of each coordinate. For order ten, start on the full grid.
void iterate(const std::vector<Row>& rows, const Parameters& params, int offsets,
             std::vector<double>& current) {
    const double z = static_cast<double>(params.tilt_num) / tilt_den;
    const int lift_bit = offsets / 2;
    const int steps = params.order == 10 ? 300 : (offsets <= 64 ? 70 : 50);
    if (current.empty()) {
        current.assign(rows.size(), 1.0);
    } else {
        std::vector<double> lifted(rows.size());
        for (int r = 0; r < offsets / 2; ++r) {
            for (int w = 0; w < offsets; ++w) {
                lifted[r * offsets + w] =
                    current.at((r % (offsets / 4)) * (offsets / 2) + w % (offsets / 2));
            }
        }
        current.swap(lifted);
    }
    std::vector<double> next(rows.size());
    for (int step = 0; step < steps; ++step) {
        double scale = 0;
        for (std::size_t i = 0; i < rows.size(); ++i) {
            const Row& row = rows[i];
            const double s = row.same_parity ? 1.0 : z;
            const double t = row.same_parity ? z * z : z;
            const double x = s * current[row.even_child] + t * current[row.odd_child];
            const double y = s * current[row.even_child ^ lift_bit] +
                             t * current[row.odd_child ^ lift_bit];
            next[i] = std::pow(moment(x, params.order) + moment(y, params.order),
                               1.0 / params.order);
            scale = std::max(scale, params.order == 10 ? next[i] / current[i] : next[i]);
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
}

std::vector<long> round_vector(const std::vector<double>& current) {
    std::vector<long> candidate;
    candidate.reserve(current.size());
    for (double value : current) {
        const double scaled = value * 1e13;
        if (!std::isfinite(scaled) || scaled >= 0x1p63) {
            throw std::runtime_error("Candidate outside rounding range");
        }
        candidate.push_back(std::max(1L, std::lround(scaled)));
    }
    return candidate;
}

bool verify(const std::vector<Row>& rows, const std::vector<long>& candidate,
            const Parameters& params) {
    const auto [order, offsets, tilt_num, bound_num] = params;
    const int lift_bit = offsets / 2;
    if (candidate.size() != rows.size() ||
        *std::min_element(candidate.begin(), candidate.end()) <= 0) {
        throw std::runtime_error("Expected a complete positive vector");
    }

    // Clear the common denominator 500^2 * 10^8 inside each power.
    const mpz_class right_scale = mpz_class(bound_num) * tilt_den * tilt_den;
    mpz_class left, right, term;
    for (std::size_t i = 0; i < rows.size(); ++i) {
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

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    const std::string arg = argv[1];
    if (arg != "10" && arg != "11") return 1;
    const Parameters params = arg == "10" ? Parameters{10, 8192, 861, 397089988}
                                          : Parameters{11, 4096, 839, 381937414};
    try {
        std::vector<double> current;
        const int start = params.order == 10 ? params.offsets : 16;
        for (int offsets = start; offsets <= params.offsets; offsets *= 2) {
            const auto rows = make_rows(offsets);
            iterate(rows, params, offsets, current);
            if (offsets == params.offsets) {
                if (!verify(rows, round_vector(current), params)) return 1;
                std::cout << rows.size() << " rows at " << params.bound_num << '/'
                          << bound_den << '\n';
                return std::cout ? 0 : 1;
            }
        }
        return 1;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

// Certify the seventh norm for four points at tilt 147/100.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

#include <gmpxx.h>

namespace {

constexpr int labels = 16 * 32;
constexpr int row_count = 5658372;
constexpr long numerator = 568946523;
constexpr long denominator = 100000000;

struct Row {
    int weight;
    std::array<int, 16> child;
};

int index_for(int a, int b, int c) {
    if (a > b) std::swap(a, b);
    if (b > c) std::swap(b, c);
    if (a > b) std::swap(a, b);
    return a + b * (b + 1) / 2 + c * (c + 1) * (c + 2) / 6;
}

std::vector<Row> build() {
    // Retain one extra bit before halving the offset.
    std::array<int, 16> power{1};
    for (int i = 1; i < 16; ++i) power[i] = 3 * power[i - 1] % 64;
    std::array<std::array<int, 4>, labels> step;
    for (int a = 0; a < labels; ++a) {
        int r = a / 32, w = a % 32;
        for (int j = 0; j < 4; ++j) {
            int bit = j / 2, e = j % 2, f = (e + w) % 2;
            int s = (r + f - e + 16) % 16;
            int y = ((f ? 3 : 1) * (w + 32 * bit) + f - power[s] * e + 64) / 2;
            step[a][j] = 32 * s + y % 32;
        }
    }

    // Move the origin to a and sort the other three labels.
    auto relative = [&](int a, int b) {
        int r = (b / 32 - a / 32 + 16) % 16;
        unsigned w = static_cast<unsigned>(b % 32 - power[r] * (a % 32));
        return 32 * r + static_cast<int>(w % 32);
    };
    auto root = [&](int a, int b, int c) {
        return index_for(relative(a, 0), relative(a, b), relative(a, c));
    };
    std::vector<int> renumber(labels * (labels + 1) * (labels + 2) / 6, -1);
    std::vector<Row> rows;
    rows.reserve(row_count);
    for (int c = 0; c < labels; ++c) {
        for (int b = 0; b <= c; ++b) {
            for (int a = 0; a <= b; ++a) {
                int id = index_for(a, b, c);
                if (renumber.at(id) >= 0) continue;
                int number = static_cast<int>(rows.size());
                for (int rank : {id, root(a, b, c), root(b, a, c), root(c, a, b)}) {
                    int &entry = renumber.at(rank);
                    if (entry != -1 && entry != number)
                        throw std::runtime_error("Conflicting representatives");
                    entry = number;
                }
                Row row;
                row.weight = a % 2 + b % 2 + c % 2;
                // Each group of four lifts has a fixed sum of bits modulo two.
                for (int l = 0; l < 8; ++l) {
                    int i = l % 2, j = (l / 2) % 2, k = (l / 4) ^ i ^ j;
                    for (int e = 0; e < 2; ++e) {
                        row.child[2 * l + e] = index_for(
                            step[a][2 * i + e], step[b][2 * j + e], step[c][2 * k + e]);
                    }
                }
                rows.push_back(row);
            }
        }
    }
    if (rows.size() != row_count) throw std::runtime_error("Wrong row count");
    for (int entry : renumber) {
        if (entry < 0 || entry >= row_count) throw std::runtime_error("Invalid row index");
    }
    for (Row &row : rows) {
        for (int &child : row.child) child = renumber.at(child);
    }
    return rows;
}

// Floating point only proposes the vector. The target is fixed independently.
std::vector<long> propose(const std::vector<Row> &rows) {
    std::array<double, 5> weight;
    for (int i = 0; i <= 4; ++i) weight[i] = std::pow(147.0 / 100, i);
    std::vector<double> data(row_count, 1), next(row_count);
    for (int iteration = 0; iteration < 160; ++iteration) {
        double top = 0;
        for (int i = 0; i < row_count; ++i) {
            const Row &row = rows[i];
            double a = weight[row.weight], b = weight[4 - row.weight];
            double sums[2] = {};
            for (int j = 0; j < 8; ++j) {
                double y = a * data[row.child[2 * j]] + b * data[row.child[2 * j + 1]];
                double square = y * y;
                sums[j / 4] += square * square * square * y;
            }
            next[i] = std::pow(std::max(sums[0], sums[1]), 1.0 / 7);
            top = std::max(top, next[i] / data[i]);
        }
        if (!(top > 0 && std::isfinite(top))) throw std::runtime_error("Invalid scale");
        for (double &y : next) y /= top;
        data.swap(next);
    }
    std::vector<long> certificate;
    certificate.reserve(row_count);
    for (double y : data) {
        double scaled = y * 1e12;
        if (!(scaled > 0 && scaled < 0x1p63)) throw std::runtime_error("Invalid proposal");
        certificate.push_back(std::max(1L, std::lround(scaled)));
    }
    return certificate;
}

void verify(const std::vector<Row> &rows, const std::vector<long> &certificate) {
    if (certificate.size() != rows.size() ||
        *std::min_element(certificate.begin(), certificate.end()) <= 0)
        throw std::runtime_error("Invalid certificate");

    // The integer weights have common denominator 100^4.
    std::array<mpz_class, 5> q;
    for (int i = 0; i <= 4; ++i) {
        q[i] = 1;
        for (int j = 0; j < 4; ++j) q[i] *= (j < i ? 147 : 100);
    }
    mpz_class bound, base, term, sum;
    for (int i = 0; i < row_count; ++i) {
        const Row &row = rows[i];
        bound = q[0] * numerator * certificate[i];
        mpz_pow_ui(bound.get_mpz_t(), bound.get_mpz_t(), 7);
        for (int k = 0; k < 2; ++k) {
            sum = 0;
            for (int j = 4 * k; j < 4 * k + 4; ++j) {
                base = (q[row.weight] * certificate[row.child[2 * j]] +
                        q[4 - row.weight] * certificate[row.child[2 * j + 1]]) * denominator;
                mpz_pow_ui(term.get_mpz_t(), base.get_mpz_t(), 7);
                sum += term;
            }
            if (sum >= bound) {
                std::cerr << "Failed row " << i << " in lift class " << k << '\n';
                throw std::runtime_error("Strict inequality failed");
            }
        }
    }
}

}  // namespace

int main(int argc, char **) {
    if (argc != 1 || std::numeric_limits<long>::digits < 63 ||
        std::numeric_limits<int>::digits < 31 || sizeof(void *) < 8)
        return 1;
    try {
        const auto rows = build();
        verify(rows, propose(rows));
        std::cout << rows.size() << " rows at " << numerator << '/' << denominator << std::endl;
        return std::cout ? 0 : 1;
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

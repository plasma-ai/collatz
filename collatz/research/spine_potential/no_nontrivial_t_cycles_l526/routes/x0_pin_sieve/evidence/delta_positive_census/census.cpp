#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

using u64 = std::uint64_t;
using u128 = unsigned __int128;
using i128 = __int128;

static const std::vector<int> CF = {1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1};

struct CellResult {
    int j = 0, r = 0, p = 0, q = 0, p_next = 0, q_next = 0;
    u64 modulus = 0, window = 0, dj_mod = 0, dj_inverse = 0;
    u64 raw = 0, valid = 0, invalid = 0, in_window = 0, misses = 0;
    u64 equalities = 0, formula_checks = 0, formula_mismatches = 0;
    u64 twin_pin = 0;
    u64 zero_pin_count = 0;
    u64 min_positive_pin = std::numeric_limits<u64>::max();
    u64 max_pin = 0;
    u64 nearest_above_window_pin = std::numeric_limits<u64>::max();
    std::array<int, 6> min_positive_config{};
    std::array<int, 6> nearest_above_window_config{};
    double seconds = 0.0;
};

static u64 add_mod(u64 a, u64 b, u64 m) {
    u64 c = a + b;
    if (c < a || c >= m) c = static_cast<u64>((static_cast<u128>(a) + b) % m);
    return c;
}

static u64 sub_mod(u64 a, u64 b, u64 m) {
    return a >= b ? a - b : m - (b - a);
}

static u64 mul_mod(u64 a, u64 b, u64 m) {
    return static_cast<u64>((static_cast<u128>(a) * b) % m);
}

static u64 pow_mod(u64 a, int n, u64 m) {
    u64 out = 1 % m;
    while (n > 0) {
        if (n & 1) out = mul_mod(out, a, m);
        a = mul_mod(a, a, m);
        n >>= 1;
    }
    return out;
}

static i128 pow_i128(i128 a, int n) {
    i128 out = 1;
    while (n > 0) {
        if (n & 1) out *= a;
        a *= a;
        n >>= 1;
    }
    return out;
}

static std::tuple<i128, i128, i128> egcd(i128 a, i128 b) {
    if (b == 0) return {a, 1, 0};
    auto [g, x1, y1] = egcd(b, a % b);
    return {g, y1, x1 - (a / b) * y1};
}

static u64 inv_mod(u64 a, u64 m) {
    auto [g, x, y] = egcd(static_cast<i128>(a), static_cast<i128>(m));
    (void)y;
    if (g != 1) throw std::runtime_error("modular inverse does not exist");
    x %= static_cast<i128>(m);
    if (x < 0) x += static_cast<i128>(m);
    return static_cast<u64>(x);
}

static std::vector<std::pair<int, int>> convergents() {
    int pm2 = 0, pm1 = 1, qm2 = 1, qm1 = 0;
    std::vector<std::pair<int, int>> out;
    for (int a : CF) {
        int p = a * pm1 + pm2;
        int q = a * qm1 + qm2;
        out.push_back({p, q});
        pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    }
    return out;
}

static std::vector<int> standard_word(int j) {
    std::vector<int> a = {1}, b = {2};
    if (j == 0) return a;
    if (j == 1) return b;
    for (int k = 2; k <= j; ++k) {
        std::vector<int> next;
        next.reserve(CF[k] * b.size() + a.size());
        for (int t = 0; t < CF[k]; ++t) next.insert(next.end(), b.begin(), b.end());
        next.insert(next.end(), a.begin(), a.end());
        a = std::move(b);
        b = std::move(next);
    }
    return b;
}

static u64 rho_direct_mod(const std::vector<int>& word, u64 modulus) {
    u64 rho = 0, two_height = 1 % modulus;
    for (int e : word) {
        rho = add_mod(mul_mod(3, rho, modulus), two_height, modulus);
        two_height = mul_mod(two_height, pow_mod(2, e, modulus), modulus);
    }
    return rho;
}

static void enforce_deadline(
    const std::chrono::steady_clock::time_point& start, int timeout_seconds
) {
    auto elapsed = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - start
    ).count();
    if (elapsed > timeout_seconds) throw std::runtime_error("registered timeout reached");
}

static CellResult run_cell(
    int j,
    int r,
    const std::string& outdir,
    int timeout_seconds,
    const std::chrono::steady_clock::time_point& global_start
) {
    const auto conv = convergents();
    auto [p, q] = conv.at(j);
    auto [pnext, qnext] = conv.at(j + 1);
    auto [pr, qr] = conv.at(r);
    const std::vector<int> word = standard_word(j);
    if (static_cast<int>(word.size()) != q) throw std::runtime_error("word length mismatch");
    int word_sum = 0;
    for (int e : word) word_sum += e;
    if (word_sum != p) throw std::runtime_error("word weight mismatch");

    i128 dr_exact = pow_i128(2, pr) - pow_i128(3, qr);
    if (dr_exact < 0) dr_exact = -dr_exact;
    const u64 modulus = static_cast<u64>(dr_exact);
    const u64 window = static_cast<u64>(q) * static_cast<u64>(qnext);
    if (!(modulus > window)) throw std::runtime_error("modulus/window preflight failed");

    const u64 dj_mod = sub_mod(pow_mod(2, p, modulus), pow_mod(3, q, modulus), modulus);
    const u64 dj_inv = inv_mod(dj_mod, modulus);
    const u64 inv2 = inv_mod(2, modulus);

    std::vector<int> heights(q, 0);
    for (int s = 1; s < q; ++s) heights[s] = heights[s - 1] + word[s - 1];

    u64 rho_mod = 0;
    u64 two_height_mod = 1 % modulus;
    for (int i = 0; i < q; ++i) {
        rho_mod = add_mod(mul_mod(3, rho_mod, modulus), two_height_mod, modulus);
        two_height_mod = mul_mod(two_height_mod, pow_mod(2, word[i], modulus), modulus);
    }
    if (rho_direct_mod(word, modulus) != rho_mod)
        throw std::runtime_error("base rho modular mismatch");

    // Index 0 means c=-1, index 1 means c=+1.
    std::vector<std::array<u64, 2>> delta_mod(q);
    for (int s = 1; s < q; ++s) {
        u64 term = mul_mod(
            pow_mod(3, q - 1 - s, modulus),
            pow_mod(2, heights[s], modulus),
            modulus
        );
        delta_mod[s][0] = sub_mod(0, mul_mod(term, inv2, modulus), modulus);
        delta_mod[s][1] = term;
    }

    const std::string survivor_path = outdir + "/survivors_raw_j" + std::to_string(j) + ".tsv";
    std::ofstream survivors(survivor_path);
    if (!survivors) throw std::runtime_error("cannot open survivor output");
    survivors
        << "j\tr\ts1\ts2\ts3\tc1\tc2\tc3\tgap12\tgap23\tx\trho_mod"
        << "\n";

    CellResult res;
    res.j = j; res.r = r; res.p = p; res.q = q;
    res.p_next = pnext; res.q_next = qnext;
    res.modulus = modulus; res.window = window;
    res.dj_mod = dj_mod; res.dj_inverse = dj_inv;

    const auto cell_start = std::chrono::steady_clock::now();
    for (int s1 = 1; s1 <= q - 5; ++s1) {
        for (int s2 = s1 + 2; s2 <= q - 3; ++s2) {
            for (int s3 = s2 + 2; s3 <= q - 1; ++s3) {
                for (int mask = 0; mask < 8; ++mask) {
                    ++res.raw;
                    int c1 = (mask & 1) ? 1 : -1;
                    int c2 = (mask & 2) ? 1 : -1;
                    int c3 = (mask & 4) ? 1 : -1;
                    const int ss[3] = {s1, s2, s3};
                    const int cc[3] = {c1, c2, c3};
                    bool valid = true;
                    for (int z = 0; z < 3; ++z) {
                        int s = ss[z], c = cc[z];
                        // e'_{s-1}=e_{s-1}+c and e'_s=e_s-c.
                        if (c == 1 && word[s] < 2) valid = false;
                        if (c == -1 && word[s - 1] < 2) valid = false;
                    }
                    if (!valid) {
                        ++res.invalid;
                        continue;
                    }
                    ++res.valid;

                    u64 rp = rho_mod;
                    rp = add_mod(rp, delta_mod[s1][c1 == 1], modulus);
                    rp = add_mod(rp, delta_mod[s2][c2 == 1], modulus);
                    rp = add_mod(rp, delta_mod[s3][c3 == 1], modulus);
                    const u64 x = mul_mod(rp, dj_inv, modulus);
                    const bool in_window = 1 <= x && x <= window;
                    const std::array<int, 6> config = {s1, s2, s3, c1, c2, c3};
                    if (x == 0) {
                        ++res.zero_pin_count;
                    } else {
                        if (x < res.min_positive_pin) {
                            res.min_positive_pin = x;
                            res.min_positive_config = config;
                        }
                        if (x > res.max_pin) res.max_pin = x;
                    }
                    if (x > window && x < res.nearest_above_window_pin) {
                        res.nearest_above_window_pin = x;
                        res.nearest_above_window_config = config;
                    }

                    // Definition-first checks on the first 2048 valid rows and
                    // on every in-window row.
                    if (res.formula_checks < 2048 || in_window) {
                        std::vector<int> moved = word;
                        moved[s1 - 1] += c1; moved[s1] -= c1;
                        moved[s2 - 1] += c2; moved[s2] -= c2;
                        moved[s3 - 1] += c3; moved[s3] -= c3;
                        for (int e : moved) {
                            if (e < 1) throw std::runtime_error("validity predicate admitted nonpositive letter");
                        }
                        u64 direct = rho_direct_mod(moved, modulus);
                        ++res.formula_checks;
                        if (direct != rp) {
                            ++res.formula_mismatches;
                            throw std::runtime_error("definition-first rho mismatch");
                        }
                    }

                    if (!in_window) continue;
                    ++res.in_window;
                    survivors
                        << j << '\t' << r << '\t'
                        << s1 << '\t' << s2 << '\t' << s3 << '\t'
                        << c1 << '\t' << c2 << '\t' << c3 << '\t'
                        << (s2 - s1) << '\t' << (s3 - s2) << '\t'
                        << x << '\t' << rp << '\n';
                }
                if ((res.raw & ((1u << 20) - 1)) == 0)
                    enforce_deadline(global_start, timeout_seconds);
            }
        }
    }
    res.misses = res.valid - res.in_window;
    if (res.min_positive_pin == std::numeric_limits<u64>::max())
        throw std::runtime_error("no positive pin representative");
    if (res.nearest_above_window_pin == std::numeric_limits<u64>::max())
        throw std::runtime_error("no above-window pin representative");
    res.seconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - cell_start
    ).count();

    const u64 twin_d = 139;
    const u64 twin_rho = 2363;
    res.twin_pin = mul_mod(twin_rho % modulus, inv_mod(twin_d % modulus, modulus), modulus);
    if (res.twin_pin != 17) throw std::runtime_error("twin inhabitation check failed");
    if (res.formula_mismatches != 0) throw std::runtime_error("formula mismatch count nonzero");
    return res;
}

static void write_json(const std::string& path, const std::vector<CellResult>& cells) {
    std::ofstream out(path);
    if (!out) throw std::runtime_error("cannot open JSON output");
    out << "{\n"
        << "  \"arithmetic\": \"exact uint64/uint128 modular arithmetic; Python integers for equality in postprocess\",\n"
        << "  \"family\": \"fixed-cut interior pairwise-nonadjacent three-singleton area-3\",\n"
        << "  \"cells\": [\n";
    for (std::size_t i = 0; i < cells.size(); ++i) {
        const auto& c = cells[i];
        double miss_fraction = c.valid ? static_cast<double>(c.misses) / c.valid : 0.0;
        out << "    {\n"
            << "      \"j\": " << c.j << ",\n"
            << "      \"r\": " << c.r << ",\n"
            << "      \"p_j\": " << c.p << ",\n"
            << "      \"q_j\": " << c.q << ",\n"
            << "      \"q_next\": " << c.q_next << ",\n"
            << "      \"modulus_abs_D_r\": " << c.modulus << ",\n"
            << "      \"window_width\": " << c.window << ",\n"
            << "      \"D_j_mod_modulus\": " << c.dj_mod << ",\n"
            << "      \"D_j_inverse_mod_modulus\": " << c.dj_inverse << ",\n"
            << "      \"raw_signed_configurations\": " << c.raw << ",\n"
            << "      \"letter_valid_configurations\": " << c.valid << ",\n"
            << "      \"letter_invalid_configurations\": " << c.invalid << ",\n"
            << "      \"in_window_survivors\": " << c.in_window << ",\n"
            << "      \"window_misses\": " << c.misses << ",\n"
            << "      \"window_miss_fraction_of_valid\": "
            << std::setprecision(17) << miss_fraction << ",\n"
            << "      \"zero_pin_count\": " << c.zero_pin_count << ",\n"
            << "      \"min_positive_pin\": " << c.min_positive_pin << ",\n"
            << "      \"max_pin\": " << c.max_pin << ",\n"
            << "      \"nearest_above_window_pin\": "
            << c.nearest_above_window_pin << ",\n"
            << "      \"nearest_above_window_margin\": "
            << (c.nearest_above_window_pin - c.window) << ",\n"
            << "      \"min_positive_pin_configuration\": ["
            << c.min_positive_config[0] << ", "
            << c.min_positive_config[1] << ", "
            << c.min_positive_config[2] << ", "
            << c.min_positive_config[3] << ", "
            << c.min_positive_config[4] << ", "
            << c.min_positive_config[5] << "],\n"
            << "      \"nearest_above_window_configuration\": ["
            << c.nearest_above_window_config[0] << ", "
            << c.nearest_above_window_config[1] << ", "
            << c.nearest_above_window_config[2] << ", "
            << c.nearest_above_window_config[3] << ", "
            << c.nearest_above_window_config[4] << ", "
            << c.nearest_above_window_config[5] << "],\n"
            << "      \"exact_equalities_pre_postprocess\": null,\n"
            << "      \"definition_first_formula_checks\": " << c.formula_checks << ",\n"
            << "      \"definition_first_formula_mismatches\": " << c.formula_mismatches << ",\n"
            << "      \"twin_17_cycle_pin\": " << c.twin_pin << ",\n"
            << "      \"seconds\": " << std::setprecision(8) << c.seconds << "\n"
            << "    }" << (i + 1 == cells.size() ? "\n" : ",\n");
    }
    out << "  ],\n"
        << "  \"fallback_used\": false,\n"
        << "  \"registered_raw_cap\": 50000000,\n"
        << "  \"timeout_seconds\": 1800\n"
        << "}\n";
}

int main(int argc, char** argv) {
    try {
        std::string outdir;
        int timeout_seconds = 1800;
        for (int i = 1; i < argc; ++i) {
            std::string arg = argv[i];
            if (arg == "--out" && i + 1 < argc) outdir = argv[++i];
            else if (arg == "--timeout-seconds" && i + 1 < argc)
                timeout_seconds = std::stoi(argv[++i]);
            else throw std::runtime_error("usage: census --out DIR [--timeout-seconds N]");
        }
        if (outdir.empty()) throw std::runtime_error("--out is required");
        const auto start = std::chrono::steady_clock::now();
        std::vector<CellResult> results;
        results.push_back(run_cell(5, 4, outdir, timeout_seconds, start));
        results.push_back(run_cell(7, 5, outdir, timeout_seconds, start));
        write_json(outdir + "/census_raw.json", results);
        std::cout << "P3 modular census complete\n";
        for (const auto& c : results) {
            std::cout
                << "j=" << c.j
                << " raw=" << c.raw
                << " valid=" << c.valid
                << " in_window=" << c.in_window
                << " misses=" << c.misses
                << " twin_pin=" << c.twin_pin
                << " formula_mismatches=" << c.formula_mismatches
                << " seconds=" << std::fixed << std::setprecision(6) << c.seconds
                << "\n";
        }
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "ERROR: " << e.what() << "\n";
        return 2;
    }
}

// Resolve all starts below a given threshold, or print one that reaches target.
// Nothing is excluded when a bound or uint64 capacity is exhausted.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    const uint64_t target = std::strtoull(argv[1], nullptr, 10);
    const uint64_t bound = std::strtoull(argv[2], nullptr, 10);
    if (bound < 2 || bound > 100000000 || target < 2) return 2;
    std::vector<unsigned char> safe(bound, 0);
    safe[1] = 1;
    std::vector<uint64_t> path;
    uint64_t total_steps = 0, maximum = 1, max_path = 0;
    for (uint64_t start = 1; start < bound; ++start) {
        if (safe[start]) continue;
        path.clear();
        uint64_t n = start;
        while (true) {
            if (n == target) {
                std::cout << "{\"found\":true,\"start\":" << start
                          << ",\"target\":" << target << ",\"bound\":" << bound
                          << ",\"path\":[";
                for (auto x : path) std::cout << x << ',';
                std::cout << target << "]}\n";
                return 0;
            }
            if (n < bound && safe[n]) break;
            if (path.size() >= 100000) {
                std::cerr << "Unresolved path cap at start " << start << '\n';
                return 3;
            }
            path.push_back(n);
            maximum = std::max(maximum, n);
            if (n & 1) {
                const __uint128_t next = (3*(__uint128_t)n+1)/2;
                if (next > UINT64_MAX) {
                    std::cerr << "Unresolved arithmetic capacity\n";
                    return 4;
                }
                n = static_cast<uint64_t>(next);
            } else n /= 2;
            ++total_steps;
        }
        max_path = std::max(max_path, static_cast<uint64_t>(path.size()));
        for (auto x : path) if (x < bound) safe[x] = 1;
    }
    for (uint64_t n = 1; n < bound; ++n) if (!safe[n]) return 5;
    std::cout << "{\"found\":false,\"target\":" << target
              << ",\"bound\":" << bound << ",\"resolved_starts\":" << bound-1
              << ",\"new_steps\":" << total_steps << ",\"maximum\":" << maximum
              << ",\"max_uncached_path\":" << max_path << "}\n";
}

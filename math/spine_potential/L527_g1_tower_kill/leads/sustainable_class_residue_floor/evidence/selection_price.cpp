#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <mutex>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>

namespace {

constexpr std::array<int, 4> VS{1, 2, 4, 8};
constexpr std::array<int, 5> FS{2, 6, 10, 14, 18};
constexpr int NMIN = 16;
constexpr int NMAX = 28;
constexpr int NN = NMAX - NMIN + 1;
constexpr int NEG = -1000000000;
constexpr uint32_t NO_MIN = std::numeric_limits<uint32_t>::max();

struct Anchor {
  int r;
  int d;
  int score;
};

struct State {
  int k = 0;
  uint32_t residue = 0;
  uint64_t x = 0;
  uint64_t pow3 = 1;
  uint64_t gauge = 1;
  uint64_t gauge_no_carry = 1;
  std::array<int, 4> last_dip{0, 0, 0, 0};
  std::array<int, 4> last_dip_no_carry{0, 0, 0, 0};
  std::array<Anchor, 16> anchors{};
  int nanchors = 0;
  int open_run = -1;
};

struct Cell {
  uint64_t count = 0;
  uint32_t minimum = NO_MIN;
};

struct Results {
  std::array<std::array<std::array<Cell, 5>, 4>, NN> base{};
  std::array<std::array<Cell, 5>, 4> no_carry{};
  std::array<std::array<Cell, 5>, 4> coefficient2{};
  uint64_t evaluated_nodes = 0;
};

int least_f(const State &s, int last_dip, int v, int coefficient) {
  int answer = std::numeric_limits<int>::max();
  const bool truncated = s.open_run >= 0;
  if (truncated && last_dip < s.open_run) {
    answer = s.open_run;
  }
  if (s.nanchors == 0) return answer;

  std::array<int, 16> record{};
  int nr = 0;
  int running = NEG;
  for (int i = s.nanchors - 1; i >= 0; --i) {
    if (s.anchors[i].score >= running) record[nr++] = i;
    running = std::max(running, s.anchors[i].score);
  }
  std::reverse(record.begin(), record.begin() + nr);

  const int gmin =
      truncated ? 3 * (s.k - s.open_run) - 2 * s.open_run : NEG;
  for (int h = 0; h < nr; ++h) {
    const int score_h = s.anchors[record[h]].score;
    if (score_h < gmin) break;
    // Varying G can stop the record chain only after a full equal-score block.
    if (h + 1 < nr && s.anchors[record[h + 1]].score == score_h) continue;
    const Anchor &last = s.anchors[record[h]];
    if (5 * last.d <= v) continue;

    int first_valid = 0;
    for (int j = 0; j < h; ++j) {
      const Anchor &a = s.anchors[record[j]];
      const Anchor &b = s.anchors[record[j + 1]];
      const int q =
          2 * a.d + coefficient * b.d - 2 * (b.r - a.r);
      if (q <= v) first_valid = j + 1;
    }
    int j = first_valid;
    while (j <= h && s.anchors[record[j]].r <= last_dip) ++j;
    if (j <= h) answer = std::min(answer, s.anchors[record[j]].r);
  }
  return answer;
}

void add_cell(Cell &cell, uint32_t residue) {
  ++cell.count;
  cell.minimum = std::min(cell.minimum, residue);
}

void evaluate(const State &s, Results &out) {
  const int ni = s.k - NMIN;
  for (int vi = 0; vi < 4; ++vi) {
    const int mf = least_f(s, s.last_dip[vi], VS[vi], 3);
    for (int fi = 0; fi < 5; ++fi) {
      if (mf <= FS[fi]) add_cell(out.base[ni][vi][fi], s.residue);
    }
    if (s.k == NMIN) {
      const int mf_nc =
          least_f(s, s.last_dip_no_carry[vi], VS[vi], 3);
      const int mf_c2 = least_f(s, s.last_dip[vi], VS[vi], 2);
      for (int fi = 0; fi < 5; ++fi) {
        if (mf_nc <= FS[fi]) add_cell(out.no_carry[vi][fi], s.residue);
        if (mf_c2 <= FS[fi])
          add_cell(out.coefficient2[vi][fi], s.residue);
      }
    }
  }
  ++out.evaluated_nodes;
}

State extend(const State &s, int bit) {
  State t = s;
  const int k = s.k;
  const uint64_t eta = static_cast<uint64_t>(bit ^ (s.x & 1ULL));
  t.residue = s.residue + static_cast<uint32_t>(eta << k);
  const uint64_t lifted_x = s.x + eta * s.pow3;
  if (bit) {
    if ((lifted_x & 1ULL) == 0) throw std::logic_error("odd parity lift");
    t.x = (3 * lifted_x + 1) / 2;
    t.pow3 = 3 * s.pow3;
    t.gauge = 3 * s.gauge + (1ULL << k);
    t.gauge_no_carry = 3 * s.gauge_no_carry;
  } else {
    if ((lifted_x & 1ULL) != 0) throw std::logic_error("even parity lift");
    t.x = lifted_x / 2;
    t.pow3 = s.pow3;
    t.gauge = s.gauge;
    t.gauge_no_carry = s.gauge_no_carry;
  }
  t.k = k + 1;
  for (int vi = 0; vi < 4; ++vi) {
    if (t.gauge <= (static_cast<uint64_t>(VS[vi]) << t.k))
      t.last_dip[vi] = t.k;
    if (t.gauge_no_carry <=
        (static_cast<uint64_t>(VS[vi]) << t.k))
      t.last_dip_no_carry[vi] = t.k;
  }
  if (bit) {
    if (s.open_run < 0) t.open_run = k;
  } else if (s.open_run >= 0) {
    const int d = k - s.open_run;
    t.anchors[t.nanchors++] =
        Anchor{s.open_run, d, 3 * d - 2 * s.open_run};
    t.open_run = -1;
  }
  return t;
}

void dfs(const State &s, Results &out) {
  if (s.k >= NMIN) evaluate(s, out);
  if (s.k == NMAX) return;
  if (s.k == 0) {
    dfs(extend(s, 1), out);
  } else {
    dfs(extend(s, 0), out);
    dfs(extend(s, 1), out);
  }
}

void merge_cell(Cell &dst, const Cell &src) {
  dst.count += src.count;
  dst.minimum = std::min(dst.minimum, src.minimum);
}

void merge_results(Results &dst, const Results &src) {
  for (int n = 0; n < NN; ++n)
    for (int v = 0; v < 4; ++v)
      for (int f = 0; f < 5; ++f)
        merge_cell(dst.base[n][v][f], src.base[n][v][f]);
  for (int v = 0; v < 4; ++v)
    for (int f = 0; f < 5; ++f) {
      merge_cell(dst.no_carry[v][f], src.no_carry[v][f]);
      merge_cell(dst.coefficient2[v][f], src.coefficient2[v][f]);
    }
  dst.evaluated_nodes += src.evaluated_nodes;
}

void make_tasks(const State &s, int split_depth, std::vector<State> &tasks) {
  if (s.k == split_depth) {
    tasks.push_back(s);
    return;
  }
  if (s.k == 0) {
    make_tasks(extend(s, 1), split_depth, tasks);
  } else {
    make_tasks(extend(s, 0), split_depth, tasks);
    make_tasks(extend(s, 1), split_depth, tasks);
  }
}

std::string show_min(uint32_t m) {
  return m == NO_MIN ? "" : std::to_string(m);
}

void validate_and_write(const Results &r, const std::filesystem::path &outdir,
                        int threads, double seconds) {
  const uint64_t expected_nodes = (1ULL << NMAX) - (1ULL << (NMIN - 1));
  if (r.evaluated_nodes != expected_nodes) {
    throw std::runtime_error("evaluated-node census is incomplete");
  }
  for (int ni = 0; ni < NN; ++ni) {
    const uint64_t universe = 1ULL << (NMIN + ni - 1);
    for (int vi = 0; vi < 4; ++vi) {
      for (int fi = 0; fi < 5; ++fi) {
        const Cell &c = r.base[ni][vi][fi];
        if (c.count > universe) throw std::runtime_error("count > universe");
        if ((c.count == 0) != (c.minimum == NO_MIN))
          throw std::runtime_error("count/minimum emptiness mismatch");
        if (c.count > 0 && (c.minimum & 1U) == 0)
          throw std::runtime_error("even minimum baseline cell");
        if (fi > 0) {
          const Cell &prev = r.base[ni][vi][fi - 1];
          if (c.count < prev.count || c.minimum > prev.minimum)
            throw std::runtime_error("F monotonicity failed");
        }
      }
    }
  }
  for (int vi = 0; vi < 4; ++vi) {
    bool gauge_fired = false;
    bool c2_fired = false;
    for (int fi = 0; fi < 5; ++fi) {
      const Cell &b = r.base[0][vi][fi];
      const Cell &g = r.no_carry[vi][fi];
      const Cell &c = r.coefficient2[vi][fi];
      gauge_fired |= (b.count != g.count || b.minimum != g.minimum);
      c2_fired |= (b.count != c.count || b.minimum != c.minimum);
    }
    if (!gauge_fired)
      throw std::runtime_error("gauge-no-carry mutation did not fire");
    if (VS[vi] >= 2 && !c2_fired)
      throw std::runtime_error("coefficient-2 mutation did not fire at V>=2");
  }

  std::filesystem::create_directories(outdir);
  std::ofstream table(outdir / "selection_price.csv");
  table << "N,V,F,count,min_survivor,accepted_fraction,log2_count\n";
  table << std::setprecision(17);
  for (int ni = 0; ni < NN; ++ni) {
    const int n = NMIN + ni;
    const double universe = std::ldexp(1.0, n - 1);
    for (int vi = 0; vi < 4; ++vi)
      for (int fi = 0; fi < 5; ++fi) {
        const Cell &c = r.base[ni][vi][fi];
        table << n << ',' << VS[vi] << ',' << FS[fi] << ',' << c.count
              << ',' << show_min(c.minimum) << ','
              << static_cast<double>(c.count) / universe << ',';
        if (c.count > 0)
          table << std::log2(static_cast<double>(c.count));
        table << '\n';
      }
  }

  std::ofstream mut(outdir / "mutations_N16.csv");
  mut << "V,F,base_count,base_min,no_carry_count,no_carry_min,"
         "coefficient2_count,coefficient2_min\n";
  for (int vi = 0; vi < 4; ++vi)
    for (int fi = 0; fi < 5; ++fi) {
      const Cell &b = r.base[0][vi][fi];
      const Cell &g = r.no_carry[vi][fi];
      const Cell &c = r.coefficient2[vi][fi];
      mut << VS[vi] << ',' << FS[fi] << ',' << b.count << ','
          << show_min(b.minimum) << ',' << g.count << ','
          << show_min(g.minimum) << ',' << c.count << ','
          << show_min(c.minimum) << '\n';
    }

  std::ofstream meta(outdir / "run_metadata.txt");
  meta << "domain: all parity words with w0=1 at every integer N=16..28\n"
       << "classes evaluated across levels: " << r.evaluated_nodes << '\n'
       << "V grid: 1,2,4,8\n"
       << "F grid: 2,6,10,14,18\n"
       << "arithmetic: uint64 exact for orbit/gauge; uint32 residues\n"
       << "threads: " << threads << '\n'
       << "elapsed_seconds: " << std::setprecision(12) << seconds << '\n'
       << "controls: gauge-no-carry and coefficient-2 ledger, exhaustive N=16\n"
       << "status: COMPLETE\n";
}

}  // namespace

int main(int argc, char **argv) {
  try {
    if (argc != 3) {
      std::cerr << "usage: selection_price THREADS OUTPUT_DIR\n";
      return 64;
    }
    const int nthreads = std::stoi(argv[1]);
    if (nthreads < 1 || nthreads > 64) throw std::runtime_error("bad threads");
    const std::filesystem::path outdir(argv[2]);
    const auto begin = std::chrono::steady_clock::now();

    std::vector<State> tasks;
    make_tasks(State{}, 12, tasks);
    std::atomic<size_t> next{0};
    std::vector<Results> locals(static_cast<size_t>(nthreads));
    std::vector<std::thread> workers;
    for (int t = 0; t < nthreads; ++t) {
      workers.emplace_back([&, t]() {
        for (;;) {
          const size_t i = next.fetch_add(1);
          if (i >= tasks.size()) break;
          dfs(tasks[i], locals[static_cast<size_t>(t)]);
        }
      });
    }
    for (auto &worker : workers) worker.join();
    Results total;
    for (const Results &local : locals) merge_results(total, local);
    const double seconds =
        std::chrono::duration<double>(std::chrono::steady_clock::now() - begin)
            .count();
    validate_and_write(total, outdir, nthreads, seconds);
    std::cout << "COMPLETE nodes=" << total.evaluated_nodes
              << " seconds=" << std::setprecision(8) << seconds << '\n';
    return 0;
  } catch (const std::exception &e) {
    std::cerr << "FAIL: " << e.what() << '\n';
    return 1;
  }
}

#include <algorithm>
#include <stdexcept>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <vector>

// Exhaust the bounded raw binary map, without stabilization or lattice tests.
void run(const std::string& name, const std::vector<int>& Q, int m) {
  const int r = Q.size();
  std::vector<int> base(r), stride(r);
  int size = 1;
  for (int i=0; i<r; ++i) {
    base[i] = Q[i]+m-1; stride[i] = size; size *= base[i];
  }
  auto decode = [&](int v) {
    std::vector<int> s(r);
    for (int i=0; i<r; ++i) { s[i] = v%base[i]; v/=base[i]; }
    return s;
  };
  std::vector<int> next(size), indeg(size,0), depth(size,0), queue;
  queue.reserve(size);
  for (int v=0; v<size; ++v) {
    const auto s = decode(v); int w=0;
    for (int i=0; i<r; ++i) {
      int t = s[i]/2+(m-1)/2*(1-s[i]%2)+Q[i]/2*(s[(i+1)%r]%2);
      if (!(t>=0 && t<base[i])) throw std::runtime_error("raw map left its box"); w += stride[i]*t;
    }
    next[v]=w; ++indeg[w];
  }
  for (int v=0; v<size; ++v) if (!indeg[v]) queue.push_back(v);
  for (size_t j=0; j<queue.size(); ++j) {
    int w=next[queue[j]];
    if (!--indeg[w]) queue.push_back(w);
  }
  std::vector<int> periodic;
  std::map<int,int> cycles, depths;
  for (int v=0; v<size; ++v) if (indeg[v]) periodic.push_back(v);
  for (int v : periodic) if (indeg[v]) {
    int w=v,n=0;
    do { indeg[w]=0; w=next[w]; ++n; } while (w!=v);
    ++cycles[n];
  }
  for (auto it=queue.rbegin(); it!=queue.rend(); ++it) depth[*it]=depth[next[*it]]+1;
  for (int d : depth) ++depths[d];
  auto pairs = [](const std::map<int,int>& values) {
    bool first=true; std::cout << "{";
    for (auto [k,v] : values) {
      if (!first) std::cout << ","; first=false;
      std::cout << "\"" << k << "\":" << v;
    }
    std::cout << "}";
  };
  std::cout << "{\"name\":\"" << name << "\",\"m\":" << m << ",\"Q\":[";
  for (int i=0; i<r; ++i) { if (i) std::cout << ","; std::cout << Q[i]; }
  std::cout << "],\"size\":" << size << ",\"cycles\":"; pairs(cycles);
  std::cout << ",\"depths\":"; pairs(depths);
  std::cout << ",\"periodic\":[";
  bool first=true;
  for (int v : periodic) {
    if (!first) std::cout << ","; first=false;
    std::cout << "["; const auto s=decode(v);
    for (int i=0; i<r; ++i) { if (i) std::cout << ","; std::cout << s[i]; }
    std::cout << "]";
  }
  std::cout << "]}\n";
}

int main() {
  run("terminal",{4},3);
  run("rational19",{8,2,2},3);
  run("rational5",{8,2},3);
  run("plus5_13",{32,2,2},5);
  run("plus5_17",{8,2,8},5);
  run("threshold10",{10,2,2,2,2,4,4,2,4},3);
  run("minus3_5",{4,2},3);
  run("minus3_17",{16,2,2,2,4,2,2},3);
  run("noncoprime",{6,2},3);
}

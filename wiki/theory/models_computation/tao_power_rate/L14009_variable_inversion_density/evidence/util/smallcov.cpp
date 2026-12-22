#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
static void check(int q, int P) {
    const int S=P/3;
    vector<vector<uint8_t>> masks(q+1,vector<uint8_t>(P));
    masks[0][0]=1;
    int p=1;
    for (int h=1; h<=81; ++h) {
        for (int j=min(h,q); j>0; --j)
            for (int i=0; i<P; i++)
                if (masks[j-1][i])
                    masks[j][(3*i+p)%P]=1;
        p=2*p%P;
        if (!(h==54 || h==58 || h==64 || h==70 || h==81)) continue;
        for (int j=1;j<q;j++) {
            int count[3]={},paired[3]={};
            for (int i=0; i<P;i++) {
                count[i%3]+=masks[j][i];
                paired[i%3]+=masks[j][i] | masks[j][(i+S)%P];
            }
            cout << q << " " << j << " " << h << " " << min(count[1],count[2])
                 << " " << min(paired[1],paired[2]) << "\n";
        }
    }
}
int main() {
    int P=3;
    for (int q=1;q<=12;q++) {
        P*=3;
        check(q,P);
    }
}

// Note I, integer arithmetic. Run with the kernel from ker.py. C++17.
#include <bits/stdc++.h>
#ifdef NDEBUG
#error Assertions are required
#endif
using namespace std;
using I=long long;
using Z=__int128_t;
constexpr int SCALE=1000000,CAP=28000000,Q=40000,J=32;
int E[J][Q/2+1];
int m,side,b,T,DIST;
struct Law {int wt,a;vector<int> ban;};
vector<Law> P;
int total;
void setup(){
    T=m==12?759000:810000;DIST=m==12?4000:500; b=8;int a=side==1?1:3;
    if(m==4)P={{2,a,{5,11,13,17}},{2,a,{9,11,19,23}},{1,a,{9,13,17,29}},{1,a,{9,7,19,31}}};
    if(m==12){
        b=24;
        P=side==1?vector<Law>{{9,1,{}},{11,7,{}}}:vector<Law>{{1,5,{}},{1,11,{}}};
    }
    if(m==20||m==28) P={{1,a,{m/4}}};
    if(m==36){b=24;P=side==1?vector<Law>{{1,1,{}},{3,7,{}}}:vector<Law>{{1,5,{}},{1,11,{}}};}
    total=0;
    for(auto &l:P)total+=l.wt;
    assert(total>0);
}
struct Fr {
    I u,n;
    Fr(I a=0,I d=1){I g=gcd(a,d);u=a/g;n=d/g;}
    bool operator<(Fr o)const{return Z(u)*o.n<Z(n)*o.u;}
    bool operator==(Fr o)const{return u==o.u&&n==o.n;}
    Fr add(Fr y,int sign=1)const{
        I g=gcd(n,y.n);
        Z a=Z(u)*(y.n/g)+sign*Z(y.u)*(n/g),d=Z(n)*(y.n/g);
        assert(a>=-LLONG_MAX&&a<=LLONG_MAX&&d<=LLONG_MAX);
        return Fr(I(a),I(d));
    }
};
using Set=vector<Fr>;
void show(const Set &A){for(auto x:A)cout<<x.u<<'/'<<x.n<<" ";cout<<endl;}
bool outside(int n){
    int d=gcd(b,n);
    for(auto &l:P){
        I a=DIST*d,c=1;
        for(int p:l.ban)if(gcd(n,p)>1){a*=2*p;c*=p-1;}
        if(a>=I(n)*c)return false;
    }
    return true;
}
using ID=array<int,4>;
map<ID,int> memo;
int calc(int n,int c,int j,int t){
    int d=gcd(n,b);c=min(c,d-c);
    ID id={n,c,j,t};
    auto it=memo.find(id);if(it!=memo.end())return it->second;
    I s=0;
    for(auto &l:P){
        I sum=0,w=0;
        vector<int> active;
        for(int p:l.ban)if(gcd(n,p)>1)active.push_back(p);
        for(int k=c*l.a%d;k<n;k+=d){
            int wt=3;
            for(int p:active){
                if(n%p==0){if(k%p==0)wt=0;}
                else {assert(p==9&&n%3==0);if(k%3==0)wt=2;}
            }
            if(!wt)continue;
            int f=E[j][I(min(k,n-k))*Q/n];
            sum+=I(wt)*min(CAP,t*f);w+=wt;
        }
        assert(w>0);
        s+=l.wt*((sum+w-1)/w);
    }
    return memo[id]=(s+total-1)/total;
}
int price(Fr x,int t=1){
    assert(x.u>0&&Z(2*m)*x.u<=x.n&&t<=7);
    if(x.n>120000||outside(int(x.n)))return T*t;
    return calc(x.n,x.u%gcd(x.n,I(b)),J*m*x.u/x.n,t);
}
vector<pair<int,Fr>> pool;
void prepare(){
    pool.clear();memo.clear();
    for(auto &l:P){
        I a=DIST*b,c=1;
        for(int p:l.ban){a*=2*p;c*=p-1;}
        assert(a<=120000*c);
    }
    for(int n=2*m;n<=120000;n++){
        if(outside(n))continue;
        int d=gcd(n,b);
        for(int c=1;c<=min(d,n/(2*m));c++){
            if(gcd(c,d)>1)continue;
            if(calc(n,c%d,0,1)<=T)continue;
            for(int i=c;2*m*i<=n;i+=d){
                int v=calc(n,c%d,J*m*i/n,1);
                if(v<=T)break;
                if(gcd(i,n)==1)pool.emplace_back(v,Fr(i,n));
            }
        }
    }
    sort(pool.rbegin(),pool.rend());
}
int score(const Set&A){
    map<Fr,int> D;
    for(int i=0;i<int(A.size());++i)for(int j=0;j<i;++j)D[A[i].add(A[j],-1)]++;
    int s=0;
    for(auto [x,t]:D)s+=price(x,t);
    return s;
}
int joint(const Set &A){
    I L=24;
    for(auto x:A){
        if(x.n>120000)return CAP;
        L=lcm(L,x.n);
        if(L>120000)return CAP;
    }
    struct Gap{int num,j;};
    vector<Gap> gaps;
    for(int i=0;i<int(A.size());++i)for(int r=0;r<i;++r){
        Fr h=A[i].add(A[r],-1);
        gaps.push_back({int(h.u*(L/h.n)),int(h.u*J*m/h.n)});
    }
    I sum=0;
    for(auto &l:P)for(I k=l.a;k<L;k+=24){
        int v=0;
        for(auto x:gaps){
            I u=k*x.num%L;
            v+=E[x.j][min(u,L-u)*Q/L];
            if(v>=CAP)break;
        }
        sum+=I(l.wt)*min(CAP,v);
    }
    I cnt=L/24*total;
    return int((sum+cnt-1)/cnt);
}

void solve(){
    setup();prepare();
    map<Set,int> X;
    for(auto [v,h]:pool)if(v>=SCALE)X[{Fr(),h}]=v;
    cout<<"case "<<m<<" "<<side<<" pool "<<pool.size()<<" pairs "<<X.size()<<endl;
    Fr width(1,2*m);
    for(int k=3;k<=8&&!X.empty();k++){
        int goal=SCALE*(k*(k-1)/2),slack=goal;
        map<Set,int> Y;
        for(auto &[A,v]:X){
            int need=goal-v;
            slack=min(slack,need-(k-1)*T);
            set<Fr> cand;
            for(auto [w,h]:pool){
                if(w*(k-1)<need)break;
                for(auto y:A)for(int sign:{1,-1}){
                    Fr x=y.add(h,sign);
                    if(width<x||x<A.back().add(width,-1)||binary_search(A.begin(),A.end(),x))continue;
                    if(!cand.insert(x).second)continue;
                    int bound=0;
                    for(Fr q:A)bound+=price(max(x,q).add(min(x,q),-1));
                    if(bound<need)continue;
                    Set B=A;B.push_back(x);sort(B.begin(),B.end());
                    Set U,V;
                    for(Fr q:B){U.push_back(q.add(B[0],-1));V.push_back(B.back().add(q,-1));}
                    reverse(V.begin(),V.end());
                    if(V<U)U=V;
                    if(Y.count(U))continue;
                    int z=score(U);
                    if(z>=goal && m==12)z=min(z,joint(U));
                    if(z>=goal)Y[U]=z;
                }
            }
        }
        cout<<"size "<<k<<" slack "<<slack<<" kept "<<Y.size();
        if(!Y.empty()){
            auto it=max_element(Y.begin(),Y.end(),[](auto &l,auto &r){return l.second<r.second;});
            cout<<" max "<<it->second<<" ";show(it->first);
        }else cout<<endl;
        assert(slack>0);
        X.swap(Y);
    }
    assert(X.empty());
}
int main(){
    ifstream f("costs.txt");
    for(auto &row:E)for(int &c:row){f>>c;assert(f&&c>0&&c<=CAP);}
    for(int i=1;i<J;i++)for(int t=0;t<=Q/2;t++)assert(E[i][t]<=E[i-1][t]);
    for(int i:{4,12,20,28,36})for(int s:{1,-1}){m=i;side=s;solve();}
    cout<<"PASS all ten exceptional cases"<<endl;
}

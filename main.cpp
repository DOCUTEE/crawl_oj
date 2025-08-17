#include <bits/stdc++.h>
using namespace std;
int a[5001];

int main(){
    int n ;cin >> n;
    // vector<int> a(n);
    for (int i = 0 ; i < n ; i++){
        cin >> a[i];
    }
    sort(a,a + n);
    int res = 0;
    for (int i = 0 ; i < n - 2; i++){
        for (int j = i + 1 ; j < n - 1 ;j++){
            int sum = a[i] + a[j];
            int k = lower_bound(a + j + 1, a + n, sum) - a - 1;
            res += k-j;
            // cout << k << '\n';
        }
    }
    cout << res;
    // cout << 5000*5000*log2(5000);
}

// 1 3 4 5 7
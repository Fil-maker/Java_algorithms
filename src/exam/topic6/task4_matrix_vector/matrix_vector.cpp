#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int m, n;
    cin >> m >> n;
    vector<vector<long long>> a(m, vector<long long>(n));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) cin >> a[i][j];
    }
    vector<long long> x(n);
    for (auto& value : x) cin >> value;

    for (int i = 0; i < m; i++) {
        long long sum = 0;
        for (int j = 0; j < n; j++) sum += a[i][j] * x[j];
        cout << sum << (i + 1 == m ? '\n' : ' ');
    }
}

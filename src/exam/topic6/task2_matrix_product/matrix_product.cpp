#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int m, k, n;
    cin >> m >> k >> n;
    vector<vector<long long>> a(m, vector<long long>(k));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < k; j++) cin >> a[i][j];
    }
    vector<vector<long long>> b(k, vector<long long>(n));
    for (int i = 0; i < k; i++) {
        for (int j = 0; j < n; j++) cin >> b[i][j];
    }

    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            long long sum = 0;
            for (int r = 0; r < k; r++) sum += a[i][r] * b[r][j];
            cout << sum << (j + 1 == n ? '\n' : ' ');
        }
    }
}

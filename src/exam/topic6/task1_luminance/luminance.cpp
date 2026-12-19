#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int m, n;
    cin >> m >> n;
    vector<vector<int>> r(m, vector<int>(n));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) cin >> r[i][j];
    }
    vector<vector<int>> g(m, vector<int>(n));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) cin >> g[i][j];
    }
    vector<vector<int>> b(m, vector<int>(n));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) cin >> b[i][j];
    }

    cout << setprecision(12);
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            double y = 0.299 * r[i][j] + 0.587 * g[i][j] + 0.114 * b[i][j];
            cout << y << (j + 1 == n ? '\n' : ' ');
        }
    }
}

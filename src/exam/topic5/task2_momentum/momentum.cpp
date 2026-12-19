#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    double eta;
    cin >> eta;
    double beta;
    cin >> beta;
    vector<double> p(n);
    for (double& x : p) cin >> x;
    vector<double> g(n);
    for (double& x : g) cin >> x;
    vector<double> v(n);
    for (double& x : v) cin >> x;

    for (int i = 0; i < n; i++) {
        v[i] = beta * v[i] + g[i];
        p[i] -= eta * v[i];
    }

    cout << setprecision(15);
    for (int i = 0; i < n; i++) cout << p[i] << (i + 1 == n ? '\n' : ' ');
    for (int i = 0; i < n; i++) cout << v[i] << (i + 1 == n ? '\n' : ' ');
}

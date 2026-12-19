#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    int t;
    cin >> t;
    double eta;
    cin >> eta;
    double beta1;
    cin >> beta1;
    double beta2;
    cin >> beta2;
    double epsilon;
    cin >> epsilon;
    vector<double> p(n);
    for (double& x : p) cin >> x;
    vector<double> g(n);
    for (double& x : g) cin >> x;
    vector<double> m(n);
    for (double& x : m) cin >> x;
    vector<double> v(n);
    for (double& x : v) cin >> x;

    for (int i = 0; i < n; i++) {
        m[i] = beta1 * m[i] + (1 - beta1) * g[i];
        v[i] = beta2 * v[i] + (1 - beta2) * g[i] * g[i];
        double mHat = m[i] / (1 - pow(beta1, t));
        double vHat = v[i] / (1 - pow(beta2, t));
        p[i] -= eta * mHat / (sqrt(vHat) + epsilon);
    }

    cout << setprecision(15);
    for (int i = 0; i < n; i++) cout << p[i] << (i + 1 == n ? '\n' : ' ');
    for (int i = 0; i < n; i++) cout << m[i] << (i + 1 == n ? '\n' : ' ');
    for (int i = 0; i < n; i++) cout << v[i] << (i + 1 == n ? '\n' : ' ');
}

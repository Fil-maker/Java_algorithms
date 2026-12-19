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
    double rho;
    cin >> rho;
    double epsilon;
    cin >> epsilon;
    vector<double> p(n);
    for (double& x : p) cin >> x;
    vector<double> g(n);
    for (double& x : g) cin >> x;
    vector<double> s(n);
    for (double& x : s) cin >> x;

    for (int i = 0; i < n; i++) {
        s[i] = rho * s[i] + (1 - rho) * g[i] * g[i];
        p[i] -= eta * g[i] / (sqrt(s[i]) + epsilon);
    }

    cout << setprecision(15);
    for (int i = 0; i < n; i++) cout << p[i] << (i + 1 == n ? '\n' : ' ');
    for (int i = 0; i < n; i++) cout << s[i] << (i + 1 == n ? '\n' : ' ');
}

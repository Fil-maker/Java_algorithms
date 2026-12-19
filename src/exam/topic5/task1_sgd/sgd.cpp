#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n = 2;
    double eta;
    cin >> eta;
    vector<double> p(n);
    for (double& x : p) cin >> x;

    p[0] -= eta * 200 * p[0];
    p[1] -= eta * 2 * p[1];

    cout << setprecision(15);
    for (int i = 0; i < n; i++) cout << p[i] << (i + 1 == n ? '\n' : ' ');
}

#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int m, n, delta;
    cin >> m >> n >> delta;

    for (int channel = 0; channel < 3; channel++) {
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                int value;
                cin >> value;
                value = clamp(value + delta, 0, 255);
                cout << value << (j + 1 == n ? '\n' : ' ');
            }
        }
    }
}

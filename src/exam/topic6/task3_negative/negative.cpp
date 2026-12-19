#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int m, n;
    cin >> m >> n;

    for (int channel = 0; channel < 4; channel++) {
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                int value;
                cin >> value;
                if (channel < 3) value = 255 - value;
                cout << value << (j + 1 == n ? '\n' : ' ');
            }
        }
    }
}

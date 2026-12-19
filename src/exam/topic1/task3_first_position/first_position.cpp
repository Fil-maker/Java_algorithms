#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n, x;
    cin >> n >> x;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    int left = 0, right = n;
    while (left < right) {
        int mid = (left + right) / 2;
        if (a[mid] < x) left = mid + 1;
        else right = mid;
    }
    cout << (left < n && a[left] == x ? left + 1 : -1) << '\n';
}

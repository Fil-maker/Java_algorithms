#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n, capacity;
    cin >> n >> capacity;
    vector<int> dp(capacity + 1);
    for (int i = 0; i < n; i++) {
        int w, v;
        cin >> w >> v;
        for (int j = capacity; j >= w; j--) {
            dp[j] = max(dp[j], dp[j - w] + v);
        }
    }
    cout << dp[capacity] << '\n';
}

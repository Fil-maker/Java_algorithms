#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> graph(n + 1);
    vector<int> degree(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        degree[v]++;
    }
    queue<int> ready;
    for (int i = 1; i <= n; i++) {
        if (degree[i] == 0) ready.push(i);
    }
    int done = 0;
    while (!ready.empty()) {
        int u = ready.front();
        ready.pop();
        done++;
        for (int v : graph[u]) {
            if (--degree[v] == 0) ready.push(v);
        }
    }
    cout << (done == n ? "YES" : "NO") << '\n';
}

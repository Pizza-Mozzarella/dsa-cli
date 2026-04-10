#include <bits/stdc++.h>
using namespace std;

mt19937 rng(chrono::steady_clock::now().time_since_epoch().count());

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    // generate random test

    int n = rng() % 10 + 1;
    cout << n << '\n';

    for (int i = 0; i < n; i++) {
        cout << (rng() % 100) << " ";
    }

    return 0;
}
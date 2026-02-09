#include <iostream>
#include <limits>

using namespace std;

struct Result {
    unsigned long long cores;
    unsigned long long ops;
};

static Result betterResult(const Result &a, const Result &b) {
    if (a.cores != b.cores) {
        return (a.cores > b.cores) ? a : b;
    }
    return (a.ops < b.ops) ? a : b;
}

/*
    Brute-force baseline (correct but intentionally slow):
    - Recursively explores all choices for a single core energy x:
        1) stop
        2) Quarter-Press (2 children of floor(x/4))
        3) Heptic Loom   (3 children of floor(x/7))
    - No memoization: repeated subproblems are recomputed.
*/
static Result solveBrute(unsigned long long x) {
    // Option 0: stop immediately.
    Result best{1ULL, 0ULL};

    if (x < 7ULL) {
        return best;
    }

    // Option 1: Quarter-Press
    {
        unsigned long long childEnergy = x / 4ULL;
        Result child = solveBrute(childEnergy);

        Result cand;
        cand.cores = 2ULL * child.cores;
        cand.ops = 2ULL * child.ops + 1ULL;

        best = betterResult(best, cand);
    }

    // Option 2: Heptic Loom
    {
        unsigned long long childEnergy = x / 7ULL;
        Result child = solveBrute(childEnergy);

        Result cand;
        cand.cores = 3ULL * child.cores;
        cand.ops = 3ULL * child.ops + 1ULL;

        best = betterResult(best, cand);
    }

    return best;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        unsigned long long n;
        cin >> n;
        Result ans = solveBrute(n);
        cout << ans.cores << ' ' << ans.ops << "\n";
    }

    return 0;
}
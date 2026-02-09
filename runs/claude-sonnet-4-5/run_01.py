
memo = {}

def solve(x):
    if x in memo:
        return memo[x]
    
    if x < 7:
        return (1, 0)
    
    # Quarter-Press: split into 2 cores with energy floor(x/4)
    x1 = x // 4
    cores1, ops1 = solve(x1)
    cores1_total = 2 * cores1
    ops1_total = 1 + 2 * ops1
    
    # Heptic Loom: split into 3 cores with energy floor(x/7)
    x2 = x // 7
    cores2, ops2 = solve(x2)
    cores2_total = 3 * cores2
    ops2_total = 1 + 3 * ops2
    
    # Choose the option that maximizes cores, with tie-breaking by operations
    if cores1_total > cores2_total:
        result = (cores1_total, ops1_total)
    elif cores2_total > cores1_total:
        result = (cores2_total, ops2_total)
    else:  # cores1_total == cores2_total
        result = (cores1_total, min(ops1_total, ops2_total))
    
    memo[x] = result
    return result

t = int(input())
for _ in range(t):
    n = int(input())
    C, O = solve(n)
    print(C, O)

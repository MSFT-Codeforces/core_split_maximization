
def make_input(ns):
    return str(len(ns)) + "\n" + "\n".join(map(str, ns)) + "\n"

tests = []

# 1) Minimum n
tests.append(make_input([1]))

# 2) Just below activation threshold (off-by-one check)
tests.append(make_input([6]))

# 3) Smallest splittable n; both machines yield 1 (floor correctness)
tests.append(make_input([7]))

# 4) Just above threshold
tests.append(make_input([8]))

# 5) Around x=28 where Quarter-Press children become splittable (27/28/29)
tests.append(make_input([27, 28, 29]))

# 6) Around x=49 where Heptic Loom children become splittable (48/49/50)
tests.append(make_input([48, 49, 50]))

# 7) Floor boundaries around multiples of 4 and around 28
tests.append(make_input([15, 16, 17, 31, 32, 33]))

# 8) Floor boundaries around multiples of 7 (and nearby)
tests.append(make_input([13, 14, 15, 20, 21, 22]))

# 9) Duplicate-heavy batch (tests memoization / repeated queries)
tests.append(make_input([28, 28, 28, 28, 28]))

# 10) Duplicates + mixed key values (7/28/49 repeated)
tests.append(make_input([7, 7, 28, 49, 49]))

# 11) Clean powers / near-powers for long consistent division chains
tests.append(make_input([16, 64, 49, 343]))

# 12) Mixed-factor around 4^a * 7^b and neighbors (112 = 16*7)
tests.append(make_input([111, 112, 113]))

# 13) Knife-edge near producing 6/7/8 after a division step
tests.append(make_input([27, 28, 31, 32]))

# 14) Many small cases in one input (batch handling)
tests.append(make_input(list(range(1, 11))))

# 15) Mixed targeted thresholds and floor boundaries (incl. 55/56/57 region)
tests.append(make_input([6, 7, 8, 27, 28, 29, 34, 48, 49, 50, 55, 56, 57]))

print("Test Cases:")
for i, inp in enumerate(tests, 1):
    print(f"Input {i}:")
    print(inp, end="")
    if i != len(tests):
        print()

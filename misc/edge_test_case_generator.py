
def build_input(nums):
    return str(len(nums)) + "\n" + "\n".join(map(str, nums)) + "\n"

cases = []

# 1) Minimum n values (all unsplittable)
cases.append(build_input([1, 2, 3, 4, 5, 6]))

# 2) Around the activation threshold x >= 7 (off-by-one)
cases.append(build_input([6, 7, 8]))

# 3) Quarter-Press child just becomes splittable at x=28
cases.append(build_input([27, 28, 29]))

# 4) Heptic Loom child just becomes splittable at x=49
cases.append(build_input([48, 49, 50]))

# 5) Multiple small floor-boundaries around 4k and 7k
cases.append(build_input([15, 16, 17, 20, 21, 22, 27, 28]))

# 6) Pure powers of 7 (deep repeated behavior)
cases.append(build_input([7**k for k in range(1, 7)]))  # 7^1..7^6

# 7) Near powers of 7 (floor boundary +1/-1 effects)
cases.append(build_input([48, 49, 50, 342, 343, 344]))

# 8) Powers of 4 and neighbors (including <7 and boundary at 16)
cases.append(build_input([4, 5, 6, 7, 15, 16, 17]))

# 9) Larger-scale floor boundaries (4k±1 and 7k±1 style)
cases.append(build_input([31, 32, 33, 55, 56, 57, 195, 196, 197, 391]))

# 10) Very large: n = 7^21 (maximal depth-ish under 1e18)
cases.append(build_input([7**21]))

# 11) Very large: n = 7^21 - 1 (knife-edge flooring)
cases.append(build_input([7**21 - 1]))

# 12) Maximum n boundary region near 1e18
cases.append(build_input([10**18 - 2, 10**18 - 1, 10**18]))

# 13) Mixed-factor values near 4^a * 7^b (encourages mixed strategies), with neighbors
n1 = (4**10) * (7**10)
n2 = (4**20) * (7**5)
n3 = (4**15) * (7**8)
cases.append(build_input([n1 - 1, n1, n1 + 1, n2, n3]))

# 14) Max t stress + duplicates (tests caching/state + IO performance)
# 5000 times 28 and 5000 times 49
cases.append(build_input([28] * 5000 + [49] * 5000))

# 15) Mixed batch, unsorted with duplicates and some huge values (order/caching robustness)
mixed = [
    1, 7, 6, 8, 28, 27, 29, 49, 48, 50,
    55, 56, 57, 63, 64, 65, 195, 196, 197, 343,
    10**12, 10**12 + 1, 10**12 - 1,
    7**15, 7**15 - 1, 7**15 + 1,
    10**18, 10**18 - 1, 10**18 - 2, 10**18
]
cases.append(build_input(mixed))

print("Test Cases:")
for i, s in enumerate(cases, 1):
    print(f"Input {i}:")
    print(s, end="" if s.endswith("\n") else "\n")
    if i != len(cases):
        print()

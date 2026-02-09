
import random

MAXN = 10**18

def format_input(ns):
    return str(len(ns)) + "\n" + "\n".join(map(str, ns))

def clamp_vals(vals):
    return [v for v in vals if 1 <= v <= MAXN]

def repeat_to_length(base, L):
    if not base:
        raise ValueError("Base list is empty")
    out = []
    i = 0
    while len(out) < L:
        out.append(base[i % len(base)])
        i += 1
    return out

# Input 1: Max n repeated (duplicates, overflow in C/O, caching)
ns1 = [MAXN] * 10000

# Input 2: Near-maximum descending by 1 (off-by-one floors at top end, large t)
ns2 = [MAXN - i for i in range(10000)]

# Input 3: Large boundary values around multiples of 4, 7, and 28 near 1e18
m4 = (MAXN // 4) * 4
m7 = (MAXN // 7) * 7
m28 = (MAXN // 28) * 28
pattern3 = []
for base in (m4, m7, m28):
    for d in (-3, -2, -1, 0, 1, 2, 3):
        v = base + d
        if 1 <= v <= MAXN:
            pattern3.append(v)
pattern3 += clamp_vals([MAXN - 27, MAXN - 28, MAXN - 48, MAXN - 49, MAXN - 50])
ns3 = repeat_to_length(pattern3, 10000)

# Input 4: Powers of 4 and 7 (and +/-1) near limit, repeated to large t
vals4 = []
p = 1
for _ in range(1, 100):
    p *= 4
    if p > MAXN:
        break
    vals4 += [p - 1, p, p + 1]
q = 1
for _ in range(1, 100):
    q *= 7
    if q > MAXN:
        break
    vals4 += [q - 1, q, q + 1]
vals4 = clamp_vals(vals4)
vals4.sort(reverse=True)
ns4 = repeat_to_length(vals4, 10000)

# Input 5: Mixed-factor values 4^a * 7^b (and neighbors)
vals5 = set()
p4_list = [1]
for _ in range(1, 70):
    nxt = p4_list[-1] * 4
    if nxt > MAXN:
        break
    p4_list.append(nxt)

p7_list = [1]
for _ in range(1, 70):
    nxt = p7_list[-1] * 7
    if nxt > MAXN:
        break
    p7_list.append(nxt)

for p4 in p4_list:
    for p7 in p7_list:
        v = p4 * p7
        if v > MAXN:
            break
        for d in (-1, 0, 1):
            vv = v + d
            if 1 <= vv <= MAXN:
                vals5.add(vv)

vals5 = sorted(vals5, reverse=True)
slice5 = [v for v in vals5 if v >= 10**12][:1500]
if len(slice5) < 1500:
    slice5 = vals5[:1500]
ns5 = repeat_to_length(slice5, 10000)

# Input 6: Knife-edge cascades near 7 after repeated divisions
vals6 = []
pow4 = [1]
while pow4[-1] * 4 <= MAXN:
    pow4.append(pow4[-1] * 4)
pow7 = [1]
while pow7[-1] * 7 <= MAXN:
    pow7.append(pow7[-1] * 7)

for d in [len(pow4) - 1, len(pow4) - 2, len(pow4) // 2, len(pow4) // 3]:
    if d <= 0:
        continue
    base = 7 * pow4[d]
    vals6 += [base + r for r in range(0, 4)]
    base28 = 28 * pow4[d]
    vals6 += [base28 + r for r in range(0, 4)]

for d in [len(pow7) - 1, len(pow7) - 2, len(pow7) // 2, len(pow7) // 3]:
    if d <= 0:
        continue
    base = 7 * pow7[d]
    vals6 += [base + r for r in range(0, 7)]
    base49 = 49 * pow7[d]
    vals6 += [base49 + r for r in range(0, 7)]

vals6 = clamp_vals(vals6)
vals6u = sorted(set(vals6), reverse=True)
ns6 = repeat_to_length(vals6u, 10000)

# Input 7: Random skewed large distribution around powers (stress)
random.seed(0)
pow4_upto = pow4[:]  # reuse computed lists
pow7_upto = pow7[:]

ns7 = []
for _ in range(10000):
    if random.random() < 0.7:
        base = random.choice(pow7_upto[1:])  # exclude 1 most of the time
    else:
        base = random.choice(pow4_upto[1:])
    maxmul = MAXN // base
    mul = random.randint(1, min(6, maxmul))
    off = random.randint(-6, 6)
    n = base * mul + off
    if n < 1:
        n = 1
    if n > MAXN:
        n = MAXN
    ns7.append(n)

# Input 8: Same idea as Input 7 but sorted descending
ns8 = sorted(ns7, reverse=True)

# Input 9: Scaled threshold band [27..50] at large scale (forces 28/49 boundary effects)
vals9 = []
scale4 = 4**27          # ~1.8e16 (50*scale4 ~9e17)
scale7 = 7**19          # ~1.14e16 (50*scale7 ~5.7e17)
for k in range(27, 51):
    base = k * scale4
    for r in (-2, -1, 0, 1, 2):
        vals9.append(base + r)
for k in range(27, 51):
    base = k * scale7
    for r in (-3, -2, -1, 0, 1, 2, 3):
        vals9.append(base + r)

vals9 = clamp_vals(vals9)
vals9.sort(reverse=True)
ns9 = repeat_to_length(vals9, 10000)

# Input 10: Mixed extremes in one file: include small boundaries + lots of huge tricky values
small_boundaries = list(range(1, 61))
huge_mix = []
huge_mix += [MAXN - i for i in range(0, 5000, 7)]
huge_mix += vals4[:200]
huge_mix += slice5[:300]
huge_mix += vals9[:300]
huge_mix = clamp_vals(huge_mix)
random.seed(1)
random.shuffle(huge_mix)
ns10 = repeat_to_length(small_boundaries + huge_mix, 10000)

inputs = [ns1, ns2, ns3, ns4, ns5, ns6, ns7, ns8, ns9, ns10]

print("**Test Cases: **")
for i, ns in enumerate(inputs, 1):
    print(f"Input {i}:")
    print(format_input(ns))
    if i != len(inputs):
        print()

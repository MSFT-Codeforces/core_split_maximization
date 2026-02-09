**Core Split Maximization**

Time Limit: **4 seconds**

Memory Limit: **32 MB**

You are given a single core with energy $n$. You may apply the following procedure any number of times (possibly zero):

Choose one existing core with energy $x$ such that $x \ge 7$, then apply exactly one of the machines below (this counts as one activation):

1. **Quarter-Press**: remove the chosen core and create $2$ new cores, each with energy
   $$\left\lfloor \frac{x}{4} \right\rfloor$$
2. **Heptic Loom**: remove the chosen core and create $3$ new cores, each with energy
   $$\left\lfloor \frac{x}{7} \right\rfloor$$

You may stop at any time; the multiset of cores you have then is the final result.

For each test case, output two integers:

- $C$: the maximum possible number of cores you can end with.
- $O$: among all ways that achieve this maximum $C$, the minimum possible number of activations.

It is guaranteed that this tie-break makes the answer unique.

**Input Format:-**

The first line contains an integer $t$ $(1 \le t \le 10^4)$ — the number of test cases.  
Each of the next $t$ lines contains one integer $n$.

**Output Format:-**

For each test case, print two integers $C$ and $O$ on one line.

**Constraints:-**

- $1 \le t \le 10^4$
- $1 \le n \le 10^{18}$
**Examples:-**
 - **Input:**
```
10
1
2
3
4
5
6
7
8
9
10
```

 - **Output:**
```
1 0
1 0
1 0
1 0
1 0
1 0
3 1
3 1
3 1
3 1
```

 - **Input:**
```
13
6
7
8
27
28
29
34
48
49
50
55
56
57
```

 - **Output:**
```
1 0
3 1
3 1
3 1
6 3
6 3
6 3
6 3
9 4
9 4
9 4
9 4
9 4
```

**Note:-**
In the first example, for $n=1,2,3,4,5,6$ we cannot activate any machine because the rule requires $x \ge 7$, so we stop immediately and get $C=1$ core with $O=0$ activations.

In the first example, for $n=7$ we can apply **Heptic Loom** once:
$$7 \rightarrow 3 \text{ cores of energy } \left\lfloor \frac{7}{7} \right\rfloor = 1,$$
so $C=3$ and $O=1$ (no further split is possible since $1<7$).

In the first example, for $n=8,9,10$ the best is still one **Heptic Loom** activation:
$$n \rightarrow 3 \text{ cores of energy } \left\lfloor \frac{n}{7} \right\rfloor = 1,$$
hence $C=3$ and $O=1$.

In the first example, for $n=6$ again no activation is possible, so $C=1$ and $O=0$.

In the first example, for $n=7$ one **Heptic Loom** activation gives $3$ cores of energy $1$, so $C=3$ and $O=1$.

In the first example, for $n=8$ one **Heptic Loom** activation gives $3$ cores of energy $1$, so $C=3$ and $O=1$.

In the first example, for $n=27$ the best is one **Heptic Loom** activation:
$$27 \rightarrow 3 \text{ cores of energy } \left\lfloor \frac{27}{7} \right\rfloor = 3,$$
so $C=3$ and $O=1$ (and $3<7$, so we must stop).

In the first example, for $n=28$ we can increase the count further by using **Quarter-Press** and then splitting each resulting core:
1. First activation (Quarter-Press):
$$28 \rightarrow 2 \text{ cores of energy } \left\lfloor \frac{28}{4} \right\rfloor = 7.$$
2. Split each $7$ once with Heptic Loom (2 more activations):
$$7 \rightarrow 3 \text{ cores of energy } 1.$$
Total cores $C=2 \cdot 3 = 6$ and activations $O=1+2=3$.

In the first example, for $n=29,34,48$ the same pattern still works because $\left\lfloor \frac{n}{4} \right\rfloor = 7,8,12$ respectively; after one Quarter-Press we get two splittable cores, and splitting each once yields $C=6$ with $O=3$.

In the first example, for $n=49$ one **Heptic Loom** activation produces $3$ cores of energy $7$, and each $7$ can be split once more:
1. First activation (Heptic Loom):
$$49 \rightarrow 3 \text{ cores of energy } \left\lfloor \frac{49}{7} \right\rfloor = 7.$$
2. Split each $7$ once (3 more activations):
$$7 \rightarrow 3 \text{ cores of energy } 1.$$
Thus $C=3 \cdot 3 = 9$ and $O=1+3=4$.

In the first example, for $n=50,55,56,57$ we still have $\left\lfloor \frac{n}{7} \right\rfloor = 7$ or $8$, so performing one Heptic Loom gives three splittable cores, and splitting each once gives the same final result $C=9$ and $O=4$.
# The Math Behind Building an Evolutionary Tree

## The Big Idea

Every living thing descends from common ancestors. When a population splits into two species, each lineage accumulates its own mutations. The longer ago they split, the more their DNA differs.

The key claim is this:

> Compare the same gene across species. First **align** the sequences so that each column holds letters that share an ancestor (dynamic programming). Then measure how different each pair is, correct for hidden mutations, and **join** the closest pairs repeatedly to build a tree.

---

## Step 1: Choosing Sequences

Pick a gene that every species in your group has, that changes at a useful rate:

| Gene                      | Good for                                |
|---------------------------|-----------------------------------------|
| Cytochrome b, COI (mitochondrial) | Closely related animals (genera, species) |
| 16S rRNA                  | Bacteria                                |
| 18S rRNA                  | Distant eukaryotes                      |

Download from NCBI GenBank with Biopython's `Entrez.efetch`. Include an **outgroup**, a species known to be outside the group, to root the tree.

---

## Step 2: Pairwise Alignment, Needleman-Wunsch

Sequences differ by substitutions (one letter for another) and by insertions or deletions (**indels**). An alignment inserts gaps so that related positions line up:

```
ACGT-TGCA
AC-TATGCA
```

Score each alignment:

```
score = sum of  s(a, b)  over aligned pairs  +  gap penalties
```

with, for example, `s(match) = +1`, `s(mismatch) = -1`, `gap = -2`.

There are exponentially many alignments, but **dynamic programming** finds the best one in `O(n m)` time. Define `F(i, j)` = best score aligning the first `i` letters of `x` with the first `j` letters of `y`:

```
F(0, 0) = 0
F(i, 0) = i * gap,     F(0, j) = j * gap

F(i, j) = max( F(i-1, j-1) + s(x_i, y_j),     match or mismatch
               F(i-1, j)   + gap,              gap in y
               F(i, j-1)   + gap )             gap in x
```

Fill the table row by row, recording which option won. The best score is `F(n, m)`. **Traceback** from the bottom-right corner following the recorded choices recovers the alignment.

Real aligners use **affine gaps** (a cost to open a gap and a smaller cost to extend it), since one long indel is more likely than many short ones. Gotoh's algorithm does this with three tables.

For more than two sequences, **progressive alignment** (Clustal, MAFFT) aligns the most similar pairs first and adds the others one by one.

---

## Step 3: Distances

From the aligned sequences, the **p-distance** is the fraction of sites that differ (ignoring gaps):

```
p = (number of differing sites) / (number of compared sites)
```

But `p` underestimates how many mutations happened. If a site mutated A to G and later G to A, we see no difference. As time increases, `p` saturates at 0.75 (random DNA matches 1 in 4 letters).

The **Jukes-Cantor** correction assumes all substitutions are equally likely:

```
d = -(3/4) * ln(1 - (4/3) * p)
```

`d` is the estimated number of substitutions per site. For small `p`, `d ≈ p`. As `p → 0.75`, `d → ∞`.

The **Kimura 2-parameter** model separates transitions (A↔G, C↔T, more common) from transversions:

```
d = -(1/2) ln(1 - 2P - Q) - (1/4) ln(1 - 2Q)
```

with `P` = fraction of transitions and `Q` = fraction of transversions.

---

## Step 4: Building the Tree, Neighbour Joining

Given a distance matrix `D` for `n` taxa, **neighbour joining** (Saitou and Nei 1987) repeatedly joins the pair that is closest after correcting for how far each is from everyone else:

```
r_i = sum over k of D(i, k)

Q(i, j) = (n - 2) * D(i, j) - r_i - r_j
```

1. Find the pair `(i, j)` with the smallest `Q(i, j)`.
2. Join them into a new node `u`. Branch lengths:

```
L(i, u) = D(i, j)/2 + (r_i - r_j) / (2 (n - 2))
L(j, u) = D(i, j) - L(i, u)
```

3. Distance from `u` to every other taxon `k`:

```
D(u, k) = (D(i, k) + D(j, k) - D(i, j)) / 2
```

4. Replace `i` and `j` with `u`, decrease `n` by 1, repeat until three nodes remain, then join them.

Unlike a simple "join the two closest" rule (UPGMA), NJ does not assume all lineages evolve at the same rate.

---

## Step 5: How Confident Is the Tree?

**Bootstrap**: resample alignment columns with replacement to make a new alignment of the same length, rebuild the tree, repeat 100 to 1,000 times. For each branch in the original tree, report the percentage of bootstrap trees that contain the same split. Values above 70% are usually taken as well supported.

More powerful methods use **maximum likelihood** (RAxML, IQ-TREE): search over tree shapes for the one that maximises the probability of the alignment under a substitution model. NJ is a fast first answer and a good starting tree for ML.

---

## Why Different Genes Can Give Different Trees

Each gene has its own history. In fast successive speciation, an ancestral population may carry several gene variants, and which variant ends up in each descendant species is partly random (**incomplete lineage sorting**). Genes can also jump between species by hybridization or, in bacteria, horizontal transfer. About 30% of human genes are more similar to gorillas than to chimpanzees, even though the species tree puts humans and chimps together.

---

## What the Analysis Cannot Capture

| Limitation              | Why                                                  |
|-------------------------|------------------------------------------------------|
| Alignment errors        | Bad alignment produces wrong distances               |
| Rate variation          | Some sites mutate much faster; Jukes-Cantor ignores it |
| Long-branch attraction  | Fast-evolving lineages are pulled together falsely  |
| Gene tree vs species tree | One gene may not match the species history         |

---

## The One-Line Summary

**Line them up, count the differences, join the neighbours.** Dynamic programming aligns the sequences, a substitution model corrects the distances, and neighbour joining assembles the tree.

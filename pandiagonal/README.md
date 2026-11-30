# The consecutive pandiagonal question, order nine

Peter Kogel expressed interest in whether a 9×9 square of consecutive ten-digit pandigital integers can have the same pandigital sum on every row, column and wrapped diagonal. The 36 lines belong to the four directions indexed by row, column, column minus row, and column plus row modulo 9. [Original problem](https://primepuzzles.net/puzzles/puzz_849.htm)

**Only three line sums survive a necessary arithmetic condition. Two of these are translates, leaving two entry sets to investigate. Their existence is open in this note.**

| Candidate sum | Window starts | Relationship |
|---:|---:|---|
| 9,508,174,632 | 1,056,428,973 | First representative |
| 9,581,074,632 | 1,064,528,973 | Add 8,100,000 to each of the 81 entries of the first |
| 9,758,460,231 | 1,084,256,397 | Second representative |

## A necessary divisibility condition

Let an integer pandiagonal square of order 9 have line sum $S$. Weight each line of each family by the square of its index modulo 9. Writing $a_{rc}$ for a cell, summing $(r+c)^2+(r-c)^2=2r^2+2c^2$ against $a_{rc}$ and gathering terms along lines gives

$$2S\sum_{j=0}^8 j^2\equiv4S\sum_{j=0}^8j^2\pmod9.$$

Here $\sum j^2=204$, so $3\mid S$. The original entries are all divisible by 9 because their digits sum to 45. Dividing every entry by 9 shows that the original line sum must be divisible by **27**.

The full enumeration gives 14 candidate windows on the basis of their total alone. Four fail the single-row bounds explained in the ordinary-square repository. Seven of the ten others fail the condition above. The script checks the four bounds and verifies the entrywise translation of the two surviving instances. [Ordinary-square classification](../README.md)

The factor 3 in the general integer lemma is sharp. On the torus put a 1 where $c-2r$ belongs to $\{0,1,2\}$ and 0 elsewhere. Rows, columns, and lines of constant $c-r$ each have three ones because the relevant coefficients 1 and 2 are units. A line of constant $c+r=k$ has $c-2r=k-3r$, which visits the three residues in the class of $k$ modulo 3 three times each. Exactly one of those residues belongs to $\{0,1,2\}$. Its line sum is therefore 3 as well.

## Other restrictions and tested constructions

* The nine cells in **each** of the nine coordinate-residue classes $(r\bmod 3,c\bmod 3)$ must sum to $S$. Aggregate all entries into a 3×3 table by residue classes. Each of its twelve lines has sum $3S$. The four lines through any cell with value $b$ cover it four times and every other cell once. Thus $12S=9S+3b$ and $b=S$.
* Neither surviving entry set is a Cartesian direct sum $A+B$ with dimensions $3\times27$ or $9\times9$. Subtract the minimum of each factor and the minimum of the entry set. Given partially constructed factors, the smallest uncovered element $x$ must itself belong to one of the factors in any completion. All smaller remaining factor elements are ruled out by uniqueness: if $z<x$ belonged to a factor, the representation $z+0$ must be its already-covered representation. Thus a decomposition of $x$ with two positive summands would already have covered $x$. Branch on adding $x$ to either factor and reject collisions or out-of-set sums. This also covers real-valued component labels, since after shifting, their differences from each factor's minimum must be integer differences of entries.
* A partition into 27 equal-sum triples would require each triple to sum to $S/3$. The first representative permits 33 such triples involving 54 distinct entries. The second permits 12 triples involving 26 entries. Neither partition exists.
* None of the three ordinary-square CSV witnesses in the sibling repository can acquire even one full diagonal family by arbitrary row and column permutations. A row/column reorder maps the nine parallel wrapped diagonals to $p,p\rho,\ldots,p\rho^8$ for a 9-cycle $\rho$ on the rows. We enumerate all sum-correct transversals, then try all choices for $p$ and $p\rho$, counting cyclic packs. The three witnesses have respectively 10, 10, and 29 target transversals, each with zero cyclic packs.
* Suppose each entry $v_i$ is given a label $f_i$ and every allowable nine-subset has the same label sum $T$. Over the rationals every such labeling is affine in the entries. To certify it, take the matrix whose row for each allowable subset consists of its 81 incidence indicators followed by $-1$. The script finds 80 independent rows modulo 3, so its rational rank is at least 80. Constant labels and labels $(v_i-v_0)/9$ are independent solutions over the rationals, so rank is exactly 80 and they span its kernel. They also span the kernel modulo 3, since the normalized entries take multiple residues. This constrains arguments based solely on individual target-sum subsets. It leaves room for conditions involving their placement or simultaneous compatibility.

## Reproduce

Run `python pandiagonal/screen.py` from the repository root. It uses Python's standard library and reads the three stored ordinary-square witnesses only for the row-and-column-reordering test. The randomized rank search uses seed 849 and verifies each accepted row by exact modular elimination.

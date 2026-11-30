# 連続する81個のパンデジタル数で作る9×9魔方陣

0〜9を一度ずつ使う10桁の数を小さい順に並べ、連続する81個を選びます。それらを9×9の盤に置き、すべての行・列・主対角線の和を等しくし、その和にも0〜9を一度ずつ使います。2016年の公開問題 Rivera Puzzle 849 は、この和の最大値と最小値を尋ねました。[出題文と Peter Kogel の盤面](https://primepuzzles.net/puzzles/puzz_849.htm)

**最小は 9,345,821,706、最大は 9,841,537,620 です。条件を満たす和は全部で10種類あります。** 最小を実現する81個は 1,038,295,764 から 1,038,469,275 までです。数の並べ方は、次のリンクでそのまま読めます。[最小値の盤面](consecutive/9345821706.csv) · [全14候補の結果](#complete-classification)

**English.** We settle both questions of Rivera's Puzzle 849 and classify every possible line sum. Peter Kogel supplied the maximum witness in 2016. We construct the minimum and eight intermediate witnesses, and certify impossibility for the four remaining candidate windows.

折り返してつなぐ斜めの線まで同じ和にする「汎対角魔方陣」では、通常の魔方陣で成立する10候補が3候補に絞られます。うち2候補は全マスに同じ定数を加えると一致するため、存在判定が残るのは実質2例です。[証明・残った2例・検算](pandiagonal/README.md)

| 数の選び方 | 9×9での最大の和 | 根拠 |
|---|---:|---|
| 81個を自由に選ぶ | **9,876,543,210** | 下の構成と、10桁の数の上限 |
| パンデジタル数の昇順で連続する81個を使う | **9,841,537,620** | Peter Kogel の2016年の盤面と、全候補の検算 |

連続条件を外すと、9×9のまま和の上限 9,876,543,210 に届きます。その場合、向きを区別すれば少なくとも **131,681,894,400 通り**の盤面が盤の大きさと和の両方で最大になります。[連続条件を外した盤面](square.csv)

## 手元で確かめる

Git と Python 3 があれば次の3行で検証できます。追加パッケージは不要です。

```sh
git clone https://github.com/Crazykimwipe/pandigital-magic-squares.git
cd pandigital-magic-squares
python verify.py
```

プログラムは81個の数の重複と各桁を調べ、行9本・列9本・主対角線2本をすべて足します。その後、連続条件の全候補と Kogel の数の並べ方を照合します。候補の和と両端をすべて表示するには `python windows.py`、使った数字ブロックを再探索するには `python block_search.py` を実行してください。[ブラウザで検証ログを開く](https://github.com/Crazykimwipe/pandigital-magic-squares/actions/workflows/verify.yml)

最小値だけを別実装で確認するには `python verify_minimum.py` を実行してください。すべての該当数の桁和は45なので、10桁の最小のパンデジタル数 1,023,456,789 から9刻みで調べれば一つも漏れません。81個の和を9で割った値が初めてパンデジタルになるのは8,748番目の区間です。次の区間に移るたびに合計は必ず増えるため、ここに実際の盤面があれば最小性が確定します。

## なぜこれ以上大きくならないか

一番小さい10桁のパンデジタル数は 1,023,456,789 です。1行に10個置くと、合計は少なくとも 10,234,567,890 となり、最大のパンデジタル数 9,876,543,210 を超えます。よって盤は最大でも9×9です。以下の構成が両方の上限に達します。

## Construction and proof

Choose the following nine prefixes and nine suffixes. Each prefix permutes the digits 0, 1, 3, 4, 6, 8, and each suffix permutes the other four digits.

```text
H = 103468 103486 103648 103684 103846 104386 108364 108463 148306
L =   2579   2597   2759   2795   2957   2975   5279   5297   5972
```

Their sums are 987,651 and 33,210. Concatenating a prefix with a suffix makes a ten-digit pandigital number. A line using each prefix and each suffix once has sum $10^4\cdot987651+33210=9876543210$.

Index a row by $r=(a,b)$ with row number $3a+b$, and a column by $s=(c,d)$ with column number $3c+d$. The coordinates take values in the field of three elements. Define $J(c,d)=(-d,c)$. For a vector index $(u,v)$ use array index $3u+v$ with residues represented by 0, 1, 2. At position $(r,s)$ place

$$10^4 H[r+Js] + L[r-Js].$$

In a fixed row or column, each index visits all nine values. On the main diagonal the index maps have matrices $I+J$ and $I-J$, each with determinant 2 modulo 3. On the other diagonal $s=(2,2)-r$, so the maps have the same two invertible linear parts up to interchange. Thus all 20 line sums are correct. From a pair of indices we recover $2r$ by addition and $2Js$ by subtraction, proving all 81 cells distinct. Independently permuting the two arrays of labels yields $(9!)^2$ different labeled squares. The nine prefix and nine suffix assignments can be read back from the completed square.

## Consecutive entries and Puzzle 849

Generate permutations of the ten digits in increasing lexicographic order and omit leading zero. This gives every ten-digit pandigital number once in increasing numerical order. Slide a window of length 81 along that stream. If its numbers form a magic square with line sum $M$, their total must equal $9M$. Discard a window unless this quotient is integral and pandigital. Stop when the total exceeds $9\cdot9876543210$. Every later total is larger. The enumeration leaves exactly 14 candidates. The highest is 9,841,537,620, attained by Kogel's published example. The file below encodes his layout by ranks 0 through 80 within the winning window. [Kogel's ranks](kogel-ranks.csv) · [Source and questions Q1–Q2](https://primepuzzles.net/puzzles/puzz_849.htm)

### Complete classification

Every candidate in the following table has either a directly checkable witness or an obstruction. Each linked CSV contains all 81 entries, except the final CSV which gives Kogel's arrangement by rank within the winning window. The classification concerns attainable **line sums**; it does not count all the arrangements with a given sum.

| Candidate line sum | Certificate |
|---:|---|
| **9,345,821,706** | [Minimum square](consecutive/9345821706.csv) |
| 9,356,102,784 | [Square](consecutive/9356102784.csv) |
| 9,416,502,783 | [Square](consecutive/9416502783.csv) |
| 9,431,750,268 | Impossible, $t=79$ below |
| 9,483,275,160 | [Square](consecutive/9483275160.csv) |
| 9,508,174,632 | [Square](consecutive/9508174632.csv) |
| 9,538,024,716 | [Square](consecutive/9538024716.csv) |
| 9,564,027,381 | Impossible, $t=37$ below |
| 9,581,074,632 | [Square](consecutive/9581074632.csv) |
| 9,615,704,382 | [Square](consecutive/9615704382.csv) |
| 9,675,203,148 | Impossible, $t=64$ below |
| 9,758,460,231 | [Square](consecutive/9758460231.csv) |
| 9,802,364,715 | Impossible, $t=1$ below |
| **9,841,537,620** | [Kogel's maximum square, by rank](kogel-ranks.csv) |

To exclude a window, call its first $t$ numbers low and suppose a row contains $k$ of them. The $k$ smallest low entries plus the $9-k$ smallest remaining entries bound that row from below. The corresponding largest entries bound it from above. Apply the test for $k=0,\dots,9$.

| Candidate sum | $t$ | Values of $k$ surviving the bounds | Contradiction across nine rows |
|---:|---:|---|---|
| 9,431,750,268 | 79 | 9 | 81 low entries required |
| 9,564,027,381 | 37 | 3, 4 | At most 36 |
| 9,675,203,148 | 64 | 6, 7 | At most 63 |
| 9,802,364,715 | 1 | 0 | The lowest entry cannot occur |

### Finding a square

The construction splits the problem into three stages. First search for a partition into nine rows with the target sum. Then enumerate candidate columns by choosing one entry from each row. Group choices from the first four rows by sum, and look up the sum needed from the remaining five rows. An exact cover by nine such columns arranges all 81 cells and gives the correct row and column sums.

Finally enumerate permutations $p$ for which the transversal consisting of the cells $(i,p(i))$ has the target sum. Two such permutations $p,q$ can be placed on opposite diagonals precisely when $p^{-1}q$ has one fixed point and four disjoint two-cycles. Indeed, place the fixed row in the middle, the rows of each pair in opposite positions, and order columns by the images under $p$ of the reordered rows. The main diagonal then reads $p$ and the other reads $q$. Necessity follows because opposite row positions induce precisely that reversal permutation.

The checked-in C# search used seed 849. To reproduce the minimum from scratch under the Windows .NET Framework compiler, run the following from the repository root. The program prints the square as CSV and writes its trial number separately to standard error. Other windows can be searched by substituting their first number from `python windows.py`. The independent Python checks use the published witnesses directly. [Search source](search/FindSquare.cs)

```powershell
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /optimize+ /out:FindSquare.exe .\search\FindSquare.cs
.\FindSquare.exe 1038295764 849
```

## Prior work

Rodolfo Kurchan posed questions on the largest possible pandigital line sum and on orders of at least five. Claudio Meller exhibited the maximum sum at order four in 2015. Peter Kogel exhibited order nine with consecutive entries in 2016, identified the largest candidate and mentioned thirteen smaller candidate windows. Our unrestricted construction attains both upper bounds simultaneously at order nine. Our consecutive-window computation provides witnesses for nine of Kogel's thirteen smaller candidates and exclusions for the other four. Searches by puzzle number, exact minimum and window endpoints through November 30, 2026 located no previous minimum square or complete classification. Historical priority remains subject to further evidence. Project initiated by Crazykimwipe, construction and verifiers by OpenAI Codex. [Kurchan, “Magic, Antimagic, and Talisman Squares,” in *A Lifetime of Puzzles*](https://www.routledge.com/A-Lifetime-of-Puzzles/Demaine-Demaine-Rodgers/p/book/9780429107955) · [Meller, entry 1421](https://simplementenumeros.blogspot.com/2015/11/?m=0) · [Kogel's 2016 example](https://primepuzzles.net/puzzles/puzz_849.htm)

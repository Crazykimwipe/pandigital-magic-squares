# 盤の大きさと和が同時に最大のパンデジタル魔方陣

0〜9をちょうど1回ずつ使った10桁の数を81個並べました。どの行・列・主対角線を足しても **9,876,543,210** になります。このルールで作れる最大サイズは **9×9**、最大の和は **9,876,543,210** です。一枚の盤で両方に到達します。[9×9の盤面を見る](square.csv)

| 数の選び方 | 9×9での最大の和 | 根拠 |
|---|---:|---|
| 81個を自由に選ぶ | **9,876,543,210** | 下の構成と、10桁の数の上限 |
| パンデジタル数の昇順で連続する81個を使う | **9,841,537,620** | Peter Kogel の2016年の盤面と、全候補の検算 |

自由に選ぶ場合、少なくとも **131,681,894,400 通り**の盤面が同時最大になります（向きは区別）。連続条件で最大となる盤面の発見者は Kogel です。今回、その最大性を確認する公開問題 Q1 の再現可能な検証器を作り、最小値を求める Q2 では14候補のうち4つを除外しました。Q2 の最小値はこの研究では未確定です。[出題文と Kogel の盤面](https://primepuzzles.net/puzzles/puzz_849.htm)

## 手元で確かめる

Git と Python 3 があれば次の3行で検証できます。追加パッケージは不要です。

```sh
git clone https://github.com/Crazykimwipe/pandigital-magic-squares.git
cd pandigital-magic-squares
python verify.py
```

プログラムは81個の数の重複と各桁を調べ、行9本・列9本・主対角線2本をすべて足します。その後、連続条件の全候補と Kogel の数の並べ方を照合します。候補の和と両端をすべて表示するには `python windows.py`、使った数字ブロックを再探索するには `python block_search.py` を実行してください。[ブラウザで検証ログを開く](https://github.com/Crazykimwipe/pandigital-magic-squares/actions/workflows/verify.yml)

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

For Q2, sort a candidate window, call its first $t$ numbers low, and suppose a row contains $k$ of them. The $k$ smallest low entries plus the $9-k$ smallest remaining entries bound that row from below. The corresponding largest entries bound it from above. Apply the test for $k=0,\dots,9$.

| Candidate sum | $t$ | Values of $k$ surviving the bounds | Contradiction across nine rows |
|---:|---:|---|---|
| 9,431,750,268 | 79 | 9 | 81 low entries required |
| 9,564,027,381 | 37 | 3, 4 | At most 36 |
| 9,675,203,148 | 64 | 6, 7 | At most 63 |
| 9,802,364,715 | 1 | 0 | The lowest entry cannot occur |

## Prior work

Rodolfo Kurchan posed questions on the largest possible pandigital line sum and on orders of at least five. Claudio Meller exhibited the maximum sum at order four in 2015. Peter Kogel exhibited order nine with consecutive entries in 2016, identified the largest candidate and mentioned thirteen smaller candidate windows. Our unrestricted construction attains both upper bounds simultaneously at order nine. Our consecutive-window computation independently confirms Kogel's reported maximum and rules out four smaller windows. A search in English and Spanish did not establish historical priority for the unrestricted joint construction. Project initiated by Crazykimwipe, construction and verifiers by OpenAI Codex. [Kurchan, “Magic, Antimagic, and Talisman Squares,” in *A Lifetime of Puzzles*](https://www.routledge.com/A-Lifetime-of-Puzzles/Demaine-Demaine-Rodgers/p/book/9780429107955) · [Meller, entry 1421](https://simplementenumeros.blogspot.com/2015/11/?m=0) · [Kogel's 2016 example](https://primepuzzles.net/puzzles/puzz_849.htm)

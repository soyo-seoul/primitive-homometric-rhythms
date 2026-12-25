# MUS-002 — Two binary timing patterns with the same interval vector and total local diversity

**[soyo-seoul](https://github.com/soyo-seoul)** · MUS-002 · v1.0.0

## Definitions and scope

A rhythm is a subset of a circle of N integer pulses. The distance between
two onsets is the smaller arc length. H counts unordered distinct pairs at
each distance, d(x) counts the distinct nonzero distances seen from x, D
is the sorted multiset of d(x) over onsets, and DD is their sum. Primitive
means that only the zero translation fixes the set. This note uses exact
counting plus direct checks for the short lengths. It makes no priority claim.

**Result.** The conclusion below holds for every m ≥ 12. The proof for
m ≥ 25 uses a uniform construction. The final section treats 12 through 24.

## Statement

For every integer m ≥ 25 there are two primitive, dihedrally inequivalent
m-onset rhythms on 3m pulses using all three gaps 2, 3, 4. They have equal
interval vectors H and equal sums DD of local distinct-distance counts,
but unequal sorted lists D of these counts. Both even have the same gap histogram.

Choose any finite set J of nonnegative integers containing 0, with
m ≥ 50 max(J) + 25. The choice J = {0} works throughout. Set

    P = {0,1,3,6,7,8,12}      Q = {0,1,5,6,7,9,12}
    S(U) = {25j + u : j in J, u in U}
    A(U) = {3i + 1_{S(U)}(i) : 0 ≤ i < m}   in Z/(3m).

In musical terms, start with one onset per three pulses and delay selected
onsets by one pulse. Compare A(P) and A(Q).

## Proof

**Gaps and primitivity.** Write b_i for the binary delay. The gap after i is
3 + b_{i+1} − b_i with indices modulo m. Each copy of either seed has four
runs of ones, separated from other copies by zeros. Thus gaps 2 and 4 occur
4·card(J) times each and gap 3 occurs m−8·card(J) times. Since |J|≤max(J)+1,
m−8·card(J)≥42 max(J)+17>0 and 0<7|J|<m. In general the numbers of
2s and 4s are each T(1)/2, so the gap histogram is forced by H in this
class. Here T(1) counts adjacent unequal bits, as defined below. A translation preserving the
onsets must preserve the two occupied residue classes {0,1} modulo 3,
so is divisible by 3. It therefore induces a period of S(U) modulo m.
The largest element L = 25 max(J)+12 satisfies 2L < m. The wrap gap
m−L is the unique largest gap of S(U). A preserving translation fixes its
endpoint, hence is zero.

**Homometry.** The positive integer differences of each seed have the
following multiplicities for differences 1 through 12, by listing 21 pairs.

    3 2 2 2 3 3 2 1 1 0 1 1

For a second verification, the generating polynomials of P and Q are
(1−x²+x³) B(x) and (1−x²+x³) x⁹ B(1/x), where
B(x)=1+x+x²+x³+x⁷+x⁸+x⁹. Reversing a factor preserves the product
of the polynomial with its reciprocal. This is a classical homometry
mechanism. For the direct-sum version used in the nine-delay construction
see Averkov and Langfeld, Proposition 1.1 and Remark 3.1
(https://arxiv.org/abs/1412.7676).

Including zero and negatives, the ordered difference counts still agree.
Every ordered difference in S(U) is 25(j−k)+(u−v), counted by independently
choosing the two ordered pairs. Reduction modulo m thus preserves equality.
For each lag r let C(r) count i with b_i=b_{i+r}=1. These counts agree.
With w=7|J|, the ordered bit-pair counts 11, 10, 01, 00 at r are
C(r), w−C(r), w−C(r), m−2w+C(r). The directed onset difference is
3r+b_{i+r}−b_i modulo 3m. Hence directed difference histograms agree.
Discard the diagonal r=0. Fold each directed pair to its shortest
distance and halve the resulting counts, including at the antipode where
each unordered pair contributes two directed pairs at that one residue.

**A binary identity for DD.** At a fixed onset, each nonzero shortest distance
occurs once or twice. A repeated distance corresponds exactly to an unordered
pair of distinct other onsets symmetric about the center. Thus its local
count is m−1 minus the number of those pairs. An antipodal singleton
contributes no such pair.

The symmetry equation modulo 3 implies both endpoints have the center's
bit, since the only residues used are 0 and 1. Dividing out 3 then gives
indices i−r and i+r around i modulo m. Use 1 ≤ r ≤ floor((m−1)/2)
to count each pair once. For any binary triple the all-equal indicator
equals one minus half the number of unequal pairs in the triple.
Let T(r)=2(w−C(r)), the number of transitions at lag r. Summing over i
counts m−T(r)−T(2r)/2 monochromatic triples for that r. Consequently

    DD = m(m−1) − sum_{1 ≤ r ≤ floor((m−1)/2)} [m−T(r)−T(2r)/2].

This part holds for any binary delay pattern of fixed length. In fact H determines DD within this class. The directed difference count at 3r is m−T(r). For nonzero r it is the corresponding H entry doubled only at the antipode, and T(0)=0. This proves
equality of DD for our pair without assuming equal numbers of progressions
among the delayed indices alone.

**Closed forms and their provenance.** For odd m, doubling permutes the
residues, so the sum of T(2r) over the half-range is w(m−w), just as
for T(r). This gives

    DD = [m(m−1)+3w(m−w)]/2.

This also follows from Cameron, Cilleruelo and Serra, Theorem 1.1
(https://ems.press/content/serial-article-files/38197), applied to
x+y−2z=0. The monochromatic ordered count is
[w³+(m−w)³]/m. Subtract m constant triples and halve for the unordered
endpoints at a specified center. Even when 3 divides m, a triple with
several possible centers is counted once per center, as required here.
The binary indicator itself is equivalent to the polynomial in section 4
of Sjöland (https://arxiv.org/abs/1408.1058).

For even m=2h, let w0 and w1 count delayed even and odd indices.
The sum of all T(r) is 2w(m−w). Removing T(0) and T(h) and pairing
opposite lags gives w(m−w)−T(h)/2 over 1 to h−1. The lags 2r
there run once through all nonzero even residues, so their total
transition count is twice the number of unlike unordered pairs within
the same parity class. Consequently

    DD = mh + w(m−w) − T(h)/2 + w0(h−w0) + w1(h−w1).

For the nine-delay construction below, w=9. When m is even and at least
26, h>12, so T(h)=18 and the parity counts are 4 and 5 in either order.
Its DD is m(m+27)/2−131 for even m ≥ 26 and (m−1)(m+27)/2−108
for odd m ≥ 25. No closed form from this paragraph is needed for the
short-length tests.

**Separation.** Count entries equal to m−1 in D. Here m ≥ 50|J|−25, so ceil(m/2)>7|J|+1. An undelayed center cannot
attain m−1 because m−w−1 > floor(m/2) undelayed neighbors have at most
floor(m/2) distinct distances. For a delayed center maximality means no
nontrivial symmetric pair within S(U). Such a congruence is an integer
equality since 2L<m. The equation

    25(j_1+j_2−2j) + (u_1+u_2−2u) = 0

splits into two equations because the absolute seed term is at most 24.
A center is free of nontrivial pairs exactly when both its coordinates are
free of them. Indeed a nontrivial pair in either coordinate lifts with the
other coordinate held constant. In increasing seed order the pair counts are

    P    0 0 1 1 1 0 0
    Q    0 0 1 2 1 1 0

Let z(J) count the pair-free indices in J. It is positive since 0 is one.
The multiplicities of m−1 are therefore **4z(J) and 3z(J)**. This proves
D differs, excluding rotation and reflection because both preserve D.

## Consequences and checks

* J={0}, m=25 gives N=75, DD=489. The counts for distance diversity 24
  are four versus three. This starting length is sufficient, not minimal.
* For J={0,...,k−1} and m=50k, the proportions of gaps 2 and 4 are both
  4/50 even as k grows. The result need not dilute the irregular gaps.
* For J consisting of all integers with h ternary digits in {0,1}, no
  nontrivial symmetric pair occurs since adding two such numbers is
  carry-free. Thus z(J)=2^h and the discrepancy in maximal entries is unbounded.
* Run python rhythms.py for independent direct shortest-distance checks.
  The proof uses no finite upper bound on m. No publication priority is claimed.

## Cyclic blocks with bounded constant runs

To avoid a growing run of gap 3, take any odd q ≥ 3, m = 25q, and a
nonempty subset J of Z/q with no translational period. Use the same
formula for S with representatives 0 to q−1, dropping the earlier size
restriction on m. The gap, H and DD arguments are unchanged. A period of
S reduces modulo 25 to a period of U. Since U has seven elements and 7
is coprime to 25, that period must be zero modulo 25. The resulting shift
of blocks would be a period of J, proving primitivity.

For a delayed center (j,u), let R_J(j) count ordered block pairs with
sum 2j modulo q, including (j,j), and define R_U(u) using integer sums.
Since |u_1+u_2−2u| ≤ 24, reduction modulo 25 splits the two equations.
There are R_J(j) R_U(u) ordered symmetric pairs including the center.
Only the center is diagonal because m is odd. Local diversity is therefore

    m−1 − (R_J(j) R_U(u) − 1)/2.

Write a = min over j in J of R_J(j), and b for its multiplicity on J. All minima of R_U likewise range over u in U. Both seeds have minimum
R_U = 1 with multiplicities four and three. The maximum among delayed
centers is m−1−(a−1)/2, at least m−1−(q−1)/2 since a ≤ q.
Undelayed centers have at most floor(m/2)+7|J| distinct distances,
strictly smaller. Thus the global maximum has multiplicities 4b and 3b.

In particular take J = Z/q minus {0}. Its unique missing block rules out
a period. For each j in J, R_J(j)=q−2 since the two forbidden ordered
pairs are (0,2j) and (2j,0). The discrepancy in multiplicities is q−1.
The largest separation of consecutive delayed indices is 50−12=38.
There are at most 37 consecutive undelayed indices and at most three
consecutive delayed ones. Hence at most 36 consecutive gaps of size 3
occur, independent of q. No two gaps of size 2 can be consecutive, and
likewise for size 4. The same bound holds whenever J has no two adjacent
missing blocks, enabling irregular arrangements.


## Short lengths and the independent nine-delay construction

Combining the proof with small witnesses gives existence at every N=3m
for m≥12. For 18≤m≤24 use the seeds independently supplied by Gemini
and Claude. These are {0,1,3}+{0,4,9} and {0,1,3}+{0,5,9}.
The ordered difference counts agree because the second summands are
reflections and the sums are direct. For m≥25 this also gives a second
general construction. The nine delayed centers have respectively five
and three centers with no symmetric pair by direct inspection, while the
undelayed centers have local count at most floor(m/2)+9 < m−1.
For the seven smaller m from 18 to 24, direct tests in verify.py
give multiplicities of the specific value m−1 (zero if absent) (4,0),(1,0),(3,0),(3,1),(4,2),(4,2),(5,3).
The wrap gap m−12 exceeds every internal seed gap for these m.

For 12 through 17, small.py supplies these delay sets. verify.py reads these exact rows and checks all properties without a search.

|m|First|Second|DD|
|---:|---|---|---:|
|12|0,1,3,5,6|0,1,2,7,10|121|
|13|0,1,2,4,5,8|0,1,2,3,6,10|141|
|14|0,1,2,5,7|0,1,2,4,9|162|
|15|0,1,2,4,5,7|0,1,2,3,6,13|186|
|16|0,2,6,8|0,2,4,10|190|
|17|0,1,2,6,7,9|0,1,2,3,8,12|235|

Here are full D distributions for these six rows. Each (d,count) records
one local diversity and its frequency. Compute each d at a center i by
starting at m−1 and subtracting one for each r=1,...,floor((m−1)/2)
with the bits at i−r, i, i+r all equal, modulo m.

|m |First D|Second D|
|---|---|---|
| 12 |(8,1) (9,1) (10,6) (11,4)|(9,2) (10,7) (11,3)|
| 13 |(10,3) (11,9) (12,1)|(9,1) (11,12)|
| 14 |(10,1) (11,8) (12,1) (13,4)|(10,1) (11,6) (12,5) (13,2)|
| 15 |(11,4) (12,4) (13,4) (14,3)|(11,2) (12,7) (13,4) (14,2)|
| 16 |(10,2) (11,10) (15,4)|(11,12) (14,2) (15,2)|
| 17 |(12,3) (13,7) (14,1) (15,2) (16,4)|(11,1) (13,10) (15,2) (16,4)|

At m=17 both have four entries equal to 16, but only the second
contains 11. At m=18,19,20 the pigeonhole argument alone does not
exclude undelayed maxima. The finite tests check both types of center.
For a hand check of H compare the sorted lists of all forward differences
between distinct delay indices modulo m. This determines C and hence H.
Primitivity follows by comparing the binary word with its shifts by proper
divisors of m. Both residues are occupied.

These are sufficient witnesses. This extension does not require a negative
search at any smaller size.

## Scope of the counting question (restricted corollary)

The cyclic construction also bounds the number of genuinely different
pairs without claiming a count of all solutions. For a fixed odd prime q,
all 2^q−2 nonempty proper choices of J are primitive, with q rotations
per orbit. Two resulting rhythms can agree up to rotation or reflection
only for the same seed and block sets related by rotation. Indeed the
occupied residues are 0 and 1 modulo 3. A reflection preserving this
support must swap them, impossible as class 0 is always larger. A
translation must be divisible by 3, inducing a translation on the block
indices and offsets. Modulo 25 the seed sets each have the same unique
largest gap from 12 to 0. A translation carrying either seed to either
must fix 0, so the seed stays the same and the translation on the
delay indices is a multiple of 25. Conversely rotating J simply rotates
the rhythm. Thus this subfamily contains exactly (2^q−2)/q distinct
unordered pairs of dihedral classes on 75q pulses.

If J contains every even representative in 0,...,q−1 and omits at least
one odd representative, no consecutive blocks are missing. At least
ceil((2^((q−1)/2)−1)/q) different pairs therefore satisfy the uniform
run bound as well. This is only a lower bound on the full problem.

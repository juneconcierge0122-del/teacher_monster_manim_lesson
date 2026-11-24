"""advcalc E92 -- chapter 8, sections 3 and 4 (book pp. 324-328): rectangles and
paved sets, and why the axioms already fix mu on a rectangle.

Section 3 is combinatorics about one shape.  A rectangle here is half-open,
a <= x < b in every coordinate, and that choice is the whole reason the section
works: half-open translates of a cube tile space with no overlap and no gap,
where closed ones would share faces and open ones would leave them bare.  Three
facts follow almost immediately -- the intersection of two rectangles is a
rectangle, the difference of two is a finite disjoint union of rectangles, and
any rectangle is a finite disjoint union of arbitrarily small ones -- and
together they say that finite unions of rectangles form a class satisfying the
axioms D1 to D3, the smallest one that does.

Section 4 then shows mu was never free on a rectangle.  Axiom mu4 gives the
unit cube, Lemma 3.1 with mu2 and mu3 halves it down to any dyadic cube, and
squeezing an arbitrary rectangle between the dyadic cubes it contains and the
dyadic cubes that cover it pins mu to the product of the side lengths, with no
choice left anywhere.

The rectangle squeezed here has corners with odd denominators -- 69 and 115 --
so no dyadic refinement ever lands on them exactly and the inner and outer
counts are always strictly apart.  Had the corners been dyadic the two bounds
would coincide at some finite r and the limit would prove nothing about the
general case.  Everything is exact rational arithmetic.

The counts are computed twice.  The formula route takes the integer part of
c times two to the r and multiplies.  The enumeration route builds the actual
dyadic cubes, tests each one for containment in the rectangle or for meeting
it, and counts what passes -- no floors, no products.  They are compared for
every r small enough to enumerate.
"""
import itertools
import math
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import (ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN)
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import (PavingArt, TOPY, UNIT, WIN, area, carve,
                                                  cut_out, disjoint, fr, inter, inside,
                                                  minus, mu, mu_cells, shift)
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

FS_TAG = 17
PANEL_X, PANEL_W = 3.55, 5.20
N = 2                                       # the plane, so the figures can be drawn


def ms(v, spec=".0f"):
 """A number as it should read on screen: a real minus sign, not a hyphen."""
 if v == 0:
  v = 0.0
 return format(v, spec).replace("-", "−")


# ── beat 0: half-open is what makes translates tile ─────────────────
TILES = [shift([UNIT], (Q(i), Q(j)))[0] for i in range(3) for j in range(3)]
assert disjoint(TILES), "half-open translates of the cube overlap nowhere"
assert mu(TILES) == 9 == mu_cells(TILES), "and leave no gap: nine cubes, area nine"
BIG = ((Q(0), Q(0)), (Q(3), Q(3)))
assert not cut_out([BIG], TILES), "they cover the big square exactly"
CORNER = (Q(1), Q(1))                       # a point in exactly one of the nine
OWNERS = [k for k, r in enumerate(TILES) if inside(CORNER, r)]
assert len(OWNERS) == 1, "a shared corner belongs to exactly one tile, not four"

# ── beat 1: (3.2) and (3.3) ─────────────────────────────────────────
R1 = ((Q(1, 2), Q(1, 4)), (Q(5, 2), Q(7, 4)))
R2 = ((Q(3, 2), Q(3, 4)), (Q(7, 2), Q(9, 4)))
R3 = inter(R1, R2)
assert R3 == ((Q(3, 2), Q(3, 4)), (Q(5, 2), Q(7, 4))), "(3.3) spelled out on this pair"
EMPTY = inter(R1, shift([R1], (Q(5), Q(0)))[0])
assert area(EMPTY) == 0, "(3.2): a crossed-over pair gives the empty rectangle"
# the formula checked against membership, which knows nothing about max and min
_g = carve([R1, R2])
INT_ERR = sum(1 for c in _g
              for p in [tuple((x + y) / 2 for x, y in zip(*c))]
              if (inside(p, R1) and inside(p, R2)) != inside(p, R3))
assert INT_ERR == 0, "(3.3) agrees with membership on every cell of the refinement"

# ── beat 2: the difference, as a disjoint union (Fig. 8.2) ──────────
DIFF = minus(R1, R2)
assert disjoint(DIFF), "the slabs peeled off are pairwise disjoint"
assert len(DIFF) <= 2 * N, "and there are at most two per axis"
assert mu(DIFF) + area(R3) == area(R1), "difference plus intersection is the whole"
DIFF_ERR = mu_cells(DIFF) - (area(R1) - area(R3))
assert DIFF_ERR == 0

# ── beats 3 and 4: Lemma 3.1, the 2^n midpoint cut (3.5) ────────────
def halve(r):
 """(3.5) as the book indexes it: one piece per subset J of the coordinates."""
 a, b = r
 out = []
 for J in itertools.chain.from_iterable(itertools.combinations(range(len(a)), k)
                                        for k in range(len(a) + 1)):
  aJ = tuple(a[i] + (b[i] - a[i]) / 2 if i in J else a[i] for i in range(len(a)))
  bJ = tuple(b[i] if i in J else b[i] - (b[i] - a[i]) / 2 for i in range(len(a)))
  out.append((aJ, bJ))
 return out


BOX = ((Q(1, 3), Q(1, 5)), (Q(7, 3), Q(9, 5)))
HALF = halve(BOX)
assert len(HALF) == 2 ** N, "two to the n pieces, one per subset of the coordinates"
assert disjoint(HALF), "pairwise disjoint"
assert mu_cells(HALF) == area(BOX), "and they fill the box"
assert all(tuple(b - a for a, b in zip(*h))
           == tuple((b - a) / 2 for a, b in zip(*BOX)) for h in HALF), \
    "every piece has exactly half of every side"

PIECES, STEPS = [BOX], 0
while max(b - a for p in PIECES for a, b in zip(*p)) >= 1:
 PIECES = [h for p in PIECES for h in halve(p)]
 STEPS += 1
assert len(PIECES) == 2 ** (N * STEPS)
assert disjoint(PIECES) and mu_cells(PIECES) == area(BOX)
assert all(tuple(b - a for a, b in zip(*p)) in [tuple((y - x) / 2 ** STEPS
                                                      for x, y in zip(*BOX))]
           for p in PIECES), "and all of them are congruent by translation"
SIDE0 = tuple(b - a for a, b in zip(*BOX))
SIDE1 = tuple(b - a for a, b in zip(*PIECES[0]))

# ── beat 5: (3.6), (3.7) and D_min ──────────────────────────────────
C36 = (Q(3, 4), Q(2, 5))                    # a point of the unit cube
L36 = ((Q(0),) * N, C36)
R36 = inter(UNIT, (tuple(c - 1 for c in C36), C36))
assert L36 == R36, "(3.6): the cube from the origin to c is an intersection of translates"
PAVED_A = carve([R1, shift([R2], (Q(1, 2), Q(0)))[0]])
PAVED_B = carve([BOX, shift([R1], (Q(0), Q(1)))[0]])
CLOSURE = {"∪": carve(PAVED_A + PAVED_B),
           "∩": [t for r in PAVED_A for s in PAVED_B
                 for t in [inter(r, s)] if area(t) > 0],
           "−": cut_out(PAVED_A, PAVED_B)}
for _k, _v in CLOSURE.items():
 assert disjoint(_v), f"{_k} of two paved sets is again a disjoint union of rectangles"
 assert mu(_v) == mu_cells(_v), f"{_k}: both routes to its size agree"
UNION_CHK = mu(CLOSURE["∪"]) + mu(CLOSURE["∩"]) - mu(PAVED_A) - mu(PAVED_B)
assert UNION_CHK == 0, "inclusion and exclusion, as a check on all three at once"

# ── beats 6 to 9: section 4, the squeeze ────────────────────────────
CV = (Q(97, 69), Q(121, 115))               # odd denominators: never dyadic
assert all(c.denominator % 2 == 1 and c.denominator > 1 for c in CV), \
    "an even denominator would let some dyadic grid land on c exactly, " \
    "and the two bounds would meet at a finite r instead of only in the limit"
TRUE = Q(1)
for _c in CV:
 TRUE *= _c
CBOX = ((Q(0),) * N, CV)
assert area(CBOX) == TRUE

RMAX, RSHOW, RENUM = 14, (1, 2, 3, 5, 8, 11, 14), 6


def dyad(r, k):
 """The dyadic cube of level r at lattice point k."""
 return (tuple(Q(ki, 2 ** r) for ki in k),
         tuple(Q(ki + 1, 2 ** r) for ki in k))


SQ = []
for _r in range(1, RMAX + 1):
 Nv = tuple(int(c * 2 ** _r) for c in CV)
 lo = Q(1)
 hi = Q(1)
 for _i in range(N):
  lo *= Q(Nv[_i], 2 ** _r)
  hi *= Q(Nv[_i] + 2, 2 ** _r)
 assert lo <= TRUE <= hi, "(4.4) and (4.5) bracket the product at every level"
 assert all(Q(Nv[_i], 2 ** _r) <= CV[_i] <= Q(Nv[_i] + 1, 2 ** _r) for _i in range(N)), \
     "(4.3): N over two to the r straddles c"
 SQ.append((_r, Nv, lo, hi, hi - lo))
assert all(SQ[k][4] > SQ[k + 1][4] for k in range(len(SQ) - 1)), "the gap shrinks"
assert SQ[-1][4] < Q(1, 1000), "and is small by the last level shown"
GAP0, GAPL = SQ[0][4], SQ[-1][4]

# the same counts with no floor and no product: build the cubes and test them
ENUM = []
for _r in range(1, RENUM + 1):
 Nv = SQ[_r - 1][1]
 ins = [k for k in itertools.product(*[range(int(c * 2 ** _r) + 3) for c in CV])
        if area(inter(dyad(_r, k), CBOX)) == area(dyad(_r, k))]
 met = [k for k in itertools.product(*[range(int(c * 2 ** _r) + 3) for c in CV])
        if area(inter(dyad(_r, k), CBOX)) > 0]
 ENUM.append((_r, len(ins), Nv[0] * Nv[1], len(met)))
 assert len(ins) == Nv[0] * Nv[1], \
     "the cubes really inside are exactly the ones the floors count"
 assert len(met) <= (Nv[0] + 2) * (Nv[1] + 2), "and the covering count is an upper bound"
ENUM_ERR = sum(a - b for _r, a, b, _m in ENUM)
assert ENUM_ERR == 0

# (4.2): the unit cube halved r times gives congruent cubes of size 2^{-nr}
DY = []
for _r in (1, 2, 3):
 cubes = [dyad(_r, k) for k in itertools.product(range(2 ** _r), repeat=N)]
 assert disjoint(cubes) and mu_cells(cubes) == 1
 assert len({area(c) for c in cubes}) == 1
 DY.append((_r, len(cubes), area(cubes[0])))
 assert len(cubes) * area(cubes[0]) == 1, "(4.2): equal pieces of a cube of size one"

# ── beat 10: Proposition 4.1 ────────────────────────────────────────
KS = (Q(1), Q(5, 2))
assert all((k * area(CBOX)) / area(CBOX) == k for k in KS), \
    "dropping mu4 leaves exactly one constant, as it did in the previous episode"

# the level the figures are drawn at: small enough to see every cube
R_DRAW = 2
N_DRAW = tuple(int(c * 2 ** R_DRAW) for c in CV)
IN_DRAW = [dyad(R_DRAW, k) for k in itertools.product(*[range(n) for n in N_DRAW])]
MET_DRAW = [dyad(R_DRAW, k)
            for k in itertools.product(*[range(n + 2) for n in N_DRAW])
            if area(inter(dyad(R_DRAW, k), CBOX)) > 0]
assert len(IN_DRAW) == N_DRAW[0] * N_DRAW[1] and disjoint(IN_DRAW)
assert not cut_out([CBOX], MET_DRAW), "the cubes that meet it do cover it"
BOUND_DRAW = (N_DRAW[0] + 2) * (N_DRAW[1] + 2)
assert len(MET_DRAW) <= BOUND_DRAW, "the book's covering count is generous, not tight"
LO_DRAW, HI_DRAW = SQ[R_DRAW - 1][2], SQ[R_DRAW - 1][3]


class AdvCalcE92Base(PavingArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 92

 MODE_LABEL = {
  0: {"zh": "( 3.1 )：半開的矩形，為什麼要半開",
      "en": "(3.1): the half-open rectangle, and why half-open"},
  1: {"zh": "( 3.2 ) 與 ( 3.3 )：交集還是矩形",
      "en": "(3.2) and (3.3): an intersection is again a rectangle"},
  2: {"zh": "差集：有限個互斥矩形",
      "en": "a difference: finitely many disjoint rectangles"},
  3: {"zh": "引理 3.1：從中點切成 2 ⁿ 塊",
      "en": "Lemma 3.1: cut at the midpoint into two to the n"},
  4: {"zh": "一直切下去，要多小有多小",
      "en": "iterated, the pieces get as small as we like"},
  5: {"zh": "鋪砌集與命題 3.1：𝔇 min",
      "en": "paved sets and Proposition 3.1: the smallest class"},
  6: {"zh": "第 4 節：μ 在矩形上沒有選擇的餘地",
      "en": "section 4: mu has no freedom on a rectangle"},
  7: {"zh": "( 4.2 )：二進位立方體被逼出來",
      "en": "(4.2): the dyadic cube is forced"},
  8: {"zh": "( 4.3 ) 與 ( 4.4 )：裡面的格子給下界",
      "en": "(4.3) and (4.4): the cubes inside give a lower bound"},
  9: {"zh": "( 4.5 )：外面的覆蓋給上界，兩邊夾住",
      "en": "(4.5): the covering gives an upper bound, and they pinch"},
  10: {"zh": "命題 4.1：定死了，只剩一個常數",
       "en": "Proposition 4.1: determined, up to one constant"},
 }

 # ── shared pieces ─────────────────────────────────────────────────
 def _foot(self, zh1, en1, col1, zh2, en2, col2=DIM):
  return VGroup(self._mid(-1.22, zh1, en1, col1, FS_TAG, w=11.9),
                self._mid(-1.74, zh2, en2, col2, FS_TAG, w=11.9))

 def _table(self, rows, x=PANEL_X, w=PANEL_W, y0=0.92, dy=0.24, size=FS_TAG - 4):
  g = VGroup()
  for k, (lab, col) in enumerate(rows):
   g.add(self._sym(y0 - k * dy, lab, col, size, x=x, w=w))
  return g

 def _cap(self, zh, en):
  return self._mid(-0.90, zh, en, ACCENT_A, FS_TAG, x=PANEL_X, w=PANEL_W)

 # ── beat 0: half-open is what makes translates tile ───────────────
 def _halfopen(self):
  w = self._win(TILES)
  g = VGroup(self._draw(w, TILES, ACCENT_B, sw=2.0, fill=0.10))
  g.add(self._mbox(w, TILES[OWNERS[0]], ACCENT_A, sw=2.6, fill=0.26))
  g.add(self._dot(self._pt(w, *CORNER), WARN))
  g.add(self._sym(TOPY, "□ ᵃ ᵇ   =   { x  :  a ᶦ  ≤  x ᶦ  <  b ᶦ }", ACCENT_A,
                  FS_TAG - 2, x=WIN[0], w=2.00))
  g.add(self._col([(f"|  T  □ ₀ ¹  |        {len(TILES)}", ACCENT_B),
                   (f"Σ  μ        {fr(mu(TILES))}", ACCENT_B),
                   (f"μ ( ∪ )        {fr(mu_cells(TILES))}", ACCENT_A),
                   (f"( 1 , 1 )   ∈        {len(OWNERS)}", WARN),
                   ("∩        =        ∅", DIM),
                   ("∪        =        □ ₀ ³", DIM)]))
  g.add(self._table((("□ ᵃ ᵇ   =   { x  :  a ᶦ  ≤  x ᶦ  <  b ᶦ  ,  i  =  1 … n }", ACCENT_A),
                     ("[  a  ,  b  )        ×        ⋯        ×        [  a  ,  b  )", ACCENT_A),
                     (f"{len(TILES)}        T  □ ₀ ¹        ⇒        ∩   =   ∅", ACCENT_B),
                     (f"Σ  μ   =   {fr(mu(TILES))}   =   μ ( □ ₀ ³ )", ACCENT_B),
                     (f"( 1 , 1 )        ∈        {len(OWNERS)}        T  □ ₀ ¹", WARN),
                     ("[  a  ,  b  ]        ⇒        ∩   ≠   ∅", DIM),
                     ("(  a  ,  b  )        ⇒        ∪   ≠   □ ₀ ³", DIM))))
  g.add(self._cap("紅點在九塊裡只屬於一塊，閉的會屬於四塊、開的一塊都不屬於",
                  "the marked corner belongs to one tile of the nine; closed gives four, open gives none"))
  return g.add(self._foot(
   "第 3 節只研究一個形狀。這裡的矩形是半開的：每個座標都是大於等於 a、小於 b。看起來只是個約定，其實整節能走下去全靠它——半開的立方體平移之後，彼此不重疊，又不留縫",
   "section 3 studies one shape: here a rectangle is half-open, at least a and less than b in every coordinate; it looks like a convention, but the whole section rests on it -- translates of a half-open cube overlap nowhere and leave no gap",
   ACCENT_A,
   "左邊九塊是同一個單位立方體的九個平移，面積加起來正好是整塊。那個紅點是四塊共用的角，但它只屬於其中一塊：換成閉區間它會屬於四塊、面積就會重複算，換成開區間它一塊都不屬於、整條格線都漏掉",
   "the nine tiles on the left are nine translates of one unit cube and their areas add to the whole; the marked corner is shared by four of them but belongs to exactly one -- closed intervals would put it in four and double count, open ones in none and lose every grid line",
   ))

 # ── beat 1: (3.2) and (3.3) ───────────────────────────────────────
 def _intersect(self):
  w = self._win([R1, R2])
  g = VGroup(self._mbox(w, R1, ACCENT_B, sw=2.2),
             self._mbox(w, R2, ACCENT_C, sw=2.2),
             self._mbox(w, R3, ACCENT_A, sw=2.6, fill=0.30))
  g.add(self._sym(TOPY, "□ ᵃ ᵇ   ∩   □ ᶜ ᵈ   =   □ ᵉ ᶠ", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=2.10))
  g.add(self._col([(f"a        {fr(R1[0][0])} , {fr(R1[0][1])}", ACCENT_B),
                   (f"b        {fr(R1[1][0])} , {fr(R1[1][1])}", ACCENT_B),
                   (f"c        {fr(R2[0][0])} , {fr(R2[0][1])}", ACCENT_C),
                   (f"d        {fr(R2[1][0])} , {fr(R2[1][1])}", ACCENT_C),
                   (f"e        {fr(R3[0][0])} , {fr(R3[0][1])}", ACCENT_A),
                   (f"f        {fr(R3[1][0])} , {fr(R3[1][1])}", ACCENT_A)]))
  g.add(self._table((("e ᶦ   =   max  (  a ᶦ  ,  c ᶦ  )", ACCENT_A),
                     ("f ᶦ   =   min  (  b ᶦ  ,  d ᶦ  )", ACCENT_A),
                     (f"μ ( □ ᵉ ᶠ )   =   {fr(area(R3))}", ACCENT_B),
                     (f"Δ        {INT_ERR}", ACCENT_B),
                     ("a ᶦ   ≥   b ᶦ        ⇒        □ ᵃ ᵇ   =   ∅", WARN),
                     (f"μ ( ∅ )   =   {fr(area(EMPTY))}", WARN),
                     ("T  □ ᵃ ᵇ   =   □ ᵀ ᵃ ᵀ ᵇ", DIM))))
  g.add(self._cap("那個零是逐格比對出來的：公式與「同時屬於兩邊」每一格都一致",
                  "that zero is cell by cell: the formula and belonging to both agree everywhere"))
  return g.add(self._foot(
   "兩個矩形交起來還是矩形，而且公式很簡單：下界取兩個下界的大的，上界取兩個上界的小的。如果某個座標上下界交叉了，照定義那個矩形就是空集合，這也包含在同一條公式裡",
   "the intersection of two rectangles is a rectangle, with a simple formula: take the larger of the two lower bounds and the smaller of the two upper ones; if they cross in some coordinate the rectangle is empty by definition, and that case is covered by the same formula",
   ACCENT_A,
   "右表那個差是這樣驗的：把兩個矩形的角點切出一張格子，逐格問「中點同時屬於兩邊嗎」和「中點屬於公式算出來的那個矩形嗎」，兩個答案每一格都一樣。那條公式沒有被拿去驗它自己",
   "the zero in the table is checked like this: cut a grid at the corners of both rectangles and ask of each cell whether its midpoint lies in both, and whether it lies in the rectangle the formula produced -- the answers agree in every cell, and the formula was not used to test itself",
   ))

 # ── beat 2: the difference ────────────────────────────────────────
 def _difference(self):
  w = self._win([R1, R2])
  g = VGroup(self._mbox(w, R1, DIM, sw=1.6), self._mbox(w, R2, DIM, sw=1.6))
  for k, r in enumerate(DIFF):
   g.add(self._mbox(w, r, (ACCENT_B, ACCENT_C, WARN, ACCENT_A)[k % 4], sw=2.4, fill=0.28))
  g.add(self._sym(TOPY, "□ ᵃ ᵇ   −   □ ᶜ ᵈ", ACCENT_A, FS_TAG - 2, x=WIN[0], w=1.70))
  g.add(self._col([(f"|  −  |        {len(DIFF)}", ACCENT_A),
                   (f"≤   2 n        {2 * N}", DIM)]
                  + [(f"μ        {fr(area(r))}", (ACCENT_B, ACCENT_C, WARN, ACCENT_A)[k % 4])
                     for k, r in enumerate(DIFF)]
                  + [(f"Σ        {fr(mu(DIFF))}", ACCENT_A),
                     (f"Δ        {DIFF_ERR}", ACCENT_A)]))
  g.add(self._table((("□ ᵃ ᵇ  −  □ ᶜ ᵈ   =   ⊔ ₁ ᵐ  □ ᵢ", ACCENT_A),
                     (f"m   =   {len(DIFF)}   ≤   2 n   =   {2 * N}", ACCENT_B),
                     ("□ ᵢ  ∩  □ ⱼ   =   ∅", ACCENT_B),
                     (f"μ ( − )  +  μ ( ∩ )   =   {fr(mu(DIFF))}  +  {fr(area(R3))}",
                      ACCENT_C),
                     (f"=   {fr(area(R1))}   =   μ ( □ ᵃ ᵇ )", ACCENT_C),
                     (f"Δ        {DIFF_ERR}", ACCENT_A),
                     ("𝔇 1        ⇐        ∪ , ∩ , −", DIM))))
  g.add(self._cap("差集加上交集正好補回原來那一塊，所以沒有漏也沒有重複",
                  "difference plus intersection gives the whole back, so nothing is lost or doubled"))
  return g.add(self._foot(
   "差集就不是矩形了，但它是有限個互斥矩形的聯集。做法是一個座標一個座標地削：先削掉左邊那一條、再削掉右邊那一條，然後把剩下的夾在中間那一段，換下一個座標繼續",
   "a difference is not a rectangle, but it is a finite disjoint union of them: peel one coordinate at a time, take off the slab on the low side and the slab on the high side, clip what is left to the middle, and move to the next coordinate",
   ACCENT_A,
   "每個座標最多削出兩條，所以 n 維最多兩 n 塊。驗算用的是差集加上交集必須補回原來那一塊——這條等式同時檢查了沒有漏掉和沒有重複，光看互斥是看不出有沒有漏的",
   "each coordinate yields at most two slabs, so at most two n pieces in n dimensions; the check is that the difference plus the intersection gives the original back, which catches both a gap and an overlap at once, where disjointness alone would miss a gap",
   ))

 # ── beat 3: Lemma 3.1 ─────────────────────────────────────────────
 def _lemma31(self):
  w = self._win([BOX])
  g = VGroup(self._mbox(w, BOX, DIM, sw=1.6))
  cols = (ACCENT_B, ACCENT_C, WARN, ACCENT_A)
  for k, r in enumerate(HALF):
   g.add(self._mbox(w, r, cols[k % 4], sw=2.2, fill=0.24))
  g.add(self._sym(TOPY, "J   ⊂   { 1 , … , n }", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=1.90))
  g.add(self._col([(f"2 ⁿ        {len(HALF)}", ACCENT_A),
                   (f"a        {fr(BOX[0][0])} , {fr(BOX[0][1])}", DIM),
                   (f"b        {fr(BOX[1][0])} , {fr(BOX[1][1])}", DIM),
                   (f"b − a        {fr(SIDE0[0])} , {fr(SIDE0[1])}", ACCENT_B),
                   (f"μ        {fr(area(BOX))}", ACCENT_A),
                   (f"Σ  −  μ        {mu_cells(HALF) - area(BOX)}", ACCENT_A)]))
  g.add(self._table((("a J ᶦ   =   a ᶦ  +  ( b ᶦ  −  a ᶦ ) / 2            i   ∈   J",
                      ACCENT_A),
                     ("a J ᶦ   =   a ᶦ                                        i   ∉   J",
                      ACCENT_A),
                     ("b J ᶦ   =   b ᶦ                                        i   ∈   J",
                      ACCENT_B),
                     ("b J ᶦ   =   b ᶦ  −  ( b ᶦ  −  a ᶦ ) / 2            i   ∉   J",
                      ACCENT_B),
                     (f"|  { '{' } J { '}' }  |   =   2 ⁿ   =   {len(HALF)}", ACCENT_C),
                     ("b J  −  a J   =   ( b  −  a ) / 2", ACCENT_C),
                     (f"Σ  −  μ        {mu_cells(HALF) - area(BOX)}", ACCENT_A))))
  g.add(self._cap("每一塊的每一邊都剛好是一半，不是「大約一半」",
                  "every side of every piece is exactly half, not approximately half"))
  return g.add(self._foot(
   "引理 3.1 說任何矩形都能切成有限個互斥的小矩形。證法是從正中間那個頂點切下去：每個座標選切上半還是下半，n 個座標就有二的 n 次方種選法，正好是二的 n 次方塊",
   "Lemma 3.1 says any rectangle is a finite disjoint union of smaller ones, proved by cutting at the vertex in the middle: each coordinate picks the lower or the upper half, so n coordinates give two to the n choices and exactly that many pieces",
   ACCENT_A,
   "書上用座標的子集合當索引，上面那四行就是它的公式。重點是每一塊的每一邊都是原來的一半，所以再切一次就是四分之一，想多小就多小。右欄最後一列是四塊加起來與原來那塊的差",
   "the book indexes them by subsets of the coordinates, which is what the four lines above spell out; the point is that every side of every piece is exactly half the original, so cutting again gives a quarter and the pieces shrink as far as wanted",
   ))

 # ── beat 4: iterating it ──────────────────────────────────────────
 def _small(self):
  w = self._win([BOX])
  g = VGroup(self._draw(w, PIECES, ACCENT_B, sw=1.5, fill=0.14))
  g.add(self._mbox(w, BOX, ACCENT_A, sw=2.6))
  g.add(self._mbox(w, ((BOX[0][0], BOX[0][1]),
                       (BOX[0][0] + 1, BOX[0][1] + 1)), WARN, sw=2.2))
  g.add(self._sym(TOPY, f"□ ᵃ ᵇ   =   ⊔ ₁ ᵐ  □ ᵢ        m   =   {len(PIECES)}",
                  ACCENT_A, FS_TAG - 3, x=WIN[0], w=2.40))
  g.add(self._col([(f"r        {STEPS}", ACCENT_A),
                   (f"2 ⁿ ʳ        {len(PIECES)}", ACCENT_B),
                   (f"b − a        {fr(SIDE0[0])} , {fr(SIDE0[1])}", DIM),
                   (f"→        {fr(SIDE1[0])} , {fr(SIDE1[1])}", ACCENT_B),
                   (f"μ        {fr(area(BOX))}", ACCENT_A),
                   (f"Δ        {mu_cells(PIECES) - area(BOX)}", ACCENT_A)]))
  g.add(self._table((("□ ᵃ ᵇ   =   ⊔ ₁ ᵐ  □ ᵃ ᵣ ᵇ ᵣ            b ᵣ  −  a ᵣ   ∈   □ ₀ ¹",
                      ACCENT_A),
                     (f"r   =   {STEPS}        m   =   2 ⁿ ʳ   =   {len(PIECES)}",
                      ACCENT_B),
                     (f"b  −  a   =   (  {fr(SIDE0[0])}  ,  {fr(SIDE0[1])}  )", DIM),
                     (f"( b  −  a ) / 2 ʳ   =   (  {fr(SIDE1[0])}  ,  {fr(SIDE1[1])}  )",
                      ACCENT_B),
                     (f"{fr(SIDE1[0])}  <  1        {fr(SIDE1[1])}  <  1", ACCENT_C),
                     (f"Δ        {mu_cells(PIECES) - area(BOX)}", ACCENT_A),
                     ("( 3.7 )        □ ᵃ ᵇ   ∈   𝔇", DIM))))
  g.add(self._cap("紅框是單位立方體，每一小塊的邊長都放得進去",
                  "the red frame is the unit cube, and every piece's sides fit inside it"))
  return g.add(self._foot(
   "把這個切法重複做，每一輪邊長減半，所以切 r 輪之後邊長是原來的二的 r 分之一。左邊那塊切了兩輪，從兩塊乘八五分之一變成十六塊，每一塊的邊長都小於一",
   "repeating the cut halves every side each round, so after r rounds the sides are the original divided by two to the r; the box on the left was cut twice, from one piece into sixteen, and every side is now less than one",
   ACCENT_A,
   "這件事要緊的地方是：它把任何矩形化約成「邊長放得進單位立方體」的小矩形。下一拍用它證明每個矩形都屬於滿足公理的那一類，而第 4 節整節都靠它把大小一路逼出來",
   "what matters is that it reduces any rectangle to small ones whose sides fit inside the unit cube; the next beat uses that to show every rectangle lies in any class satisfying the axioms, and the whole of section 4 uses it to force the size out",
   ))

 # ── beat 5: paved sets and Proposition 3.1 ────────────────────────
 def _paved(self):
  g = VGroup()
  for k, (ttl, boxes) in enumerate((("∪", CLOSURE["∪"]), ("∩", CLOSURE["∩"]),
                                    ("−", CLOSURE["−"]))):
   cx = -5.45 + k * 1.15
   w = self._win(PAVED_A + PAVED_B, cx, 0.44, 0.82, 0.58)
   g.add(self._draw(w, PAVED_A, DIM, sw=1.2), self._draw(w, PAVED_B, DIM, sw=1.2))
   g.add(self._draw(w, boxes, ACCENT_B, sw=1.8, fill=0.30))
   g.add(self._sym(TOPY, ttl, ACCENT_A, FS_TAG, x=cx, w=0.40))
   g.add(self._sym(-0.14, fr(mu(boxes)), ACCENT_C, FS_TAG - 5, x=cx, w=1.05))
  g.add(self._sym(-0.48, f"μ ( ∪ )  +  μ ( ∩ )  −  μ ( A )  −  μ ( B )   =   {UNION_CHK}",
                  ACCENT_A, FS_TAG - 3, x=-4.30, w=3.40))
  g.add(self._table((("S   ∈   𝔇 min        ⇔        S   =   ⊔ ₁ ᵐ  □ ᵢ", ACCENT_A),
                     ("( 3.6 )        □ ₀ ᶜ   =   □ ₀ ¹  ∩  □ ᶜ ⁻ ¹ ᶜ", ACCENT_C),
                     ("( 3.7 )        □ ᵃ ᵇ   ∈   𝔇            ∀  a , b", ACCENT_C),
                     ("𝔇 1 , 𝔇 2 , 𝔇 3        ⇒        𝔇   ⊃   𝔇 min", ACCENT_A),
                     (f"|  A  |  =  {len(PAVED_A)}        |  B  |  =  {len(PAVED_B)}", DIM),
                     (f"|  ∪  |  =  {len(CLOSURE['∪'])}        "
                      f"|  ∩  |  =  {len(CLOSURE['∩'])}        "
                      f"|  −  |  =  {len(CLOSURE['−'])}", ACCENT_B),
                     (f"Δ        {UNION_CHK}", ACCENT_A))))
  g.add(self._cap("容斥一次把三個運算的大小一起核過，錯一個就不會是零",
                  "inclusion and exclusion checks all three sizes at once; one slip and it is not zero"))
  return g.add(self._foot(
   "把前面三件事合起來：交集是矩形、差集是有限個矩形、聯集本來就是。所以「有限個矩形的聯集」這一類對三種運算都封閉，書上叫它鋪砌集。命題 3.1 說它滿足前三條公理，而且是最小的那一類",
   "putting the three facts together -- an intersection is a rectangle, a difference is finitely many, a union is one by definition -- the class of finite unions of rectangles is closed under all three; the book calls these paved sets, and Proposition 3.1 says this class satisfies the first three axioms and is the smallest that does",
   ACCENT_A,
   "最小是因為公式 3.6 與 3.7：單位立方體加上平移與交集，就把每一個矩形都生出來了，所以任何滿足公理的那一類都得把矩形全部裝進去。左邊三格是同兩個鋪砌集的三種運算，底下那條容斥式是一次核三個",
   "smallest because of (3.6) and (3.7): the unit cube with translation and intersection already generates every rectangle, so any class satisfying the axioms must contain them all; the three panels show the operations on one pair of paved sets, and the identity below checks all three sizes at once",
   ))

 # ── beat 6: section 4 opens ───────────────────────────────────────
 def _forced(self):
  w = self._win([CBOX])
  g = VGroup(self._mbox(w, CBOX, ACCENT_A, sw=2.6, fill=0.18))
  g.add(self._sym(TOPY, f"c   =   (  {fr(CV[0])}  ,  {fr(CV[1])}  )", ACCENT_A,
                  FS_TAG - 2, x=WIN[0], w=2.20))
  g.add(self._col([("μ 1 … μ 4", DIM),
                   ("⇒", DIM),
                   ("μ ( □ ᵃ ᵇ )", ACCENT_A),
                   ("=   Π ( b ᶦ  −  a ᶦ )", ACCENT_A),
                   (f"=   {fr(TRUE)}", ACCENT_B),
                   (f"≈   {ms(float(TRUE), '.5f')}", ACCENT_B)]))
  g.add(self._table((("( 4.1 )        □ ᵃ ᵇ   =   ∅        ⇒        μ   =   0", ACCENT_A),
                     ("( 4.1 )        □ ᵃ ᵇ   ≠   ∅        ⇒", ACCENT_A),
                     ("μ ( □ ᵃ ᵇ )   =   ( b ₁ − a ₁ ) ⋯ ( b ₙ − a ₙ )", ACCENT_A),
                     (f"c ₁   =   {fr(CV[0])}        c ₂   =   {fr(CV[1])}", ACCENT_C),
                     (f"69   =   3 · 23        115   =   5 · 23", WARN),
                     (f"c ᶦ        ∉        { '{' } k / 2 ʳ { '}' }", WARN),
                     (f"Π  c ᶦ   =   {fr(TRUE)}", ACCENT_B))))
  g.add(self._cap("兩個分母都是奇數，所以沒有任何一層二進位格線會剛好落在角上",
                  "both denominators are odd, so no dyadic grid ever lands on the corner"))
  return g.add(self._foot(
   "第 4 節問的是：公理替矩形留了多少選擇？答案是一點都沒有。μ 4 只說了單位立方體是一，但那一條加上前三條，已經把每一個矩形的大小定死成邊長的乘積，也就是公式 4.1",
   "section 4 asks how much freedom the axioms leave on a rectangle, and the answer is none: mu4 only names the unit cube, but with the first three it already forces every rectangle to have the product of its side lengths, which is formula (4.1)",
   ACCENT_A,
   "左邊這個矩形是後面四拍要夾的對象。兩個邊長的分母是六十九與一百一十五，都是奇數，所以不管二進位格子切得多細，格線永遠不會剛好落在角點上——內外兩個界永遠嚴格分開，只在極限相遇",
   "the rectangle on the left is what the next four beats squeeze; its side lengths have denominators sixty-nine and a hundred and fifteen, both odd, so however fine the dyadic grid is cut no grid line ever lands on the corner, and the two bounds stay strictly apart until the limit",
   ))

 # ── beat 7: (4.2) ─────────────────────────────────────────────────
 def _dyadic(self):
  g = VGroup()
  for k, (r, cnt, a) in enumerate(DY):
   cx = -5.45 + k * 1.15
   cubes = [dyad(r, kk) for kk in itertools.product(range(2 ** r), repeat=N)]
   w = self._win([UNIT], cx, 0.46, 0.62, 0.62)
   g.add(self._draw(w, cubes, ACCENT_B, sw=1.4, fill=0.12))
   g.add(self._mbox(w, UNIT, ACCENT_A, sw=2.4))
   g.add(self._sym(TOPY, f"r  =  {r}", ACCENT_C, FS_TAG - 2, x=cx, w=0.80))
   g.add(self._sym(-0.14, f"{cnt}  ·  {fr(a)}", ACCENT_B, FS_TAG - 5, x=cx, w=1.05))
  g.add(self._sym(-0.48, "2 ⁿ ʳ   ·   2 ⁻ ⁿ ʳ   =   1   =   μ ( □ ₀ ¹ )", ACCENT_A,
                  FS_TAG - 2, x=-4.30, w=3.40))
  g.add(self._table((("μ 4        μ ( □ ₀ ¹ )   =   1", ACCENT_A),
                     ("3.1        □ ₀ ¹   =   ⊔ ₁ ²ⁿ  T  □ ₀ ¹ ᐟ ²", ACCENT_B),
                     ("μ 2  ,  μ 3        ⇒        μ ( □ ₀ ¹ ᐟ ² )   =   2 ⁻ ⁿ", ACCENT_B),
                     ("( 4.2 )        μ ( □ ₀ ¹ ᐟ ² ʳ )   =   2 ⁻ ⁿ ʳ", ACCENT_A),
                     (f"r  =  1 , 2 , 3        {' , '.join(str(c) for _r, c, _a in DY)}",
                      ACCENT_C),
                     (f"μ        {' , '.join(fr(a) for _r, _c, a in DY)}", ACCENT_C),
                     ("Σ   =   1", ACCENT_A))))
  g.add(self._cap("每一層的小立方體兩兩全等，所以公理逼得出它們必須一樣大",
                  "the cubes at each level are translates of one another, so the axioms make them equal"))
  return g.add(self._foot(
   "先從單位立方體下手。引理 3.1 把它切成二的 n 次方個小立方體，彼此只差一個平移。μ 3 說平移不改大小，所以它們一樣大；μ 2 說互斥可加，所以每一個是二的負 n 次方",
   "start from the unit cube: Lemma 3.1 cuts it into two to the n small cubes, each a translate of the others; mu3 makes them equal and mu2 makes them add to one, so each is two to the minus n",
   ACCENT_A,
   "再切一次就再除一次，於是邊長二的負 r 次方的立方體，大小是二的負 n r 次方，這是公式 4.2。注意這裡完全沒有選擇：一旦接受那四條公理，這些數字就只能是這樣",
   "cutting again divides again, so a cube of side two to the minus r has size two to the minus n r, which is formula (4.2); nothing was chosen anywhere -- once the four axioms are accepted these numbers can only be what they are",
   ))

 # ── beat 8: (4.3) and (4.4) ───────────────────────────────────────
 def _lower(self):
  w = self._win([CBOX])
  g = VGroup(self._draw(w, IN_DRAW, ACCENT_B, sw=1.3, fill=0.26))
  g.add(self._mbox(w, CBOX, ACCENT_A, sw=2.6))
  g.add(self._sym(TOPY, f"r   =   {R_DRAW}        N   =   (  {N_DRAW[0]}  ,  "
                        f"{N_DRAW[1]}  )", ACCENT_C, FS_TAG - 2, x=WIN[0], w=2.20))
  g.add(self._col([(f"Π N ᶦ        {len(IN_DRAW)}", ACCENT_B),
                   (f"|  ⊂  |        {ENUM[R_DRAW - 1][1]}", ACCENT_B),
                   (f"Δ        {ENUM[R_DRAW - 1][1] - ENUM[R_DRAW - 1][2]}", ACCENT_A),
                   (f"2 ⁻ ⁿ ʳ        {fr(Q(1, 2 ** (N * R_DRAW)))}", DIM),
                   (f"( 4.4 )        {fr(LO_DRAW)}", ACCENT_B),
                   (f"Π c        {fr(TRUE)}", ACCENT_A)]))
  g.add(self._table((("( 4.3 )        N ᶦ / 2 ʳ   ≤   c ᶦ   ≤   ( N ᶦ + 1 ) / 2 ʳ",
                      ACCENT_A),
                     ("k   <   N        ⇒        □ k        ⊂        □ ₀ ᶜ", ACCENT_B),
                     (f"|  k  <  N  |   =   Π  N ᶦ   =   {len(IN_DRAW)}", ACCENT_B),
                     ("( 4.4 )        μ ( □ ₀ ᶜ )   ≥   Π ( c ᶦ  −  2 ⁻ ʳ )", ACCENT_A),
                     (f"{fr(LO_DRAW)}   ≤   {fr(TRUE)}", ACCENT_C),
                     (f"Δ        {ENUM[R_DRAW - 1][1] - ENUM[R_DRAW - 1][2]}", ACCENT_A),
                     ("μ 2        ⇒        Σ        ≤        μ", DIM))))
  g.add(self._cap("格子數是數出來的，不是用地板函數算的，兩邊對上才記這個零",
                  "the cubes were counted by testing them, not by the floor formula; the zero is the two agreeing"))
  return g.add(self._foot(
   "現在夾一般的矩形。把它平移到原點，只要處理從原點到 c 這種。取 r 層的二進位格子，令 N 是 c 乘二的 r 次方的整數部分，那麼完全落在矩形裡面的格子恰好是指標小於 N 的那些",
   "now squeeze a general rectangle: translate it to the origin, so only boxes from the origin to c matter; take the dyadic grid of level r and let N be the integer part of c times two to the r, and the cubes lying entirely inside are exactly those with index below N",
   ACCENT_A,
   "它們有 N 一乘 N 二個，每個大小是二的負 n r 次方，互斥，所以加起來不超過整塊的大小，這就是下界 4.4。左邊畫的是 r 等於二那一層，二十個格子；那二十個是逐格測出來的，與地板函數算的數目對上",
   "there are N one times N two of them, each of size two to the minus n r, and they are disjoint, so their total is at most the size of the whole -- that is the lower bound (4.4); the figure is level two with twenty cubes, counted by testing each one and matching what the floors predict",
   ))

 # ── beat 9: (4.5) and the pinch ───────────────────────────────────
 def _upper(self):
  w = self._win(MET_DRAW)
  g = VGroup(self._draw(w, MET_DRAW, WARN, sw=1.3, fill=0.14))
  g.add(self._draw(w, IN_DRAW, ACCENT_B, sw=1.3, fill=0.26))
  g.add(self._mbox(w, CBOX, ACCENT_A, sw=2.6))
  g.add(self._sym(TOPY, f"□ ₀ ᶜ   ⊂   ∪ ₍ k < N + 2 ₎  □ k", ACCENT_A, FS_TAG - 3,
                  x=WIN[0], w=2.40))
  rows = [("    r            ( 4.4 )            ( 4.5 )            Δ", DIM)]
  for r, Nv, lo, hi, gap in SQ:
   if r in RSHOW:
    rows.append((f"  {r}        {ms(float(lo), '.4f')}        {ms(float(hi), '.4f')}"
                 f"        {ms(float(gap), '.4f')}",
                 ACCENT_B if r != RSHOW[-1] else ACCENT_A))
  g.add(self._table(tuple(rows), y0=0.92, dy=0.22, size=FS_TAG - 5))
  g.add(self._col([(f"|  ∩  ≠  ∅  |        {len(MET_DRAW)}", WARN),
                   (f"Π ( N + 2 )        {BOUND_DRAW}", DIM),
                   (f"( 4.5 )        {fr(HI_DRAW)}", WARN),
                   (f"Π c        {fr(TRUE)}", ACCENT_A),
                   (f"( 4.4 )        {fr(LO_DRAW)}", ACCENT_B),
                   (f"Δ        →        {ms(float(GAPL), '.1e')}", ACCENT_A)]))
  g.add(self._cap("最後一列的上下界差到萬分之三，中間夾的就是邊長的乘積",
                  "by the last row the two bounds are three ten-thousandths apart, with the product between"))
  return g.add(self._foot(
   "另一邊也一樣。指標小於 N 加二的那些格子蓋住整塊矩形，一共 N 一加二乘 N 二加二個，所以大小不超過它們的和，這是上界 4.5。右表把 r 從一跑到十四，上下界從差三一路夾到差萬分之三",
   "the other side is the same: the cubes with index below N plus two cover the whole rectangle, so its size is at most their total, which is the upper bound (4.5); the table runs r from one to fourteen and the two bounds close from a gap of three to three ten-thousandths",
   ACCENT_A,
   "令 r 趨於無窮，兩個界都收斂到邊長的乘積，中間只剩一個數。注意這不是「定義成」乘積，而是公理不准它是別的：每一層的不等式都只用到 μ 1 到 μ 4，沒有加任何新假設",
   "letting r go to infinity sends both bounds to the product of the side lengths, leaving one number between them; this is not defining the size as the product but the axioms refusing anything else, since every inequality used only mu1 to mu4 and assumed nothing new",
   ))

 # ── beat 10: Proposition 4.1 ──────────────────────────────────────
 def _prop41(self):
  w = self._win([CBOX])
  g = VGroup(self._mbox(w, CBOX, ACCENT_A, sw=2.6, fill=0.20))
  g.add(self._draw(w, IN_DRAW, ACCENT_B, sw=1.0))
  g.add(self._sym(TOPY, f"μ ( □ ₀ ᶜ )   =   {fr(TRUE)}", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=2.20))
  g.add(self._col([("μ 1 … μ 4", DIM),
                   ("⇒        ∃ !   μ", ACCENT_A),
                   ("μ 1 … μ 3", DIM),
                   ("⇒   μ ′   =   K  μ", ACCENT_C)]
                  + [(f"K  =  {fr(k)}        {fr(k * TRUE)}", ACCENT_C) for k in KS]))
  g.add(self._table((("4.1        μ 1 … μ 4        ⇒", ACCENT_A),
                     ("μ ( □ ᵃ ᵇ )   =   Π ₁ ⁿ ( b ᶦ  −  a ᶦ )", ACCENT_A),
                     ("4.1        μ 1 … μ 3        ⇒", ACCENT_C),
                     ("μ ′ ( □ ᵃ ᵇ )   =   K  μ ( □ ᵃ ᵇ )            K   =   μ ′ ( □ ₀ ¹ )",
                      ACCENT_C),
                     ("§ 5        μ        ↾        𝔇 min", ACCENT_B),
                     ("p  ,  q        ⇒        Σ p   =   Σ q", ACCENT_B),
                     ("5.1", DIM))))
  g.add(self._cap("矩形上定死了，但鋪砌集還沒有：同一塊切兩種切法要先證一樣",
                  "settled on a rectangle, but not yet on a paved set: two pavings must first be shown to agree"))
  return g.add(self._foot(
   "命題 4.1 把這一節收起來：滿足四條公理的 μ，在每一個矩形上的值都被唯一決定，就是邊長的乘積；只滿足前三條的話，差一個常數，而那個常數就是它在單位立方體上的值",
   "Proposition 4.1 closes the section: a mu satisfying all four axioms has one possible value on every rectangle, the product of the side lengths, and one satisfying only the first three differs by a constant, which is its value on the unit cube",
   ACCENT_A,
   "但這還不夠。鋪砌集是有限個矩形的聯集，而同一塊圖形可以用不同的方式切成矩形。要讓「把各塊加起來」成為一個定義，得先證兩種切法給出同樣的和——那是下一集第 5 節的全部內容",
   "that is still not enough: a paved set is a finite union of rectangles, and one figure can be cut into rectangles in different ways, so adding the pieces up only defines something once two cuttings are shown to give the same total, which is all of section 5 and the next episode",
   ))

 def stage(self):
  a, b, c = self._halfopen(), self._intersect(), self._difference()
  d, e, f_ = self._lemma31(), self._small(), self._paved()
  h, i, j = self._forced(), self._dyadic(), self._lower()
  k, l = self._upper(), self._prop41()
  return [([a], []), ([b], [a]), ([c], [b]), ([d], [c]),
          ([e], [d]), ([f_], [e]), ([h], [f_]), ([i], [h]),
          ([j], [i]), ([k], [j]), ([l], [k])]


AdvCalcE92ZH, AdvCalcE92EN = make(AdvCalcE92Base, "92", prefix="AdvCalcE")

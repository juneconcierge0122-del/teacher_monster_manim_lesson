"""advcalc E91 -- chapter 8, sections 1 and 2 (book pp. 321-324): what a notion of
size ought to do, why it cannot do all of it, and the axioms we settle for.

Section 1 is a list of six things we would like a size function to satisfy, and
then a reason we cannot have them all.  The reason is Banach and Tarski: in
three dimensions any two bounded open sets can be cut into finitely many pieces
and the pieces moved rigidly onto each other.  Granted that, finite additivity
and congruence-invariance force every bounded open set to have the same size,
and since an open set contains two disjoint open sets, that common size is
zero -- which contradicts wanting open sets to be positive.  So one of the six
has to go, and the one the book gives up is the quietest of them: that every
bounded set gets a size at all.

Section 2 writes down what is kept, as axioms on a class D of subsets and a
function mu on it.  Three axioms say D is a reasonable class, four say mu is a
reasonable size.  Two details are worth noticing on the way past.  The axioms
ask only for invariance under translations, although the wish list asked for
all Euclidean motions -- invariance under the rest is going to be proved, not
assumed.  And the last axiom only normalises: without it the axioms would be
satisfied by K times any solution, which is the whole of the remaining freedom.

The numbers here all come from one model: finite disjoint unions of half-open
rectangles with exact rational corners, with mu the sum of the products of the
side lengths.  Chapter 8 will build that model properly in sections 3 to 5; it
is used here only to show that the axioms are not vacuous, which the text does
not get to until Theorem 5.1.  Arithmetic is exact, in Fraction, so every
residual below is an exact zero rather than a small float.

The box arithmetic and the window drawing are in `paving.py`, shared with the
three episodes that follow, and the checking rests on the pair `mu` and
`mu_cells` defined there: one adds the side-length products over the
decomposition the figure was built from, the other throws that decomposition
away and counts cells of the grid cut along every corner coordinate.  They
share no code, so a figure assembled wrongly separates them at once.
"""
import itertools
import math
import pathlib, random, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import (ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN)
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import (PavingArt, TOPY, UNIT, WIN, area, carve,
                                                  cut_out, disjoint, fr, grow, inter, minus,
                                                  mu, mu_cells, shift)
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

FS_TAG = 17
PANEL_X, PANEL_W = 3.55, 5.20


def ms(v, spec=".0f"):
 """A number as it should read on screen: a real minus sign, not a hyphen."""
 if v == 0:
  v = 0.0
 return format(v, spec).replace("-", "−")


_rng = random.Random(8008)


def _rnd(hi=4, den=4):
 while True:
  a = tuple(Q(_rng.randrange(0, hi * den), den) for _ in range(2))
  b = tuple(x + Q(_rng.randrange(1, 2 * den), den) for x in a)
  if area((a, b)) > 0:
   return (a, b)


# ── the figure every beat measures ──────────────────────────────────
FIG = carve([_rnd() for _ in range(5)])
assert disjoint(FIG), "the carved pieces are pairwise disjoint"
MU_FIG = mu(FIG)
MU_CELL = mu_cells(FIG)
assert MU_FIG == MU_CELL, \
    "summing the pieces and counting refinement cells are two routes to one number"
PARTS = [area(r) for r in FIG]

# ── beat 0: mu1 and mu2, the two requirements with content ──────────
A2 = carve([_rnd() for _ in range(3)])
B2 = cut_out(carve([_rnd() for _ in range(3)]), A2)
assert disjoint(A2 + B2) and mu(A2) > 0 and mu(B2) > 0
ADD_ERR = mu(A2 + B2) - mu(A2) - mu(B2)
assert ADD_ERR == 0, "mu2 holds exactly, not to within a rounding error"
# Requirement (ii) has to be shown against a set that really meets A. Cutting
# away a disjoint set removes nothing, so mu(A - B) would equal mu(A) by
# construction: the inequality on screen would be true, the assert could not
# fail, and neither would demonstrate monotonicity. C overlaps A partially, so
# the inequality is strict and something is still left over.
C2 = shift(A2, (Q(1, 3), Q(1, 5)))
assert any(area(inter(r, s)) > 0 for r in A2 for s in C2), \
    "C really does meet A, so cutting it away removes something"
SUB = cut_out(A2, C2)
assert 0 < mu(SUB) < mu(A2), \
    "mu2 and mu1 give monotonicity, requirement (ii), and here it is strict"

# ── beat 1: additivity does not care how the figure was cut ─────────
_LINES = [Q(k, 3) for k in range(0, 19)]                   # thirds: a grid FIG does not sit on
_STRIPS = [(_LINES[i], _LINES[i + 1]) for i in range(len(_LINES) - 1)]
ALT = [t for r in FIG
       for t in [inter(r, ((u, v), (w, x))) for u, w in _STRIPS for v, x in _STRIPS]
       if area(t) > 0]
assert disjoint(ALT), "cutting every piece along a grid leaves them disjoint"
assert mu_cells(ALT) == MU_CELL, "and leaves the floor alone"
assert len(ALT) > 2 * len(FIG), "but it really is a different, finer decomposition"
CUT_ERR = mu(ALT) - MU_FIG
assert CUT_ERR == 0, "two decompositions of one figure give one number"

# ── beat 2 and 3: the collapse, with a packing we check ─────────────
RAD = Q(1, 5)
STEP = Q(1, 2)


def _pack(rad, step):
 """Lattice centres whose open balls of that radius lie inside the open unit ball."""
 out, m = [], int(1 / step) + 2
 for i, j, k in itertools.product(range(-m, m + 1), repeat=3):
  p = (Q(i) * step, Q(j) * step, Q(k) * step)
  if sum(x * x for x in p) < (1 - rad) ** 2:
   out.append(p)
 return out


CEN = _pack(RAD, STEP)
assert all(sum((x - y) ** 2 for x, y in zip(p, q)) > (2 * RAD) ** 2
           for i, p in enumerate(CEN) for q in CEN[i + 1:]), "the packed balls are disjoint"
assert all(sum(x * x for x in p) < (1 - RAD) ** 2 for p in CEN), "and each lies inside"
M_BALL = len(CEN)
assert M_BALL >= 2, "two already finish the argument; the rest only show the room"
# The packing is three-dimensional, so a picture of it has to be a slice. These
# are the balls centred on the equatorial plane, and they are what beat 3 draws
# -- drawing a handful of hand-placed rings beside a column reading M_BALL
# would be a picture of a different set, which no layout gate can see.
SLICE = [p for p in CEN if p[2] == 0]
assert 2 <= len(SLICE) < M_BALL, \
    "the slice holds more than the argument needs and fewer than the whole packing"
# mu(U) >= M mu(U) with mu >= 0 leaves one value
COLLAPSE = [(m, "0") for m in (2, M_BALL)]

# ── beat 8: the whole remaining freedom is one constant ─────────────
KS = (Q(1), Q(7, 3), Q(1, 4))
RATIO = {k: {(k * mu([r])) / mu([r]) for r in FIG} for k in KS}
assert all(RATIO[k] == {k} for k in KS), "K mu is constant times mu on every member"
assert mu_cells([UNIT]) == 1, "mu4 pins the constant by naming one value"

# ── beat 9: mu5, with a covering that really overlaps ───────────────
COV = [grow(r, Q(1, 8)) for r in FIG]
assert not cut_out(FIG, COV), "the enlarged pieces do cover the figure"
SUM_COV = sum((area(c) for c in COV), Q(0))
assert MU_FIG <= SUM_COV, "mu5: a covering can only overcount"
SLACK = SUM_COV - MU_FIG
assert SLACK > 0, "and here it does overcount, so the inequality is not an equality"
UNION_COV = mu_cells(carve(COV))
DOUBLE = SUM_COV - UNION_COV                               # counted more than once
OUTSIDE = UNION_COV - MU_FIG                               # swept up outside the figure
assert DOUBLE > 0, "part of the slack is where the enlarged pieces overlap each other"
assert DOUBLE + OUTSIDE == SLACK, "and those two parts are the whole of it"

# ── beat 7: a translate stays in the model, a rotation leaves it ────
TV = (Q(5, 7), Q(-3, 11))
TR_ERR = mu_cells(shift(FIG, TV)) - MU_CELL
assert TR_ERR == 0, "mu3 holds exactly for a shift nothing is aligned to"
_c, _s = math.cos(0.40), math.sin(0.40)
ROT_CORNER = (_c - _s, _s + _c)                             # a corner of the rotated unit square
assert abs(ROT_CORNER[0] - round(ROT_CORNER[0])) > 1e-3, \
    "a rotated unit square has corners off every rational grid, so it is not in this model"




class AdvCalcE91Base(PavingArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 91

 MODE_LABEL = {
  0: {"zh": "想要的六條性質",
      "en": "the six things we would like size to do"},
  1: {"zh": "( ii ) 與 ( iii )：有內容的那兩條",
      "en": "(ii) and (iii): the two with content"},
  2: {"zh": "Banach–Tarski：切成有限塊再搬過去",
      "en": "Banach and Tarski: finitely many pieces, moved rigidly"},
  3: {"zh": "塌陷：六條一起要就只剩零",
      "en": "the collapse: all six together leave only zero"},
  4: {"zh": "放棄的是「每個集合都有大小」",
      "en": "what is given up is that every set has a size"},
  5: {"zh": "𝔇 1 , 𝔇 2 , 𝔇 3：好集合的那一類",
      "en": "D1, D2, D3: the class of good sets"},
  6: {"zh": "μ 1 … μ 4：大小本身",
      "en": "mu1 to mu4: the size itself"},
  7: {"zh": "為什麼只假設平移",
      "en": "why only translations are assumed"},
  8: {"zh": "𝔇 3 與 μ 4：不空，而且只差一個常數",
      "en": "D3 and mu4: not empty, and only a constant of freedom"},
  9: {"zh": "μ 5：覆蓋只會多算",
      "en": "mu5: a covering can only overcount"},
  10: {"zh": "這一章的計畫",
       "en": "the plan for this chapter"},
 }

 # ── shared pieces ─────────────────────────────────────────────────
 def _foot(self, zh1, en1, col1, zh2, en2, col2=DIM):
  return VGroup(self._mid(-1.22, zh1, en1, col1, FS_TAG, w=11.9),
                self._mid(-1.74, zh2, en2, col2, FS_TAG, w=11.9))

 def _table(self, rows, x=PANEL_X, w=PANEL_W, y0=0.92, dy=0.24, size=FS_TAG - 4):
  """Seven rows, so dy is tighter than the six-row episodes used: at 0.27 the
  last row lands on the caption and crowd reports every beat."""
  g = VGroup()
  for k, (lab, col) in enumerate(rows):
   g.add(self._sym(y0 - k * dy, lab, col, size, x=x, w=w))
  return g

 def _cap(self, zh, en):
  return self._mid(-0.90, zh, en, ACCENT_A, FS_TAG, x=PANEL_X, w=PANEL_W)

 def _wish(self):
  w = self._win(FIG)
  g = VGroup(self._draw(w, FIG, ACCENT_B, fill=0.16))
  g.add(self._sym(TOPY, "A   ⊂   𝔼 ²            diam  A   <   ∞", ACCENT_A,
                  FS_TAG - 2, x=WIN[0], w=1.90))
  g.add(self._col([(fr(a), ACCENT_B) for a in PARTS]
                  + [(f"Σ   =   {fr(MU_FIG)}", ACCENT_C)]))
  g.add(self._table((("( i )        μ ( A )   ≥   0", ACCENT_A),
                     ("( ii )        A  ⊂  B        ⇒        μ ( A )   ≤   μ ( B )", ACCENT_A),
                     ("( iii )        A  ∩  B  =  ∅        ⇒", ACCENT_B),
                     ("μ ( A  ∪  B )   =   μ ( A )  +  μ ( B )", ACCENT_B),
                     ("( iv )        T        ⇒        μ ( T A )   =   μ ( A )", ACCENT_C),
                     ("( v )        dim  A  <  n        ⇒        μ ( A )   =   0", DIM),
                     ("( vi )        U  =  int  U  ≠  ∅        ⇒        μ ( U )  >  0", WARN))))
  g.add(self._cap("六條都很合理，而且前五條單獨看都不難滿足",
                  "all six look reasonable, and the first five are each easy on their own"))
  return g.add(self._foot(
   "這一章要替 n 維空間裡的集合定義「大小」：二維是面積、三維是體積。動手之前先問清楚想要什麼。書上列了六條，左邊這個有界集合由五塊不重疊的矩形拼成，右邊那一欄就是五塊的面積",
   "this chapter defines size for subsets of n-space -- area in two dimensions, volume in three -- and starts by asking what we want; the book lists six things, the bounded set on the left is built from five non-overlapping rectangles, and the column beside it is their areas",
   ACCENT_A,
   "非負、單調、互斥可加、剛體運動之下不變、低維的是零、開集是正的。五塊的面積加起來就是整塊的大小，這是第三條在做的事。六條分開看都很合理，問題出在一起要",
   "nonnegative, monotone, additive on disjoint pieces, invariant under rigid motions, zero on lower-dimensional sets, positive on open ones; the five areas add to the size of the whole, which is the third requirement at work, and each looks reasonable until all six are wanted at once",
   ))

 # ── beat 1: the two requirements with content ─────────────────────
 def _content(self):
  w = self._win(A2 + B2)
  g = VGroup(self._draw(w, A2, ACCENT_B, fill=0.18),
             self._draw(w, B2, ACCENT_C, fill=0.18))
  g.add(self._sym(TOPY, "A  ∩  B   =   ∅", ACCENT_A, FS_TAG - 2, x=WIN[0], w=1.70))
  g.add(self._col([(f"μ ( A )        {fr(mu(A2))}", ACCENT_B),
                   (f"μ ( B )        {fr(mu(B2))}", ACCENT_C),
                   (f"μ ( ∪ )        {fr(mu(A2 + B2))}", ACCENT_A),
                   (f"Δ        {ADD_ERR}", ACCENT_A),
                   (f"|  p |   =   {len(FIG)}", DIM),
                   (f"|  q |   =   {len(ALT)}", DIM)]))
  g.add(self._table((("( ii )        μ ( A  −  C )   <   μ ( A )", DIM),
                     (f"{fr(mu(SUB))}   <   {fr(mu(A2))}", DIM),
                     ("( iii )        μ ( A  ∪  B )  −  μ ( A )  −  μ ( B )", ACCENT_A),
                     (f"Δ   =   {ADD_ERR}", ACCENT_A),
                     (f"Σ p   =   {fr(MU_FIG)}        Σ q   =   {fr(mu(ALT))}", ACCENT_B),
                     (f"Σ p  −  Σ q   =   {CUT_ERR}", ACCENT_B),
                     ("ℚ        ⇒        Δ   =   0", ACCENT_C))))
  g.add(self._cap("那兩個零是精確的零，不是很小的浮點數：這一集全部用分數算",
                  "those zeros are exact, not small floats: everything here is done in fractions"))
  return g.add(self._foot(
   "六條裡面只有兩條真的有內容：第二條單調，第三條互斥可加。左邊兩個集合互不相交，大小分別是這兩個數，合起來就是第三個數，差是零——注意是精確的零，因為這一集的算術全是分數",
   "only two of the six have real content: monotonicity and additivity on disjoint sets; the two sets on the left are disjoint, their sizes are these two numbers, the union is the third, and the difference is zero -- exactly zero, since the arithmetic here is in fractions",
   ACCENT_A,
   "可加性還有一件事要成立才有意義：答案不能取決於怎麼切。同一塊圖形，一個切成五塊、一個沿三分點的格線切成六十一塊，兩邊加起來必須一樣，右表倒數第二列就是這個差",
   "additivity only means something if the answer does not depend on how the set was cut up: the same figure cut into five pieces and cut along a grid of thirds into sixty-one must give the same total, and the second-to-last row is that difference",
   ))

 # ── beat 2: Banach and Tarski ─────────────────────────────────────
 def _paradox(self):
  cuts = [((Q(0), Q(0)), (Q(1), Q(1))), ((Q(1), Q(0)), (Q(2), Q(1))),
          ((Q(0), Q(1)), (Q(1), Q(2))), ((Q(1), Q(1)), (Q(2), Q(2)))]
  cols = (ACCENT_B, ACCENT_C, WARN, ACCENT_A)
  g = VGroup()
  for cx, order in ((-5.30, (0, 1, 2, 3)), (-3.45, (2, 0, 3, 1))):
   w = self._win(cuts, cx, 0.34, 0.92, 0.92)
   for slot, k in enumerate(order):
    g.add(self._mbox(w, cuts[slot], cols[k], sw=2.0, fill=0.22))
  g.add(self._sym(TOPY, "U", ACCENT_A, FS_TAG - 1, x=-5.30, w=0.50))
  g.add(self._sym(TOPY, "V", ACCENT_A, FS_TAG - 1, x=-3.45, w=0.50))
  g.add(self._arr([-4.70, 0.34, 0], [-4.05, 0.34, 0], DIM, sw=2.4, tl=0.13))
  g.add(self._sym(-0.42, "T ᵢ  U ᵢ   =   V ᵢ", ACCENT_A, FS_TAG - 2, x=-4.38, w=1.80))
  g.add(self._table((("U , V   ⊂   𝔼 ³            U  =  int  U   ≠   ∅", ACCENT_A),
                     ("U   =   U ₁  ∪  ⋯  ∪  U k", ACCENT_B),
                     ("V   =   V ₁  ∪  ⋯  ∪  V k", ACCENT_C),
                     ("U ᵢ  ∩  U ⱼ   =   ∅   =   V ᵢ  ∩  V ⱼ", DIM),
                     ("T ᵢ        ⇒        T ᵢ  U ᵢ   =   V ᵢ", ACCENT_A),
                     ("k   <   ∞", WARN),
                     ("Banach  1924        Robinson  1947", DIM))))
  g.add(self._cap("塊數是有限的，所以第三條可以一塊一塊疊上去",
                  "the number of pieces is finite, so the third requirement applies piece by piece"))
  return g.add(self._foot(
   "問題出在第四條。Banach 與 Tarski 一九二四年證了一件事：三維空間裡任何兩個有界開集，都能切成同樣多的有限塊，再把每一塊剛體搬動，拼成另外那一個。塊數是有限的，但那些塊長得非常壞",
   "the trouble is the fourth requirement: Banach and Tarski showed in 1924 that any two bounded open sets in three-space can be cut into the same finite number of pieces and the pieces moved rigidly to form the other one -- finitely many pieces, but very bad ones",
   ACCENT_A,
   "左邊只是示意：真正的那些塊畫不出來，它們的存在要用選擇公理。重點只有「有限」兩個字——有限塊才能把第三條一塊一塊疊上去，無窮多塊的話那一條根本用不上",
   "the picture is only schematic: the real pieces cannot be drawn and their existence needs the axiom of choice; all that matters is the word finite, since only finitely many pieces let the third requirement be applied one at a time, and with infinitely many it says nothing",
   ))

 # ── beat 3: the collapse ──────────────────────────────────────────
 def _collapse(self):
  _R = 0.66                                   # the unit ball, as drawn
  g = VGroup(self._ring(-4.95, 0.22, _R, ACCENT_A, sw=2.6))
  for _p in SLICE:                            # the real centres, at the real scale
   g.add(self._ring(-4.95 + _R * float(_p[0]), 0.22 + _R * float(_p[1]),
                    _R * float(RAD), ACCENT_B, sw=2.2))
  g.add(self._sym(TOPY, "U   ⊂   𝔼 ³            z   =   0", ACCENT_A,
                  FS_TAG - 2, x=-4.95, w=1.70))
  g.add(self._col([(f"r   =   {fr(RAD)}", ACCENT_B),
                   (f"{len(SLICE)}   /   {M_BALL}        ⊂        U", ACCENT_B),
                   ("μ ( U )   ≥   2  μ ( U )", ACCENT_A),
                   (f"μ ( U )   ≥   {M_BALL}  μ ( U )", ACCENT_A),
                   ("μ ( U )   =   0", WARN),
                   ("μ ( U )   >   0", WARN)]))
  g.add(self._table((("( iii )        ⇒        μ ( U )   =   Σ  μ ( U ᵢ )", ACCENT_B),
                     ("( iv )        ⇒        μ ( U ᵢ )   =   μ ( V ᵢ )", ACCENT_C),
                     ("⇒        μ ( U )   =   μ ( V )", ACCENT_A),
                     ("( ii )        ⇒        μ ( U )   ≥   2  μ ( U )", ACCENT_A),
                     ("( i )        ⇒        μ ( U )   =   0", WARN),
                     ("( vi )        ⇒        μ ( U )   >   0", WARN),
                     ("⇒        ⊥", WARN))))
  g.add(self._cap("最後兩列直接打架，所以六條不能同時成立",
                  "the last two rows contradict each other, so the six cannot all hold"))
  return g.add(self._foot(
   "把這件事接上去就塌了。有限塊加上第三條，一個開集的大小是各塊的和；第四條說每一塊搬過去大小不變；於是任何兩個有界開集一樣大。但任何開集裡面都塞得下兩個互不相交的開集",
   "putting that together collapses everything: finitely many pieces and the third requirement make the size of an open set the sum over its pieces, the fourth says each piece keeps its size when moved, so any two bounded open sets are equally big -- and any open set holds two disjoint open sets",
   ACCENT_A,
   f"既然一樣大，它的大小就至少是自己的兩倍，配上非負就只能是零，而第六條要它大於零。單位球裡塞得下 {M_BALL} 個互不相交的開球，兩兩不相交與都在球內都是算過的；那是三維的，所以左邊畫的是赤道那一片，上面坐著其中 {len(SLICE)} 個",
   f"being equally big makes its size at least twice itself, which with nonnegativity forces zero, while the sixth requirement wants it positive; the unit ball holds {M_BALL} disjoint open balls, checked pairwise and for containment, but that packing is three-dimensional, so the picture on the left is its equatorial slice, and {len(SLICE)} of them sit on it",
   ))

 # ── beat 4: what is given up ──────────────────────────────────────
 def _choice(self):
  g = VGroup(self._box(-5.20, 0.34, "𝒫 ( 𝔼 ⁿ )", DIM, w=1.50, h=0.62, size=FS_TAG - 1),
             self._box(-3.30, 0.34, "𝔇", ACCENT_A, w=1.00, h=0.62, size=FS_TAG + 2))
  g.add(self._sym(0.34, "⊋", ACCENT_A, FS_TAG, x=-4.25, w=0.34))
  g.add(self._sym(-0.34, "A   ∈   𝔇        ⇒        μ ( A )", ACCENT_B,
                  FS_TAG - 2, x=-4.25, w=2.60))
  g.add(self._sym(TOPY, "A   ∉   𝔇        ⇒        —", DIM, FS_TAG - 2,
                  x=-4.25, w=2.20))
  g.add(self._table((("( i ) … ( vi )        ⇒        ⊥", WARN),
                     ("𝒫 ( 𝔼 ⁿ )        ↦        𝔇", ACCENT_A),
                     ("𝔇   ⊊   𝒫 ( 𝔼 ⁿ )", ACCENT_A),
                     ("( i ) … ( vi )        ↾        𝔇", ACCENT_B),
                     ("§ 2        𝔇  ,  μ", ACCENT_C),
                     ("§ 3 – § 5        𝔇 min", DIM),
                     ("§ 6        𝔇 con", DIM))))
  g.add(self._cap("六條都留著，只是不再要求每個集合都有大小",
                  "all six are kept; what goes is the demand that every set have one"))
  return g.add(self._foot(
   "六條要丟一條。書上丟的不是那六條裡的任何一條，而是前面沒寫出來、一直默認的那一條：每個有界集合都有大小。改成只替一類好的集合定義大小，六條在那一類上全部保留",
   "one of the six has to go, and what the book drops is not any of them but the unstated assumption underneath: that every bounded set has a size at all; size is defined only on a class of good sets, and all six are kept on that class",
   ACCENT_A,
   "於是問題變成兩個：那一類集合要長什麼樣，以及在上面的大小函數要滿足什麼。第二節就是把這兩件事寫成公理，第三節到第六節才去造出符合的那一類",
   "that turns the problem into two: what the class should look like, and what the size function on it should satisfy; section 2 writes both down as axioms, and sections 3 to 6 construct a class that meets them",
   ))

 # ── beat 5: the axioms on the class ───────────────────────────────
 def _dclass(self):
  pr = ((Q(1, 2), Q(1, 2)), (Q(5, 2), Q(2)))
  ps = ((Q(3, 2), Q(1)), (Q(7, 2), Q(5, 2)))
  g = VGroup()
  for k, (ttl, boxes) in enumerate((("∪", carve([pr, ps])),
                                    ("∩", [inter(pr, ps)]),
                                    ("−", minus(pr, ps)))):
   cx = -5.45 + k * 1.15
   w = self._win([pr, ps], cx, 0.44, 0.80, 0.56)
   g.add(self._draw(w, [pr, ps], DIM, sw=1.5))
   g.add(self._draw(w, boxes, ACCENT_B, sw=2.0, fill=0.30))
   g.add(self._sym(TOPY, ttl, ACCENT_A, FS_TAG, x=cx, w=0.40))
   g.add(self._sym(-0.14, fr(mu(boxes)), ACCENT_C, FS_TAG - 4, x=cx, w=0.90))
  g.add(self._sym(-0.48, "∪ , ∩ , −        ∈        𝔇", ACCENT_A, FS_TAG - 2,
                  x=-4.30, w=2.40))
  g.add(self._table((("𝔇 1        A , B   ∈   𝔇        ⇒", ACCENT_A),
                     ("A  ∪  B  ,  A  ∩  B  ,  A  −  B        ∈   𝔇", ACCENT_A),
                     ("𝔇 2        A   ∈   𝔇        ⇒        T A   ∈   𝔇", ACCENT_B),
                     ("T  x   =   x  +  v", DIM),
                     ("𝔇 3        □ ₀ ¹   =   { x : 0  ≤  x ᶦ  <  1 }   ∈   𝔇", ACCENT_C),
                     ("𝔇 1        ⇒        ∅   ∈   𝔇", DIM),
                     ("𝔇   =   { ∅ }        ⊨        𝔇 1 , 𝔇 2", WARN))))
  g.add(self._cap("三個運算的結果都還在同一類裡，這就是 𝔇 1 全部的要求",
                  "all three operations land back in the class, which is the whole of D1"))
  return g.add(self._foot(
   "第二節的公理分兩半，前三條管那一類集合。𝔇 1 說這一類對聯集、交集、差集封閉，也就是可以做初等的集合運算而不掉出去；左邊三格畫的就是同兩個矩形的這三種結果，底下是各自的大小",
   "the axioms of section 2 come in two halves, and the first three govern the class: D1 says it is closed under union, intersection and difference, so elementary set operations do not leave it, which the three panels show for one pair of rectangles, with their sizes underneath",
   ACCENT_A,
   "𝔇 2 說平移之後還在裡面。𝔇 3 說那個半開的單位立方體在裡面——這一條看起來不起眼，但右表最後一列就是沒有它的後果：只含空集合的那一類滿足其他每一條，整套理論變成空話",
   "D2 says a translate is still in the class, and D3 says the half-open unit cube is in it; that one looks like nothing, but the last row is what happens without it -- the class holding only the empty set satisfies every other axiom and the theory says nothing at all",
   ))

 # ── beat 6: the axioms on mu ──────────────────────────────────────
 def _muaxioms(self):
  sh = shift(FIG, TV)
  w = self._win(FIG + sh + [UNIT])
  g = VGroup(self._draw(w, FIG, ACCENT_B, fill=0.12),
             self._draw(w, sh, ACCENT_C, sw=1.8),
             self._mbox(w, UNIT, ACCENT_A, sw=2.4, fill=0.26))
  g.add(self._sym(TOPY, f"v   =   (  {fr(TV[0])}  ,  {fr(TV[1])}  )", ACCENT_C,
                  FS_TAG - 2, x=WIN[0], w=2.00))
  g.add(self._col([(f"μ 1        {fr(min(PARTS))}   ≥   0", ACCENT_A),
                   (f"μ 2        Δ   =   {ADD_ERR}", ACCENT_B),
                   (f"μ 3        Δ   =   {TR_ERR}", ACCENT_C),
                   (f"μ 4        {mu_cells([UNIT])}", ACCENT_A),
                   (f"μ ( A )        {fr(MU_FIG)}", DIM),
                   (f"μ ( T A )        {fr(mu_cells(sh))}", DIM)]))
  g.add(self._table((("μ 1        μ ( A )   ≥   0", ACCENT_A),
                     ("μ 2        A  ∩  B  =  ∅        ⇒", ACCENT_B),
                     ("μ ( A  ∪  B )   =   μ ( A )  +  μ ( B )", ACCENT_B),
                     ("μ 3        μ ( T A )   =   μ ( A )", ACCENT_C),
                     ("μ 4        μ ( □ ₀ ¹ )   =   1", ACCENT_A),
                     ("μ 1  ,  μ 2        ⇒        ( ii )", DIM),
                     ("𝔇 3  ,  μ 4        ⇒        μ        ≢        0", WARN))))
  g.add(self._cap("平移量兩個分母都和圖形的格線無關，所以那個零不是對齊出來的",
                  "neither denominator of the shift matches the figure's grid, so that zero is not an alignment"))
  return g.add(self._foot(
   "後四條管大小本身。μ 1 非負，μ 2 互斥可加，μ 3 平移不變，μ 4 說單位立方體的大小是一。中間那一欄是這四條在左邊那個模型裡的驗證，三個差都是精確的零",
   "the other four govern the size itself: nonnegative, additive on disjoint sets, unchanged by translation, and one on the unit cube; the middle column checks all four in the model on the left, with three exact zeros",
   ACCENT_A,
   "平移取的是七分之五與負的十一分之三，兩個分母都跟圖形的四分之一格線無關，所以那個零不是因為剛好對齊。順帶一提，μ 2 配上 μ 1 就直接給出第二條單調性，所以六條裡的第二條不用另外假設",
   "the shift is five sevenths and minus three elevenths, and neither denominator has anything to do with the quarter grid the figure sits on, so that zero is not an artefact of alignment; incidentally mu2 with mu1 already gives monotonicity, so requirement (ii) need not be assumed",
   ))

 # ── beat 7: translations only ─────────────────────────────────────
 def _onlyshift(self):
  tr = shift([UNIT], (Q(5, 4), Q(1, 2)))
  w = self._win([UNIT] + tr, -5.35, 0.36, 0.94, 0.66)
  g = VGroup(self._mbox(w, UNIT, ACCENT_B, sw=2.4, fill=0.20),
             self._mbox(w, tr[0], ACCENT_C, sw=2.4, fill=0.20))
  rc = [-3.40, 0.26]
  g.add(self._curve([[rc[0] + 0.46 * (_c * x - _s * y) - 0.14,
                      rc[1] + 0.46 * (_s * x + _c * y) - 0.30, 0]
                     for x, y in ((0, 0), (1, 0), (1, 1), (0, 1), (0, 0))], WARN, sw=2.4))
  g.add(self._sym(TOPY, "T", ACCENT_C, FS_TAG - 1, x=-5.35, w=0.40))
  g.add(self._sym(TOPY, "O", WARN, FS_TAG - 1, x=-3.40, w=0.40))
  g.add(self._sym(-0.44, f"O  ( 1 , 1 )   =   (  {ms(ROT_CORNER[0], '.4f')}  ,  "
                         f"{ms(ROT_CORNER[1], '.4f')}  )", WARN, FS_TAG - 3,
                  x=-4.30, w=3.20))
  g.add(self._table((("𝔇 2  ,  μ 3        ⇐        T", ACCENT_A),
                     ("( iv )        ⇐        T  ,  O", DIM),
                     ("( iv )        ⇐        §  8.1", ACCENT_C),
                     (f"μ ( T A )  −  μ ( A )            {TR_ERR}", ACCENT_B),
                     ("O  □ ₀ ¹        ∉        𝔇 min", WARN),
                     ("O  □ ₀ ¹        ∈        𝔇 con", ACCENT_C),
                     ("𝔇 min        ⊊        𝔇 con", DIM))))
  g.add(self._cap("轉過的正方形連角點都不是有理數，當然不在矩形拼出來的那一類裡",
                  "the rotated square has irrational corners, so it is not in the class rectangles build"))
  return g.add(self._foot(
   "有一個細節值得停一下。第四條想要的是所有剛體運動之下不變，但 𝔇 2 與 μ 3 只假設了平移。這不是偷懶——書上明說，對好的那一類而言公理已經唯一決定大小，於是旋轉之下不變會變成一條定理",
   "one detail is worth a pause: requirement (iv) wanted invariance under every rigid motion, but D2 and mu3 only assume translations -- deliberately, because the book says the axioms already pin size down for a good class, so invariance under the rest becomes a theorem",
   ACCENT_A,
   "那條定理要到第八節才證。現在只看得出為什麼不能一開始就假設：把單位正方形轉零點四弧度，角點落在無理數上，整個形狀根本不在矩形拼得出來的那一類裡，連談它的大小都還談不上",
   "that theorem waits until section 8; for now one can only see why it cannot be assumed up front -- rotate the unit square by four tenths of a radian and its corners land on irrational points, so the shape is not in the class rectangles build and its size cannot even be discussed yet",
   ))

 # ── beat 8: not empty, and one constant of freedom ────────────────
 def _constant(self):
  w = self._win(FIG + [UNIT])
  g = VGroup(self._draw(w, FIG, ACCENT_B, fill=0.12),
             self._mbox(w, UNIT, ACCENT_A, sw=2.4, fill=0.28))
  g.add(self._sym(TOPY, "□ ₀ ¹        ⊂        A", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=1.60))
  g.add(self._col([("K        μ ′ ( A )        μ ′ / μ", DIM)]
                  + [(f"{fr(k)}        {fr(k * MU_FIG)}        {fr(k)}",
                      ACCENT_B if k == Q(1) else ACCENT_C) for k in KS]
                  + [("μ ′   =   K  μ", ACCENT_A)]))
  g.add(self._table((("μ 1 , μ 2 , μ 3        ⊨        μ ′   =   K  μ", ACCENT_A),
                     ("K   =   μ ′ ( □ ₀ ¹ )   ≥   0", ACCENT_A),
                     ("μ 4        ⇒        K   =   1", ACCENT_B),
                     ("K   =   0        ⊨        μ 1 , μ 2 , μ 3", WARN),
                     ("K   =   0        ⊭        μ 4", WARN),
                     (f"μ ( A )   =   {fr(MU_FIG)}", DIM),
                     ("§  4.1", DIM))))
  g.add(self._cap("第三欄是常數，所以那整族只差一個數，μ 4 就是用來挑它的",
                  "the third column is constant, so the family differs by one number and mu4 picks it"))
  return g.add(self._foot(
   "第二個細節是 μ 4 在做什麼。它只是歸一化。把任何一個滿足前三條的解乘上一個非負常數，前三條照樣成立，所以不加 μ 4 的話，解不是一個而是一整族，彼此只差一個倍數",
   "the second detail is what mu4 does: it only normalises; multiplying any solution of the first three by a nonnegative constant still satisfies them, so without mu4 there is not one solution but a whole family differing by a factor",
   ACCENT_A,
   "中間那一欄取了三個常數，最右邊那一行完全一樣，那就是整族的全部自由度。μ 4 指定單位立方體的值是一，剛好把常數挑定。少了它，常數取零也滿足前三條，整個理論就沒有內容",
   "the middle column takes three constants and the rightmost figure is the same throughout, which is the whole of that freedom; mu4 names the value on the unit cube and fixes the constant -- without it the constant could be zero, which satisfies the first three and empties the theory",
   ))

 # ── beat 9: mu5 ───────────────────────────────────────────────────
 def _cover(self):
  w = self._win(FIG + COV)
  g = VGroup(self._draw(w, FIG, ACCENT_B, fill=0.22),
             self._draw(w, COV, WARN, sw=1.5))
  g.add(self._sym(TOPY, "A   ⊂   ∪  A ᵢ", ACCENT_A, FS_TAG - 2, x=WIN[0], w=1.70))
  g.add(self._col([(f"μ ( A )        {fr(MU_FIG)}", ACCENT_B),
                   (f"Σ  μ ( A ᵢ )        {fr(SUM_COV)}", WARN),
                   (f"μ ( ∪  A ᵢ )        {fr(UNION_COV)}", ACCENT_C),
                   (f"Σ  −  μ ( ∪ )        {fr(DOUBLE)}", WARN),
                   (f"μ ( ∪ )  −  μ ( A )        {fr(OUTSIDE)}", DIM),
                   (f"Σ  −  μ ( A )        {fr(SLACK)}", ACCENT_A)]))
  g.add(self._table((("μ 5        A   ⊂   ∪ ₁ ⁿ  A ᵢ        ⇒", ACCENT_A),
                     ("μ ( A )   ≤   Σ ₁ ⁿ  μ ( A ᵢ )", ACCENT_A),
                     ("μ 1  ,  μ 2        ⊢        μ 5", ACCENT_B),
                     (f"{fr(MU_FIG)}   ≤   {fr(SUM_COV)}", ACCENT_B),
                     (f"{fr(DOUBLE)}  +  {fr(OUTSIDE)}   =   {fr(SLACK)}", ACCENT_C),
                     ("A ᵢ  ∩  A ⱼ   ≠   ∅", WARN),
                     ("δ   =   1 / 8", DIM))))
  g.add(self._cap("多算的拆成兩塊：重疊重複算的，和蓋到圖形外面去的",
                  "the overcount splits in two: what is counted twice, and what falls outside"))
  return g.add(self._foot(
   "公理之外還有一條常用的推論，書上叫 μ 5：一個集合被有限多個集合蓋住，它的大小就不超過那些大小的和。這條只要 μ 1 與 μ 2 就推得出來，證明是把聯集重新拆成互斥的部分",
   "one consequence gets used so often the book numbers it mu5: if a set is covered by finitely many sets, its size is at most the sum of theirs; it needs only mu1 and mu2, proved by splitting the union up into disjoint parts again",
   ACCENT_A,
   "左邊把五塊各往外長八分之一當成覆蓋，和比原來的大小大。多出來的恰好拆成兩塊：重疊處被重複算的四分之一，以及蓋到圖形外面的那些，兩個加起來正好是差額——這是程式核過的等式，不是說法",
   "on the left each of the five pieces is grown by an eighth to make a covering, and the sum exceeds the original size; the excess splits exactly in two, a quarter counted twice where the enlarged pieces overlap and the rest swept up outside, and the two add to the gap as a checked identity",
   ))

 # ── beat 10: the plan ─────────────────────────────────────────────
 def _plan(self):
  g = VGroup(self._box(-5.45, 0.34, "𝔇 min", ACCENT_B, w=1.02, h=0.56, size=FS_TAG - 2),
             self._box(-4.20, 0.34, "𝔇", ACCENT_A, w=0.72, h=0.56, size=FS_TAG + 1),
             self._box(-2.90, 0.34, "𝔇 con", ACCENT_C, w=1.02, h=0.56, size=FS_TAG - 2))
  g.add(self._sym(0.34, "⊂", DIM, FS_TAG - 1, x=-4.78, w=0.30),
        self._sym(0.34, "⊂", DIM, FS_TAG - 1, x=-3.52, w=0.30))
  g.add(self._sym(TOPY, "§ 3 – § 5                        § 6", DIM, FS_TAG - 3,
                  x=-4.20, w=3.00))
  g.add(self._sym(-0.34, f"μ ( A )   =   {fr(MU_FIG)}        Δ   =   {CUT_ERR}",
                  ACCENT_A, FS_TAG - 2, x=-4.20, w=3.00))
  g.add(self._table((("§ 3        □        𝔇 min", ACCENT_B),
                     ("§ 4        μ ( □ )   =   Π ₁ ⁿ ( b ᶦ  −  a ᶦ )", ACCENT_B),
                     ("§ 5        μ        ↾        𝔇 min", ACCENT_B),
                     ("§ 6        μ *   =   μ̄        ⇒        𝔇 con", ACCENT_C),
                     ("§ 7        ∂ A        §  8        | det L |", ACCENT_C),
                     ("§ 9        ∫", ACCENT_A),
                     ("( i ) … ( vi )        ↾        𝔇 con", ACCENT_A))))
  g.add(self._cap("這一集所有的數字都出自最左邊那一類，它第 5 節才正式建好",
                  "every number in this episode came from the leftmost class, built properly in section 5"))
  return g.add(self._foot(
   "公理寫完了，剩下的是證明它們不是空話。計畫是這樣：第 3 節造出矩形與鋪砌集這一類，第 4 節證大小在矩形上被公理逼成邊長的乘積，第 5 節證它在整個那一類上定義得好",
   "the axioms are written, and the rest of the chapter has to show they are not empty talk: section 3 builds the class of rectangles and paved sets, section 4 forces size on a rectangle to be the product of the side lengths, and section 5 shows it is well defined on all of it",
   ACCENT_A,
   "第 6 節再用內外逼近把那一類撐大成有容量的集合，六條就都回來了。這一集螢幕上所有數字都來自最左邊那一類——它要到第 5 節才正式建好，這裡先借來說明公理確實有東西滿足",
   "section 6 then enlarges that class by inner and outer approximation to the contented sets, which brings all six requirements back; every number on screen here came from the leftmost class, borrowed early, since it is only built properly in section 5",
   ))

 def stage(self):
  a, b, c = self._wish(), self._content(), self._paradox()
  d, e, f_ = self._collapse(), self._choice(), self._dclass()
  h, i, j = self._muaxioms(), self._onlyshift(), self._constant()
  k, l = self._cover(), self._plan()
  return [([a], []), ([b], [a]), ([c], [b]), ([d], [c]),
          ([e], [d]), ([f_], [e]), ([h], [f_]), ([i], [h]),
          ([j], [i]), ([k], [j]), ([l], [k])]


AdvCalcE91ZH, AdvCalcE91EN = make(AdvCalcE91Base, "91", prefix="AdvCalcE")

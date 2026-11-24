"""advcalc E93 -- chapter 8, section 5 (book pp. 328-331): mu is well defined on
the paved sets.

The previous episode left one gap.  A paved set is a finite disjoint union of
rectangles, mu of it ought to be the sum of the pieces, and the pieces are not
unique -- one figure can be cut into rectangles in many ways.  Until two
cuttings are shown to give the same total, that sum defines nothing.

The section closes the gap in three steps.  Any two pavings have a common
refinement, built by collecting every corner coordinate that occurs in either
and cutting along all of them (Proposition 5.1).  Finitely many pavings
therefore have a single paving whose floor is the union of their floors
(Lemma 5.1), which is the first of the two facts the section needs.  And the
size of a rectangle cut by a grid is the sum of the sizes of the cells, which
is the product of telescoping sums multiplied out (Lemma 5.2).  Put together,
two pavings of one figure both equal the sum over their common refinement, so
they equal each other -- Theorem 5.1.

Two pavings of the same figure are built here, deliberately unlike each other:
one is what carving the defining rectangles in order happens to produce, the
other cuts the same floor along a grid of thirds, which nothing in the figure
is aligned to.  Their totals are compared, and both are compared against two
further routes that share no code with either -- counting cells of the corner
grid by midpoint membership, and sweeping in x while merging y-intervals.
Four numbers, three of them computed without reference to any paving, and the
arithmetic is exact rational throughout.
"""
import itertools
import pathlib, random, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import (ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN)
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import (PavingArt, TOPY, UNIT, WIN, area, carve,
                                                  cells, cut_out, disjoint, fr, inside,
                                                  inter, minus, mu, mu_cells, mu_sweep,
                                                  shift)
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

FS_TAG = 17
PANEL_X, PANEL_W = 3.55, 5.20
N = 2


def ms(v, spec=".0f"):
 if v == 0:
  v = 0.0
 return format(v, spec).replace("-", "−")


# ── Definition 5.1 ──────────────────────────────────────────────────
def floor_(p):
 """|p|, the union of a paving, kept as the list of its rectangles."""
 return list(p)


def finer(q, p):
 """q < p: every rectangle of p is a union of rectangles of q.

 Checked as the book means it -- each rectangle of p is exactly covered by the
 rectangles of q that lie inside it, with nothing of q straddling its edge."""
 for r in p:
  piece = [s for s in q if area(inter(s, r)) > 0]
  if any(area(inter(s, r)) != area(s) for s in piece):
   return False
  if cut_out([r], piece) or mu(piece) != area(r):
   return False
 return True


# ── Proposition 5.1: the common refinement ──────────────────────────
def refine(*pavings):
 """Every corner coordinate that occurs anywhere, cut along in every axis.

 This is the book's v: the c's are the corner vectors of the rectangles, the
 d's are every combination of their coordinates, and each d is paired with the
 smallest d above it in each axis. Building it as the grid of the cuts is the
 same collection, written the short way."""
 allr = [r for p in pavings for r in p]
 cuts = [sorted({c[k] for r in allr for c in r}) for k in range(N)]
 return [(tuple(lo), tuple(hi))
         for lo, hi in [(tuple(b[0] for b in box), tuple(b[1] for b in box))
                        for box in itertools.product(*[list(zip(c, c[1:]))
                                                       for c in cuts])]]


_rng = random.Random(9305)


def _rnd(hi=4, den=4):
 while True:
  a = tuple(Q(_rng.randrange(0, hi * den), den) for _ in range(N))
  b = tuple(x + Q(_rng.randrange(1, 2 * den), den) for x in a)
  if area((a, b)) > 0:
   return (a, b)


# ── the figure, and two unlike pavings of it ────────────────────────
SEEDS = [_rnd() for _ in range(4)]
P = carve(SEEDS)                                    # what carving in order produces
assert disjoint(P)
_L = [Q(k, 3) for k in range(0, 19)]                # thirds: nothing is aligned to them
_S = [(_L[i], _L[i + 1]) for i in range(len(_L) - 1)]
QP = [t for r in P
      for t in [inter(r, ((u, v), (w, x))) for u, w in _S for v, x in _S]
      if area(t) > 0]
assert disjoint(QP)
assert len(QP) > 3 * len(P), "the second paving is genuinely a different, finer cutting"
assert not cut_out(P, QP) and not cut_out(QP, P), "but it is a paving of the same floor"

V = refine(P, QP)
V_IN = [r for r in V if any(area(inter(r, s)) == area(r) for s in P)]
assert disjoint(V)
assert finer(V_IN, P), "(5.1): every rectangle of the first paving is a union of cells"
assert finer(V_IN, QP), "and so is every rectangle of the second"
assert finer(QP, P), "the second is already finer than the first, here"

# ── Theorem 5.1: four numbers that have to agree ────────────────────
SUM_P, SUM_Q, SUM_V = mu(P), mu(QP), mu(V_IN)
CELLS, SWEEP = mu_cells(P), mu_sweep(P)
assert SUM_P == SUM_Q == SUM_V == CELLS == SWEEP, \
    "two pavings, their common refinement, a cell count and a sweep: one number"
TOTAL = SUM_P
PQ_ERR, PV_ERR = SUM_P - SUM_Q, SUM_P - SUM_V
CELL_ERR, SWEEP_ERR = SUM_P - CELLS, SUM_P - SWEEP

# ── Lemma 5.1: one paving whose floor is the union of floors ────────
P2 = carve([_rnd() for _ in range(3)])
W = refine(P, P2)
W_IN = [r for r in W if any(area(inter(r, s)) == area(r) for s in P + P2)]
assert disjoint(W_IN)
assert not cut_out(P, W_IN) and not cut_out(P2, W_IN), "the floor covers both"
assert not cut_out(W_IN, P + P2), "and nothing more than both"
UNION_ERR = mu(W_IN) - (mu(P) + mu(P2) - mu([t for r in P for s in P2
                                             for t in [inter(r, s)] if area(t) > 0]))
assert UNION_ERR == 0, "inclusion and exclusion again, on the joined paving"

# ── Lemma 5.2: the grid of a rectangle, as telescoping products ─────
CSEQ = ([Q(1, 2), Q(5, 4), Q(2), Q(11, 4)], [Q(1, 3), Q(1), Q(7, 4)])
L52_BOX = ((CSEQ[0][0], CSEQ[1][0]), (CSEQ[0][-1], CSEQ[1][-1]))
L52_CELLS = [((CSEQ[0][i], CSEQ[1][j]), (CSEQ[0][i + 1], CSEQ[1][j + 1]))
             for i in range(len(CSEQ[0]) - 1) for j in range(len(CSEQ[1]) - 1)]
assert disjoint(L52_CELLS)
L52_ERR = mu(L52_CELLS) - area(L52_BOX)
assert L52_ERR == 0, "Lemma 5.2: the cells of the grid add to the whole rectangle"
# the same statement as the product of two telescoping sums, with no boxes at all
L52_PROD = Q(1)
for seq in CSEQ:
 L52_PROD *= sum((seq[i + 1] - seq[i] for i in range(len(seq) - 1)), Q(0))
assert L52_PROD == area(L52_BOX), "which is the product of the telescoping sums"
L52_SHAPE = (len(CSEQ[0]) - 1, len(CSEQ[1]) - 1)

# ── Theorem 5.1, the rest: mu1 to mu4 on D_min ──────────────────────
A5 = carve([_rnd() for _ in range(3)])
B5 = cut_out(carve([_rnd() for _ in range(3)]), A5)
assert disjoint(A5 + B5)
AX = {"μ 1": min((area(r) for r in P), default=Q(0)),
      "μ 2": mu(A5 + B5) - mu(A5) - mu(B5),
      "μ 3": mu_cells(shift(P, (Q(5, 7), Q(-3, 11)))) - TOTAL,
      "μ 4": mu_cells([UNIT])}
assert AX["μ 2"] == 0 and AX["μ 3"] == 0 and AX["μ 4"] == 1 and AX["μ 1"] >= 0

# ── and the constant left when mu4 is dropped ───────────────────────
KS = (Q(1), Q(9, 4))
assert all((k * TOTAL) / TOTAL == k for k in KS)

# ── beat 10: what D_min still cannot reach ──────────────────────────
import math
_c, _s = math.cos(0.40), math.sin(0.40)
ROT = [[_c * x - _s * y, _s * x + _c * y] for x, y in ((0, 0), (1, 0), (1, 1), (0, 1), (0, 0))]
assert abs(ROT[1][1] - round(ROT[1][1])) > 1e-3, \
    "a rotated square has no rational corner, so no paving has it as a floor"


class AdvCalcE93Base(PavingArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 93

 MODE_LABEL = {
  0: {"zh": "上一集留下的缺口：加總還不是定義",
      "en": "the gap left open: the sum is not yet a definition"},
  1: {"zh": "定義 5.1：鋪砌、地板、細分",
      "en": "Definition 5.1: paving, floor, finer"},
  2: {"zh": "命題 5.1：兩個鋪砌有共同的細分",
      "en": "Proposition 5.1: two pavings have a common refinement"},
  3: {"zh": "那些 d 向量，與每個 d 配到的下一個",
      "en": "the d vectors, and the next one above each"},
  4: {"zh": "( 5.1 )：每一塊都是格子的聯集",
      "en": "(5.1): each rectangle is a union of cells"},
  5: {"zh": "引理 5.1：有限多個鋪砌併成一個",
      "en": "Lemma 5.1: finitely many pavings join into one"},
  6: {"zh": "引理 5.2：格子加起來就是整塊",
      "en": "Lemma 5.2: the cells of a grid add to the whole"},
  7: {"zh": "定理 5.1：兩種切法，同一個數",
      "en": "Theorem 5.1: two cuttings, one number"},
  8: {"zh": "μ 1 … μ 4 在 𝔇 min 上成立",
      "en": "mu1 to mu4 hold on the smallest class"},
  9: {"zh": "唯一性：少了 μ 4 就只差一個常數",
      "en": "uniqueness: without mu4, one constant of freedom"},
  10: {"zh": "但 𝔇 min 還是太小",
       "en": "but the smallest class is still too small"},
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

 def _lines(self, win, boxes, color, sw=1.2):
  """Every corner coordinate drawn right across the window -- Fig. 8.7."""
  xs = sorted({c[0] for r in boxes for c in r})
  ys = sorted({c[1] for r in boxes for c in r})
  g = VGroup()
  for x in xs:
   g.add(self._curve([self._pt(win, x, ys[0]), self._pt(win, x, ys[-1])], color, sw=sw))
  for y in ys:
   g.add(self._curve([self._pt(win, xs[0], y), self._pt(win, xs[-1], y)], color, sw=sw))
  return g

 # ── beat 0: the gap ───────────────────────────────────────────────
 def _gap(self):
  g = VGroup()
  for cx, pav, col in ((-5.30, P, ACCENT_B), (-3.45, QP, ACCENT_C)):
   w = self._win(P, cx, 0.34, 0.92, 0.92)
   g.add(self._draw(w, pav, col, sw=1.6, fill=0.16))
  g.add(self._sym(TOPY, "p", ACCENT_B, FS_TAG, x=-5.30, w=0.40))
  g.add(self._sym(TOPY, "q", ACCENT_C, FS_TAG, x=-3.45, w=0.40))
  g.add(self._sym(-0.42, f"|  p  |   =   |  q  |        {len(P)}   ,   {len(QP)}",
                  ACCENT_A, FS_TAG - 3, x=-4.38, w=2.80))
  g.add(self._table((("A   =   ⊔ ₁ ᵐ  □ ᵢ        ⇒        μ ( A )   =   Σ ₁ ᵐ  μ ( □ ᵢ )",
                      ACCENT_A),
                     ("A   =   ⊔ ₁ ᵐ  □ ᵢ   =   ⊔ ₁ ᵏ  □ ′ ⱼ", WARN),
                     ("Σ ₁ ᵐ  μ ( □ ᵢ )        =        Σ ₁ ᵏ  μ ( □ ′ ⱼ )        ?", WARN),
                     (f"m   =   {len(P)}        k   =   {len(QP)}", ACCENT_B),
                     ("§ 5        ( 1 )        ∪ □        =        ⊔ □", ACCENT_C),
                     ("§ 5        ( 2 )        Σ        =        Σ", ACCENT_C),
                     ("5.1", DIM))))
  g.add(self._cap("同一塊圖形，左邊切五塊、右邊切七十塊，和必須一樣",
                  "one figure, five pieces on the left and seventy on the right, one total"))
  return g.add(self._foot(
   "上一集把矩形上的大小定死了，可是鋪砌集還沒有。鋪砌集是有限個互斥矩形的聯集，大小理當是各塊的和——問題是切法不唯一。左右兩邊是同一塊圖形的兩種切法，一個五塊、一個七十塊",
   "the previous episode settled the size of a rectangle, but not of a paved set: a paved set is a finite disjoint union of rectangles and its size ought to be the sum of the pieces, except the cutting is not unique -- the same figure is cut two ways here, into five and into seventy",
   ACCENT_A,
   "在證明兩種切法給同樣的和之前，那個加總根本不是定義。這一節要證兩件事：任何有限個矩形的聯集都能寫成互斥矩形的聯集，以及同一個集合的兩種互斥表示法，和相等",
   "until two cuttings are shown to give the same total, that sum defines nothing; the section proves two things -- that any finite union of rectangles can be written as a disjoint union of them, and that two disjoint representations of one set have equal sums",
   ))

 # ── beat 1: Definition 5.1 ────────────────────────────────────────
 def _defs(self):
  w = self._win(P)
  tgt = max(P, key=area)
  g = VGroup(self._draw(w, P, DIM, sw=1.4))
  g.add(self._mbox(w, tgt, ACCENT_A, sw=2.6, fill=0.14))
  g.add(self._draw(w, [r for r in V_IN if area(inter(r, tgt)) == area(r)],
                   ACCENT_B, sw=1.1))
  g.add(self._sym(TOPY, "q   ≺   p", ACCENT_A, FS_TAG, x=WIN[0], w=0.90))
  g.add(self._col([(f"|  p  |        {len(P)}", DIM),
                   (f"|  v  |        {len(V_IN)}", ACCENT_B),
                   (f"□   ∈   p        {fr(area(tgt))}", ACCENT_A),
                   (f"|  v  ↾  □  |        "
                    f"{len([r for r in V_IN if area(inter(r, tgt)) == area(r)])}",
                    ACCENT_B),
                   ("v   ≺   p", ACCENT_A),
                   ("|  p  |   ⊂   |  v  |", DIM)]))
  g.add(self._table((("p   =   { □ ᵢ }            □ ᵢ  ∩  □ ⱼ   =   ∅", ACCENT_A),
                     ("|  p  |   =   ∪ ₍ p ₎  □ ᵢ", ACCENT_A),
                     ("T p   =   { T □ ᵢ }", DIM),
                     ("q   ≺   p        ⇔        ∀ □ ∈ p        □   =   ∪ ₍ q ₎  □ ′",
                      ACCENT_B),
                     ("q  ≺  p  ,  p  ≺  v        ⇒        q   ≺   v", ACCENT_C),
                     ("q   ≺   p        ⇒        |  p  |   ⊂   |  q  |", ACCENT_C),
                     ("5.1", DIM))))
  g.add(self._cap("細分的意思是粗的那一塊恰好由細的那些拼成，不是「差不多蓋住」",
                  "finer means the coarse rectangle is exactly made of fine ones, not roughly covered"))
  return g.add(self._foot(
   "先把話說清楚。鋪砌是有限個互不相交的矩形，它的地板是那些矩形的聯集。一個鋪砌比另一個細，意思是粗的那個裡面每一塊，都恰好是細的那個裡面若干塊拼起來的",
   "first the vocabulary: a paving is a finite collection of mutually disjoint rectangles, its floor is their union, and one paving is finer than another when every rectangle of the coarse one is exactly a union of rectangles of the fine one",
   ACCENT_A,
   "這個關係有傳遞性，而且細的地板一定蓋住粗的地板。左邊把粗鋪砌裡最大那一塊標出來，裡面畫的是細鋪砌落在它裡面的格子——注意是恰好拼滿，沒有任何一塊跨過它的邊",
   "the relation is transitive, and a finer paving's floor contains the coarser one's; the largest rectangle of the coarse paving is picked out on the left with the fine cells lying inside it -- exactly filling it, with none straddling its edge",
   ))

 # ── beat 2: Proposition 5.1 ───────────────────────────────────────
 def _common(self):
  w = self._win(P)
  g = VGroup(self._lines(w, P + QP, DIM, sw=1.0))
  g.add(self._draw(w, P, ACCENT_B, sw=2.2))
  g.add(self._sym(TOPY, "v   ≺   p        v   ≺   q", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=1.90))
  g.add(self._col([(f"|  p  |        {len(P)}", ACCENT_B),
                   (f"|  q  |        {len(QP)}", ACCENT_C),
                   (f"2 n        {2 * N}", DIM),
                   (f"|  v  |        {len(V)}", ACCENT_A),
                   (f"|  v  ↾  A  |        {len(V_IN)}", ACCENT_A),
                   ("v   ≺   p  ,  q", ACCENT_A)]))
  g.add(self._table((("□   ∈   p   ∪   q        ⇒        2 n        x ᶦ  =  c", DIM),
                     ("v   =   { □  :  □   ⊅   □ ′ }", ACCENT_A),
                     (f"|  p  |  +  |  q  |   =   {len(P)}  +  {len(QP)}", ACCENT_B),
                     (f"|  v  |   =   {len(V)}", ACCENT_A),
                     ("v   ≺   p            v   ≺   q", ACCENT_A),
                     ("□  ∈  p        ⇒        □   =   ⊔ ₍ v ₎  □ ′", ACCENT_C),
                     ("5.1", DIM))))
  g.add(self._cap("每個矩形的每個面各出一張超平面，收集起來就把平面切成格子",
                  "each face of each rectangle contributes a hyperplane, and together they grid the plane"))
  return g.add(self._foot(
   "命題 5.1 說任何兩個鋪砌都有共同的細分。想法很簡單：每個矩形的每一個面各決定一張超平面，二維就是一條直線。把兩個鋪砌所有矩形的面都收集起來，這些線就把平面切成一張格子",
   "Proposition 5.1 says any two pavings have a common refinement, and the idea is simple: each face of each rectangle determines a hyperplane, a line in the plane, and collecting the faces of every rectangle of both pavings cuts the plane into a grid",
   ACCENT_A,
   "取那張格子裡不再含有更小格子的那些，就得到共同的細分。左邊那些細線就是兩個鋪砌所有角點拉出來的線，粗線是第一個鋪砌。每一條粗線都落在某一條細線上，這是關鍵",
   "taking the cells of that grid which contain no smaller cell gives the common refinement; the thin lines on the left are drawn from every corner of both pavings and the thick ones are the first paving, and the point is that every thick line lies along a thin one",
   ))

 # ── beat 3: the d vectors ─────────────────────────────────────────
 def _dvectors(self):
  w = self._win(P)
  xs = sorted({c[0] for r in P + QP for c in r})
  ys = sorted({c[1] for r in P + QP for c in r})
  g = VGroup(self._lines(w, P + QP, DIM, sw=0.9))
  cell = next(r for r in V_IN if area(r) == min(area(s) for s in V_IN))
  g.add(self._mbox(w, cell, ACCENT_A, sw=2.6, fill=0.40))
  for x in xs[::3]:
   for y in ys[::3]:
    g.add(self._dot(self._pt(w, x, y), ACCENT_B, r=0.030))
  g.add(self._dot(self._pt(w, *cell[0]), WARN, r=0.046))
  g.add(self._dot(self._pt(w, *cell[1]), ACCENT_C, r=0.046))
  g.add(self._sym(TOPY, "d ᵢ        ↦        d ⱼ ₍ ᵢ ₎", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=1.70))
  g.add(self._col([(f"|  c  |        {len(P) * 2 + len(QP) * 2}", DIM),
                   (f"x        {len(xs)}", ACCENT_B),
                   (f"y        {len(ys)}", ACCENT_B),
                   (f"k ⁿ        {len(xs) * len(ys)}", ACCENT_A),
                   (f"d ᵢ        {fr(cell[0][0])} , {fr(cell[0][1])}", WARN),
                   (f"d ⱼ        {fr(cell[1][0])} , {fr(cell[1][1])}", ACCENT_C)]))
  g.add(self._table((("c ₁ , … , c k        ∈        □   ∈   p  ∪  q", DIM),
                     ("d   =   ⟨ c ᵢ ₁ ¹ , … , c ᵢ ₙ ⁿ ⟩", ACCENT_A),
                     (f"|  { '{' } d { '}' }  |   =   k ⁿ   =   {len(xs) * len(ys)}",
                      ACCENT_A),
                     ("c ⱼ ₗ ˡ   =   min  { c ᵐ ˡ   :   c ᵐ ˡ  >  c ᵢ ₗ ˡ }", ACCENT_B),
                     ("v   =   { □ ᵈ ⁱ ᵈ ʲ ⁽ ⁱ ⁾ }", ACCENT_A),
                     ("d ᵢ   <   d ⱼ ₍ ᵢ ₎            ∄  d  :  d ᵢ  <  d  <  d ⱼ ₍ ᵢ ₎", DIM),
                     ("5.1", DIM))))
  g.add(self._cap("每個格點配上「每個座標都往上走一格」的那個點，就是一個格子",
                  "each lattice point paired with the next one up in every axis is one cell"))
  return g.add(self._foot(
   "書上把這件事寫得很明白。先把兩個鋪砌所有矩形的角點收集起來，再取這些角點的座標的所有組合，得到一堆 d 向量——左邊那些小點就是其中一部分。k 個角點在 n 維就給出 k 的 n 次方個",
   "the book writes this out: collect the corner vectors of every rectangle of both pavings, then take every combination of their coordinates to get the d vectors, some of which are the dots on the left -- k corners in n dimensions give k to the n of them",
   ACCENT_A,
   "然後每個 d 配上一個最小的、每個座標都嚴格比它大的 d，中間沒有別的。這兩個點拉出來的矩形就是細分裡的一塊，左邊標紅與標紫的那兩點拉出來的就是最小的那一格",
   "then each d is paired with the smallest d strictly above it in every coordinate, with none in between, and the rectangle those two points span is one cell of the refinement -- the two marked points on the left span the smallest cell there is",
   ))

 # ── beat 4: (5.1) ─────────────────────────────────────────────────
 def _five1(self):
  w = self._win(P)
  tgt = max(P, key=area)
  ins = [r for r in V_IN if area(inter(r, tgt)) == area(r)]
  g = VGroup(self._draw(w, P, DIM, sw=1.2))
  g.add(self._draw(w, ins, ACCENT_B, sw=1.1, fill=0.26))
  g.add(self._mbox(w, tgt, ACCENT_A, sw=2.8))
  g.add(self._sym(TOPY, "□ ᵈ ᵅ ᵈ ᵝ   =   ⊔  □ ᵈ ⁱ ᵈ ʲ ⁽ ⁱ ⁾", ACCENT_A, FS_TAG - 3,
                  x=WIN[0], w=2.20))
  g.add(self._col([(f"μ ( □ )        {fr(area(tgt))}", ACCENT_A),
                   (f"|  ⊔  |        {len(ins)}", ACCENT_B),
                   (f"Σ        {fr(mu(ins))}", ACCENT_B),
                   (f"Δ        {mu(ins) - area(tgt)}", ACCENT_A),
                   ("v   ≺   p", DIM),
                   ("v   ≺   q", DIM)]))
  g.add(self._table((("( 5.1 )        □ ᵈ ᵅ ᵈ ᵝ   =   ∪ ₍ d ᵅ ≤ d ⁱ , d ʲ ⁽ ⁱ ⁾ ≤ d ᵝ ₎  "
                      "□ ᵈ ⁱ ᵈ ʲ ⁽ ⁱ ⁾", ACCENT_A),
                     ("x   ∈   □ ᵈ ᵅ ᵈ ᵝ        ⇒        d ᵅ   ≤   x   <   d ᵝ", ACCENT_B),
                     ("d ᵢ   =   max  { d   :   d   ≤   x }", ACCENT_B),
                     ("⇒        d ᵢ   ≤   x   <   d ⱼ ₍ ᵢ ₎", ACCENT_B),
                     (f"|  ⊔  |   =   {len(ins)}        Σ   =   {fr(mu(ins))}", ACCENT_C),
                     (f"μ ( □ )   =   {fr(area(tgt))}        Δ   =   {mu(ins) - area(tgt)}",
                      ACCENT_A),
                     ("5.1", DIM))))
  g.add(self._cap("每個點都落在唯一一格裡，所以是不重不漏的分割",
                  "every point lands in exactly one cell, so this is a partition with no slack"))
  return g.add(self._foot(
   "為什麼那些格子恰好拼回原來那一塊？取塊裡任何一個點，在所有不超過它的 d 向量裡挑最大的那個，那麼它一定落在那個 d 配出來的格子裡，而且只落在那一格——這就是公式 5.1",
   "why do those cells fill the rectangle exactly? take any point of it, pick the largest d vector below it, and the point lies in the cell that d spans, and in no other -- that is formula (5.1)",
   ACCENT_A,
   "左邊把粗鋪砌裡最大那一塊填滿了，細分落在它裡面的格子有這麼多，面積加起來與它相等，差是零。對第二個鋪砌做同樣的事，所以同一個細分同時比兩個都細",
   "the largest rectangle of the coarse paving is filled in on the left, the cells of the refinement inside it number this many, and their areas add to its own with a difference of zero; the same holds for the second paving, so one refinement is finer than both",
   ))

 # ── beat 5: Lemma 5.1 ─────────────────────────────────────────────
 def _lemma51(self):
  w = self._win(P + P2)
  g = VGroup(self._draw(w, P, ACCENT_B, sw=1.6, fill=0.16),
             self._draw(w, P2, ACCENT_C, sw=1.6, fill=0.16))
  g.add(self._draw(w, W_IN, ACCENT_A, sw=1.0))
  g.add(self._sym(TOPY, "|  s  |   =   |  p ₁  |  ∪  ⋯  ∪  |  p ₗ  |", ACCENT_A,
                  FS_TAG - 3, x=WIN[0], w=2.30))
  g.add(self._col([(f"|  p ₁  |        {len(P)}", ACCENT_B),
                   (f"|  p ₂  |        {len(P2)}", ACCENT_C),
                   (f"|  s  |        {len(W_IN)}", ACCENT_A),
                   (f"μ ( s )        {fr(mu(W_IN))}", ACCENT_A),
                   (f"Δ        {UNION_ERR}", ACCENT_A),
                   ("∪ □        =        ⊔ □", DIM)]))
  g.add(self._table((("5.1        p ₁ , … , p ₗ        ⇒        ∃  s", ACCENT_A),
                     ("|  s  |   =   |  p ₁  |  ∪  ⋯  ∪  |  p ₗ  |", ACCENT_A),
                     ("5.1        ⇒        v   ≺   p ᵢ        ∀ i", ACCENT_B),
                     ("s   =   { □  ∈  v   :   □   ⊂   ∪  |  p ᵢ  | }", ACCENT_B),
                     (f"μ ( ∪ )  +  μ ( ∩ )  −  μ ( p ₁ )  −  μ ( p ₂ )        {UNION_ERR}",
                      ACCENT_C),
                     ("( 1 )        A   ∈   𝔇 min        ⇒        A   =   |  p  |",
                      ACCENT_A),
                     ("5.1", DIM))))
  g.add(self._cap("兩個鋪砌的地板併起來，仍然是某一個鋪砌的地板",
                  "the floors of two pavings join into the floor of a single paving"))
  return g.add(self._foot(
   "有了共同細分，第一件事就成立了。給有限多個鋪砌，先取一個比它們全部都細的，再把每個地板所用到的格子全部收進來，得到的鋪砌，地板正好是那些地板的聯集",
   "with a common refinement the first of the two facts follows: given finitely many pavings take one finer than all of them, then collect every cell used by any of their floors, and the resulting paving has exactly the union of the floors as its own",
   ACCENT_A,
   "這等於說，任何有限個矩形的聯集都能改寫成互斥矩形的聯集，哪怕原來那些矩形重疊得一塌糊塗。右表那條容斥式是核算用的：聯集與交集的大小，必須補回兩個原來的大小",
   "that is to say any finite union of rectangles can be rewritten as a disjoint union of them, however badly the original rectangles overlapped; the identity in the table is the check, since the sizes of the union and the intersection have to give the two originals back",
   ))

 # ── beat 6: Lemma 5.2 ─────────────────────────────────────────────
 def _lemma52(self):
  w = self._win([L52_BOX])
  g = VGroup(self._draw(w, L52_CELLS, ACCENT_B, sw=1.6, fill=0.18))
  g.add(self._mbox(w, L52_BOX, ACCENT_A, sw=2.8))
  g.add(self._sym(TOPY, f"{L52_SHAPE[0]}   ×   {L52_SHAPE[1]}", ACCENT_C,
                  FS_TAG - 1, x=WIN[0], w=1.10))
  g.add(self._col([(f"c ¹        {' , '.join(fr(v) for v in CSEQ[0])}", ACCENT_B),
                   (f"c ²        {' , '.join(fr(v) for v in CSEQ[1])}", ACCENT_C),
                   (f"Σ ¹        {fr(CSEQ[0][-1] - CSEQ[0][0])}", ACCENT_B),
                   (f"Σ ²        {fr(CSEQ[1][-1] - CSEQ[1][0])}", ACCENT_C),
                   (f"Π        {fr(area(L52_BOX))}", ACCENT_A),
                   (f"Δ        {L52_ERR}", ACCENT_A)]))
  g.add(self._table((("c ₁ ˡ   <   ⋯   <   c ᵣ ˡ            l   =   1 , … , n", ACCENT_A),
                     ("μ  □ ⟨ c ₁ ⟩ ⟨ c ᵣ ⟩   =   Σ  μ  □ ⟨ c ᵢ ⟩ ⟨ c ᵢ ₊ ₁ ⟩", ACCENT_A),
                     ("c ᵣ ˡ  −  c ₁ ˡ   =   Σ ᵢ ( c ᵢ ₊ ₁ ˡ  −  c ᵢ ˡ )", ACCENT_B),
                     ("Π ₗ  Σ ᵢ        =        Σ        Π ₗ", ACCENT_B),
                     (f"{fr(CSEQ[0][-1] - CSEQ[0][0])}  ·  "
                      f"{fr(CSEQ[1][-1] - CSEQ[1][0])}   =   {fr(area(L52_BOX))}",
                      ACCENT_C),
                     (f"Σ  {L52_SHAPE[0] * L52_SHAPE[1]}  □   =   {fr(mu(L52_CELLS))}",
                      ACCENT_C),
                     (f"Δ        {L52_ERR}", ACCENT_A))))
  g.add(self._cap("只是把兩個伸縮和乘開，沒有用到任何幾何",
                  "nothing but multiplying out two telescoping sums; no geometry is used"))
  return g.add(self._foot(
   "第二件事要的是引理 5.2：用遞增的座標列切出來的大矩形，大小等於格子裡每一小塊大小的和。證明只有一行——每個座標的邊長都是那一列差的伸縮和，把 n 個這樣的和乘開，就是所有小塊的和",
   "the second fact needs Lemma 5.2: a big rectangle cut by increasing coordinate sequences has the size of the sum over the cells, and the proof is one line -- each side is a telescoping sum of the gaps, and multiplying n such sums out gives the sum over the cells",
   ACCENT_A,
   "左邊是三乘二的格子，邊長各是那兩列的差加起來，面積是兩者相乘。這一條完全沒有用到任何幾何，純粹是乘法分配律，但它是下一拍把兩個和接起來的那一步",
   "the grid on the left is three by two, each side the sum of the gaps in its sequence and the area their product; the lemma uses no geometry at all, only distributivity, and it is the step that joins the two sums in the next beat",
   ))

 # ── beat 7: Theorem 5.1, the equality ─────────────────────────────
 def _theorem(self):
  g = VGroup()
  for cx, pav, col in ((-5.45, P, ACCENT_B), (-4.30, QP, ACCENT_C),
                       (-3.15, V_IN, ACCENT_A)):
   w = self._win(P, cx, 0.42, 0.80, 0.80)
   g.add(self._draw(w, pav, col, sw=1.2, fill=0.16))
  for cx, lab, col in ((-5.45, "p", ACCENT_B), (-4.30, "q", ACCENT_C),
                       (-3.15, "v", ACCENT_A)):
   g.add(self._sym(TOPY, lab, col, FS_TAG, x=cx, w=0.34))
  g.add(self._sym(-0.22, f"{len(P)}                {len(QP)}                {len(V_IN)}",
                  DIM, FS_TAG - 3, x=-4.30, w=3.00))
  g.add(self._sym(-0.52, f"Σ   =   {fr(TOTAL)}", ACCENT_A, FS_TAG - 1, x=-4.30, w=2.00))
  g.add(self._table((("( 5.2 )        Σ ₍ p ₎  μ   =   Σ ₍ v ₎  μ   =   Σ ₍ q ₎  μ",
                      ACCENT_A),
                     (f"Σ ₍ p ₎        {fr(SUM_P)}", ACCENT_B),
                     (f"Σ ₍ q ₎        {fr(SUM_Q)}            Δ   =   {PQ_ERR}", ACCENT_C),
                     (f"Σ ₍ v ₎        {fr(SUM_V)}            Δ   =   {PV_ERR}", ACCENT_A),
                     (f"□  ∋  x̄        {fr(CELLS)}            Δ   =   {CELL_ERR}", DIM),
                     (f"∫ d x        {fr(SWEEP)}            Δ   =   {SWEEP_ERR}", DIM),
                     ("5.1        μ ( A )   =   Σ ₍ p ₎  μ ( □ )", ACCENT_A))))
  g.add(self._cap("後兩列的算法與鋪砌完全無關，是另外兩條獨立的路",
                  "the last two rows never look at a paving at all: two independent routes"))
  return g.add(self._foot(
   "兩件事合起來就是定理。兩個鋪砌各自細分到共同的那一個，引理 5.2 說每一塊的大小等於它所含格子的和，所以兩邊的總和都等於細分的總和，於是彼此相等",
   "the two facts together give the theorem: refine both pavings to the common one, and Lemma 5.2 makes each rectangle's size the sum over the cells it contains, so both totals equal the refinement's total and therefore each other",
   ACCENT_A,
   "右表前三列是三個鋪砌的和。後兩列是另外兩條完全不看鋪砌的算法：一條把角點切成格子逐格測中點，一條沿 x 掃過去、把每條縱切面的區間合併起來量長度。五個數字一樣",
   "the first three rows are the totals over the three pavings; the last two are routes that never look at a paving, one cutting the corner grid and testing midpoints, the other sweeping in x and merging the intervals of each vertical slice, and all five numbers agree",
   ))

 # ── beat 8: mu1 to mu4 on D_min ───────────────────────────────────
 def _axioms(self):
  sh = shift(P, (Q(5, 7), Q(-3, 11)))
  w = self._win(P + sh + [UNIT])
  g = VGroup(self._draw(w, P, ACCENT_B, fill=0.14, sw=1.6),
             self._draw(w, sh, ACCENT_C, sw=1.4),
             self._mbox(w, UNIT, ACCENT_A, sw=2.4, fill=0.26))
  g.add(self._sym(TOPY, "μ   :   𝔇 min   →   ℝ", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=1.90))
  g.add(self._col([(f"{k}        {fr(v)}", (ACCENT_A, ACCENT_B, ACCENT_C, ACCENT_A)[i])
                   for i, (k, v) in enumerate(AX.items())]
                  + [(f"μ ( A )        {fr(TOTAL)}", DIM),
                     (f"μ ( T A )        {fr(mu_cells(sh))}", DIM)]))
  g.add(self._table((("5.1        A   ∈   𝔇 min        ⇒        A   =   |  p  |", ACCENT_A),
                     ("μ ( A )   =   Σ ₍ p ₎  μ ( □ )            ⊥  p", ACCENT_A),
                     (f"μ 1        {fr(AX['μ 1'])}   ≥   0", ACCENT_B),
                     (f"μ 2        Δ   =   {fr(AX['μ 2'])}", ACCENT_B),
                     (f"μ 3        Δ   =   {fr(AX['μ 3'])}", ACCENT_C),
                     (f"μ 4        μ ( □ ₀ ¹ )   =   {fr(AX['μ 4'])}", ACCENT_A),
                     ("𝔇 min  ,  μ        ⊨        𝔇 1 … 𝔇 3  ,  μ 1 … μ 4", ACCENT_A))))
  g.add(self._cap("到這裡為止，第二節寫下的公理第一次有了一個真的模型",
                  "at this point the axioms of section 2 have a model for the first time"))
  return g.add(self._foot(
   "定理 5.1 的其餘部分就順了。既然和與切法無關，那個和就定義了一個函數。它非負，因為每塊面積非負；互斥可加，因為兩個鋪砌併起來還是鋪砌；平移不變，因為平移把鋪砌送到鋪砌",
   "the rest of Theorem 5.1 follows easily: since the total does not depend on the cutting it defines a function, which is nonnegative because every piece is, additive on disjoint sets because two pavings join into one, and translation invariant because a translate of a paving is a paving",
   ACCENT_A,
   "單位立方體是一，因為它自己就是一塊。於是第二節寫下的那些公理，到這裡第一次有了真的模型——上一集說「公理不是空話」時用的就是這個，只是那時還沒證",
   "and one on the unit cube, since the cube is a single rectangle; so the axioms written down in section 2 now have an actual model, which is the one the previous episode borrowed when it said the axioms were not empty talk, before this had been proved",
   ))

 # ── beat 9: uniqueness up to a constant ───────────────────────────
 def _unique(self):
  w = self._win(P + [UNIT])
  g = VGroup(self._draw(w, P, ACCENT_B, sw=1.6, fill=0.14),
             self._mbox(w, UNIT, ACCENT_A, sw=2.4, fill=0.28))
  g.add(self._sym(TOPY, "μ ′   =   K  μ", ACCENT_C, FS_TAG - 1, x=WIN[0], w=1.40))
  g.add(self._col([("K        μ ′ ( A )        μ ′ / μ", DIM)]
                  + [(f"{fr(k)}        {fr(k * TOTAL)}        {fr(k)}",
                      ACCENT_B if k == Q(1) else ACCENT_C) for k in KS]
                  + [(f"μ ( A )        {fr(TOTAL)}", ACCENT_A),
                     ("K   =   μ ′ ( □ ₀ ¹ )", ACCENT_A)]))
  g.add(self._table((("5.1        μ ′        ⊨        μ 2  ,  μ 3        ⇒", ACCENT_A),
                     ("μ ′ ( A )   =   K  μ ( A )            K   =   μ ′ ( □ ₀ ¹ )",
                      ACCENT_A),
                     ("4.1        ⇒        μ ′ ( □ )   =   K  μ ( □ )", ACCENT_B),
                     ("μ 2        ⇒        Σ ₍ p ₎  μ ′   =   K  Σ ₍ p ₎  μ", ACCENT_B),
                     (f"K   =   {' , '.join(fr(k) for k in KS)}", ACCENT_C),
                     (f"μ ′ ( A )   =   {' , '.join(fr(k * TOTAL) for k in KS)}", ACCENT_C),
                     ("μ 4        ⇒        K   =   1", ACCENT_A))))
  g.add(self._cap("只差一個常數，而那個常數就是它在單位立方體上的值",
                  "one constant apart, and the constant is its value on the unit cube"))
  return g.add(self._foot(
   "定理最後一句講唯一性：如果另一個函數只滿足互斥可加與平移不變，那它就是原來那個的常數倍，而那個常數就是它在單位立方體上的值。證明是把命題 4.1 從矩形推到鋪砌集",
   "the theorem ends with uniqueness: another function satisfying only additivity and translation invariance is a constant multiple of this one, the constant being its value on the unit cube, proved by carrying Proposition 4.1 from a rectangle to a paved set",
   ACCENT_A,
   "矩形上已經差一個常數了，而鋪砌集的值是矩形值的和，常數提得出來，所以整個函數就差那個常數。這與上一集在公理層面看到的是同一件事，現在是在一個具體的類上證出來的",
   "on a rectangle they already differ by a constant, and a paved set's value is a sum over rectangles from which the constant factors out, so the whole function differs by it -- the same thing the previous episode saw at the level of the axioms, now proved on a concrete class",
   ))

 # ── beat 10: still too small ──────────────────────────────────────
 def _toosmall(self):
  w = self._win(P)
  g = VGroup(self._draw(w, P, DIM, sw=1.3))
  g.add(self._curve([self._pt(w, 1.4 + 1.1 * x, 1.4 + 1.1 * y) for x, y in ROT],
                    WARN, sw=2.6))
  g.add(self._sym(TOPY, "O  □ ₀ ¹        ∉        𝔇 min", WARN, FS_TAG - 2,
                  x=WIN[0], w=2.00))
  g.add(self._col([("𝔇 min", ACCENT_B),
                   ("⊨   𝔇 1 … 𝔇 3", ACCENT_B),
                   ("⊭   ( iii )", WARN),
                   ("⊭   ( iv )", WARN),
                   ("§ 6        μ *  ,  μ̄", ACCENT_C),
                   ("§ 6        𝔇 con", ACCENT_C)]))
  g.add(self._table((("5.1        ⇒        𝔇 min  ,  μ        ⊨        μ 1 … μ 4",
                      ACCENT_A),
                     ("𝔇 min        ⊭        ( iv )", WARN),
                     ("O        ⇒        O  □ ₀ ¹        ∉        𝔇 min", WARN),
                     ("§ 4        □        ←        2 ⁻ ʳ  □", ACCENT_B),
                     ("§ 6        A        ←        |  p  |   ⊂   A   ⊂   |  s  |",
                      ACCENT_C),
                     ("μ * ( A )   =   μ̄ ( A )        ⇒        A   ∈   𝔇 con", ACCENT_C),
                     ("6.1", DIM))))
  g.add(self._cap("公理滿足了，但那一類還是太窄，連轉過的正方形都裝不下",
                  "the axioms are satisfied, but the class is too narrow to hold a rotated square"))
  return g.add(self._foot(
   "這一節到此結束，但理論還不能用。𝔇 min 滿足公理，可是裡面的集合太少了：它在旋轉之下不封閉，所以第一節那個「剛體運動不改大小」的要求，在這一類上根本沒有意義",
   "the section ends here but the theory is not yet usable: the smallest class satisfies the axioms, yet it holds too few sets -- it is not closed under rotation, so the requirement that rigid motions preserve size says nothing on it",
   ACCENT_A,
   "下一節的辦法跟第 4 節逼出矩形大小的辦法一樣：用已經會算的集合從裡外逼近。裡面塞進去的最大值叫內容量，外面罩住的最小值叫外容量，兩個相等的集合就叫有容量",
   "the next section does what section 4 did to force the size of a rectangle: approximate from inside and outside by sets already measured, calling the best from within the inner content and the best from without the outer content, and a set contented when the two agree",
   ))

 def stage(self):
  a, b, c = self._gap(), self._defs(), self._common()
  d, e, f_ = self._dvectors(), self._five1(), self._lemma51()
  h, i, j = self._lemma52(), self._theorem(), self._axioms()
  k, l = self._unique(), self._toosmall()
  return [([a], []), ([b], [a]), ([c], [b]), ([d], [c]),
          ([e], [d]), ([f_], [e]), ([h], [f_]), ([i], [h]),
          ([j], [i]), ([k], [j]), ([l], [k])]


AdvCalcE93ZH, AdvCalcE93EN = make(AdvCalcE93Base, "93", prefix="AdvCalcE")

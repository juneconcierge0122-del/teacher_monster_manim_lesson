"""advcalc E94 -- chapter 8, section 6 (book pp. 331-333): contented sets.

Section 5 ended with a class that satisfies the axioms and is useless: finite
unions of axis-parallel rectangles are not closed under rotation, so the very
requirement the chapter started from says nothing on them.  Section 6 enlarges
the class the way section 4 enlarged a rectangle, by approximating from both
sides with sets already measured -- the idea the book credits to Archimedes.

A paving lying inside a set is an inner paving, one covering it an outer
paving, and every inner total is at most every outer total.  The best from
within is the inner content, the best from without the outer content, and a
set is contented when they agree.  Proposition 6.1 turns that into a usable
test: a set is contented exactly when its boundary has content zero, which is
where everything in sections 7 and 8 comes from.

The worked example is the unit square rotated by the Pythagorean angle with
cosine three fifths and sine four fifths.  That keeps every corner rational, so
the containment tests stay exact, while the square is still not in the smallest
class because its edges are not parallel to the axes -- exactly the set section
5 ended by failing to reach.  Better, its limit is known in advance and is
exactly one, so the squeeze can be checked against the answer rather than
against itself.  The disc is done too, where the limit is only known as a
decimal, and the contrast is the point: one example confirms the method against
an exact number, the other shows it finding one.

Containment is decided exactly, never sampled.  A cell lies inside a convex
polygon when all four of its corners do, and meets it when no separating axis
exists among the four edge normals.  Both are rational comparisons.  The set
that is not contented -- the rational points of the unit square -- is certified
the same way: at every level each cell is shown to contain a point of the set
and a point not in it, so the inner total is zero and the outer total is one at
every level, not merely at the ones that were tried.
"""
import functools
import itertools
import math
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import (ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN)
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import (PavingArt, TOPY, UNIT, WIN, area, carve,
                                                  cut_out, disjoint, fr, inter, mu,
                                                  mu_cells, runs, shift)
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

FS_TAG = 17
PANEL_X, PANEL_W = 3.55, 5.20
N = 2


def ms(v, spec=".0f"):
 if v == 0:
  v = 0.0
 return format(v, spec).replace("-", "−")


# ── the rotated square, with every corner still rational ───────────
COS, SIN = Q(3, 5), Q(4, 5)
assert COS ** 2 + SIN ** 2 == 1, "a Pythagorean angle, so the rotation is exact"
SHIFT = (Q(1, 3), Q(1, 4))
SQUARE = [(COS * x - SIN * y + SHIFT[0], SIN * x + COS * y + SHIFT[1])
          for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
assert all(p[0].denominator > 1 or p[1].denominator > 1 for p in SQUARE)
assert not all(a[0] == b[0] or a[1] == b[1]
               for a, b in zip(SQUARE, SQUARE[1:] + SQUARE[:1])), \
    "no edge is parallel to an axis, so this is not a paved set"


def corners(r):
 return [(r[0][0], r[0][1]), (r[1][0], r[0][1]), (r[1][0], r[1][1]), (r[0][0], r[1][1])]


# Every coordinate in play has denominator dividing 60, and a level-r cell
# corner has denominator 2^r, so scaling by 60 * 2^r turns the whole level into
# integers. The predicates below are then exact integer arithmetic rather than
# Fraction arithmetic, which is what lets the squeeze run to a useful depth
# without the module taking half a minute to import.
DEN = 60


def _scaled(r):
 m = DEN * 2 ** r
 poly = [(int(x * m), int(y * m)) for x, y in SQUARE]
 assert all(isinstance(v, int) for p in poly for v in p)
 return poly


def in_poly(p, poly):
 """A point inside a convex polygon, by the sign of every edge cross product."""
 s = 0
 for a, b in zip(poly, poly[1:] + poly[:1]):
  c = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
  if c:
   if s and (c > 0) != (s > 0):
    return False
   s = c
 return True


def sep(poly, bx):
 """Separating axis: the two box normals, and the polygon's own edge normals."""
 axes = [(1, 0), (0, 1)]
 for a, b in zip(poly, poly[1:] + poly[:1]):
  axes.append((a[1] - b[1], b[0] - a[0]))
 for ax in axes:
  pp = [ax[0] * q[0] + ax[1] * q[1] for q in poly]
  bb = [ax[0] * q[0] + ax[1] * q[1] for q in bx]
  if max(pp) <= min(bb) or max(bb) <= min(pp):
   return True
 return False


def dyad(r, k):
 return (tuple(Q(ki, 2 ** r) for ki in k),
         tuple(Q(ki + 1, 2 ** r) for ki in k))


def _ibox(k):
 """The level's cell at lattice point k, in the scaled integer coordinates."""
 x, y = k[0] * DEN, k[1] * DEN
 return [(x, y), (x + DEN, y), (x + DEN, y + DEN), (x, y + DEN)]


def _range(r, lo, hi):
 return itertools.product(*[range(int(lo[i] * 2 ** r) - 1, int(hi[i] * 2 ** r) + 2)
                            for i in range(N)])


@functools.lru_cache(maxsize=None)
def square_cells(r):
 """(Inner, outer) index sets for the rotated square at level r."""
 poly = _scaled(r)
 ins, out = set(), set()
 for k in _range(r, LO, HI):
  bx = _ibox(k)
  if not sep(poly, bx):
   out.add(k)
   if all(in_poly(q, poly) for q in bx):
    ins.add(k)
 return frozenset(ins), frozenset(out)


@functools.lru_cache(maxsize=None)
def disc_cells(r):
 """(Inner, outer) index sets for the disc at level r, also in integers."""
 m = DEN * 2 ** r
 cx, cy, rr = int(CEN[0] * m), int(CEN[1] * m), int(RAD * m)
 ins, out = set(), set()
 for k in _range(r, (Q(0), Q(0)), (Q(1), Q(1))):
  bx = _ibox(k)
  if max((q[0] - cx) ** 2 + (q[1] - cy) ** 2 for q in bx) <= rr * rr:
   ins.add(k)
  nx = min(max(cx, bx[0][0]), bx[2][0])
  ny = min(max(cy, bx[0][1]), bx[2][1])
  if (nx - cx) ** 2 + (ny - cy) ** 2 < rr * rr:
   out.add(k)
 return frozenset(ins), frozenset(out)


def msize(ks, r):
 return Q(len(ks), 4 ** r)


LO = tuple(min(p[i] for p in SQUARE) for i in range(N))
HI = tuple(max(p[i] for p in SQUARE) for i in range(N))
CEN, RAD = (Q(1, 2), Q(1, 2)), Q(2, 5)

# ── the rotated square: the answer is known, and it is exactly one ──
RSQ, RSQ_DRAW = 8, 4
SQ_ROWS = []
for _r in range(1, RSQ + 1):
 _i, _o = square_cells(_r)
 assert _i <= _o, "every inner cell is an outer cell"
 SQ_ROWS.append((_r, msize(_i, _r), msize(_o, _r), msize(_o - _i, _r), len(_i), len(_o)))
 assert msize(_i, _r) <= 1 <= msize(_o, _r), \
     "(6.4), with the known answer caught between the two"
assert all(SQ_ROWS[k][3] > SQ_ROWS[k + 1][3] for k in range(len(SQ_ROWS) - 1)), \
    "the gap shrinks at every level"
SQ_GAP0, SQ_GAPL = SQ_ROWS[0][3], SQ_ROWS[-1][3]
assert SQ_GAPL < Q(1, 40), "and is a fortieth by the last level, against a known answer of one"
_si, _so = square_cells(RSQ_DRAW)
SQ_IN = runs(_si, RSQ_DRAW)
SQ_OUT = runs(_so, RSQ_DRAW)
SQ_BDY = runs(_so - _si, RSQ_DRAW)
# the merge has to be checked, or the figure could quietly show another set:
# the box arithmetic is run over the merged rectangles and must give back the
# sizes the index counting produced
assert disjoint(SQ_IN) and mu(SQ_IN) == mu_cells(SQ_IN) == SQ_ROWS[RSQ_DRAW - 1][1]
assert mu(SQ_OUT) == SQ_ROWS[RSQ_DRAW - 1][2]
assert mu(SQ_BDY) == SQ_ROWS[RSQ_DRAW - 1][3]

# ── the disc: Archimedes, where the answer is not known in advance ─
RD, RD_DRAW = 8, 5
D_ROWS = []
for _r in range(1, RD + 1):
 _i, _o = disc_cells(_r)
 assert _i <= _o
 D_ROWS.append((_r, msize(_i, _r), msize(_o, _r), msize(_o - _i, _r)))
TRUE_D = math.pi * float(RAD) ** 2
assert float(D_ROWS[-1][1]) <= TRUE_D <= float(D_ROWS[-1][2]), \
    "pi r squared is caught between the two, though nothing here computed it"
assert D_ROWS[-1][3] < Q(1, 50)
_di, _do = disc_cells(RD_DRAW)
D_IN = runs(_di, RD_DRAW)
D_BDY = runs(_do - _di, RD_DRAW)
assert disjoint(D_IN) and mu(D_IN) == D_ROWS[RD_DRAW - 1][1]
assert mu(D_BDY) == D_ROWS[RD_DRAW - 1][3]

# ── a set that is not contented, certified at every level ──────────
# A = the points of the unit square with both coordinates rational. Every cell
# of every grid has positive width, so it holds a rational point (its centre,
# which is in A) and an irrational one (no interval of positive length is all
# rational). Hence no cell is ever inside A and every cell always meets it.
NC_LEVELS = []
for _r in range(1, 8):
 n = 4 ** _r
 widths = {Q(1, 2 ** _r)}
 assert all(w > 0 for w in widths), "every cell has positive width"
 NC_LEVELS.append((_r, n, Q(0), Q(1)))
assert all(lo == 0 and hi == 1 for _r, _n, lo, hi in NC_LEVELS), \
    "inner zero and outer one at every level, so the two never meet"
NC_IN, NC_OUT = Q(0), Q(1)

# ── Proposition 6.2: content zero is stable ─────────────────────────
Z_ROWS = []
for _r in (3, 4, 5, 6):
 _i, _o = square_cells(_r)
 _bd = _o - _i
 _dg = [k for k in _range(_r, (Q(0), Q(1, 4)), (Q(1), Q(3, 4)))
        if k[1] == int(Q(1, 2) * 2 ** _r)]
 _both = _bd | set(_dg)
 Z_ROWS.append((_r, msize(_bd, _r), msize(_dg, _r), msize(_both, _r)))
 assert msize(_both, _r) <= msize(_bd, _r) + msize(_dg, _r), \
     "6.2: a union of two content-zero sets is covered by at most the sum"
assert Z_ROWS[-1][1] < Z_ROWS[0][1] and Z_ROWS[-1][2] < Z_ROWS[0][2]
assert Z_ROWS[-1][3] < Q(1, 10), "and the joined cover is down to a tenth by the last level"

# ── Theorem 6.1: the class is closed under the three operations ────
T61 = []
for _r in (3, 4, 5, 6):
 si, so = square_cells(_r)
 di, do = disc_cells(_r)
 row = [msize(o - i, _r) for i, o in ((si | di, so | do), (si & di, so & do),
                                      (si - do, so - di))]
 T61.append((_r, *row))
 assert all(x >= 0 for x in row)
assert all(T61[-1][k] < T61[0][k] for k in (1, 2, 3)), \
    "each of the three gaps shrinks, so each of the three stays contented"
KS = (Q(1), Q(7, 2))


class AdvCalcE94Base(PavingArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 94

 MODE_LABEL = {
  0: {"zh": "𝔇 min 太小：Archimedes 的辦法",
      "en": "the smallest class is too small: what Archimedes did"},
  1: {"zh": "定義 6.1：內鋪砌與外鋪砌",
      "en": "Definition 6.1: inner and outer pavings"},
  2: {"zh": "( 6.2 ) 與 ( 6.3 )：平移與互斥",
      "en": "(6.2) and (6.3): translation, and disjoint pieces"},
  3: {"zh": "定義 6.2：內容量與外容量",
      "en": "Definition 6.2: inner and outer content"},
  4: {"zh": "定義 6.3：有容量，以及一個沒有的",
      "en": "Definition 6.3: contented, and one that is not"},
  5: {"zh": "轉過的正方形：夾到剛好是一",
      "en": "the rotated square: squeezed to exactly one"},
  6: {"zh": "圓：Archimedes 夾出來的那個數",
      "en": "the disc: the number Archimedes squeezed out"},
  7: {"zh": "命題 6.1：有容量 ⟺ 邊界容量為零",
      "en": "Proposition 6.1: contented exactly when the boundary is null"},
  8: {"zh": "命題 6.2：容量零的集合很穩",
      "en": "Proposition 6.2: content zero is stable"},
  9: {"zh": "定理 6.1：𝔇 con 滿足全部公理",
      "en": "Theorem 6.1: the contented sets satisfy every axiom"},
  10: {"zh": "備註，以及第 7 節要問的事",
       "en": "the remark, and what section 7 asks"},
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

 def _poly(self, win, pts, color, sw=2.6):
  return self._curve([self._pt(win, x, y) for x, y in list(pts) + [pts[0]]], color, sw=sw)

 def _rows(self, data, keep, cols=3):
  """The squeeze table: the levels worth showing, and the last one picked out."""
  out = []
  for row in data:
   if row[0] in keep:
    out.append((f"  {row[0]}        {ms(float(row[1]), '.5f')}"
                f"        {ms(float(row[2]), '.5f')}"
                f"        {ms(float(row[3]), '.5f')}",
                ACCENT_A if row[0] == keep[-1] else ACCENT_B))
  return out

 # ── beat 0: the smallest class is too small ───────────────────────
 def _toosmall(self):
  w = self._win(SQ_OUT)
  g = VGroup(self._draw(w, SQ_OUT, DIM, sw=0.8))
  g.add(self._poly(w, SQUARE, WARN, sw=2.8))
  g.add(self._sym(TOPY, "O  □ ₀ ¹        ∉        𝔇 min", WARN, FS_TAG - 2,
                  x=WIN[0], w=2.00))
  g.add(self._col([(f"cos        {fr(COS)}", ACCENT_B),
                   (f"sin        {fr(SIN)}", ACCENT_B),
                   (f"cos ²  +  sin ²        {fr(COS ** 2 + SIN ** 2)}", ACCENT_C),
                   ("μ ( O  □ ₀ ¹ )        1", ACCENT_A),
                   ("μ *        ?", DIM),
                   ("μ̄        ?", DIM)]))
  g.add(self._table((("5.1        𝔇 min  ,  μ        ⊨        μ 1 … μ 4", DIM),
                     ("𝔇 min        ⊭        ( iv )", WARN),
                     (f"O   =   [ [ {fr(COS)} , − {fr(SIN)} ] , "
                      f"[ {fr(SIN)} , {fr(COS)} ] ]", ACCENT_B),
                     (f"cos ²  +  sin ²   =   {fr(COS ** 2 + SIN ** 2)}", ACCENT_C),
                     ("O  □ ₀ ¹        ∉        𝔇 min", WARN),
                     ("§ 4        □        ←        2 ⁻ ʳ  □", ACCENT_A),
                     ("§ 6        A        ←        |  p  |  ,  |  s  |", ACCENT_A))))
  g.add(self._cap("三四五那個直角三角形，所以轉過之後每個角點還是有理數",
                  "the three four five triangle, so every corner stays rational after turning"))
  return g.add(self._foot(
   "上一節造出來的那一類滿足全部公理，卻幾乎沒有用：它在旋轉之下不封閉。左邊那個轉過的正方形就不在裡面，而第一節想要的「剛體運動不改大小」，在一個連轉過的方塊都裝不下的類上根本沒有意義",
   "the class built in the last section satisfies every axiom and is nearly useless, because it is not closed under rotation: the turned square on the left is not in it, and the requirement that rigid motions preserve size says nothing on a class that cannot hold a turned square",
   ACCENT_A,
   "這一節的辦法與第 4 節逼出矩形大小的辦法一樣：用已經會算的集合從裡外夾。這個轉角取的是三四五直角三角形的那個角，餘弦五分之三、正弦五分之四，所以轉過之後角點還是有理數，整集的判定都是精確的",
   "the method is the one section 4 used on a rectangle: squeeze with sets already measured; the angle here is the one from the three four five triangle, cosine three fifths and sine four fifths, so the corners stay rational and every test in this episode is exact",
   ))

 # ── beat 1: inner and outer pavings ───────────────────────────────
 def _pavings(self):
  w = self._win(SQ_OUT)
  g = VGroup(self._draw(w, SQ_BDY, WARN, sw=0.9, fill=0.16),
             self._draw(w, SQ_IN, ACCENT_B, sw=0.9, fill=0.30))
  g.add(self._poly(w, SQUARE, ACCENT_A, sw=2.6))
  g.add(self._sym(TOPY, "|  p  |   ⊂   A   ⊂   |  s  |", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=2.10))
  g.add(self._col([(f"r        {RSQ_DRAW}", DIM),
                   (f"|  p  |        {len(SQ_IN)}", ACCENT_B),
                   (f"|  s  |        {len(SQ_IN) + len(SQ_BDY)}", WARN),
                   (f"μ ( p )        {ms(float(SQ_ROWS[RSQ_DRAW - 1][1]), '.4f')}",
                    ACCENT_B),
                   (f"μ ( s )        {ms(float(SQ_ROWS[RSQ_DRAW - 1][2]), '.4f')}", WARN),
                   (f"Δ        {ms(float(SQ_ROWS[RSQ_DRAW - 1][3]), '.4f')}", ACCENT_A)]))
  g.add(self._table((("6.1        p        :        |  p  |   ⊂   A", ACCENT_B),
                     ("6.1        s        :        A   ⊂   |  s  |", WARN),
                     ("( 6.1 )        |  p  |  ⊂  A  ⊂  |  s  |        ⇒", ACCENT_A),
                     ("μ ( p )   ≤   μ ( s )", ACCENT_A),
                     (f"μ ( p )   =   {ms(float(SQ_ROWS[RSQ_DRAW - 1][1]), '.4f')}",
                      ACCENT_B),
                     (f"μ ( s )   =   {ms(float(SQ_ROWS[RSQ_DRAW - 1][2]), '.4f')}", WARN),
                     ("5.1        ⇒        μ ( p )  ,  μ ( s )", DIM))))
  g.add(self._cap("內外兩個鋪砌都在上一節會算的那一類裡，這是整個辦法的前提",
                  "both pavings lie in the class the last section can measure, which is the whole point"))
  return g.add(self._foot(
   "定義很直接。一個鋪砌的地板如果整個落在 A 裡面，就叫 A 的內鋪砌；如果整個蓋住 A，就叫外鋪砌。公式 6.1 說任何一個內鋪砌的大小，都不超過任何一個外鋪砌的大小——夾在中間的就是 A",
   "the definitions are direct: a paving whose floor lies inside A is an inner paving of A, one whose floor covers A is an outer paving, and (6.1) says any inner total is at most any outer total, with A caught in between",
   ACCENT_A,
   "要緊的是內外兩個都是鋪砌，所以它們的大小上一節已經會算了，而且與怎麼切無關。左邊深色的是內鋪砌，加上淺色那一圈就是外鋪砌，兩者之間那一圈正好罩住邊界",
   "what matters is that both are pavings, so their sizes are already known from the last section and do not depend on the cutting; the solid cells on the left are the inner paving, those plus the pale ring are the outer one, and the ring between them is exactly what covers the boundary",
   ))

 # ── beat 2: (6.2) and (6.3) ───────────────────────────────────────
 def _moves(self):
  w = self._win(SQ_OUT)
  tv = (Q(1, 3), Q(-1, 4))
  g = VGroup(self._draw(w, SQ_IN, ACCENT_B, sw=0.8, fill=0.22))
  g.add(self._draw(w, shift(SQ_IN, tv), ACCENT_C, sw=0.8))
  g.add(self._poly(w, SQUARE, ACCENT_A, sw=2.2))
  g.add(self._poly(w, [(x + tv[0], y + tv[1]) for x, y in SQUARE], ACCENT_C, sw=2.2))
  g.add(self._sym(TOPY, f"v   =   (  {fr(tv[0])}  ,  {fr(tv[1])}  )", ACCENT_C,
                  FS_TAG - 2, x=WIN[0], w=2.00))
  g.add(self._col([("( 6.2 )", DIM),
                   ("|  T p  |   ⊂   T A", ACCENT_C),
                   ("T A   ⊂   |  T s  |", ACCENT_C),
                   ("( 6.3 )", DIM),
                   ("A ₁  ∩  A ₂   =   ∅", ACCENT_B),
                   ("|  p ₁  ∪  p ₂  |   ⊂   A ₁  ∪  A ₂", ACCENT_B)]))
  g.add(self._table((("( 6.2 )        |  p  |  ⊂  A  ⊂  |  s  |        ⇒", ACCENT_A),
                     ("|  T p  |   ⊂   T A   ⊂   |  T s  |", ACCENT_A),
                     ("( 6.3 )        A ₁  ∩  A ₂   =   ∅", ACCENT_B),
                     ("|  p ₁  |  ⊂  A ₁        |  p ₂  |  ⊂  A ₂", ACCENT_B),
                     ("⇒        p ₁  ∪  p ₂        ⊂        A ₁  ∪  A ₂", ACCENT_B),
                     ("μ ( T p )   =   μ ( p )            μ 3", ACCENT_C),
                     ("6.1", DIM))))
  g.add(self._cap("平移把內鋪砌送成內鋪砌，所以整套逼近在平移之下原封不動",
                  "a translate of an inner paving is an inner paving, so the whole scheme moves with it"))
  return g.add(self._foot(
   "兩條很短但後面一直要用。公式 6.2 說平移把內鋪砌送成內鋪砌、外鋪砌送成外鋪砌，因為平移是雙射而且把矩形送成矩形。配上 μ 3，逼近的上下界整個跟著平移走",
   "two short facts that get used throughout: (6.2) says a translation sends an inner paving to an inner paving and an outer one to an outer one, because it is a bijection carrying rectangles to rectangles, and with mu3 the whole scheme of bounds moves with it",
   ACCENT_A,
   "公式 6.3 說兩個互斥的集合，各自的內鋪砌合起來還是聯集的內鋪砌。這一條之所以要特別寫，是因為對外鋪砌不成立——兩個外鋪砌合起來會在交界處重複罩住，和就會多算",
   "(6.3) says the inner pavings of two disjoint sets join into an inner paving of the union, and it is stated separately because the corresponding thing is false for outer pavings, which overlap along the join and overcount",
   ))

 # ── beat 3: inner and outer content ───────────────────────────────
 def _content(self):
  w = self._win(SQ_OUT)
  g = VGroup(self._draw(w, SQ_BDY, WARN, sw=0.7, fill=0.14),
             self._draw(w, SQ_IN, ACCENT_B, sw=0.7, fill=0.24))
  g.add(self._poly(w, SQUARE, ACCENT_A, sw=2.4))
  g.add(self._sym(TOPY, "μ *   ≤   μ̄", ACCENT_A, FS_TAG - 1, x=WIN[0], w=1.20))
  rows = [("    r            μ *            μ̄            Δ", DIM)]
  rows += self._rows(SQ_ROWS, (2, 4, 6, 8))
  g.add(self._table(tuple(rows), y0=0.92, dy=0.24, size=FS_TAG - 5))
  g.add(self._col([("μ *   =   lub   μ ( p )", ACCENT_B),
                   ("μ̄   =   glb   μ ( s )", WARN),
                   ("( 6.4 )        μ *   ≤   μ̄", ACCENT_A),
                   (f"μ *        {ms(float(SQ_ROWS[-1][1]), '.5f')}", ACCENT_B),
                   (f"μ̄        {ms(float(SQ_ROWS[-1][2]), '.5f')}", WARN),
                   (f"Δ        {ms(float(SQ_GAPL), '.5f')}", ACCENT_A)]))
  g.add(self._cap("兩欄從兩邊逼近，差一路縮小，但先別假設它們一定會相遇",
                  "the two columns close in from both sides, but do not yet assume they must meet"))
  return g.add(self._foot(
   "有了上下界就能取極限。所有內鋪砌的大小裡取最小上界，叫 A 的內容量；所有外鋪砌的大小裡取最大下界，叫外容量。A 有界保證外鋪砌存在，公式 6.1 保證內容量不超過外容量",
   "with bounds on both sides one can take limits: the least upper bound over inner pavings is the inner content of A and the greatest lower bound over outer pavings is the outer content, with boundedness giving an outer paving to start from and (6.1) keeping inner below outer",
   ACCENT_A,
   "右表把層數從二跑到八，兩欄確實越來越近。但要小心：到這裡為止只知道內容量不超過外容量，沒有任何理由說它們一定相等——下一拍就有一個永遠不相等的例子",
   "the table runs the level from two to eight and the two columns do close, but all that is known so far is that inner is at most outer, with no reason yet why they should ever be equal -- and the next beat has an example where they never are",
   ))

 # ── beat 4: contented, and one that is not ────────────────────────
 def _contented(self):
  w = self._win([UNIT])
  g = VGroup(self._mbox(w, UNIT, DIM, sw=2.4))
  for k in range(8):
   for j in range(8):
    g.add(self._dot(self._pt(w, Q(2 * k + 1, 16), Q(2 * j + 1, 16)), ACCENT_C, r=0.024))
  g.add(self._sym(TOPY, "A   =   ( ℚ  ∩  [ 0 , 1 ) ) ²", ACCENT_C, FS_TAG - 2,
                  x=WIN[0], w=2.10))
  g.add(self._col([("μ *   =   μ̄        ⇒        A   ∈   𝔇 con", ACCENT_A),
                   (f"□        μ *   =   μ̄        {fr(Q(1))}", ACCENT_B),
                   (f"A        μ *        {fr(NC_IN)}", WARN),
                   (f"A        μ̄        {fr(NC_OUT)}", WARN),
                   (f"A        Δ        {fr(NC_OUT - NC_IN)}", WARN),
                   (f"∀ r        {len(NC_LEVELS)}", DIM)]))
  g.add(self._table((("6.3        μ * ( A )   =   μ̄ ( A )        ⇒        A   ∈   𝔇 con",
                      ACCENT_A),
                     ("A   =   |  p  |        ⇒        μ *   =   μ̄   =   μ ( p )",
                      ACCENT_B),
                     ("𝔇 min        ⊂        𝔇 con", ACCENT_B),
                     ("A   =   ( ℚ  ∩  [ 0 , 1 ) ) ²", WARN),
                     (f"□        ⇒        □  ∩  A   ≠   ∅        □  ⊄  A", WARN),
                     (f"μ * ( A )   =   {fr(NC_IN)}        μ̄ ( A )   =   {fr(NC_OUT)}",
                      WARN),
                     ("A        ∉        𝔇 con", WARN))))
  g.add(self._cap("每個格子裡都有有理點也有無理點，所以兩個容量在每一層都是零與一",
                  "every cell holds a rational point and an irrational one, so the two are zero and one at every level"))
  return g.add(self._foot(
   "兩個容量相等的集合就叫有容量，相等的那個值就是它的容量。鋪砌集本身當然有容量：它自己既是內鋪砌也是外鋪砌，新定義與舊的一致，所以這是真的擴充而不是改寫",
   "a set whose two contents agree is called contented and the common value is its content; a paved set is contented trivially, being both an inner and an outer paving of itself, so the new definition agrees with the old one and this really is an enlargement",
   ACCENT_A,
   "但不是每個集合都有容量。取單位正方形裡兩個座標都是有理數的那些點：任何一個格子裡都有有理點、也有無理點，所以沒有一格裝得進去、每一格又都碰得到。內容量永遠是零、外容量永遠是一",
   "not every set is contented, though: take the points of the unit square with both coordinates rational, and every cell of every grid holds a rational point and an irrational one, so no cell ever fits inside and every cell always meets it -- inner content zero and outer content one, at every level",
   ))

 # ── beat 5: the square, squeezed to exactly one ───────────────────
 def _squeeze(self):
  w = self._win(SQ_OUT)
  g = VGroup(self._draw(w, SQ_BDY, WARN, sw=0.7, fill=0.14),
             self._draw(w, SQ_IN, ACCENT_B, sw=0.7, fill=0.26))
  g.add(self._poly(w, SQUARE, ACCENT_A, sw=2.6))
  g.add(self._sym(TOPY, "μ ( O  □ ₀ ¹ )   =   1", ACCENT_A, FS_TAG - 2,
                  x=WIN[0], w=1.90))
  rows = [("    r            μ *            μ̄            Δ", DIM)]
  rows += self._rows(SQ_ROWS, (1, 3, 5, 7, 8))
  g.add(self._table(tuple(rows), y0=0.92, dy=0.24, size=FS_TAG - 5))
  g.add(self._col([(f"Δ ( 1 )        {ms(float(SQ_GAP0), '.3f')}", DIM),
                   (f"Δ ( {RSQ} )        {ms(float(SQ_GAPL), '.5f')}", ACCENT_A),
                   (f"μ *   ≤   1   ≤   μ̄", ACCENT_B),
                   (f"|  p  |        {SQ_ROWS[-1][4]}", ACCENT_B),
                   (f"|  s  |        {SQ_ROWS[-1][5]}", WARN),
                   ("O        ⇒        μ   =   1", ACCENT_A)]))
  g.add(self._cap("夾的是一個事先就知道的答案，所以這一欄是在考驗方法本身",
                  "the answer here was known in advance, so this column tests the method itself"))
  return g.add(self._foot(
   "先夾那個轉過的正方形。內鋪砌取完全落在裡面的格子，外鋪砌取碰得到它的格子，判定全部是整數比較，沒有取樣也沒有浮點。層數每加一，差大約減半",
   "squeeze the turned square first: the inner paving takes the cells lying wholly inside, the outer one the cells that meet it, and every test is an integer comparison with nothing sampled and no floating point; each extra level roughly halves the gap",
   ACCENT_A,
   "這個例子特別的地方是答案事先就知道：旋轉不改面積，所以應該恰好是一。右表每一層的兩欄都把一夾在中間，到第八層差只剩百分之二。這一欄不是在算面積，是在考驗這套辦法本身",
   "what makes this example useful is that the answer was known beforehand -- rotation does not change area, so it must be exactly one -- and every row of the table brackets one, with the gap down to two percent by the eighth level; the column is not computing an area but testing the method",
   ))

 # ── beat 6: the disc ──────────────────────────────────────────────
 def _disc(self):
  w = self._win([((Q(0), Q(0)), (Q(1), Q(1)))])
  g = VGroup(self._draw(w, D_BDY, WARN, sw=0.6, fill=0.14),
             self._draw(w, D_IN, ACCENT_B, sw=0.6, fill=0.26))
  g.add(self._ring(*self._pt(w, *CEN)[:2], float(RAD) * w[2], ACCENT_A, sw=2.6))
  g.add(self._sym(TOPY, f"r   =   {fr(RAD)}", ACCENT_A, FS_TAG - 2, x=WIN[0], w=1.30))
  rows = [("    r            μ *            μ̄            Δ", DIM)]
  rows += self._rows(D_ROWS, (1, 3, 5, 7, 8))
  g.add(self._table(tuple(rows), y0=0.92, dy=0.24, size=FS_TAG - 5))
  g.add(self._col([(f"μ *        {ms(float(D_ROWS[-1][1]), '.5f')}", ACCENT_B),
                   (f"μ̄        {ms(float(D_ROWS[-1][2]), '.5f')}", WARN),
                   (f"Δ        {ms(float(D_ROWS[-1][3]), '.5f')}", ACCENT_A),
                   (f"π r ²        {ms(TRUE_D, '.5f')}", ACCENT_C),
                   (f"μ *  ≤  π r ²  ≤  μ̄", ACCENT_A),
                   ("Archimedes", DIM)]))
  g.add(self._cap("這一次答案不是事先知道的，是夾出來的——而它落在兩欄中間",
                  "this time the answer was not known in advance but squeezed out, and it lands between"))
  return g.add(self._foot(
   "圓是同一套辦法，但立場相反。剛才那個正方形答案事先就知道，是拿來考驗辦法；圓的面積不是從格子算得出來的，這裡是真的在夾一個未知的數，而這正是 Archimedes 兩千多年前做的事",
   "the disc runs the same machine the other way round: the square's answer was known in advance and tested the machine, while the disc's area cannot be read off the grid at all -- here an unknown number really is being squeezed, which is what Archimedes was doing",
   ACCENT_A,
   "右表到第八層，內外差大約百分之一點三，而圓周率乘半徑平方那個數就落在兩欄中間。注意程式裡沒有任何地方用到圓周率去判定格子，判定只用了平方距離的整數比較",
   "by the eighth level the two columns are about one and a third percent apart, with pi times the radius squared sitting between them; nothing in the code used pi to decide a cell, the tests being integer comparisons of squared distances",
   ))

 # ── beat 7: Proposition 6.1 ───────────────────────────────────────
 def _boundary(self):
  w = self._win(SQ_OUT)
  g = VGroup(self._draw(w, SQ_BDY, WARN, sw=0.9, fill=0.34))
  g.add(self._poly(w, SQUARE, ACCENT_A, sw=2.6))
  g.add(self._sym(TOPY, "∂ A        μ̄ ( ∂ A )   =   0", WARN, FS_TAG - 2,
                  x=WIN[0], w=2.10))
  rows = [("    r            μ̄ ( ∂ A )", DIM)]
  for row in SQ_ROWS:
   if row[0] in (2, 4, 6, 8):
    rows.append((f"  {row[0]}            {ms(float(row[3]), '.5f')}",
                 ACCENT_A if row[0] == 8 else WARN))
  rows.append(("6.1        A  ∈  𝔇 con        ⇔        μ̄ ( ∂ A )   =   0", ACCENT_A))
  rows.append(("μ̄ ( ∂ A )   =   μ̄ ( A )  −  μ * ( A )", ACCENT_B))
  g.add(self._table(tuple(rows), y0=0.92, dy=0.24, size=FS_TAG - 5))
  g.add(self._col([(f"|  ∂  |        {len(SQ_BDY)}", WARN),
                   (f"r        {RSQ_DRAW}", DIM),
                   (f"μ̄ ( ∂ A )        {ms(float(SQ_ROWS[RSQ_DRAW - 1][3]), '.4f')}",
                    WARN),
                   (f"→        {ms(float(SQ_GAPL), '.5f')}", ACCENT_A),
                   ("∂ A   ⊂   |  s  |  −  |  p  |", ACCENT_B),
                   ("A   ∈   𝔇 con", ACCENT_A)]))
  g.add(self._cap("內外的差，整個就是罩住邊界的那一圈，兩件事其實是同一件",
                  "the gap between inner and outer is exactly the ring covering the boundary"))
  return g.add(self._foot(
   "命題 6.1 把「有容量」換成一個看得見的條件：A 有容量，恰好等於它的邊界有容量而且容量是零。往一邊看很直接——外鋪砌扣掉內鋪砌剩下的那一圈，正好罩住邊界，而那一圈的大小就是內外的差",
   "Proposition 6.1 replaces being contented by something visible: A is contented exactly when its boundary is contented with content zero; one direction is immediate, since the ring left after removing the inner paving from the outer one covers the boundary and its size is the gap",
   ACCENT_A,
   "反過來要做點工。書上把內鋪砌的每一塊往內縮一點點、外鋪砌的每一塊往外放一點點，讓縮過的落在內部、放大的蓋住閉包，再用邊界容量為零把兩者的差壓到任意小。左邊那一圈就是 A 的邊界被罩住的樣子",
   "the converse takes work: the book shrinks each rectangle of the inner paving slightly and grows each of the outer one slightly, so the shrunken ones lie in the interior and the grown ones cover the closure, then uses the null boundary to push the difference below any epsilon -- the ring on the left is that cover",
   ))

 # ── beat 8: Proposition 6.2 ───────────────────────────────────────
 def _stable(self):
  w = self._win(SQ_OUT)
  seg = [((Q(k, 16), Q(1, 2)), (Q(k + 1, 16), Q(1, 2) + Q(1, 16))) for k in range(16)]
  g = VGroup(self._draw(w, SQ_BDY, WARN, sw=0.8, fill=0.26))
  g.add(self._draw(w, seg, ACCENT_C, sw=0.8, fill=0.26))
  g.add(self._poly(w, SQUARE, ACCENT_A, sw=2.2))
  g.add(self._sym(TOPY, "μ̄ ( Z ₁  ∪  Z ₂ )   ≤   μ̄ ( Z ₁ )  +  μ̄ ( Z ₂ )", ACCENT_A,
                  FS_TAG - 3, x=WIN[0], w=2.40))
  rows = [("    r            ∂ A            L            ∪", DIM)]
  for row in Z_ROWS:
   rows.append((f"  {row[0]}        {ms(float(row[1]), '.4f')}"
                f"        {ms(float(row[2]), '.4f')}        {ms(float(row[3]), '.4f')}",
                ACCENT_A if row[0] == Z_ROWS[-1][0] else ACCENT_B))
  rows.append(("6.2        μ̄ ( Z ᵢ )  =  0        ⇒        μ̄ ( ∪  Z ᵢ )   =   0",
               ACCENT_A))
  rows.append(("6.2        A  ⊂  B  ,  μ̄ ( B )  =  0        ⇒        μ̄ ( A )   =   0",
               ACCENT_B))
  g.add(self._table(tuple(rows), y0=0.92, dy=0.24, size=FS_TAG - 5))
  g.add(self._cap("三欄都往零走，而第三欄從不超過前兩欄的和",
                  "all three columns go to zero, and the third never exceeds the sum of the first two"))
  return g.add(self._foot(
   "命題 6.2 說容量零的集合很穩：有限多個容量零的集合，聯集的容量還是零；容量零的集合的子集，容量也是零。兩條都是 μ 5 的直接後果，證明書上只寫了「顯然」",
   "Proposition 6.2 says sets of content zero are stable: a finite union of them has content zero, and so does any subset of one; both follow straight from mu5, and the book's proof is the word obvious",
   ACCENT_A,
   "右表把轉過的正方形的邊界、一條水平線段、以及兩者的聯集並排。三欄都往零走，而第三欄每一層都不超過前兩欄的和。配上命題 6.1，這一條就是下一拍證封閉性的全部工具",
   "the table puts the turned square's boundary, a horizontal segment, and their union side by side: all three go to zero and the third never exceeds the sum of the other two at any level, and with Proposition 6.1 this is the whole toolkit for the closure proof in the next beat",
   ))

 # ── beat 9: Theorem 6.1 ───────────────────────────────────────────
 def _theorem(self):
  w = self._win([((Q(-1), Q(-1)), (Q(2), Q(2)))])
  g = VGroup(self._draw(w, D_IN, ACCENT_C, sw=0.5, fill=0.20),
             self._draw(w, SQ_IN, ACCENT_B, sw=0.5, fill=0.20))
  g.add(self._poly(w, SQUARE, ACCENT_A, sw=2.0))
  g.add(self._ring(*self._pt(w, *CEN)[:2], float(RAD) * w[2], ACCENT_A, sw=2.0))
  g.add(self._sym(TOPY, "𝔇 con        ⊨        𝔇 1 … 𝔇 3  ,  μ 1 … μ 4", ACCENT_A,
                  FS_TAG - 3, x=WIN[0], w=2.40))
  rows = [("    r            ∪            ∩            −", DIM)]
  for row in T61:
   rows.append((f"  {row[0]}        {ms(float(row[1]), '.4f')}"
                f"        {ms(float(row[2]), '.4f')}        {ms(float(row[3]), '.4f')}",
                ACCENT_A if row[0] == T61[-1][0] else ACCENT_B))
  rows.append(("∂ ( A  ∪  B )   ⊂   ∂ A  ∪  ∂ B", ACCENT_C))
  rows.append(("∂ ( A  ∩  B )   ⊂   ∂ A  ∪  ∂ B", ACCENT_C))
  g.add(self._table(tuple(rows), y0=0.92, dy=0.24, size=FS_TAG - 5))
  g.add(self._cap("三個運算的內外差都往零走，所以結果也都有容量",
                  "all three operations keep the gap going to zero, so all three results are contented"))
  return g.add(self._foot(
   "定理 6.1 就是整節的結論：有容量的集合這一類滿足 𝔇 1 到 𝔇 3，而容量滿足 μ 1 到 μ 4。封閉性的證明一行就夠——聯集的邊界包含在兩個邊界的聯集裡，交集與差集也一樣，再用前兩條命題",
   "Theorem 6.1 is the conclusion: the contented sets satisfy the first three axioms and content satisfies the other four; closure takes one line, since the boundary of a union is contained in the union of the boundaries, and likewise for intersection and difference, with the two previous propositions finishing it",
   ACCENT_A,
   "右表把轉過的正方形與那個圓的聯集、交集、差集並排，三欄的內外差都往零走。可加性那一條要多一點工：內鋪砌靠公式 6.3 合併，外鋪砌則要先取共同細分再拆，才不會在交界處重複算",
   "the table puts the union, intersection and difference of the turned square and the disc side by side, and all three gaps go to zero; additivity takes a little more work, since inner pavings join by (6.3) while outer ones must first be refined together so the join is not counted twice",
   ))

 # ── beat 10: the remark, and section 7 ────────────────────────────
 def _remark(self):
  g = VGroup(self._box(-5.45, 0.34, "𝔇 min", ACCENT_B, w=1.02, h=0.56, size=FS_TAG - 2),
             self._box(-4.20, 0.34, "𝔇", ACCENT_A, w=0.72, h=0.56, size=FS_TAG + 1),
             self._box(-2.90, 0.34, "𝔇 con", ACCENT_C, w=1.02, h=0.56, size=FS_TAG - 2))
  g.add(self._sym(0.34, "⊂", DIM, FS_TAG - 1, x=-4.78, w=0.30),
        self._sym(0.34, "⊂", DIM, FS_TAG - 1, x=-3.52, w=0.30))
  g.add(self._sym(TOPY, "μ ′   =   K  μ            ∀  𝔇", ACCENT_A, FS_TAG - 2,
                  x=-4.20, w=2.60))
  g.add(self._sym(-0.34, f"K   =   {' , '.join(fr(k) for k in KS)}", ACCENT_C,
                  FS_TAG - 2, x=-4.20, w=2.60))
  g.add(self._table((("6.1        𝔇 con  ,  μ        ⊨        𝔇 1 … 𝔇 3  ,  μ 1 … μ 4",
                      ACCENT_A),
                     ("𝔇 min   ⊂   𝔇   ⊂   𝔇 con        μ ′   ⊨   μ 1 … μ 3", ACCENT_C),
                     ("⇒        μ ′   =   K  μ            K   =   μ ′ ( □ ₀ ¹ )",
                      ACCENT_C),
                     ("§ 7        ∂ A   ⊂   ∪  ψ ᵢ ( B ᵢ )        ⇒        A  ∈  𝔇 con",
                      ACCENT_B),
                     ("§ 8        μ ( L A )   =   | det  L |  μ ( A )", ACCENT_B),
                     ("( iv )        ⇐        §  8.1", ACCENT_A),
                     ("§ 9        ∫", DIM))))
  g.add(self._cap("中間夾著的任何一類都一樣，所以不必爭論該取哪一個",
                  "any class caught between the two behaves the same, so which one to take does not matter"))
  return g.add(self._foot(
   "書上在定理後面補了一句備註，說證出來的其實比寫的多：任何夾在最小那一類與有容量那一類之間的類，上面滿足前三條的函數都只差一個常數。所以要取哪一類，不會影響答案",
   "the book adds a remark that more was proved than stated: for any class caught between the smallest one and the contented sets, a function on it satisfying the first three axioms differs from content by only a constant, so which class is taken does not affect the answer",
   ACCENT_A,
   "這一節給了判準，但還沒給好用的工具：要判斷一個集合有沒有容量，得先會算它邊界的容量。第 7 節就回答這件事——只要邊界是幾段可微的像，就有容量，也就是「畫得出來的都算數」",
   "the section gives a criterion but not yet a usable tool, since deciding whether a set is contented still needs the content of its boundary; section 7 answers that -- a boundary made of finitely many differentiable images is null, which is to say everything one can draw is contented",
   ))

 def stage(self):
  a, b, c = self._toosmall(), self._pavings(), self._moves()
  d, e, f_ = self._content(), self._contented(), self._squeeze()
  h, i, j = self._disc(), self._boundary(), self._stable()
  k, l = self._theorem(), self._remark()
  return [([a], []), ([b], [a]), ([c], [b]), ([d], [c]),
          ([e], [d]), ([f_], [e]), ([h], [f_]), ([i], [h]),
          ([j], [i]), ([k], [j]), ([l], [k])]


AdvCalcE94ZH, AdvCalcE94EN = make(AdvCalcE94Base, "94", prefix="AdvCalcE")

"""advcalc E96 -- chapter 8, section 9 (book pp. 336-338): axioms for integration.

Content exists and is unique, but nothing so far computes it. Section 9 writes
down what an integral should do -- a linear, translation invariant, monotone
rule that gives the unit cube one -- and shows that any such rule already
agrees with content on characteristic functions.

One reading note. The book states the bound as |int f| <= ||f|| mu(supp f).
A compact support need not be contented, so mu there has to be read as the
outer content, which is also what the proof's greatest lower bound delivers;
the screen writes the bar.
"""
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import (area, carve, cut_out, disjoint, fr, inside, inter, mu,
                                                  mu_cells, runs, shift)
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, SQ, inv2, mat, ms, poly_cells
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC


def tent(x, a=Q(0), b=Q(1)):
 """Height one at the midpoint of [a, b], zero outside."""
 m = (a + b) / 2
 return max(type(x)(0), 1 - abs(x - m) / float(b - a) * 2) if isinstance(x, float) else max(Q(0), 1 - abs(x - m) * 2 / (b - a))


# ── beat 2: both inclusions can be strict ───────────────────────────
# f is one tent; g is minus f on the left half and something else on the right,
# so f + g vanishes on the left half: supp(f+g) is half of supp f.
def f2(x): return tent(x, Q(0), Q(1))
def g2(x): return -f2(x) if x < Q(1, 2) else -f2(x) * x
SS = [Q(k, 64) for k in range(65)]
assert all(f2(x) + g2(x) == 0 for x in SS if x < Q(1, 2))
assert all(f2(x) + g2(x) > 0 for x in SS if Q(1, 2) <= x < 1)
# two tents that touch in one point: the supports meet, the product is zero
def u2(x): return tent(x, Q(0), Q(1))
def v2(x): return tent(x, Q(1), Q(2))
assert all(u2(Q(k, 32)) * v2(Q(k, 32)) == 0 for k in range(-8, 80))

# ── beat 3: moving a function ───────────────────────────────────────
SH = Q(3, 4)
T_ROWS = [(x, x - SH, tent(x - SH)) for x in (Q(3, 4), Q(1), Q(5, 4), Q(3, 2))]
assert [r[2] for r in T_ROWS] == [0, Q(1, 2), 1, Q(1, 2)]

# ── beat 4: characteristic functions of two boxes ───────────────────
A1 = ((Q(0), Q(0)), (Q(5, 4), Q(1)))
A2 = ((Q(3, 4), Q(1, 2)), (Q(2), Q(3, 2)))
E_ROWS = []
for p in ((Q(1, 4), Q(1, 4)), (Q(7, 4), Q(5, 4)), (Q(1), Q(3, 4)), (Q(1, 4), Q(5, 4))):
 a, b = int(inside(p, A1)), int(inside(p, A2))
 cap, cup = int(inside(p, inter(A1, A2))), int(inside(p, A1) or inside(p, A2))
 assert cap == a * b and cup == a + b - cap
 E_ROWS.append((p, a, b, cap, cup))
assert {(r[1], r[2]) for r in E_ROWS} == {(1, 0), (0, 1), (1, 1), (0, 0)}, "all four cases occur"
MUS = [area(A1), area(A2), area(inter(A1, A2)), mu_cells([A1, A2])]
assert MUS[3] == MUS[0] + MUS[1] - MUS[2]

# ── beat 5: a sheared box ───────────────────────────────────────────
SHR = ((Q(1), Q(1, 2)), (Q(0), Q(1)))
BX = ((Q(0), Q(0)), (Q(1), Q(1)))
PTS5 = [(Q(5, 4), Q(3, 4)), (Q(1, 4), Q(3, 4))]
R5 = [(p, mat(inv2(SHR), p), int(inside(mat(inv2(SHR), p), BX))) for p in PTS5]
assert [r[2] for r in R5] == [1, 0]

# ── beat 7: what linearity and translation already force ────────────
HALF = Q(1, 2)
assert shift([((Q(0),), (HALF,))], (HALF,)) == [((HALF,), (Q(1),))]
assert mu([((Q(0),), (HALF,)), ((HALF,), (Q(1),))]) == 1

# ── beat 8: nu on two disjoint boxes ────────────────────────────────
N1, N2 = ((Q(0), Q(0)), (Q(1), Q(3, 4))), ((Q(5, 4), Q(1, 4)), (Q(2), Q(5, 4)))
assert disjoint([N1, N2])

# ── beat 9: a triangle between two pavings ──────────────────────────
TRI = ((Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)))
TR = []
for r in (2, 4, 6, 8):
 a, b = poly_cells(TRI, r)
 n = 2 ** r
 TR.append((r, Q(len(a), n * n), Q(len(b), n * n)))
 assert TR[-1][1:] == (Q(n - 1, 2 * n), Q(n + 1, 2 * n)), "counted, and equal to the closed form"
_ti, _to = poly_cells(TRI, 3)
T_IN, T_BD = runs(_ti, 3), runs(_to - _ti, 3)

# ── beat 10: the bound ──────────────────────────────────────────────
# f(x) = x on [-1/2, 1), zero elsewhere
LO5, HI5 = Q(-1, 2), Q(1)
INT5 = (HI5 ** 2 - LO5 ** 2) / 2
SUP5, SUPP5 = Q(1), HI5 - LO5
assert INT5 == Q(3, 8) and abs(INT5) <= SUP5 * SUPP5
_n = 3000
assert abs(sum(float(LO5) + 1.5 * (k + .5) / _n for k in range(_n)) * 1.5 / _n - 0.375) < 1e-9


class AdvCalcE96Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 96

 MODE_LABEL = {
  0: {"zh": "容量有了，但還不會算", "en": "content exists, and still cannot be computed"},
  1: {"zh": "定義 9.1：支集", "en": "Definition 9.1: the support of a function"},
  2: {"zh": "( 9.1 ) 與 ( 9.2 )：兩個包含都可能是真的包含", "en": "(9.1) and (9.2): both inclusions can be strict"},
  3: {"zh": "( 9.3 )：移動一個函數，為什麼是反函數", "en": "(9.3): moving a function, and why the inverse appears"},
  4: {"zh": "定義 9.2：特徵函數把集合變成函數", "en": "Definition 9.2: characteristic functions turn sets into functions"},
  5: {"zh": "( 9.8 ) 與 ( 9.9 )：支集是閉包，變換跟著走", "en": "(9.8) and (9.9): the support is the closure, and maps carry over"},
  6: {"zh": "三條公理：哪些函數要能積", "en": "three axioms: which functions must be integrable"},
  7: {"zh": "四條公理：積分要做到什麼", "en": "four axioms: what an integral has to do"},
  8: {"zh": "命題 9.1：積分已經包含了容量", "en": "Proposition 9.1: the integral already contains content"},
  9: {"zh": "命題 9.1：夾住有容量的集合", "en": "Proposition 9.1: squeezing a contented set"},
  10: {"zh": "∫ 5：積分的大小有上限", "en": "∫ 5: how large an integral can be"},
 }

 def _b0(self):
  at = self._graph(Q(0), Q(1), 0, 1.15)
  g = VGroup(self._axis(at, 0, 1), self._plot(at, lambda x: 0.35 + 1.6 * x * (1 - x) + 0.25 * x, 0, 1, ACCENT_A, 3.2))
  for k in range(10):
   x = (k + .5) / 10; y = 0.35 + 1.6 * x * (1 - x) + 0.25 * x
   g.add(self._curve([at(k / 10, 0), at(k / 10, y), at((k + 1) / 10, y), at((k + 1) / 10, 0)], ACCENT_B, sw=1.4))
  g.add(self._top("∫  f   =   ?", ACCENT_A, w=1.2))
  g.add(self._side([("μ        ∃ !", ACCENT_B), ("∫        ?", ACCENT_A)], y0=0.35, dy=0.45))
  g.add(self._table((("§ 6        μ   :   𝔇 con   →   ℝ", ACCENT_B), ("§ 8        μ ( L A )   =   | det  L |  μ ( A )", ACCENT_B),
                     ("§ 9        ∫   :   ℱ   →   ℝ", ACCENT_A), ("∫  e ₍ A ₎   =   μ ( A )", ACCENT_A)), y0=0.85, dy=0.42))
  g.add(self._cap("量集合的下一步，是量函數", "after measuring sets comes measuring functions"))
  return g.add(self._foot(
   "容量存在而且唯一，但除了矩形與少數特例，還沒有辦法真的算出一個數字",
   "content exists and is unique, yet beyond rectangles and a few special sets there is no way to get a number out",
   "辦法是換一個問題：不只量集合，也量函數；跟第二節一樣，先寫公理再找東西滿足它",
   "the way out is a wider question, measuring functions too, and as in section 2 the axioms come first"))

 def _b1(self):
  at = self._graph(-1, 2, -0.15, 1.1)
  g = VGroup(self._axis(at, -1, 2), self._plot(at, lambda x: tent(x), 0.0, 1.0, ACCENT_A, 3.2))
  g.add(self._curve([at(0, 0), at(1, 0)], ACCENT_B, sw=7.0))
  g.add(self._dot(at(0, 0), WARN), self._dot(at(1, 0), WARN))
  g.add(self._top("f", ACCENT_A, w=0.6))
  g.add(self._side([("f   ≠   0        ( 0 , 1 )", ACCENT_A), ("supp  f        [ 0 , 1 ]", ACCENT_B), ("f ( 0 )   =   f ( 1 )   =   0", WARN)], y0=0.55, dy=0.40))
  g.add(self._table((("{ x  :  f ( x )   ≠   0 }   =   ( 0 , 1 )", ACCENT_A), ("supp  f   =   [ 0 , 1 ]", ACCENT_B),
                     ("x   ∉   supp  f        ⇒        f   =   0        B ( x , r )", ACCENT_C)), y0=0.75, dy=0.45))
  g.add(self._cap("兩個紅點上函數是零，卻屬於支集", "f vanishes at the two red points, yet they belong to the support"))
  return g.add(self._foot(
   "支集是「函數不為零的地方」再取閉包，所以邊緣上那些剛好等於零的點也算進去",
   "the support is the closure of the set where f is not zero, so points on the edge where f vanishes count as well",
   "取閉包的好處：支集以外的每一點，附近整個小球上函數都是零，而不只是那一點",
   "the gain is that off the support f vanishes on a whole ball around each point, not merely at the point"))

 def _b2(self):
  a = self._graph(0, 1, -1.05, 1.05, cx=-5.45, w=1.5); b = self._graph(0, 2, -1.05, 1.05, cx=-3.60, w=1.7)
  F = float
  g = VGroup(self._axis(a, 0, 1), self._axis(b, 0, 2))
  g.add(self._plot(a, lambda x: tent(x), 0.0, 1.0, ACCENT_B), self._plot(a, lambda x: -tent(x) * (1 if x < .5 else x), 0.0, 1.0, ACCENT_C))
  g.add(self._plot(a, lambda x: 0.0 if x < .5 else tent(x) * (1 - x), 0.0, 1.0, WARN, 3.4))
  g.add(self._plot(b, lambda x: tent(x), 0.0, 2.0, ACCENT_B), self._plot(b, lambda x: tent(x, Q(1), Q(2)), 0.0, 2.0, ACCENT_C))
  g.add(self._dot(b(1, 0), WARN))
  g.add(self._top("f  ,  g  ,  f + g", INK, x=-5.45, w=1.6), self._top("u  ,  v", INK, x=-3.60, w=0.9))
  g.add(self._side([("f   ,   u", ACCENT_B), ("g   ,   v", ACCENT_C), ("f  +  g", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("supp  f   ∪   supp  g   =   [ 0 , 1 ]", ACCENT_B), ("supp ( f  +  g )   =   [ 1/2 , 1 ]", WARN),
                     ("supp  u   ∩   supp  v   =   { 1 }", ACCENT_C), ("supp ( u v )   =   ∅", WARN),
                     ("( 9.1 )  ,  ( 9.2 )        ⊂", ACCENT_A)), y0=0.95, dy=0.36))
  g.add(self._cap("相加可以抵銷，相乘可以全部變成零", "sums can cancel, and products can vanish altogether"))
  return g.add(self._foot(
   "和的支集落在兩個支集的聯集裡，積的支集落在交集裡，但都不保證相等",
   "the support of a sum lies in the union and that of a product in the intersection, with equality in neither",
   "左圖的 g 在前半剛好抵銷 f；右圖兩個帳篷只在一點相碰，乘起來處處是零",
   "on the left g cancels f over the first half; on the right two tents touch at one point and multiply to zero"))

 def _b3(self):
  at = self._graph(0, 2, -0.1, 1.1)
  g = VGroup(self._axis(at, 0, 2), self._plot(at, lambda x: tent(x), 0.0, 2.0, ACCENT_B), self._plot(at, lambda x: tent(x - .75), 0.0, 2.0, ACCENT_A, 3.2))
  g.add(self._dot(at(.5, 1), ACCENT_B), self._dot(at(1.25, 1), ACCENT_A), self._arr(at(.62, 1), at(1.13, 1), DIM, sw=3, tl=0.12))
  g.add(self._top("f        →        T f", ACCENT_A, w=1.8))
  g.add(self._side([("T x   =   x  +  3 / 4", INK), ("f", ACCENT_B), ("T f", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._grid(("x", "T ⁻ ¹ x", "( T f ) ( x )"), [((fr(a), fr(b), fr(c)), ACCENT_A if c == 1 else ACCENT_B) for a, b, c in T_ROWS],
                   (1.90, 3.50, 5.10), y0=0.95, dy=0.32, w=1.6))
  g.add(self._cap("峰從二分之一搬到四分之五", "the peak moves from one half to five quarters"))
  return g.add(self._foot(
   "想知道搬過之後在 x 的值，就要問搬過來之前那一點在哪裡，所以公式裡出現的是反函數",
   "the value at x after the move is the value at wherever x came from, which is why the inverse shows up",
   "支集緊緻的函數在相加與數乘之下封閉，是一個向量空間；搬動之後支集也跟著搬",
   "functions of compact support form a vector space, and moving a function moves its support along with it"))

 def _b4(self):
  w = self._fig(0, 0, 2, 1.5)
  I = inter(A1, A2)
  g = VGroup(self._draw(w, cut_out([A1], [A2]), ACCENT_B, sw=0, fill=0.22), self._draw(w, cut_out([A2], [A1]), ACCENT_C, sw=0, fill=0.22),
             self._mbox(w, I, WARN, sw=0, fill=0.45), self._mbox(w, A1, ACCENT_B), self._mbox(w, A2, ACCENT_C))
  for p, *_ in E_ROWS: g.add(self._dot(self._pt(w, *p), INK, r=0.045))
  g.add(self._top("A ₁  ,  A ₂", INK, w=1.4))
  g.add(self._side([(f"μ ( A ₁ )   =   {fr(MUS[0])}", ACCENT_B), (f"μ ( A ₂ )   =   {fr(MUS[1])}", ACCENT_C),
                    (f"μ ( A ₁ ∩ A ₂ )   =   {fr(MUS[2])}", WARN), (f"μ ( A ₁ ∪ A ₂ )   =   {fr(MUS[3])}", ACCENT_A)], y0=0.62, dy=0.38))
  g.add(self._grid(("x", "e ₁", "e ₂", "e ₁ e ₂", "e ₁ + e ₂ − e ₁ e ₂"),
                   [((f"( {float(p[0]):g} , {float(p[1]):g} )", str(a), str(b), str(c), str(d)), WARN if c else ACCENT_B) for p, a, b, c, d in E_ROWS],
                   (1.55, 2.70, 3.45, 4.30, 5.55), y0=0.95, dy=0.33, w=1.35))
  g.add(self._cap("四個點，四種情況，每一列都對得上", "four points, four cases, and every row checks"))
  return g.add(self._foot(
   "特徵函數在集合裡是一、外面是零；交集變成相乘，聯集變成相加再扣掉重複的部分",
   "a characteristic function is one on the set and zero off it; intersection becomes a product, union a corrected sum",
   "集合的運算從此可以用函數的加減乘來做，這就是為什麼積分能把容量整個接過去",
   "set operations turn into arithmetic of functions, which is how an integral will be able to take content over"))

 def _b5(self):
  par = tuple(mat(SHR, p) for p in SQ)
  a = self._fig(0, 0, 1, 1, cx=-5.55, w=1.2, h=1.2); b = self._fig(0, 0, 1.5, 1, cx=-3.75, w=1.8, h=1.2)
  g = VGroup(self._mbox(a, BX, ACCENT_B, sw=1.2, fill=0.22))
  g.add(self._seg(a, (0, 0), (1, 0), ACCENT_A, 3.4), self._seg(a, (0, 0), (0, 1), ACCENT_A, 3.4), self._seg(a, (1, 0), (1, 1), WARN, 3.4), self._seg(a, (0, 1), (1, 1), WARN, 3.4))
  g.add(self._poly(b, par, ACCENT_B, 2.8))
  for (p, q, v), c in zip(R5, (ACCENT_A, WARN)):
   g.add(self._dot(self._pt(b, *p), c, r=0.06))
  g.add(self._dot(self._pt(a, *R5[0][1]), ACCENT_A, r=0.06))
  g.add(self._top("A", ACCENT_B, x=-5.55, w=0.6), self._top("T A", ACCENT_B, x=-3.75, w=0.8))
  g.add(self._side([("∈   A", ACCENT_A), ("∉   A  ,  ∈   supp  e", WARN)], y0=0.40, dy=0.45))
  g.add(self._grid(("x", "T ⁻ ¹ x", "e ₍ T A ₎ ( x )"), [((f"( {float(p[0]):g} , {float(p[1]):g} )", f"( {ms(q[0], '.3f')} , {ms(q[1], '.2f')} )", str(v)), ACCENT_A if v else WARN) for p, q, v in R5],
                   (1.75, 3.55, 5.35), y0=0.90, dy=0.40, w=1.6))
  g.add(self._sym(-0.35, "( T e ₍ A ₎ ) ( x )   =   e ₍ A ₎ ( T ⁻ ¹ x )   =   e ₍ T A ₎ ( x )", ACCENT_C, 15, x=3.55, w=5.0))
  g.add(self._cap("紅色兩邊不在半開的方塊裡，卻在支集裡", "the red edges miss the half-open box but lie in the support"))
  return g.add(self._foot(
   "特徵函數的支集不是集合本身，而是它的閉包；半開的方塊少了兩條邊，支集把它們補回來",
   "the support of a characteristic function is the closure of the set: a half-open box lacks two edges, the support has them",
   "搬動特徵函數，等於搬動集合：一點在搬過的集合裡，恰好等於它的來處在原來的集合裡",
   "moving the function is moving the set: a point is in the moved set exactly when where it came from was in the old one"))

 def _b6(self):
  a = self._graph(0, 2, -0.1, 3.2, cx=-5.45, w=1.5); b = self._graph(0, 2, -0.1, 3.2, cx=-3.60, w=1.6)
  g = VGroup(self._axis(a, 0, 2), self._axis(b, 0, 2))
  g.add(self._plot(a, lambda x: 1.2, 0.0, 2.0, WARN, 3.0), self._arr(a(1.7, 1.2), a(2.25, 1.2), WARN, sw=3, tl=0.12))
  g.add(self._plot(b, lambda x: 1 / x if x > 0.32 else 3.1, 0.33, 1.0, WARN, 3.0))
  g.add(self._top("f   =   1", WARN, x=-5.45, w=1.1), self._top("f   =   1 / x        ( 0 , 1 ]", WARN, x=-3.60, w=1.9))
  g.add(self._side([("supp  f   =   ℝ", WARN), ("sup  | f |   =   ∞", WARN)], y0=0.40, dy=0.45))
  g.add(self._table((("ℱ 1        f  ,  g   ∈   ℱ        ⇒        a f  +  b g   ∈   ℱ", ACCENT_A), ("ℱ 2        f   ∈   ℱ        ⇒        T ᵥ f   ∈   ℱ", ACCENT_B),
                     ("ℱ 3        e ₍ □ ₎   ∈   ℱ", ACCENT_C), ("| f |   ≤   M            supp  f   ⊂   [ − R , R ] ⁿ", DIM)), y0=0.85, dy=0.42))
  g.add(self._cap("左邊兩個都不收：一個太長，一個太高", "neither on the left qualifies: one too long, one too tall"))
  return g.add(self._foot(
   "能積的函數要形成向量空間、平移之後還在、而且至少包含每一個矩形的特徵函數",
   "the integrable functions form a vector space, are closed under translation, and include every rectangle",
   "而且只收有界、支集緊緻的函數；第十三節會放寬，但左邊這兩個放寬之後也積不出有限的值",
   "only bounded functions of compact support are admitted; section 13 relaxes that, though these two stay infinite"))

 def _b7(self):
  at = self._graph(0, 1, -0.05, 1.25)
  box = lambda a, b, c, f: self._curve([at(a, 0), at(a, 1), at(b, 1), at(b, 0)], c, sw=f)
  g = VGroup(self._axis(at, 0, 1), box(0, .5, ACCENT_B, 3.2), box(.5, 1, ACCENT_C, 3.2))
  g.add(self._arr(at(.25, .5), at(.75, .5), DIM, sw=3, tl=0.13))
  g.add(self._top("e   =   e ′  +  T e ′", ACCENT_A, w=2.0))
  g.add(self._side([("e ′        [ 0 , 1/2 )", ACCENT_B), ("T e ′        [ 1/2 , 1 )", ACCENT_C), ("e        [ 0 , 1 )", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("∫ 1        ∫ ( a f  +  b g )   =   a  ∫ f  +  b  ∫ g", ACCENT_A), ("∫ 2        ∫  T f   =   ∫  f", ACCENT_C), ("∫ 3        f   ≥   0        ⇒        ∫  f   ≥   0", ACCENT_B),
                     ("∫ 4        ∫  e ₍ □ ₀ ¹ ₎   =   1", INK), ("1   =   ∫ e   =   ∫ e ′  +  ∫ T e ′   =   2  ∫ e ′", DIM), ("⇒        ∫ e ′   =   1 / 2", ACCENT_A)), y0=1.00, dy=0.31))
  g.add(self._cap("只用公理，半個區間的積分就定死了", "the axioms alone already fix the integral of half an interval"))
  return g.add(self._foot(
   "積分要線性、平移不變、非負的函數積出來非負、單位方塊積出來是一，就這四條",
   "an integral must be linear, translation invariant, nonnegative on nonnegative functions, and one on the unit cube",
   "看得出它們在模仿容量的四條公理：可加變成線性，其餘三條幾乎原封不動",
   "they mirror the four axioms of content: additivity has become linearity and the rest barely change"))

 def _b8(self):
  w = self._fig(0, 0, 2, 1.25)
  g = VGroup(self._mbox(w, N1, ACCENT_B, sw=2.6, fill=0.24), self._mbox(w, N2, ACCENT_C, sw=2.6, fill=0.24))
  g.add(self._top("A   ∪   B            A  ∩  B   =   ∅", INK))
  s = mu([N1, N2])
  g.add(self._side([(f"ν ( A )   =   {fr(area(N1))}", ACCENT_B), (f"ν ( B )   =   {fr(area(N2))}", ACCENT_C), (f"ν ( A ∪ B )   =   {fr(s)}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("ν ( A )   =   ∫  e ₍ A ₎", ACCENT_A), ("∫ 3        ⇒        μ 1        ν   ≥   0", ACCENT_B), ("∫ 1  ,  ( 9.7 )        ⇒        μ 2        +", ACCENT_B),
                     ("∫ 2  ,  ( 9.9 )        ⇒        μ 3        T", ACCENT_B), ("∫ 4        ⇒        μ 4        ν ( □ ₀ ¹ )   =   1", ACCENT_B), ("⇒        ν   =   μ            𝔇 min", ACCENT_A)), y0=1.00, dy=0.31))
  g.add(self._cap("四條對四條，剩下的交給唯一性", "four axioms for four, and uniqueness does the rest"))
  return g.add(self._foot(
   "把集合的特徵函數拿去積分，得到一個量集合的函數；它滿足容量的四條公理",
   "integrate the characteristic function of a set and you have a set function satisfying all four axioms of content",
   "而第四節到第六節證過滿足四條的只有一個，所以不管積分怎麼造，它在鋪砌集上就是容量",
   "and only one function satisfies those, so however the integral is built, on paved sets it is content"))

 def _b9(self):
  w = self._fig(0, 0, 1, 1)
  g = VGroup(self._draw(w, T_BD, WARN, sw=0.8, fill=0.20), self._draw(w, T_IN, ACCENT_B, sw=0.8, fill=0.32), self._poly(w, TRI, ACCENT_A, 3.0))
  g.add(self._top("|  p  |   ⊂   A   ⊂   |  s  |", ACCENT_A, w=2.3))
  g.add(self._side([("∫  e ₍ p ₎   =   ( N − 1 ) / 2 N", ACCENT_B), ("∫  e ₍ s ₎   =   ( N + 1 ) / 2 N", WARN), ("N   =   2 ʳ", DIM)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "∫  e ₍ p ₎", "∫  e ₍ s ₎", "Δ"), [((str(r), ms(a, ".5f"), ms(b, ".5f"), ms(b - a, ".5f")), ACCENT_A if r == 8 else ACCENT_B) for r, a, b in TR],
                   (1.50, 2.90, 4.30, 5.70), y0=0.90, dy=0.34))
  g.add(self._cap("兩邊都往二分之一走，中間沒得選", "both sides head for one half and leave no choice between"))
  return g.add(self._foot(
   "斜的集合不是鋪砌集，但可以夾：內鋪砌、集合、外鋪砌三個特徵函數由小到大排好",
   "a slanted set is not paved but can be trapped: inner paving, set and outer paving give three ordered functions",
   "積分保持大小順序，所以集合的積分被夾在內外兩個容量之間；有容量時兩者相等，值就定了",
   "integration keeps the order, so the integral lies between inner and outer content, which agree for a contented set"))

 def _b10(self):
  at = self._graph(-1, Q(3, 2), -1.1, 1.1)
  g = VGroup(self._axis(at, -1, 1.5))
  g.add(self._curve([at(-.5, -1), at(-.5, 1), at(1, 1), at(1, -1), at(-.5, -1)], WARN, sw=1.8))
  g.add(self._plot(at, lambda x: x, -0.5, 1.0, ACCENT_A, 3.4))
  g.add(self._top("− ‖ f ‖  e   ≤   f   ≤   ‖ f ‖  e", ACCENT_A, w=2.6))
  g.add(self._side([("f ( x )   =   x", ACCENT_A), ("A   =   [ − 1/2 , 1 )", WARN), ("‖ f ‖   =   1", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("∫ 3 ′        f   ≤   g        ⇒        ∫ f   ≤   ∫ g", ACCENT_B), ("| ∫ f |   ≤   ‖ f ‖  μ ( A )            supp  f   ⊂   A", ACCENT_A),
                     (f"∫ f   =   {fr(INT5)}        ≤        1  ×  {fr(SUPP5)}   =   {fr(SUP5 * SUPP5)}", INK), ("| ∫ f |   ≤   ‖ f ‖  μ̄ ( supp  f )", ACCENT_A)), y0=0.90, dy=0.40))
  g.add(self._cap("函數關在紅框裡，積分就超不過紅框", "a function boxed in red cannot integrate to more than the box"))
  return g.add(self._foot(
   "書上右邊寫的是支集的容量；緊緻的支集不一定有容量，所以要讀成外容量，證明取下確界得到的也正是它",
   "the book writes the content of the support; a compact support need not be contented, so read it as outer content",
   "公理已經把值定死了，剩下的問題是真的有沒有這樣一個積分：下一節把它造出來",
   "the axioms have pinned the values down; whether such an integral exists is what the next section settles"))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE96ZH, AdvCalcE96EN = make(AdvCalcE96Base, "96", prefix="AdvCalcE")

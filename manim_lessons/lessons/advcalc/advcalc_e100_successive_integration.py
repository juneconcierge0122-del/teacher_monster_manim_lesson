"""advcalc E100 -- chapter 8, section 12, first part (book pp. 346-347 top).

Definition 12.1, the iterated integral as an integral in its own right, (12.1),
the order of integration, and (12.2). The running region lies between y = x^2
and y = x, where everything is rational; inner and outer dyadic cells give the
two-dimensional integral without slicing.

Ours, not the book's: the function that is not contented on one single line, the
contented function that is not contented relative to R x R, the example with
exp(y^2), and the simplex.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import area, fr
from manim_lessons.lessons.advcalc.panel import PANEL_X, PanelArt, SQ, ms
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# ── the region x^2 <= y <= x, f = 1 and f = xy ──────────────────────
A1 = Q(1, 2) - Q(1, 3)                      # integral of x - x^2
A2 = Q(2, 3) - Q(1, 2)                      # integral of sqrt(y) - y
assert A1 == A2 == Q(1, 6)
X1 = (Q(1, 4) - Q(1, 6)) / 2                # x (x^2 - x^4) / 2
X2 = (Q(1, 3) - Q(1, 4)) / 2                # y (y - y^2) / 2
assert X1 == X2 == Q(1, 24)
SEC = [(x, x - x * x) for x in (Q(1, 4), Q(1, 2), Q(3, 4))]


def reg(r):
 """(inner, outer) cells; the edges rise, so integer comparisons decide."""
 N = 2 ** r
 ins = [(i, j) for i in range(N) for j in range(N) if j + 1 <= i and j * N >= (i + 1) ** 2]
 out = [(i, j) for i in range(N) for j in range(N) if j < i + 1 and (j + 1) * N > i * i]
 return ins, out


SUM = []
for r in (3, 5, 7, 9):
 N = 2 ** r; ins, out = reg(r)
 lo, up = Q(sum(i * j for i, j in ins), N ** 4), Q(sum((i + 1) * (j + 1) for i, j in out), N ** 4)
 assert lo < X1 < up and Q(len(ins), N * N) < A1 < Q(len(out), N * N)
 SUM.append((r, lo, up, up - lo))
assert SUM[-1][3] < Q(1, 200)

# ── beat 3: f(p/q, y) = 1/q for rational y, zero otherwise ──────────
THO = []
for n in (4, 8, 16, 32, 64):
 cnt = 2 + sum(sum(1 for p in range(1, q) if math.gcd(p, q) == 1) for q in range(2, n + 1))
 assert cnt == len({Q(p, q) for q in range(1, n + 1) for p in range(q + 1)})
 THO.append((n, cnt, Q(1, n), Q(cnt, n ** 3)))
assert all(b[3] < a[3] for a, b in zip(THO, THO[1:]))

RB = ((Q(1, 4), Q(1, 2)), (Q(1), Q(1)))
assert area(RB) == Q(3, 8)


# ── beat 7: exp(y^2) over x <= y <= 1 ───────────────────────────────
def simpson(f, a, b, n=400):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


ey = lambda y: math.exp(y * y)
EV = (math.e - 1) / 2
EXP = []
for n in (4, 16, 64, 256):
 hard = sum(simpson(ey, (i + 0.5) / n, 1.0, 60) for i in range(n)) / n
 easy = sum((i + 0.5) / n * ey((i + 0.5) / n) for i in range(n)) / n
 EXP.append((n, hard, easy))
assert abs(EXP[-1][1] - EV) < 1e-4 and abs(EXP[-1][2] - EV) < 1e-4

# ── beats 8, 9: the simplex x + y + z <= 1 ──────────────────────────
SIM = []
for n in (4, 8, 16, 32, 64):
 a, b = Q(math.comb(n, 3), n ** 3), Q(math.comb(n + 2, 3), n ** 3)
 if n <= 16:
  R = range(n)
  assert sum(1 for i in R for j in R for k in R if i + j + k + 3 <= n) == a * n ** 3
  assert sum(1 for i in R for j in R for k in R if i + j + k < n) == b * n ** 3
 assert a < Q(1, 6) < b
 SIM.append((n, a, b))


class AdvCalcE100Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 100

 MODE_LABEL = {
  0: {"zh": "高維的積分，拆成一維來算", "en": "an integral in n dimensions, one at a time"},
  1: {"zh": "定義 12.1：先切片，再把切片加起來", "en": "Definition 12.1: slice, then add the slices"},
  2: {"zh": "為什麼要容許一小塊例外", "en": "why a small set of exceptions is allowed"},
  3: {"zh": "有容量，卻不能這樣切", "en": "contented, and yet not sliceable"},
  4: {"zh": "逐次積分自己就是一個積分", "en": "the iterated integral is an integral itself"},
  5: {"zh": "( 12.1 )：唯一性說兩者相同", "en": "(12.1): uniqueness makes the two equal"},
  6: {"zh": "換個方向切，答案一樣", "en": "slice the other way, same answer"},
  7: {"zh": "答案一樣，難度不一樣", "en": "same answer, different difficulty"},
  8: {"zh": "( 12.2 )：一路拆到底", "en": "(12.2): all the way down"},
  9: {"zh": "由裡往外讀", "en": "read from the inside out"},
  10: {"zh": "上下限只能用外面的變數", "en": "limits may use only the outer variables"},
 }

 def _region(self, w, color=ACCENT_A, sw=3.0):
  return VGroup(self._path(w, [(k / 40, (k / 40) ** 2) for k in range(41)], color, sw), self._seg(w, (0, 0), (1, 1), color, sw))

 def _b0(self):
  w = self._fig(0, 0, 1, 1)
  g = VGroup(*[self._seg(w, (x, x * x), (x, x), ACCENT_B, 3.0) for x in [k / 12 for k in range(1, 12)]], self._region(w))
  g.add(self._top("∫ ₍ A ₎  f   =   ?", ACCENT_A, w=1.5))
  g.add(self._side([("ℝ ¹        ∫  F ′   =   F", ACCENT_B), ("ℝ ⁿ        ?", WARN)], y0=0.40, dy=0.45))
  g.add(self._table((("§ 10        ∫  f        ∃ !", DIM), ("§ 11        ∫ ₍ V ₎  f   =   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |", DIM), ("§ 12        ℝ ⁿ   =   ℝ ᵏ  ×  ℝ ˡ", ACCENT_B), ("∫ ₍ ℝⁿ ₎  f   =   ∫ ₍ ℝᵏ ₎  ( ∫ ₍ ℝˡ ₎  f )", ACCENT_A)), y0=0.88, dy=0.42))
  g.add(self._cap("一條一條切，一條一條積", "slice by slice, integral by integral"))
  return g.add(self._foot(
   "一個變數有微積分基本定理，找到反導數就能算；很多變數時，還缺一個真的能算的辦法",
   "in one variable the fundamental theorem computes integrals by antiderivatives; in many we still need a method",
   "辦法是切片：先沿一個方向積，再沿另一個方向積，每一步都只有一個變數",
   "the method is slicing: integrate along one direction, then along the other, one variable at each step"))

 def _b1(self):
  w = self._fig(0, 0, 1, 1); x = 0.5
  g = VGroup(self._region(w), self._poly(w, SQ, DIM, 1.2), self._seg(w, (x, x * x), (x, x), WARN, 5.0), self._dot(self._pt(w, x, 0), WARN))
  g.add(self._top("f ( x , · )", WARN, w=1.2))
  g.add(self._side([("A   :   x ²   ≤   y   ≤   x", ACCENT_A), ("F ( x )   =   ∫  f ( x , · )", ACCENT_B), ("F ( x )   =   x  −  x ²", ACCENT_B)], y0=0.50, dy=0.40))
  g.add(self._table((("x   ∉   A ₍ f ₎        ⇒        f ( x , · )   ∈   ℱ con", ACCENT_A), ("F   ∈   ℱ con", ACCENT_A), ("        ,        ".join(f"F ( {p} )   =   {q}" for p, q in SEC[:2]), ACCENT_B), (f"∫ ₀ ¹  ( x  −  x ² )   =   1/2  −  1/3   =   {fr(A1)}", ACCENT_C)), y0=0.88, dy=0.42))
  g.add(self._cap("切片的長度，又是一個函數", "the length of the slice is a function again"))
  return g.add(self._foot(
   "固定 x，剩下的是 y 的函數；把它積掉，得到一個只看 x 的函數，再積一次",
   "fix x and a function of y remains; integrate it, get a function of x alone, and integrate once more",
   "定義要求兩步都做得到：幾乎每一條切片可以積，積出來的函數也可以積",
   "the definition asks that both steps make sense: nearly every slice is integrable, and so is the result"))

 def _b2(self):
  w = self._fig(0, 0, 1, 1)
  g = VGroup(self._poly(w, SQ, DIM, 2.0), *[self._seg(w, (0.5, (k + 0.15) / 16), (0.5, (k + 0.85) / 16), WARN, 3.6) for k in range(16)])
  g.add(self._top("x   =   1/2", WARN, w=1.2))
  g.add(self._side([("f   =   1", WARN), ("x   =   1/2  ,  y   ∈   ℚ", WARN), ("f   =   0", DIM)], y0=0.50, dy=0.40))
  g.add(self._table((("μ ( { 1/2 }  ×  [ 0 , 1 ] )   =   0        ⇒        f   ∈   ℱ con", ACCENT_B), ("f ( 1/2 , · )   ∉   ℱ con", WARN), ("A ₍ f ₎   =   { 1/2 }   ,   μ ( A ₍ f ₎ )   =   0", ACCENT_A), ("∫  f   =   0   =   ∫  ( ∫  f )", ACCENT_A)), y0=0.88, dy=0.42))
  g.add(self._cap("只壞在一條線上，不影響答案", "bad on one line only, and the answer never notices"))
  return g.add(self._foot(
   "這個函數只在一條直線上有值，平面上容量是零，所以可以積；但單看那條線，有理數上是一，其餘是零，積不出來",
   "supported on one line, this function is integrable in the plane; on that line alone it is one on the rationals, and is not",
   "所以定義容許一個容量零的例外集合；這個例子書上沒有，是用來說明那句話的",
   "hence the content zero set of exceptions in the definition; the example is ours, to show what the clause is for"))

 def _b3(self):
  w = self._fig(0, 0, 1, 1); g = VGroup(self._poly(w, SQ, DIM, 1.6))
  for q in range(2, 9):
   for p in range(1, q):
    if math.gcd(p, q) == 1: g.add(self._seg(w, (p / q, 0), (p / q, 1), WARN if q <= 3 else (ACCENT_C if q <= 5 else DIM), max(1.0, 9.0 / q)))
  g.add(self._top("f ( p/q , y )   =   1/q", WARN, w=1.9))
  g.add(self._side([("y   ∈   ℚ   :   1 / q", WARN), ("y   ∉   ℚ   :   0", DIM), ("μ̄ ( ℚ  ∩  [ 0 , 1 ] )   =   1", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._grid(("N", "q   ≤   N", "ε   =   1 / N", "μ ( A )"), [((str(n), str(c), ms(e, ".5f"), ms(m, ".5f")), ACCENT_A if n == 64 else ACCENT_B) for n, c, e, m in THO], (1.45, 2.65, 4.05, 5.50), y0=0.95, dy=0.31, w=1.4))
  g.add(self._cap("丟掉有限條細長條，其餘都小於 ε", "drop finitely many thin strips, the rest is below ε"))
  return g.add(self._foot(
   "分母不超過 N 的直線只有有限條，用寬 1/N³ 的細條蓋住，其餘地方函數都小於 1/N，所以它有容量",
   "only finitely many lines have denominator up to N; cover them by strips of width 1/N³ and the rest is below 1/N: contented",
   "但每個有理數 x 的切片都積不出來，而有理數的外容量是一，不是零，所以定義 12.1 不成立",
   "yet every slice at a rational x fails, and the rationals have outer content one, not zero: Definition 12.1 breaks"))

 def _b4(self):
  w = self._fig(0, 0, 1, 1)
  g = VGroup(self._poly(w, SQ, DIM, 1.2), self._mbox(w, RB, ACCENT_A, 3.0, 0.2), self._seg(w, (0.55, 0.5), (0.55, 1), WARN, 4.5))
  g.add(self._top("□   =   □ ₁  ×  □ ₂", ACCENT_A, w=1.7))
  g.add(self._side([("μ ( □ ₁ )   =   3 / 4", ACCENT_B), ("μ ( □ ₂ )   =   1 / 2", WARN), ("μ ( □ )   =   3 / 8", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("ℱ 2        T   =   T ₁  T ₂", ACCENT_C), ("∫ 1        ∫ ( ∫  a f + b g )   =   a ∫ ( ∫ f )  +  b ∫ ( ∫ g )", ACCENT_B), ("∫ 3        f   ≥   0        ⇒        ∫ ( ∫ f )   ≥   0", ACCENT_B), ("∫ 4        ∫ ( ∫  e ₍ □ ₎ )   =   μ ( □ ₂ )  μ ( □ ₁ )", ACCENT_B), ("1/2  ×  3/4   =   3/8", ACCENT_A)), y0=0.95, dy=0.37))
  g.add(self._cap("長方形的面積，本來就是長乘寬", "a rectangle's area was always a product"))
  return g.add(self._foot(
   "能這樣切的函數滿足三條公理；平移可以拆成兩個方向各移一次，所以平移之後還是能切",
   "the functions that can be sliced obey the three axioms; a translation splits into one along each direction",
   "先積 y 再積 x 這個規則，也滿足積分的四條公理：線性、平移不變、保持非負、單位方塊是一",
   "and the rule of integrating over y then x obeys the four axioms: linear, invariant, nonnegative, one on the unit cube"))

 def _b5(self):
  w = self._fig(0, 0, 1, 1); ins, out = reg(4); s = Q(1, 16)
  def runs(c):
   d = {}
   for i, j in c: d.setdefault(j, []).append(i)
   return [((min(v) * s, j * s), ((max(v) + 1) * s, (j + 1) * s)) for j, v in sorted(d.items())]
  assert all(max(v) - min(v) + 1 == len(v) for c in (ins, out) for v in [[i for i, j in c if j == k] for k in range(16)] if v)
  g = VGroup(self._draw(w, runs(out), WARN, 1.0, 0.18), self._draw(w, runs(ins), ACCENT_B, 1.2, 0.3), self._region(w, ACCENT_A, 2.6))
  g.add(self._top("f   =   x y", ACCENT_A, w=1.2))
  g.add(self._side([("∫  x y  d y   =   ( x ³ − x ⁵ ) / 2", ACCENT_B), (f"∫ ( ∫  f )   =   {fr(X1)}", ACCENT_A), (f"=   {ms(X1, '.6f')}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "Σ  min", "Σ  max", "Δ"), [((str(r), ms(a, ".6f"), ms(b, ".6f"), ms(d, ".6f")), ACCENT_A if r == 9 else ACCENT_B) for r, a, b, d in SUM], (1.40, 2.70, 4.15, 5.60), y0=0.92, dy=0.36, w=1.5))
  g.add(self._cap("二維的格子沒有切片，答案相同", "the plane grid never slices, and still agrees"))
  return g.add(self._foot(
   "滿足四條公理的積分只有一個，所以逐次積分就是原來的積分，不需要另外證明",
   "only one integral satisfies the four axioms, so the iterated integral is the original one, with nothing more to prove",
   "右表完全不切片，用二維的格子從上從下夾，還是走向二十四分之一",
   "the table never slices: it brackets with cells in the plane, and heads for one twenty-fourth all the same"))

 def _b6(self):
  a = self._fig(0, 0, 1, 1, cx=-5.45, w=1.6, h=1.6); b = self._fig(0, 0, 1, 1, cx=-3.60, w=1.6, h=1.6); y = 0.36
  g = VGroup(self._region(a), self._region(b), *[self._seg(a, (k / 10, k * k / 100), (k / 10, k / 10), ACCENT_B, 2.4) for k in range(1, 10)], *[self._seg(b, (k / 10, k / 10), (math.sqrt(k / 10), k / 10), ACCENT_C, 2.4) for k in range(1, 10)])
  g.add(self._top("∫ ( ∫  d y )  d x", ACCENT_B, x=-5.45, w=1.5), self._top("∫ ( ∫  d x )  d y", ACCENT_C, x=-3.60, w=1.5))
  g.add(self._side([("x ²   ≤   y   ≤   x", ACCENT_B), ("y   ≤   x   ≤   √ y", ACCENT_C)], y0=0.40, dy=0.45))
  g.add(self._table((("f   =   1        ∫ ₀ ¹  ( x  −  x ² )  d x   =   1/2  −  1/3   =   1/6", ACCENT_B), ("f   =   1        ∫ ₀ ¹  ( √ y  −  y )  d y   =   2/3  −  1/2   =   1/6", ACCENT_C), ("f   =   x y        ∫ ₀ ¹  ( x ³  −  x ⁵ ) / 2  d x   =   1/24", ACCENT_B), ("f   =   x y        ∫ ₀ ¹  ( y ²  −  y ³ ) / 2  d y   =   1/24", ACCENT_C)), y0=0.88, dy=0.42))
  g.add(self._cap("直著切、橫著切，都一樣", "cut upright or cut across, no difference"))
  return g.add(self._foot(
   "如果兩個方向都能切，兩個逐次積分都等於同一個二維積分，所以彼此相等",
   "if both directions can be sliced, both iterated integrals equal the same integral in the plane, hence each other",
   "同一塊區域，換方向時上下限要重寫：這是最容易出錯的一步，所以先畫圖",
   "for the same region the limits must be rewritten when the order changes, the easiest place to slip: draw it first"))

 def _b7(self):
  w = self._fig(0, 0, 1, 1)
  g = VGroup(self._poly(w, ((0, 0), (1, 1), (0, 1)), ACCENT_A, 3.0), *[self._seg(w, (0, k / 10), (k / 10, k / 10), ACCENT_C, 2.6) for k in range(1, 10)])
  g.add(self._top("0   ≤   x   ≤   y   ≤   1", ACCENT_A, w=2.1))
  g.add(self._side([("∫  exp ( y ² )  d y   =   ?", WARN), ("∫  exp ( y ² )  d x   =   y  exp ( y ² )", ACCENT_C), (f"( e  −  1 ) / 2   =   {ms(EV, '.5f')}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._grid(("N", "d y  ,  d x", "d x  ,  d y"), [((str(n), ms(a, ".5f"), ms(b, ".5f")), ACCENT_A if n == 256 else ACCENT_B) for n, a, b in EXP], (1.70, 3.35, 5.10), y0=0.92, dy=0.36, w=1.6))
  g.add(self._cap("左欄每一格都要用數值積，右欄不用", "every entry on the left needs quadrature, none on the right"))
  return g.add(self._foot(
   "先積 y 的話，這個函數沒有初等的反導數，一步都走不動；先積 x，它是常數，馬上多出一個 y",
   "integrate over y first and there is no elementary antiderivative; over x first it is a constant, and a factor y appears",
   "多出來的 y 剛好讓第二次積分做得出來，所以順序不影響答案，卻影響算不算得出來",
   "that extra y is what makes the second integral possible: the order never changes the answer, only whether we can find it"))

 def _b8(self):
  P = {"o": (0, 0), "x": (-0.62, -0.45), "y": (1.0, -0.12), "z": (0, 1.0)}
  w = self._fig(-0.65, -0.5, 1.05, 1.05); L = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(P[a], P[b])); t = 0.4
  g = VGroup(*[self._seg(w, P["o"], P[k], DIM, 1.6) for k in "xyz"], self._poly(w, (P["x"], P["y"], P["z"]), ACCENT_A, 3.0))
  g.add(self._poly(w, (L("o", "z", t), L("x", "z", t), L("y", "z", t)), ACCENT_B, 2.6))
  g.add(self._top("x  +  y  +  z   ≤   1", ACCENT_A, w=1.9))
  g.add(self._side([("x , y , z   ≥   0", INK), ("z", ACCENT_B)], y0=0.40, dy=0.45))
  g.add(self._table((("∫ ₍ ℝⁿ ₎  f   =   ∫  ( ⋯  ( ∫  f  d x ¹ )  ⋯ )  d x ⁿ", ACCENT_A), ("∫  d x   =   1  −  y  −  z", ACCENT_B), ("∫  ( 1 − y − z )  d y   =   ( 1 − z ) ²  /  2", ACCENT_B), ("∫ ₀ ¹  ( 1 − z ) ²  /  2   d z   =   1/6", ACCENT_C)), y0=0.88, dy=0.42))
  g.add(self._cap("線段、三角形、四面體，一步一維", "segment, triangle, solid: one dimension a step"))
  return g.add(self._foot(
   "右邊的積分還可以再切，一路切到每次只剩一個變數，n 維積分就變成 n 次一維積分",
   "the pieces can be sliced again, until every step has a single variable: one n-fold integral becomes n simple ones",
   "例子是角落的四面體：先積出線段的長度，再積出三角形的面積，最後得到體積六分之一",
   "the example is a corner of the cube: first the length of a segment, then the area of a triangle, then one sixth"))

 def _b9(self):
  w = self._fig(0, 0, 1, 1); n = 8               # bottom layer: inside needs i + j + 3 <= n
  g = VGroup(*[self._mbox(w, ((0, Q(j, n)), (Q(n - j - 2, n), Q(j + 1, n))), ACCENT_B, 1.4, 0.25) for j in range(n - 2)], *[self._mbox(w, ((Q(max(0, n - j - 2), n), Q(j, n)), (Q(n - j, n), Q(j + 1, n))), WARN, 1.4, 0.2) for j in range(n)], self._poly(w, ((0, 0), (1, 0), (0, 1)), ACCENT_A, 2.8))
  g.add(self._top("z   =   0", DIM, w=1.0))
  g.add(self._side([("d x ¹        →", ACCENT_B), ("d x ²        →", ACCENT_B), ("d x ³", ACCENT_B), (f"1/6   =   {ms(Q(1, 6), '.5f')}", ACCENT_A)], y0=0.62, dy=0.36))
  g.add(self._grid(("N", "μ *", "μ̄"), [((str(n), ms(a, ".5f"), ms(b, ".5f")), ACCENT_A if n == 64 else ACCENT_B) for n, a, b in SIM], (1.70, 3.35, 5.10), y0=0.95, dy=0.31, w=1.6))
  g.add(self._cap("數小立方體，還是六分之一", "counting little cubes, one sixth again"))
  return g.add(self._foot(
   "寫成 dx¹ 到 dxⁿ 的時候，最裡面的先積；這只是逐次積分的記號，左邊的 n 維積分才是定義",
   "in the notation with dx¹ up to dxⁿ the innermost goes first; it is notation for iterating, the integral itself is on the left",
   "右表直接數三維的小立方體，裡面的與碰到的，把六分之一夾在中間",
   "the table counts cubes in space, those inside and those touching, and one sixth stays between them"))

 def _b10(self):
  w = self._fig(0, 0, 1, 1); x = 0.7
  g = VGroup(self._region(w), self._seg(w, (x, x * x), (x, x), WARN, 5.0), self._dot(self._pt(w, x, x * x), INK), self._dot(self._pt(w, x, x), INK), self._seg(w, (0, 0), (1, 0), ACCENT_C, 3.0))
  g.add(self._top("x ²   ≤   y   ≤   x", WARN, w=1.7))
  g.add(self._side([("d y   :   x ²  ,  x", ACCENT_B), ("d x   :   0  ,  1", ACCENT_C), ("d x   :   y  ,  1        ✗", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("∫ ₀ ¹  ( ∫ ₍ x² ≤ y ≤ x ₎  f  d y )  d x            ✓", ACCENT_A), ("∫ ₍ y ≤ x ≤ 1 ₎  ( ∫ ₍ x² ≤ y ≤ x ₎  f  d y )  d x            ✗", WARN), ("§ 11        x   =   φ ( u )", ACCENT_C), ("§ 12        ∫  ( ∫  ⋯ )", ACCENT_C)), y0=0.88, dy=0.42))
  g.add(self._cap("外層的上下限不會再有內層的變數", "no inner variable survives in the outer limits"))
  return g.add(self._foot(
   "裡面那層的上下限可以隨外面的變數改變，反過來不行，因為裡面的變數積完就不見了",
   "inner limits may depend on the outer variable but never the reverse, since the inner variable is gone once integrated",
   "現在有兩件工具：換變數與逐次積分；下一集用它們算三個立體",
   "that makes two tools, change of variables and successive integration; next time they compute three solids"))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE100ZH, AdvCalcE100EN = make(AdvCalcE100Base, "100", prefix="AdvCalcE")

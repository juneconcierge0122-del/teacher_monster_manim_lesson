"""advcalc E101 -- chapter 8, section 12, examples (book pp. 347-349 top).

Example 1, a cone cut by a spherical shell; Example 2, an integral between two
graphs, with the unit ball above a paraboloid; Example 3, solids of revolution.
Each answer is found a second way that shares no step with the first: cone plus
cap, horizontal slices, and stacked disks.

Two misprints are corrected: in Example 2 the outer integral runs over the plane
set B, not A; in Example 3 the solid is x^2 + y^2 <= f(z)^2, not f(z), as the
book's own next line (r <= f(z)) and its answer require. The book leaves the
one-variable integral of Example 2 unevaluated; it is finished here. The Jacobian
r^2 sin(theta) is quoted as in the text, not derived (Exercise 11.4).
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import fr
from manim_lessons.lessons.advcalc.panel import PANEL_X, PanelArt, ms
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
# ── Example 1 ───────────────────────────────────────────────────────


def vol(al): return 2 * PI * (1 - math.cos(al / 2)) * (Q(8, 3) - Q(1, 3)).__float__()


def sector(R, h):
 """The solid cone inside the ball of radius R, half angle h: cone plus cap."""
 c, d = R * math.cos(h), R * (1 - math.cos(h))
 return PI * (R * math.sin(h)) ** 2 * c / 3, PI * d * d * (3 * R - d) / 3


CONE = [(d, 1 - math.cos(math.radians(d) / 2), vol(math.radians(d))) for d in (60, 90, 180, 360)]
for d, _, v in CONE:
 assert abs(sum(sector(2, math.radians(d) / 2)) - sum(sector(1, math.radians(d) / 2)) - v) < 1e-12
assert abs(CONE[-1][2] - 4 * PI / 3 * 7) < 1e-12, "the full angle gives the whole shell"
S2, S1 = sector(2, PI / 4), sector(1, PI / 4)

# ── Example 2 ───────────────────────────────────────────────────────
A = (math.sqrt(5) - 1) / 2
assert abs(A * A + A - 1) < 1e-15
E2 = PI * (5 * A - 1) / 12
assert abs(PI * (A / 2 - A ** 2 / 4 - A ** 3 / 6) - E2) < 1e-14
LOWP, UPP = PI * A ** 3 / 3, PI * ((1 - A * A) / 2 - (1 - A ** 4) / 4)
assert abs(LOWP + UPP - E2) < 1e-14, "horizontal slices agree"
MID = []
for n in (4, 16, 64, 256):
 h = math.sqrt(A) / n
 MID.append((n, PI * h * sum((r := (i + 0.5) * h) * (1 - r * r - r ** 4) for i in range(n))))
assert abs(MID[-1][1] - E2) < 1e-4

# ── Example 3: f(z) = 1 + z^2 / 2 on [-1, 1] ────────────────────────
F2 = 2 * (1 + Q(1, 3) + Q(1, 20))
F1 = 2 * (1 + Q(1, 6))
assert F2 == Q(83, 30) and F1 == Q(7, 3)
prof = lambda z: 1 + z * z / 2
DISKS = []
for n in (8, 16, 32, 64, 128):
 e = [prof(Q(2 * k, n) - 1) ** 2 for k in range(n + 1)]
 lo = sum(min(a, b) for a, b in zip(e, e[1:])) * Q(2, n); up = sum(max(a, b) for a, b in zip(e, e[1:])) * Q(2, n)
 assert lo < F2 < up and lo > F1
 DISKS.append((n, lo, up))


def arc(r, a, b, n=40, c=(0, 0)):
 """Angles from the vertical axis, clockwise."""
 return [(c[0] + r * math.sin(a + (b - a) * k / n), c[1] + r * math.cos(a + (b - a) * k / n)) for k in range(n + 1)]


class AdvCalcE101Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 101

 MODE_LABEL = {
  0: {"zh": "兩件工具，三個立體", "en": "two tools, three solids"},
  1: {"zh": "例 1：圓錐切過球殼", "en": "Example 1: a cone through a spherical shell"},
  2: {"zh": "球座標把它拉直成長方體", "en": "spherical coordinates straighten it into a box"},
  3: {"zh": "三個一維積分", "en": "three integrals in one variable"},
  4: {"zh": "換一種算法：圓錐加球冠", "en": "another route: cone plus cap"},
  5: {"zh": "例 2：夾在兩張圖形之間", "en": "Example 2: between two graphs"},
  6: {"zh": "球在拋物面上方的部分", "en": "the part of the ball above a paraboloid"},
  7: {"zh": "先積 z，再換極座標", "en": "first over z, then polar coordinates"},
  8: {"zh": "橫著切，答案一樣", "en": "cut across instead, same answer"},
  9: {"zh": "例 3：旋轉體", "en": "Example 3: solids of revolution"},
  10: {"zh": "用圓盤疊出來", "en": "stacked from disks"},
 }

 def _cone(self, w, col=ACCENT_A):
  h = PI / 6
  return VGroup(self._path(w, arc(1, 0, 2 * PI, 60), DIM, 1.6), self._path(w, arc(2, 0, 2 * PI, 80), DIM, 1.6),
                self._path(w, arc(2, -h, h) + arc(1, h, -h) + arc(2, -h, h)[:1], col, 3.2),
                self._seg(w, (0, 0), arc(1, h, h, 1)[0], ACCENT_C, 1.8), self._seg(w, (0, 0), arc(1, -h, -h, 1)[0], ACCENT_C, 1.8), self._dot(self._pt(w, 0, 0), INK))

 def _bowl(self, w, sw=3.0):
  s = math.sqrt(A); t = math.asin(s)
  return VGroup(self._path(w, arc(1, 0, 2 * PI, 80), DIM, 1.6), self._path(w, [(x / 20, (x / 20) ** 2) for x in range(-21, 22)], DIM, 1.6),
                self._path(w, arc(1, -t, t) + [(s - 2 * s * k / 40, (s - 2 * s * k / 40) ** 2) for k in range(41)], ACCENT_A, sw))

 def _b0(self):
  a = self._fig(-2, -2, 2, 2, cx=-5.75, w=1.05, h=1.5); b = self._fig(-1.1, -1, 1.1, 1.1, cx=-4.55, w=1.1, h=1.5); c = self._fig(-1.5, -1, 1.5, 1, cx=-3.30, w=1.15, h=1.5)
  zs = [k / 20 - 1 for k in range(41)]
  g = VGroup(self._cone(a), self._bowl(b), self._path(c, [(prof(z), z) for z in zs] + [(-prof(z), z) for z in zs[::-1]] + [(prof(-1), -1)], ACCENT_A, 3.0))
  g.add(*[self._top(str(k), ACCENT_A, x=x, w=0.4) for k, x in ((1, -5.75), (2, -4.55), (3, -3.30))])
  g.add(self._side([("§ 11        φ", ACCENT_C), ("§ 12        ∫  ( ∫  ⋯ )", ACCENT_B)], y0=0.40, dy=0.45))
  g.add(self._table((("1        ( r , φ , θ )", ACCENT_A), ("2        f ₁   ≤   z   ≤   f ₂", ACCENT_A), ("3        ( r , θ , z )", ACCENT_A), ("A        →        □        →        ∫  ∫  ∫", ACCENT_C)), y0=0.88, dy=0.42))
  g.add(self._cap("左邊是三個立體的縱切面", "vertical cross-sections of the three solids"))
  return g.add(self._foot(
   "換變數把歪的區域變成好描述的區域，逐次積分再把它拆成一維；三個例子都是這兩步",
   "a change of variables makes the region easy to describe, and slicing takes it to one variable: every example is those two steps",
   "真正花力氣的不是積分，而是把區域說清楚：每個變數從哪裡走到哪裡",
   "the effort goes not into integrating but into stating the region: where each variable starts and stops"))

 def _b1(self):
  w = self._fig(-2, -2, 2, 2, h=1.74); g = VGroup(self._cone(w))
  g.add(self._top("1   ≤   r   ≤   2", ACCENT_A, w=1.6))
  g.add(self._side([("α   =   60 °", ACCENT_C), ("0   ≤   θ   ≤   α / 2", ACCENT_C), ("0   ≤   φ   <   2 π", INK)], y0=0.50, dy=0.40))
  g.add(self._table((("x   =   r  cos  φ  sin  θ", INK), ("y   =   r  sin  φ  sin  θ", INK), ("z   =   r  cos  θ", INK), ("A   =   { 1 ≤ r ≤ 2   ,   0 ≤ θ ≤ α / 2 }", ACCENT_A)), y0=0.88, dy=0.42))
  g.add(self._cap("θ 從軸量起，只走到頂角的一半", "θ is measured from the axis, up to half the angle"))
  return g.add(self._foot(
   "實心圓錐的頂點在原點，頂角是 α，被半徑一與二的兩個球面切出一塊",
   "a solid cone with vertex at the origin and vertex angle α, cut off by the spheres of radius one and two",
   "把軸轉到 z 軸不改變體積；用原來的座標寫，上下限會是一堆根號",
   "turning its axis to the z axis keeps the volume; in the old coordinates the limits would be full of square roots"))

 def _b2(self):
  P = lambda r, p, t: (r + 0.42 * t, 0.9 * p + 0.42 * t); V = [P(r, p, t) for r in (0.9, 2.1) for p in (0, 1) for t in (0, 1)]
  w = self._fig(-0.1, -0.1, 2.7, 1.45)
  g = VGroup(*[self._seg(w, V[i], V[i ^ k], ACCENT_A if not (i & 1 and k != 1 and (i & 2 == 0 or i & 4 == 0)) else DIM, 2.4) for i in range(8) for k in (1, 2, 4) if i < i ^ k])
  g.add(self._seg(w, (0, 0), (2.6, 0), DIM, 1.4), self._seg(w, (0, 0), (0, 1.35), DIM, 1.4), self._seg(w, (0, 0), (0.6, 0.6), DIM, 1.4))
  g.add(self._top("( r , φ , θ )", ACCENT_A, w=1.4))
  g.add(self._side([("r   :   1  ,  2", ACCENT_A), ("φ   :   0  ,  2 π", ACCENT_A), ("θ   :   0  ,  α / 2", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("| det  J |   =   r ²  sin  θ", ACCENT_C), ("r ²        :        2 ²  /  1 ²   =   4", ACCENT_B), ("sin  θ        :        θ   →   0   ,   sin  θ   →   0", ACCENT_B), ("μ ( A )   =   ∫ ₍ □ ₎  r ²  sin  θ", ACCENT_A)), y0=0.88, dy=0.42))
  g.add(self._cap("離原點越遠、離軸越遠，格子越大", "cells grow away from the origin and the axis"))
  return g.add(self._foot(
   "在 r、φ、θ 的空間裡，同一塊立體就只是一個長方體，三個上下限都是常數",
   "in the space of r, φ and θ the same solid is just a box, with constant limits in all three variables",
   "代價是行列式：書上引用前一節的習題，這裡也只引用結果",
   "the price is the determinant, which the book quotes from an exercise of the last section, as we do here"))

 def _b3(self):
  w = self._fig(-2, -2, 2, 2, h=1.74); g = VGroup(self._cone(w)); g.add(self._top("α   =   60 °", ACCENT_A, w=1.4))
  g.add(self._side([("∫  d φ   =   2 π", INK), ("∫  sin  θ   =   1 − cos ( α / 2 )", ACCENT_C), ("∫  r ²   =   7 / 3", ACCENT_B)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "μ ( A )   =   2 π  ( 1  −  cos ( α / 2 ) )  ×  7/3", ACCENT_A, 15, x=PANEL_X, w=4.8))
  g.add(self._grid(("α", "1  −  cos ( α / 2 )", "μ ( A )"), [((f"{d} °", ms(c, ".5f"), ms(v, ".5f")), ACCENT_A if d == 360 else ACCENT_B) for d, c, v in CONE], (1.60, 3.35, 5.20), y0=0.64, dy=0.29, w=2.0))
  g.add(self._cap("三百六十度就是整個球殼，28π/3", "at 360 degrees it is the whole shell, 28π/3"))
  return g.add(self._foot(
   "上下限都是常數，被積函數又是三個單變數函數相乘，所以積分直接拆成三個數相乘",
   "with constant limits and an integrand that factors, the integral is simply a product of three numbers",
   "把頂角開到三百六十度，圓錐佔滿整個空間，得到的正是大球減小球的體積",
   "open the angle to 360 degrees and the cone fills space: the result is the large ball minus the small one"))

 def _b4(self):
  h = PI / 4; w = self._fig(-1.6, -0.1, 1.6, 2.05); p, q = arc(2, h, h, 1)[0], arc(2, -h, -h, 1)[0]
  g = VGroup(self._poly(w, ((0, 0), p, q), ACCENT_B, 3.0), self._path(w, arc(2, -h, h), ACCENT_C, 3.0), self._path(w, arc(1, -h, h), DIM, 1.8))
  g.add(self._top("α   =   90 °", ACCENT_A, w=1.4))
  g.add(self._side([("π ( R sin ) ²  R cos  /  3", ACCENT_B), ("π h ² ( 3 R − h )  /  3", ACCENT_C), ("h   =   R ( 1 − cos )", DIM)], y0=0.50, dy=0.40))
  g.add(self._grid(("R", "△", "⌒", "+"), [(("2", ms(S2[0], ".5f"), ms(S2[1], ".5f"), ms(sum(S2), ".5f")), ACCENT_B), (("1", ms(S1[0], ".5f"), ms(S1[1], ".5f"), ms(sum(S1), ".5f")), ACCENT_B), (("2  −  1", "", "", ms(sum(S2) - sum(S1), ".5f")), ACCENT_A), (("∫", "", "", ms(CONE[1][2], ".5f")), ACCENT_C)], (1.45, 2.85, 4.25, 5.65), y0=0.92, dy=0.36, w=1.4))
  g.add(self._cap("兩條路，同一個數", "two routes, one number"))
  return g.add(self._foot(
   "換一條不用球座標的路：球裡的圓錐部分，等於一個平底圓錐加上一個球冠，兩個都有現成的公式",
   "a route without spherical coordinates: the part of the ball in the cone is a flat cone plus a cap, both with known formulas",
   "半徑二的減去半徑一的，跟三個一維積分的結果完全相同",
   "radius two minus radius one agrees with the three single integrals to every digit"))

 def _b5(self):
  at = self._graph(0, 1, 0, 1); lo = lambda x: 0.22 + 0.10 * math.sin(5 * x); up = lambda x: 0.72 + 0.16 * math.cos(4 * x)
  g = VGroup(self._axis(at, 0, 1), self._plot(at, lo, 0.15, 0.9, ACCENT_B), self._plot(at, up, 0.15, 0.9, ACCENT_C))
  g.add(*[self._curve([at(x, lo(x)), at(x, up(x))], c, sw=s) for x, c, s in ((0.15, DIM, 1.6), (0.9, DIM, 1.6), (0.55, WARN, 4.5))], self._curve([at(0.15, 0), at(0.9, 0)], ACCENT_A, sw=5))
  g.add(self._top("f ₁   ≤   z   ≤   f ₂", ACCENT_A, w=1.8))
  g.add(self._side([("z   =   f ₂ ( x , y )", ACCENT_C), ("z   =   f ₁ ( x , y )", ACCENT_B), ("B", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("A   :   ( x , y )   ∈   B   ,   f ₁   ≤   z   ≤   f ₂", ACCENT_A), ("∫ ₍ A ₎  G   =   ∫ ₍ B ₎  ( ∫ ₍ f₁ ≤ z ≤ f₂ ₎  G  d z )  d x  d y", ACCENT_A), ("G   =   1        ⇒        μ ( A )   =   ∫ ₍ B ₎  ( f ₂  −  f ₁ )", ACCENT_B)), y0=0.82, dy=0.48))
  g.add(self._cap("外層積的是底下那塊平面區域 B", "the outer integral runs over the plane set B"))
  return g.add(self._foot(
   "底是平面上的一塊 B，每一點上方有一段從下面的曲面到上面的曲面；先沿著那一段積，再在 B 上積",
   "over each point of a plane set B stands a segment from the lower surface to the upper: integrate along it, then over B",
   "書上外層的積分域印成 A，但剩下的變數只有 x 與 y，應該是 B",
   "the book prints A under the outer integral, but only x and y are left there, so it has to be B"))

 def _b6(self):
  w = self._fig(-1.1, -1, 1.1, 1.1, h=1.74); s = math.sqrt(A); g = VGroup(self._bowl(w), self._dot(self._pt(w, s, A), WARN), self._dot(self._pt(w, -s, A), WARN))
  g.add(self._top("z   ≥   x ²  +  y ²", ACCENT_A, w=1.7))
  g.add(self._side([("x ² + y ² + z ²   ≤   1", INK), (f"a   =   {ms(A, '.5f')}", WARN), (f"√ a   =   {ms(s, '.5f')}", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("∫ ₍ A ₎  z   =   ?", ACCENT_A), ("r ²  =  z   ,   r ² + z ²  =  1      ⇒      z ² + z   =   1", WARN), ("a   =   ( √ 5  −  1 )  /  2", WARN), ("B   :   x ²  +  y ²   ≤   a", ACCENT_B), ("x ² + y ²   ≤   z   ≤   √ ( 1 − x ² − y ² )", ACCENT_B)), y0=0.95, dy=0.37))
  g.add(self._cap("兩個曲面在同一個高度相遇", "the two surfaces meet at a single height"))
  return g.add(self._foot(
   "單位球裡，拋物面上方的那一塊；要積的是高度 z",
   "the piece of the unit ball lying above the paraboloid, and the function to integrate is the height z",
   "先找出兩個曲面相交的地方：高度滿足 z² + z = 1，所以底是半徑根號 a 的圓盤",
   "first find where the surfaces meet: the height solves z² + z = 1, so the base is the disk of radius √a"))

 def _b7(self):
  at = self._graph(0, 1, 0, 0.42); k = lambda r: r * (1 - r * r - r ** 4); s = math.sqrt(A)
  g = VGroup(self._axis(at, 0, 1), self._plot(at, k, 0, s, ACCENT_A), *[self._curve([at(s * i / 16, 0), at(s * i / 16, k(s * i / 16))], ACCENT_B, sw=2.0) for i in range(1, 16)], self._dot(at(s, 0), WARN))
  g.add(self._top("r  ( 1  −  r ²  −  r ⁴ )", ACCENT_A, w=1.9))
  g.add(self._side([("0   ≤   r   ≤   √ a", WARN), ("π ( 5 a  −  1 ) / 12", ACCENT_A), (f"=   {ms(E2, '.5f')}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "∫  z  d z   =   ( 1  −  r ²  −  r ⁴ )  /  2", ACCENT_B, 15, x=PANEL_X, w=4.8), self._sym(0.68, "∫ ₍ A ₎  z   =   π  ∫  r  ( 1  −  r ²  −  r ⁴ )  d r", ACCENT_A, 15, x=PANEL_X, w=4.8))
  g.add(self._grid(("N", "π  Σ  r ᵢ ( 1 − r ᵢ ² − r ᵢ ⁴ )  Δr"), [((str(n), ms(v, ".5f")), ACCENT_A if n == 256 else ACCENT_B) for n, v in MID], (1.90, 4.20), y0=0.37, dy=0.235, w=2.7))
  g.add(self._cap("書上停在這條積分，我們把它算完", "the book stops at the integral; we finish it"))
  return g.add(self._foot(
   "先沿著 z 積，得到上端平方減下端平方的一半；剩下的只跟離軸多遠有關，正好換成極座標",
   "over z first: half the difference of the squares of the ends; what is left depends on the distance to the axis only",
   "極座標多出來的那個 r，讓最後的積分變成多項式；a² = 1 − a 可以把答案化簡",
   "the extra r of polar coordinates leaves a polynomial, and a² = 1 − a simplifies the answer"))

 def _b8(self):
  w = self._fig(-1.1, -1, 1.1, 1.1, h=1.74); g = VGroup(self._bowl(w, 2.4))
  for z in (0.12, 0.25, 0.38, 0.5): g.add(self._seg(w, (-math.sqrt(z), z), (math.sqrt(z), z), ACCENT_B, 3.0))
  for z in (0.70, 0.80, 0.90): g.add(self._seg(w, (-math.sqrt(1 - z * z), z), (math.sqrt(1 - z * z), z), ACCENT_C, 3.0))
  g.add(self._top("∫  z  μ ( A ₍ z ₎ )  d z", ACCENT_A, w=1.8))
  g.add(self._side([("z   >   a   :   π ( 1 − z ² )", ACCENT_C), ("z   <   a   :   π z", ACCENT_B)], y0=0.40, dy=0.45))
  g.add(self._table((("∫ ₍ 0 ≤ z ≤ a ₎  π  z ²   =   π  a ³ / 3   =   " + ms(LOWP, ".5f"), ACCENT_B), ("∫ ₍ a ≤ z ≤ 1 ₎  π  ( z  −  z ³ )   =   " + ms(UPP, ".5f"), ACCENT_C), (f"{ms(LOWP, '.5f')}   +   {ms(UPP, '.5f')}   =   {ms(LOWP + UPP, '.5f')}", ACCENT_A), (f"π ( 5 a  −  1 ) / 12   =   {ms(E2, '.5f')}", ACCENT_A)), y0=0.88, dy=0.42))
  g.add(self._cap("上下兩段的半徑公式不同，要分開積", "the radius changes formula at a, so split there"))
  return g.add(self._foot(
   "換個順序：每個高度的切片是一個圓盤，下半段的邊在拋物面上，上半段的邊在球面上",
   "change the order: at each height the slice is a disk, its rim on the paraboloid below a and on the sphere above",
   "分成兩段積再加起來，跟剛才一樣；順序不同，好不好算也不同，答案不變",
   "two pieces, added, give the number we had: the order changes the work and not the answer"))

 def _b9(self):
  a = self._graph(0, 1.7, -1, 1, cx=-5.60, w=1.1, h=1.5); w = self._fig(-1.5, -1.25, 1.5, 1.25, cx=-3.75, w=1.9, h=1.7); zs = [k / 20 - 1 for k in range(41)]
  g = VGroup(self._curve([a(0, -1), a(0, 1)], DIM, sw=1.6), self._curve([a(prof(z), z) for z in zs], ACCENT_A, sw=3.0), self._curve([a(0, 0.4), a(prof(0.4), 0.4)], WARN, sw=3.0))
  g.add(self._path(w, [(prof(z), z) for z in zs], ACCENT_A, 3.0), self._path(w, [(-prof(z), z) for z in zs], ACCENT_A, 3.0))
  for z, c in ((-1, ACCENT_A), (0.4, WARN), (1, ACCENT_A)):
   R = prof(z); g.add(self._path(w, [(R * math.cos(2 * PI * k / 60), z + 0.16 * R * math.sin(2 * PI * k / 60)) for k in range(61)], c, 2.2))
  g.add(self._top("x   =   f ( z )", ACCENT_A, x=-5.60, w=1.1), self._top("A", ACCENT_A, x=-3.75, w=0.5))
  g.add(self._side([("r   ≤   f ( z )", WARN), ("0   ≤   θ   <   2 π", INK), ("| det  J |   =   r", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._table((("A   :   x ²  +  y ²   ≤   f ( z ) ²", ACCENT_A), ("B   :   r   ≤   f ( z )", ACCENT_A), ("∫ ₍ B ₎  r   =   2 π  ∫  ( ∫ ₍ 0 ≤ r ≤ f ₎  r  d r )  d z", ACCENT_B), ("∫ ₍ 0 ≤ r ≤ f ₎  r  d r   =   f ( z ) ²  /  2", ACCENT_B), ("μ ( A )   =   π  ∫  f ( z ) ²  d z", ACCENT_A)), y0=0.95, dy=0.37))
  g.add(self._cap("每個高度是一個半徑 f 的圓盤", "at each height, a disk of radius f"))
  return g.add(self._foot(
   "把一條曲線繞 z 軸轉一圈，圓柱座標裡它就是 r 不超過 f 的區域，裡層積出來是半個 f 平方",
   "turn a curve about the z axis: in cylindrical coordinates the solid is r at most f, and the inner integral is half f squared",
   "書上第一行寫 x² + y² 不超過 f(z)，少了一個平方；它的下一行與答案都是照平方算的",
   "the book's first line has x² + y² at most f(z), missing a square; its next line and its answer both use the square"))

 def _b10(self):
  w = self._fig(-1.5, -1.05, 1.5, 1.05); n = 8; zs = [k / 20 - 1 for k in range(41)]; g = VGroup()
  for k in range(n):
   a, b = 2 * k / n - 1, 2 * (k + 1) / n - 1; R = min(prof(a), prof(b)); g.add(self._mbox(w, ((-R, a), (R, b)), ACCENT_B, 1.6, 0.2))
  g.add(self._path(w, [(prof(z), z) for z in zs], ACCENT_A, 3.0), self._path(w, [(-prof(z), z) for z in zs], ACCENT_A, 3.0))
  g.add(self._top("f   =   1  +  z ² / 2", ACCENT_A, w=1.8))
  g.add(self._side([(f"∫  f ²   =   {fr(F2)}", ACCENT_A), (f"=   {ms(F2, '.5f')}", ACCENT_A), (f"∫  f   =   {fr(F1)}   ✗", WARN)], y0=0.50, dy=0.40))
  g.add(self._grid(("N", "Σ  min  f ²  Δz", "Σ  max  f ²  Δz"), [((str(n), ms(a, ".5f"), ms(b, ".5f")), ACCENT_A if n == 128 else ACCENT_B) for n, a, b in DISKS], (1.60, 3.30, 5.20), y0=0.95, dy=0.31, w=1.9))
  g.add(self._cap("上下夾住的都是平方，不是 f 本身", "what gets trapped is the square, not f itself"))
  return g.add(self._foot(
   "右表把立體切成薄圓盤，裡面塞的與外面包的都要再乘上 π；兩欄夾住的是八十三除以三十",
   "the table slices the solid into thin disks, inside and outside, each still to be multiplied by π: they trap 83/30",
   "三個例子到此為止；接下來，函數或區域不再有界的時候，積分還有沒有意義",
   "that ends the examples; next, what an integral can mean when the function or the region is no longer bounded"))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE101ZH, AdvCalcE101EN = make(AdvCalcE101Base, "101", prefix="AdvCalcE")

"""advcalc E107 -- chapter 9, section 3 (book pp. 369 lower - 372).

Equivalent atlases, the Hausdorff property, continuous and differentiable maps
between manifolds, propositions 3.1 and 3.2, and the pullback with (3.1).
Exercises 3.1 to 3.3 are not solved.

Ours, not the book's: the doubling map of the circle used from beat 4 on, the
cube chart in beat 1, the line with two origins in beat 3. On p. 371 the book
prints (W_2, alpha_1) for (W_2, alpha_2), beta for beta_1, x for x_1.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, frac, ms, tab, vec
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
LX, RX, HW = FIG[0] - 0.84, FIG[0] + 0.84, 1.45

# ── beat 0: the angle and the projection from the south pole ────────
EQV = []
for s, th in (("0", 0), ("π / 6", PI / 6), ("π / 2", PI / 2), ("π", PI)):
 y = lambda t: math.cos(t) / (1 + math.sin(t))
 d = -(1 + y(th) ** 2) / 2
 assert abs((y(th + 1e-5) - y(th - 1e-5)) / 2e-5 - d) < 1e-8 and d < 0
 EQV.append((s, y(th), d, 1 / d))

# ── the doubling map in t = tan(theta/2) and s = 1/t ────────────────
DBL = lambda t: 2 * t / (1 - t * t)
DD = lambda t: 2 * (1 + t * t) / (1 - t * t) ** 2
for t in (0.2, 0.7, -0.4):
 assert abs(DBL(t) - math.tan(2 * math.atan(t))) < 1e-12
 assert abs((DBL(t + 1e-6) - DBL(t - 1e-6)) / 2e-6 - DD(t)) < 1e-6
EPS = []
for r in (Q(1), Q(1, 2), Q(1, 4), Q(1, 8)):
 a = math.atan(r); e = math.tan(a / 2); assert abs(DBL(e) - r) < 1e-12
 EPS.append((r, a, e))
SQU = [(t, DBL(t), DD(t)) for t in (Q(0), Q(1, 3), Q(1, 2), Q(2, 3))]
CHN = []
for t in (Q(1, 3), Q(1, 2), Q(2), Q(3)):
 a, b, c = -t * t, DD(t), -1 / DBL(t) ** 2; s = 1 / t
 direct = (s * s + 1) / (2 * s * s)                 # derivative of (s^2 - 1)/(2 s)
 assert a * b * c == direct and 1 / DBL(t) == (s * s - 1) / (2 * s)
 CHN.append((t, a, b, c, direct))
TWI = []
for t in (Q(0), Q(1, 3), Q(1, 2), Q(2)):
 u = DBL(DBL(t)); d = DD(DBL(t)) * DD(t); assert d == 4 * (1 + u * u) / (1 + t * t)
 TWI.append((t, DBL(t), u, d))

# ── beats 9, 10: phi doubles the angle, psi is a quarter turn ───────
PH = lambda p: (p[0] ** 2 - p[1] ** 2, 2 * p[0] * p[1])
PS = lambda p: (-p[1], p[0])
PTS = [(Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(-4, 5), Q(3, 5)), (Q(1), Q(0))]
ORD = []
for p in PTS:
 a, b = PS(PH(p))[0], PH(PS(p))[0]
 assert a == -2 * p[0] * p[1] and b == p[1] ** 2 - p[0] ** 2 and a != b
 ORD.append((p, a, a, b))
ALG = [(p, PH(p)[0], PH(p)[1], sum(PH(p))) for p in PTS]
assert all(sum(c * c for c in PH(p)) == 1 for p in PTS)


class AdvCalcE107Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 107

 MODE_LABEL = {
  0: {"zh": "兩本圖冊什麼時候算一樣", "en": "when two atlases count as the same"},
  1: {"zh": "不等價，光滑的函數就不同", "en": "not equivalent: other smooth functions"},
  2: {"zh": "定義 3.1：微分流形", "en": "Definition 3.1: differentiable manifold"},
  3: {"zh": "少了分離性會怎樣", "en": "what separation rules out"},
  4: {"zh": "連續映射：開集拉回來還是開的", "en": "continuous maps pull open sets back"},
  5: {"zh": "先把座標卡切小", "en": "first cut the charts down"},
  6: {"zh": "定義 3.2：可微映射", "en": "Definition 3.2: differentiable maps"},
  7: {"zh": "命題 3.1：驗一組就夠", "en": "Proposition 3.1: one pair is enough"},
  8: {"zh": "命題 3.2：合成還是可微", "en": "Proposition 3.2: composites"},
  9: {"zh": "(3.1)：拉回，順序相反", "en": "(3.1): pullback reverses the order"},
  10: {"zh": "拉回保持加法與乘法", "en": "pullback respects sums and products"},
 }

 def _circ(self, x, r=1.18, col=DIM, sw=2.2):
  w = self._fig(-r, -r, r, r, cx=x, w=HW, h=1.45)
  return w, self._arc(w, 0, 2 * PI, col, sw)

 def _b0(self):
  (p, a), (r, b) = self._circ(LX), self._circ(RX)
  f = [a, b, self._arc(p, 0.12, 2 * PI - 0.12, ACCENT_A, 4.0), self._arc(p, 0, 1.2, ACCENT_A, 1.8, r=0.42), self._seg(p, (0, 0), (1, 0), DIM, 1.6), self._seg(p, (0, 0), (math.cos(1.2), math.sin(1.2)), ACCENT_A, 1.8)]
  f += [self._arc(r, -PI / 2 + 0.16, 1.5 * PI - 0.16, ACCENT_B, 4.0), self._dot(self._pt(r, 0, -1), WARN), self._seg(r, (-1.15, 0), (1.15, 0), DIM, 1.6), self._seg(r, (0, -1), (0.6, 0.8), ACCENT_B, 1.8), self._dot(self._pt(r, 1 / 3, 0), ACCENT_B)]
  f += [self._top("θ", ACCENT_A, x=LX, w=0.5), self._top("y", ACCENT_B, x=RX, w=0.5)]
  return self._page(f, [("𝒜 ₁   :   θ", ACCENT_A), ("𝒜 ₂   :   y", ACCENT_B), ("y   =   cos θ / ( 1 + sin θ )", INK)],
   ("兩個方向的導數都不是零", "neither derivative is ever zero"),
   ("把兩本圖冊合在一起，如果還是一本合格的圖冊，就說它們等價：每張卡都要跟另一本的每張卡合得來",
    "two atlases are equivalent if together they still form an atlas: every chart of one must fit every chart of the other",
    "圓可以用角度，也可以用投影；兩者互換都光滑，所以可微、開集、收斂的意思完全相同",
    "a circle can use angles or projections; both changes are smooth, so differentiable, open and convergent mean the same"),
   grid=(("θ", "y", "d y / d θ", "d θ / d y"), tab([(s, ms(a, ".5f"), ms(b, ".5f"), ms(c, ".5f")) for s, a, b, c in EQV])))

 def _b1(self):
  at = self._graph(-1, 1, -1.15, 1.15); cb = lambda x: math.copysign(abs(x) ** (1 / 3), x)
  f = [self._axis(at, -1, 1), self._curve([at(0, -1.1), at(0, 1.1)], DIM, sw=1.6), self._plot(at, lambda x: x, -1, 1, ACCENT_A)]
  f += [self._path_abs([at(k ** 3 / 27000, k / 30) for k in range(-30, 31)], WARN), self._dot(at(0, 0), WARN), self._top("f   =   x", INK, w=1.0)]
  return self._page(f, [("φ   =   x", ACCENT_A), ("ψ   =   x ³", ACCENT_B), ("f ∘ ψ ⁻ ¹   =   ∛ y", WARN)],
   ("右邊的光滑函數比較少", "the second has fewer smooth functions"),
   ("直線用 x 當座標，或用 x 的立方當座標，各自都是圖冊，但合不起來，所以是兩個不同的流形",
    "the line with coordinate x, or with coordinate x cubed: each is an atlas, but they do not fit, so the manifolds differ",
    "連最簡單的函數 x，在第二本裡都不可微。同一個集合可以有不同的微分結構，例子是我們補的",
    "even the plain function x is not differentiable in the second; one set can carry several structures (our example)"),
   grid=(("f", "f ∘ φ ⁻ ¹", "f ∘ ψ ⁻ ¹", "φ      ψ"), [(("x", "x", "∛ y", "✓      ✗"), WARN), (("x ²", "x ²", "( ∛ y ) ²", "✓      ✗"), WARN), (("x ³", "x ³", "y", "✓      ✓"), ACCENT_B), (("x ⁶", "x ⁶", "y ²", "✓      ✓"), ACCENT_B)]))

 def _path_abs(self, pts, col, sw=2.6):
  return self._curve(pts, col, sw=sw, maxn=400)

 def _b2(self):
  x, y = FIG[0], FIG[1] - 0.02
  blob = [[x + 1.42 * math.cos(t) + 0.10 * math.cos(3 * t), y + 0.72 * math.sin(t) + 0.06 * math.sin(2 * t), 0] for t in [2 * PI * k / 90 for k in range(91)]]
  f = [self._curve(blob, DIM, sw=2.2, maxn=200), self._ring(x - 0.62, y, 0.36, ACCENT_A, 2.4), self._ring(x + 0.58, y + 0.04, 0.36, ACCENT_B, 2.4), self._dot([x - 0.62, y, 0], ACCENT_A), self._dot([x + 0.58, y + 0.04, 0], ACCENT_B), self._top("M", DIM, w=0.5)]
  return self._page(f, [("x ₁   ∈   U ₁", ACCENT_A), ("x ₂   ∈   U ₂", ACCENT_B), ("U ₁ ∩ U ₂   =   ∅", INK)],
   ("換一本等價的圖冊，還是同一個流形", "an equivalent atlas gives the same M"),
   ("微分流形是一個集合，加上一整類等價的圖冊，再加一個條件：不同的兩點，可以用不相交的開集分開",
    "a differentiable manifold is a set with a class of equivalent atlases in which distinct points have disjoint open sets",
    "這個條件叫 Hausdorff 性質。座標卡的值都落在同一個空間 V；如果 V 是 n 維，就說流形是 n 維",
    "the last condition is the Hausdorff property; charts take values in one space V, and its dimension is that of M"),
   rows=[("M   ,   [ 𝒜 ]", ACCENT_A), ("x ₁ ≠ x ₂    ⇒    ∃   U ₁ ∋ x ₁   ,   U ₂ ∋ x ₂", INK), ("U ₁ ∩ U ₂   =   ∅", ACCENT_B)])

 def _b3(self):
  x, y = FIG[0], FIG[1]
  f = [self._curve([[x - 1.55, y, 0], [x - 0.10, y, 0]], INK, sw=2.6), self._curve([[x + 0.10, y, 0], [x + 1.55, y, 0]], INK, sw=2.6), self._dot([x, y + 0.24, 0], ACCENT_A, 0.07), self._dot([x, y - 0.24, 0], ACCENT_B, 0.07)]
  f += [self._dot([x + 1.5 / 2 ** k, y, 0], WARN, 0.045) for k in range(0, 4)] + [self._sym(y + 0.52, "0 ₁", ACCENT_A, 15, x=x, w=0.5), self._sym(y - 0.52, "0 ₂", ACCENT_B, 15, x=x, w=0.5)]
  U = [(Q(1, 2), Q(1, 3)), (Q(1, 4), Q(1, 2)), (Q(1, 10), Q(1, 10)), (Q(1, 100), Q(1, 50))]
  assert all(0 < min(u) / 2 < min(u) for u in U)
  return self._page(f, [("φ ₁ ( 0 ₁ )   =   0", ACCENT_A), ("φ ₂ ( 0 ₂ )   =   0", ACCENT_B), ("φ ₂ ∘ φ ₁ ⁻ ¹   =   x   ,   x ≠ 0", INK)],
   ("半徑再小都有共同的點", "however small, they share a point"),
   ("兩條直線除了原點以外全部黏起來：圖冊的兩條規則都滿足，卻有兩個分不開的原點",
    "glue two lines everywhere except at the origin: both rules for an atlas hold, yet two origins cannot be separated",
    "紅點這一列同時收斂到兩個原點，極限不唯一。分離性就是用來排除這種東西，例子是我們補的",
    "the red points converge to both origins, so limits are not unique; the property rules this out (our example)"),
   grid=(("r ₁", "r ₂", "x   ∈   U ₁ ∩ U ₂"), tab([(frac(a), frac(b), frac(min(a, b) / 2)) for a, b in U])))

 def _b4(self):
  (p, a), (r, b) = self._circ(LX), self._circ(RX); d = math.atan(0.5)
  f = [a, b, self._arc(p, -d, d, ACCENT_A, 5.0), self._arc(p, PI - d, PI + d, ACCENT_A, 5.0), self._arc(r, -2 * d, 2 * d, ACCENT_B, 5.0), self._dot(self._pt(p, 1, 0), INK), self._dot(self._pt(p, -1, 0), INK), self._dot(self._pt(r, 1, 0), INK)]
  f += self._arrow((LX + 0.72, 0.62), (RX - 0.72, 0.62), DIM, 2.0) + [self._top("φ ⁻ ¹ ( U ₂ )", ACCENT_A, x=LX - 0.1, w=1.1), self._top("U ₂", ACCENT_B, x=RX, w=0.5)]
  return self._page(f, [("φ   :   θ   ↦   2 θ", INK), ("U ₂   :   | t ′ |   <   r", ACCENT_B), ("t   =   tan ( θ / 2 )", ACCENT_A)],
   ("同一個 r，兩張卡的範圍不同", "one r, a different range in each chart"),
   ("映射連續，是說開集拉回來都是開集：要像點落在 U₂ 裡，原來的點只要夠接近就行",
    "a map is continuous if open sets pull back to open sets: to land in U₂, it is enough to start close enough",
    "多接近才夠，每張卡的數字不同。這裡的映射把角度加倍，所以一段弧拉回來是相對的兩段",
    "how close depends on the chart. The map here doubles angles, so one arc pulls back to two opposite arcs"),
   grid=(("r", "| θ |   <", "| t |   <"), tab([(frac(a), ms(b, ".5f"), ms(c, ".5f")) for a, b, c in EPS])))

 def _b5(self):
  (p, a), (r, b) = self._circ(LX), self._circ(RX)
  f = [a, b, self._arc(p, -PI / 2 + 0.05, PI / 2 - 0.05, ACCENT_A, 5.0), self._arc(r, -PI + 0.10, PI - 0.10, ACCENT_A, 5.0), self._ring(*self._pt(r, -1, 0)[:2], 0.06, WARN, 2.4, 20)]
  f += self._arrow((LX + 0.72, 0.62), (RX - 0.72, 0.62), DIM, 2.0) + [self._top("W ₁", ACCENT_A, x=LX, w=0.5), self._top("φ ( W ₁ )", ACCENT_A, x=RX, w=0.9)]
  return self._page(f, [("φ ( W ₁ )   ⊂   W ₂", ACCENT_A), ("t ′   :   ≠   π", INK), ("s ′   :   ≠   0", INK)],
   ("切成半圓，就都放得進去", "halves of the circle always fit"),
   ("要用座標寫出映射，像必須整個落在同一張卡裡，這時說兩張卡相容。原來的卡太大，就切小",
    "to write a map in coordinates, the image must lie in a single chart; then the charts are compatible. Too large: cut it",
    "左邊整張卡轉兩圈，兩張卡都裝不下；切成半圓就可以。書上證明任何連續映射都能這樣切",
    "a whole chart wraps twice around and fits in neither; half circles do. The book shows it works for every continuous map"),
   grid=(("W ₁", "φ ( W ₁ )", "t ′", "s ′"), [(("( − π , π )", "( − 2π , 2π )", "✗", "✗"), WARN), (("( − π/2 , π/2 )", "( − π , π )", "✓", "✗"), ACCENT_A), (("( 0 , π )", "( 0 , 2π )", "✗", "✓"), ACCENT_B), (("( π/2 , 3π/2 )", "( π , 3π )", "✓", "✗"), ACCENT_B)]), xs=(1.30, 3.05, 4.55, 5.65))

 def _b6(self):
  x = FIG[0]; f = []
  for dx, dy, s, c in ((-1.05, 0.55, "M ₁", ACCENT_A), (1.05, 0.55, "M ₂", ACCENT_A), (-1.05, -0.55, "V ₁", ACCENT_B), (1.05, -0.55, "V ₂", ACCENT_B)):
   f.append(self._box(x + dx, dy, s, c, w=0.80, h=0.44))
  f += self._arrow((x - 0.58, 0.55), (x + 0.58, 0.55), ACCENT_A) + self._arrow((x - 1.05, 0.28), (x - 1.05, -0.28), DIM) + self._arrow((x + 1.05, 0.28), (x + 1.05, -0.28), DIM) + self._arrow((x - 0.58, -0.55), (x + 0.58, -0.55), WARN)
  f += [self._sym(0.78, "φ", ACCENT_A, 16, x=x, w=0.4), self._sym(0.0, "α ₁", DIM, 15, x=x - 0.78, w=0.5), self._sym(0.0, "α ₂", DIM, 15, x=x + 0.78, w=0.5)]
  return self._page(f, [("φ   :   θ   ↦   2 θ", ACCENT_A), ("α ₁ = t   ,   α ₂ = t ′", DIM), ("t ′   =   2 t / ( 1 − t ² )", WARN)],
   ("在卡上就是普通的微分", "in the charts, ordinary calculus"),
   ("映射可微，是說它連續，而且從一張卡走進去、從另一張卡走出來，得到的普通映射都可微",
    "a map is differentiable if it is continuous and, entered through one chart and left through another, always differentiable",
    "角度加倍，換成 t 這個座標就是一條分式。它在 t = 1 沒有意義，那裡的像剛好離開了這張卡",
    "in the coordinate t doubling the angle is a fraction; it breaks down at t = 1, where the image leaves the chart"),
   grid=(("t", "t ′", "d t ′ / d t"), tab([tuple(map(frac, r)) for r in SQU])))

 def _b7(self):
  x = FIG[0]; f = []
  for dx, dy, s, c in ((-1.15, 0.45, "s", ACCENT_C), (1.15, 0.45, "s ′", ACCENT_C), (-1.15, -0.50, "t", ACCENT_B), (1.15, -0.50, "t ′", ACCENT_B)):
   f.append(self._box(x + dx, dy, s, c, w=0.62, h=0.42))
  f += self._arrow((x - 0.76, 0.45), (x + 0.76, 0.45), WARN) + self._arrow((x - 1.15, 0.18), (x - 1.15, -0.24), DIM) + self._arrow((x + 1.15, -0.24), (x + 1.15, 0.18), DIM) + self._arrow((x - 0.76, -0.50), (x + 0.76, -0.50), ACCENT_A)
  f += [self._sym(0.68, "?", WARN, 17, x=x, w=0.4), self._sym(-0.27, "✓", ACCENT_A, 16, x=x, w=0.4), self._top("s   =   1 / t", ACCENT_C, w=1.2)]
  return self._page(f, [("β ₂ ∘ φ ∘ β ₁ ⁻ ¹", WARN), ("α ₂ ∘ φ ∘ α ₁ ⁻ ¹", ACCENT_A), ("s ′   =   ( s ² − 1 ) / ( 2 s )", INK)],
   ("三個相乘，等於直接微分", "three factors, equal to the direct one"),
   ("定義要求每一組卡都可微，其實驗一組就夠：別的卡先換到這一組，走過去，再換回來",
    "the definition asks about every pair of charts, but one pair is enough: change into it, go across, change back out",
    "換卡是光滑的，中間那段驗過了，合成就可微。表中左三欄相乘，剛好等於最右欄",
    "the changes are smooth and the middle was checked, so the composite is differentiable: the table multiplies the three"),
   grid=(("t", "d t / d s", "d t ′ / d t", "d s ′ / d t ′", "d s ′ / d s"), tab([tuple(map(frac, r)) for r in CHN])), xs=(1.20, 2.20, 3.35, 4.55, 5.70), w=1.05)

 def _b8(self):
  x = FIG[0]; f = []
  for dx, s, c in ((-1.20, "M ₁", ACCENT_A), (0, "M ₂", ACCENT_B), (1.20, "M ₃", ACCENT_C)):
   f.append(self._box(x + dx, 0.0, s, c, w=0.66, h=0.46))
  f += self._arrow((x - 0.82, 0), (x - 0.38, 0), INK) + self._arrow((x + 0.38, 0), (x + 0.82, 0), INK) + [self._sym(0.24, "φ", INK, 15, x=x - 0.60, w=0.4), self._sym(0.24, "ψ", INK, 15, x=x + 0.60, w=0.4)]
  arc = [[x - 1.2 + 2.4 * k / 30, -0.30 - 0.36 * math.sin(PI * k / 30), 0] for k in range(31)]
  f += [self._curve(arc, WARN, sw=2.2), self._curve([[x + 1.05, -0.36, 0], arc[-1], [x + 1.19, -0.46, 0]], WARN, sw=2.2), self._top("ψ ∘ φ", WARN, w=1.0)]
  return self._page(f, [("φ = ψ   :   θ   ↦   2 θ", INK), ("ψ ∘ φ   :   θ   ↦   4 θ", WARN)],
   ("加倍兩次，就是四倍", "doubling twice is four times"),
   ("兩個可微映射接起來還是可微。書上從終點往回切卡：先切第二個流形的，再切第一個的",
    "a composite of differentiable maps is differentiable; the book cuts the charts from the far end backwards",
    "切好以後每一步都在卡裡，合成就是普通映射的合成。最右欄是兩個導數相乘，也等於直接算的",
    "then every step stays inside a chart, and ordinary composition applies; the last column multiplies the two derivatives"),
   grid=(("t", "φ", "ψ ∘ φ", "d / d t"), tab([tuple(map(frac, r)) for r in TWI])))

 def _b9(self):
  x = FIG[0]; f = [self._box(x - 1.05, 0.42, "M ₁", ACCENT_A, w=0.80, h=0.44), self._box(x + 1.05, 0.42, "M ₂", ACCENT_B, w=0.80, h=0.44), self._box(x + 1.05, -0.58, "ℝ", INK, w=0.80, h=0.44)]
  f += self._arrow((x - 0.58, 0.42), (x + 0.58, 0.42), ACCENT_A) + self._arrow((x + 1.05, 0.15), (x + 1.05, -0.31), ACCENT_B) + self._arrow((x - 0.78, 0.15), (x + 0.58, -0.52), WARN)
  f += [self._sym(0.66, "φ", ACCENT_A, 16, x=x, w=0.4), self._sym(-0.08, "f", ACCENT_B, 16, x=x + 1.28, w=0.4), self._sym(-0.42, "f ∘ φ", WARN, 15, x=x - 0.45, w=0.8)]
  return self._page(f, [("φ   :   θ   ↦   2 θ", ACCENT_A), ("ψ   :   θ   ↦   θ + π / 2", ACCENT_B), ("g   =   x", INK)],
   ("中間兩欄相同，最後一欄不同", "the middle two agree, the last does not"),
   ("映射把點往前送，卻把函數往回拉：右邊的函數先走過映射再取值，就變成左邊的函數",
    "a map sends points forward but pulls functions back: go through the map, then take the value, and f lives on the left",
    "兩個映射接起來，拉回的順序要倒過來：先用後一個拉，再用前一個。順序弄錯，值就不對",
    "for a composite the pullbacks come in the other order: the later map first. In the wrong order the values change"),
   grid=(("( x , z )", "( ψ ∘ φ ) * g", "φ * ψ * g", "ψ * φ * g"), tab([(vec(p), frac(a), frac(b), frac(c)) for p, a, b, c in ORD])), xs=(1.20, 2.85, 4.30, 5.62))

 def _b10(self):
  at = self._graph(0, 2 * PI, -1.6, 1.6)
  f = [self._axis(at, 0, 2 * PI), self._plot(at, lambda t: math.cos(2 * t), 0, 2 * PI, ACCENT_A, 2.4), self._plot(at, lambda t: math.sin(2 * t), 0, 2 * PI, ACCENT_B, 2.4), self._plot(at, lambda t: math.cos(2 * t) + math.sin(2 * t), 0, 2 * PI, ACCENT_C, 2.4), self._top("φ * x   ,   φ * z", INK, w=1.5)]
  return self._page(f, [("φ * x   =   x ² − z ²", ACCENT_A), ("φ * z   =   2 x z", ACCENT_B), ("φ * ( x + z )", ACCENT_C)],
   ("最後一欄是前兩欄相加", "the last column adds the two before"),
   ("先加再拉回，跟先拉回再加，結果相同；乘法也是。因為兩邊都只是在同一點取值再運算",
    "adding and then pulling back equals pulling back and then adding, and so for products: both work on values at one point",
    "映射可微，拉回來的函數就可微。下一集用曲線把函數拉回直線上，做出切向量",
    "a differentiable map pulls differentiable functions back to differentiable ones. Next, curves pull them to the line"),
   grid=(("( x , z )", "φ * x", "φ * z", "φ * ( x + z )"), tab([(vec(p), frac(a), frac(b), frac(c)) for p, a, b, c in ALG])), xs=(1.20, 2.85, 4.30, 5.62))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE107ZH, AdvCalcE107EN = make(AdvCalcE107Base, "107", prefix="AdvCalcE")

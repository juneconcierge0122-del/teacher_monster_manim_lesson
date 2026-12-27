"""advcalc E116 -- chapter 9, section 9, first half (book pp. 397 bottom - 400, to (9.10)).

Riemann metrics, g_ij (9.1)-(9.3), change of chart (9.5), what a family g_ij must
satisfy, the pullback (9.6) and immersions, and the Euclidean metric in polar
coordinates (9.7), (9.8), in space (9.9) and on the sphere (9.10).

Ours: the metric dx^2 + (1 + x^2) dy^2, the chart (u, v) = (x, y - x^2), the cusp
(t^2, t^3), the surface (s, t, s t), the four test matrices, all numbers.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import along
from manim_lessons.lessons.advcalc.panel import FIG, det2, frac, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt, iso, sph
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
V = lambda *a: tuple(Q(x) for x in a)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
gram = lambda a, b: ((dot(a, a), dot(a, b)), (dot(b, a), dot(b, b)))
form = lambda g, x, y: sum(g[i][j] * x[i] * y[j] for i in (0, 1) for j in (0, 1))
mt = lambda g: "( " + " ;  ".join(" , ".join(frac(c).replace(" ", "") for c in r) for r in g) + " )"

# ── beat 0: dx^2 + (1 + x^2) dy^2 ───────────────────────────────────
MET = [(x, 1 + x * x, r) for x, r in ((Q(0), Q(1)), (Q(3, 4), Q(5, 4)), (Q(4, 3), Q(5, 3)))]
assert all(r * r == g for _, g, r in MET)

# ── beats 1 to 3: the usual product in (u, v) = (x, y - x^2) ────────
Bi = lambda q: (q[0], q[1] + q[0] ** 2)
CU, CV = lambda q: along(Bi, q, (1, 0)), lambda q: along(Bi, q, (0, 1))
G = lambda u: gram(CU((Q(u), Q(0))), CV((Q(u), Q(0))))
GS = [(Q(u), G(u)) for u in (0, Q(1, 2), 1, 2)]
assert all(g == ((1 + 4 * u * u, 2 * u), (2 * u, 1)) and det2(g) == 1 for u, g in GS)
G1 = G(1); assert G1 == ((5, 2), (2, 1))
push = lambda x: tuple(a * x[0] + b * x[1] for a, b in zip(CU(V(1, 0)), CV(V(1, 0))))
PRD = [(x, y, form(G1, x, y), dot(push(x), push(y))) for x, y in ((V(1, 0), V(1, 0)), (V(1, 0), V(0, 1)), (V(1, -2), V(0, 1)), (V(1, -2), V(1, -2)))]
assert all(a == b for *_, a, b in PRD) and [a for *_, a, _ in PRD] == [5, 2, 0, 1]
for x in (Q(0), Q(1), Q(5, 3)):   # beat 3: coefficients of dx^2, dx dy, dy^2
 rows = [(1 + 4 * x * x, 0, 0), (-8 * x * x, 4 * x, 0), (4 * x * x, -4 * x, 1)]; assert tuple(map(sum, zip(*rows))) == (1, 0, 1)

# ── beat 4: which matrices are scalar products ──────────────────────
TST = [(g, x, form(g, x, x)) for g, x in ((((2, 0), (0, 1)), (1, 1)), (((5, 2), (2, 1)), (1, -2)), (((1, 1), (1, 1)), (1, -1)), (((1, 2), (2, 1)), (1, -1)))]
assert [r for *_, r in TST] == [3, 1, 0, -2] and [det2(g) for g, *_ in TST] == [2, 1, 0, -3]

# ── beat 5: cusp and parabola, squared length of the image of d/dt ──
CSP = []
for t in (Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1)):
 a, b = along(lambda p: (p[0] ** 2, p[0] ** 3), (t,), (1,)), along(lambda p: (p[0], p[0] ** 2), (t,), (1,))
 assert dot(a, a) == 4 * t ** 2 + 9 * t ** 4 and dot(b, b) == 1 + 4 * t * t; CSP.append((t, dot(a, a), dot(b, b)))

# ── beat 6: the surface (s, t, s t) ─────────────────────────────────
S3 = lambda p: (p[0], p[1], p[0] * p[1])
SUR = [(p, gram(along(S3, p, (1, 0)), along(S3, p, (0, 1)))) for p in (V(0, 0), V(1, 0), V(1, 1), V(2, 1))]
assert all(g == ((1 + p[1] ** 2, p[0] * p[1]), (p[0] * p[1], 1 + p[0] ** 2)) for p, g in SUR)

# ── beat 7: (9.7), checked at rational angles ───────────────────────
for r in (Q(1), Q(5)):
 for c, s in ((Q(3, 5), Q(4, 5)), (Q(-5, 13), Q(12, 13))):
  assert gram((c, s), (-r * s, r * c)) == ((1, 0), (0, r * r))

# ── beat 8: (9.8) and the jump of the angle ─────────────────────────
ANG = [(p, (-p[1] / dot(p, p), p[0] / dot(p, p))) for p in (V(1, 0), V(0, 2), V(-1, 0), V(3, 4))]
for p, w in ANG:
 e = 1e-6; f = lambda a, b: math.atan2(math.sin(math.atan2(b, a) - math.atan2(p[1], p[0])), math.cos(math.atan2(b, a) - math.atan2(p[1], p[0])))
 x, y = map(float, p); assert abs(f(x + e, y) / e - float(w[0])) < 1e-5 and abs(f(x, y + e) / e - float(w[1])) < 1e-5

# ── beat 9: (9.9) at r = 2, sin θ = 3/5, cos φ = 4/5 ─────────────────
R, st, ct, cp, sp = Q(2), Q(3, 5), Q(4, 5), Q(4, 5), Q(3, 5)
E3 = [("∂ / ∂ r", (cp * st, sp * st, ct), "1"), ("∂ / ∂ φ", (-R * sp * st, R * cp * st, Q(0)), "r ² sin ² θ"), ("∂ / ∂ θ", (R * cp * ct, R * sp * ct, -R * st), "r ²")]
assert [dot(a, a) for _, a, _ in E3] == [1, Q(36, 25), 4] and all(dot(E3[i][1], E3[j][1]) == 0 for i, j in ((0, 1), (0, 2), (1, 2)))


class AdvCalcE116Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 116

 MODE_LABEL = {
  0: {"zh": "Riemann 度量：每一點一個內積", "en": "a Riemann metric: a scalar product at each point"},
  1: {"zh": "(9.1)：內積寫成一張表", "en": "(9.1): the scalar product as a table"},
  2: {"zh": "(9.2)、(9.3)：簡短的寫法", "en": "(9.2), (9.3): the short way to write it"},
  3: {"zh": "(9.5)：換卡，還是代入", "en": "(9.5): changing charts by substitution"},
  4: {"zh": "反過來，什麼樣的表可以用", "en": "conversely, which tables will do"},
  5: {"zh": "(9.6)：拉回來，可能會退化", "en": "(9.6): a pullback may degenerate"},
  6: {"zh": "浸入：曲面借用空間的內積", "en": "immersions: a surface borrows from space"},
  7: {"zh": "(9.7)：平面的極座標", "en": "(9.7): polar coordinates in the plane"},
  8: {"zh": "(9.8)：角度不好，它的微分很好", "en": "(9.8): a bad angle with a good differential"},
  9: {"zh": "(9.9)：空間的極座標", "en": "(9.9): polar coordinates in space"},
  10: {"zh": "(9.10)：球面自己的度量", "en": "(9.10): the metric of the sphere"},
 }

 def _b0(self):
  w = self._fig(-0.75, -0.8, 2.25, 0.8); f = [self._seg(w, (-0.75, 0), (2.25, 0), DIM, 1.4)]
  for (x, g, r), c in zip(MET, (ACCENT_B, ACCENT_A, WARN)):
   X, h = {0: -0.1, 1: 0.8, 2: 1.7}[[m[0] for m in MET].index(x)], float(1 / r)
   f += [self._path(w, [(X + 0.42 * math.cos(2 * PI * k / 60), 0.42 * h * math.sin(2 * PI * k / 60)) for k in range(61)], c, 2.6), self._dot(self._pt(w, X, 0), c, 0.05)]
  return self._page(f, [("‖ ∂ / ∂ x ‖ ²   =   1", INK), ("‖ ∂ / ∂ y ‖ ²   =   1 + x ²", INK), ("( ∂ / ∂ x , ∂ / ∂ y )   =   0", INK)],
   ("同樣的箭頭，越往右越長", "the same arrow, longer to the right"),
   ("流形的切空間只是向量空間，沒有長度。Riemann 度量在每一點，替切空間指定一個正定的內積",
    "tangent spaces are bare vector spaces, without length. A Riemann metric gives each one a positive definite scalar product",
    "圖上是三個點的單位圓：長度剛好是 1 的切向量。內積隨著點改變，單位圓就變扁。例子是我們取的",
    "the unit circles, tangent vectors of length 1, at three points: as the scalar product varies, they flatten (our example)"),
   grid=(("x", "‖ ∂ / ∂ y ‖ ²", "‖ ∂ / ∂ y ‖"), [((frac(x), frac(g), frac(r)), c) for (x, g, r), c in zip(MET, (ACCENT_B, ACCENT_A, WARN))]), w=1.6)

 def _curves(self, w, x0, x1, y0, y1):
  f = [self._seg(w, (u, y0), (u, y1), DIM, 1.2) for u in (0, 0.5, 1, 1.5)]
  for c in (-1, 0, 1, 2):
   q = [(x, c + x * x) for x in [x0 + (x1 - x0) * k / 70 for k in range(71)] if y0 <= c + x * x <= y1]
   if len(q) > 1: f.append(self._path(w, q, DIM, 1.2))
  return f

 def _b1(self):
  w = self._win([((-0.4, -0.3), (2.1, 3.0))], FIG[0], FIG[1], 3.2, 1.75); f = self._curves(w, -0.4, 2.1, -0.3, 3.0)
  for u in (0.0, 1.0): f += self._vec(w, (u, u * u), (0.8, 1.6 * u), ACCENT_A, 3.0) + self._vec(w, (u, u * u), (0, 0.8), WARN, 3.0) + [self._dot(self._pt(w, u, u * u), INK, 0.05)]
  return self._page(f, [("u   =   x ,   v   =   y − x ²", INK), ("∂ / ∂ u   =   ( 1 , 2 u )", ACCENT_A), ("∂ / ∂ v   =   ( 0 , 1 )", WARN)],
   ("對稱的，一點一張表", "symmetric, one table for each point"),
   ("在座標卡上，只要知道基底兩兩的內積 g，就知道所有的內積。這裡用上一集的那張卡，量普通的平面",
    "in a chart the products g of the basis vectors, two at a time, decide every other product. Here is last time's chart on the usual plane",
    "u = 0 的地方兩個方向垂直；往右走，∂/∂u 越來越斜、越來越長。平面沒有變，變的是座標",
    "at u = 0 the two directions are perpendicular; to the right ∂ / ∂ u tilts and grows. The plane is the same, the coordinates are not"),
   grid=(("u", "g ₁₁", "g ₁₂  =  g ₂₁", "g ₂₂"), tab([(frac(u), frac(g[0][0]), frac(g[0][1]), frac(g[1][1])) for u, g in GS])))

 def _b2(self):
  w = self._fig(-0.6, -0.4, 2.2, 2.3); f = self._cross(w, -0.6, 2.2, -0.4, 2.3) + self._vec(w, (0, 0), (1, 2), ACCENT_A, 3.0) + self._vec(w, (0, 0), (0, 1), WARN, 3.0) + self._vec(w, (0, 0), (1, 0), ACCENT_B, 3.0)
  return self._page(f, [("g   =   ( 5 , 2 ;  2 , 1 )", INK), ("ξ   =   ( 1 , 0 )", ACCENT_A), ("ξ   =   ( 0 , 1 )", WARN), ("ξ   =   ( 1 , − 2 )", ACCENT_B)],
   ("最後兩欄：公式，與直接內積", "last two: the formula, and directly"),
   ("dx 取出向量的座標，所以內積寫成 g 乘 dx dx 的和。讀法：第一個 dx 餵 ξ，第二個餵 η",
    "since d x reads off a coordinate, the product is the sum of g d x d x. Read it so: the first d x takes ξ, the second takes η",
    "右表在 u = 1。向量 ( 1 , − 2 ) 在這張卡上看起來是斜的，其實就是水平的單位向量",
    "the table is at u = 1. The vector ( 1 , − 2 ) looks slanted in this chart, but it is really the horizontal unit vector"),
   grid=(("ξ", "η", "Σ g ξ η", "( ξ , η )"), tab([(vec(x), vec(y), frac(a), frac(b)) for x, y, a, b in PRD])))

 def _b3(self):
  x = FIG[0]; f = [self._sbox(x, 0.60, "( 1 + 4 u ² )  d u ²", ACCENT_A, w=2.6, h=0.74)[0], self._sym(0.75, "( 1 + 4 u ² )  d u ²", ACCENT_A, 16, x=x, w=2.4), self._sym(0.45, "+  4 u  d u d v   +   d v ²", ACCENT_A, 16, x=x, w=2.4), self._sbox(x, -0.14, "d u  =  d x ,   d v  =  d y − 2 x d x", INK, w=3.0, h=0.44), self._sbox(x, -0.74, "d x ²  +  d y ²", ACCENT_B, w=1.8, h=0.40)]
  f += self._arrow((x, 0.21), (x, 0.09), DIM, 2.2, 0.07) + self._arrow((x, -0.38), (x, -0.52), DIM, 2.2, 0.07)
  return self._page(f, [("h ₍ k l ₎   ⟶   g ₍ i j ₎", INK), ("d y ᵏ   =", INK), ("Σ  ( ∂ y ᵏ / ∂ x ᶦ )  d x ᶦ", INK)],
   ("直的加起來：1 , 0 , 1", "down the columns: 1 , 0 , 1"),
   ("換卡的規則 (9.5) 看起來很多下標，其實就是把一組 dy 用 dx 代掉，乘開，再收集係數",
    "the rule (9.5) for changing charts is full of indices, but it only says: replace the d y's by d x's, multiply out and collect",
    "右表把上一拍那三項一個一個展開。多出來的東西全部抵銷，剩下的就是普通的平面",
    "the table expands the three terms one by one. Everything extra cancels, and what is left is the ordinary plane"),
   grid=(("", "d x ²", "d x d y", "d y ²"), [(("( 1 + 4 x ² ) d u ²", "1 + 4 x ²", "0", "0"), ACCENT_A), (("4 x d u d v", "− 8 x ²", "4 x", "0"), ACCENT_A), (("d v ²", "4 x ²", "− 4 x", "1"), ACCENT_A), (("Σ", "1", "0", "1"), ACCENT_B)]), xs=(1.75, 3.30, 4.50, 5.55), w=1.65)

 def _b4(self):
  bx = ((-2.3, -2.3), (2.3, 2.3)); a, b = self._two(bx, bx); f = self._cross(a, -2.3, 2.3, -2.3, 2.3) + self._cross(b, -2.3, 2.3, -2.3, 2.3)
  f.append(self._path(a, [(math.cos(2 * PI * k / 90), math.sin(2 * PI * k / 90) - 2 * math.cos(2 * PI * k / 90)) for k in range(91)], ACCENT_B, 2.6))
  for sg in (1, -1):   # in the axes turned by 45 degrees: 3 p^2 - r^2 = 1
   q = [(sg * math.cosh(t) / math.sqrt(3), math.sinh(t)) for t in [-1.35 + 2.7 * k / 60 for k in range(61)]]
   f.append(self._path(b, [((p - r) / math.sqrt(2), (p + r) / math.sqrt(2)) for p, r in q], WARN, 2.6))
  f += self._tags("( 5 , 2 ;  2 , 1 )", ACCENT_B, "( 1 , 2 ;  2 , 1 )", WARN)
  return self._page(f, [("g ₍ i j ₎   =   g ₍ j i ₎", INK), ("Σ  g ₍ i j ₎ ξ ᶦ ξ ʲ   >   0", ACCENT_B), ("( ξ , ξ )   ≤   0", WARN)],
   ("紅色兩列不能當內積", "the red rows are no scalar product"),
   ("給每張卡一組對稱的 g，只要正定，而且換卡時符合 (9.5)，就定義出一個 Riemann 度量",
    "give symmetric g's in every chart: if they are positive definite and obey (9.5), they define a Riemann metric",
    "左圖是長度為 1 的向量：正定的時候圍成一圈，不正定的時候跑到無窮遠。之後都假設 g 是光滑的",
    "the vectors of length 1 close up when g is positive definite and run off to infinity when not. From now on g is smooth"),
   grid=(("g", "ξ", "( ξ , ξ )"), [((mt(g), vec(x), frac(r)), ACCENT_B if r > 0 else WARN) for g, x, r in TST]), w=1.6)

 def _b5(self):
  a, b = self._two(((-0.15, -1.1), (1.25, 1.1)), ((-1.1, -0.3), (1.1, 1.4))); ts = [-1 + k / 40 for k in range(81)]
  f = [self._path(a, [(t * t, t ** 3) for t in ts[:41]], ACCENT_A, 2.6), self._path(a, [(t * t, t ** 3) for t in ts[40:]], ACCENT_A, 2.6), self._dot(self._pt(a, 0, 0), WARN, 0.07), self._path(b, [(t, t * t) for t in ts], ACCENT_B, 2.6), self._dot(self._pt(b, 0, 0), INK, 0.06)]
  f += self._tags("( t ² , t ³ )", ACCENT_A, "( t , t ² )", ACCENT_B)
  return self._page(f, [("ψ ₍ * ₎ ( ∂ / ∂ t )", INK), ("=   ( 2 t , 3 t ² )", ACCENT_A), ("=   ( 1 , 2 t )", ACCENT_B)],
   ("t = 0：左邊的速度是零", "t = 0: on the left the speed is zero"),
   ("映射可以把度量拉回來：兩個向量推過去，在那邊取內積。可是推過去變成零的向量，長度就是零",
    "a map pulls a metric back: push two vectors across and multiply them there. But a vector pushed to zero gets length zero",
    "所以拉回來不一定是度量。如果切映射在每一點都是一對一，映射叫作浸入，拉回來就一定正定",
    "so the result need not be a metric. If the tangent map is one-to-one at every point, ψ is an immersion, and all is well"),
   grid=(("t", "( t ² , t ³ )", "( t , t ² )"), [((frac(t), frac(p), frac(q)), WARN if t == 0 else ACCENT_B) for t, p, q in CSP]), w=1.6)

 def _b6(self):
  f = self._saddle(ACCENT_B, (((0.7, 0, 0.28), ACCENT_A), ((0, 0.7, 0.28), WARN)))
  return self._page(f, [("ψ   =   ( s , t , s t )", ACCENT_B), ("∂ ψ / ∂ s   =   ( 1 , 0 , t )", ACCENT_A), ("∂ ψ / ∂ t   =   ( 0 , 1 , s )", WARN)],
   ("空間的內積，寫成 s、t 的式子", "the product of space, in terms of s and t"),
   ("曲面放在空間裡，就能借用空間的內積。上一集留下的問題有答案了：長度和夾角都讀得出來",
    "a surface in space can borrow the product of space. That answers last time's question: lengths and angles can be read off",
    "公式跟 (9.5) 一樣，只是意思不同。書上 399 頁推導的最後一行，有一個下標 i 印成了 j",
    "the formula is (9.5) again with a new meaning. In the last line of the derivation on page 399 one index i is printed as j"),
   grid=(("( s , t )", "1 + t ²", "s t", "1 + s ²"), tab([(vec(p), frac(g[0][0]), frac(g[0][1]), frac(g[1][1])) for p, g in SUR])))

 def _b7(self):
  w = self._fig(-0.25, -0.15, 2.9, 2.0); f = [self._arc(w, 0, 0.42 * PI, DIM, 1.4, r=r) for r in (0.7, 1.4, 2.1)] + [self._seg(w, (0, 0), (2.4 * math.cos(t), 2.4 * math.sin(t)), DIM, 1.4) for t in (0, 0.14 * PI, 0.28 * PI, 0.42 * PI)]
  t = 0.14 * PI; c, s = math.cos(t), math.sin(t)
  for r in (0.7, 1.4, 2.1): f += self._vec(w, (r * c, r * s), (0.42 * c, 0.42 * s), ACCENT_A, 2.8, 0.09) + self._vec(w, (r * c, r * s), (-0.42 * r * s, 0.42 * r * c), WARN, 2.8, 0.09)
  return self._page(f, [("x   =   r cos θ", INK), ("y   =   r sin θ", INK), ("‖ ∂ / ∂ r ‖   =   1", ACCENT_A), ("‖ ∂ / ∂ θ ‖   =   r", WARN)],
   ("平方和是 1，中間抵銷", "the squares add to 1, the middle cancels"),
   ("最有用的例子：普通平面換成極座標。把 dx、dy 用 dr、dθ 寫出來，平方，再相加",
    "the most useful example, the ordinary plane in polar coordinates: write d x and d y with d r and d θ, square, and add",
    "半徑的方向每走一單位就是一單位；角度的方向，越外圈走得越遠，所以前面有 r 平方",
    "a unit of radius is a unit of length, but a unit of angle carries you farther on a larger circle, hence the factor r squared"),
   grid=(("", "d r ²", "d r d θ", "d θ ²"), [(("d x ²", "cos ² θ", "− 2 r sin θ cos θ", "r ² sin ² θ"), ACCENT_B), (("d y ²", "sin ² θ", "2 r sin θ cos θ", "r ² cos ² θ"), ACCENT_B), (("Σ", "1", "0", "r ²"), ACCENT_A)]), xs=(1.30, 2.40, 3.95, 5.50), w=1.62)

 def _b8(self):
  w = self._fig(-1.7, -1.35, 1.7, 1.35); f = [self._seg(w, (-1.65, 0), (0, 0), WARN, 3.2)]
  for r, n in ((0.5, 12), (1.0, 12), (1.3, 12)): f += self._field(w, lambda p: (-p[1], p[0]), [(r * math.cos(PI / 12 + 2 * PI * k / n), r * math.sin(PI / 12 + 2 * PI * k / n)) for k in range(n)], ACCENT_B, 0.17 / r ** 2 if r > 0.6 else 0.4, 2.0, 0.06)
  f += [self._dot(self._pt(w, 0, 0), INK, 0.05)]
  return self._page(f, [("ℝ ²  −  { 0 }", INK), ("θ   :   π   ⟶   − π", WARN), ("d θ   :   C ᵏ", ACCENT_B)],
   ("跨過紅線，θ 跳，dθ 不跳", "across the red line θ jumps, d θ does not"),
   ("(9.7) 在哪裡成立？只要 dr 和 dθ 有定義就成立，也就是除了原點以外的整個平面",
    "where does (9.7) hold? Wherever d r and d θ are defined, and that is the whole plane without the origin",
    "角度本身繞一圈會跳，不是一個好函數。可是用 (9.8) 寫，dθ 裡只有 x 和 y，處處光滑",
    "the angle itself jumps after a full turn and is no good function there. But (9.8) writes d θ with x and y only, smooth throughout"),
   grid=(("( x , y )", "d θ", "θ"), [((vec(p), "( " + " , ".join(frac(c).replace(" ", "") for c in w0) + " )", t), WARN if t == "± π" else ACCENT_B) for (p, w0), t in zip(ANG, ("0", "π / 2", "± π", "0.927"))]), w=1.7)

 def _b9(self):
  w = self._win([((-1.05, -1.05), (1.45, 1.15))], FIG[0], FIG[1], 3.2, 1.78); f = self._ball(w, (45, 90), (0, 90)); t, h = math.radians(45), math.radians(80); p = sph(t, h)
  f += self._vec3(w, p, sph(t, h, 0.62), ACCENT_A, 3.0) + self._vec3(w, p, (-0.62 * math.sin(h), 0.62 * math.cos(h), 0), WARN, 3.0) + self._vec3(w, p, [0.62 * c for c in (math.cos(h) * math.cos(t), math.sin(h) * math.cos(t), -math.sin(t))], ACCENT_B, 3.0) + [self._dot(self._pt(w, *iso(p)), INK, 0.05)]
  return self._page(f, [("x ¹   =   r cos φ sin θ", INK), ("x ²   =   r sin φ sin θ", INK), ("x ³   =   r cos θ", INK)],
   ("r = 2 ， sin θ = 3 / 5 ， cos φ = 4 / 5", "r = 2 ,  sin θ = 3 / 5 ,  cos φ = 4 / 5"),
   ("空間裡用半徑、離北極的角度 θ、繞軸的角度 φ。三個方向互相垂直，所以沒有交叉的項",
    "in space use the radius, the angle θ from the north pole, and the angle φ around the axis. The directions are perpendicular: no mixed terms",
    "繞軸的那一圈，半徑只有 r sin θ，所以 dφ 前面多一個 sin θ 平方。在軸上 φ 沒有定義，公式不能用",
    "the circle around the axis has radius only r sin θ, hence the sine squared. On the axis φ is undefined, and the formula does not apply"),
   grid=(("", "( x ¹ , x ² , x ³ )", "‖ · ‖ ²", ""), [((s, vec(a), frac(dot(a, a)), g), c) for (s, a, g), c in zip(E3, (ACCENT_A, WARN, ACCENT_B))]), xs=(1.35, 3.05, 4.55, 5.55), w=1.85)

 def _b10(self):
  w = self._win([((-1.05, -1.05), (1.05, 1.05))], FIG[0], FIG[1], 3.2, 1.78); f = self._ball(w, (), (15, 60, 105, 150))
  for t, c in ((30, ACCENT_A), (60, ACCENT_B), (90, WARN)): f += self._split(w, [sph(math.radians(t), 2 * PI * k / 72) for k in range(73)], c, 2.6)
  return self._page(f, [("ι   :   S ²   →   ℝ ³", INK), ("r   =   1 ,   d r   =   0", INK), ("‖ ∂ / ∂ θ ‖   =   1", INK), ("‖ ∂ / ∂ φ ‖   =   sin θ", INK)],
   ("緯線一圈的長度", "the length of a circle of latitude"),
   ("把度量拉回單位球面：半徑固定，dr 變成零，剩下兩項。這是球面從空間借來的度量",
    "pull the metric back to the unit sphere: the radius is fixed, d r becomes zero, and two terms remain, the metric induced by space",
    "兩極要拿掉，因為 φ 在那裡沒有定義。有了長度，下一集就能問：兩點之間，哪一條路最短",
    "the poles must be left out, since φ is undefined there. With lengths in hand, the next episode asks for the shortest path"),
   grid=(("θ", "sin ² θ", "2 π sin θ"), [((a, b, f"{2 * PI * math.sin(math.radians(t)):.4f}"), c) for a, b, t, c in (("π / 6", "1 / 4", 30, ACCENT_A), ("π / 3", "3 / 4", 60, ACCENT_B), ("π / 2", "1", 90, WARN))]), w=1.6)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE116ZH, AdvCalcE116EN = make(AdvCalcE116Base, "116", prefix="AdvCalcE")

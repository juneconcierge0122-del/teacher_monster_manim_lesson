"""advcalc E114 -- chapter 9, section 7 (book pp. 390 middle - 393 middle).

Covectors and the cotangent space, the change of chart (7.2), the form df,
linear differential forms and (7.4), pullback (7.5)-(7.10), the Lie derivative
of a form (7.11), (7.12), and the pairing (7.13).

Ours: every numerical example, the mixed-derivative test in beat 3, the angle
form in beat 4, the comparison table in beat 10.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX, FieldArt, along, der, jac, lie, scale, sub
from manim_lessons.lessons.advcalc.panel import FIG, frac, inv2, mat, tab, vec
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
V = lambda *a: tuple(Q(x) for x in a)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
tr = lambda m: ((m[0][0], m[1][0]), (m[0][1], m[1][1]))
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
grad = lambda f: (lambda p: (along(f, p, (1, 0)), along(f, p, (0, 1))))
pull = lambda m, w: (lambda p: mat(tr(jac(m, p)), w(m(p))))      # (7.5)

# ── beat 0: the covector (1, 2) ─────────────────────────────────────
L0 = V(1, 2)
COV = [(v, dot(v, L0)) for v in (V(2, 0), V(0, 1), V(2, -1), V(2, 1))]
assert [c for _, c in COV] == [2, 2, 0, 4]

# ── beat 1: J takes beta-coordinates to alpha-coordinates ───────────
J1 = ((2, 1), (0, 1)); LB = mat(tr(J1), L0); assert LB == (2, 3)
CHG = [(v, mat(J1, v), dot(v, LB), dot(mat(J1, v), L0)) for v in (V(1, 0), V(0, 1), V(1, 1), V(3, -2))]
assert all(a == b for *_, a, b in CHG)

# ── beat 2: df for f = x y at (2, 1) ────────────────────────────────
xy = lambda p: p[0] * p[1]
P = V(2, 1); assert grad(xy)(P) == (1, 2)
DF = [(v, (xy(add(P, scale(Q(1, 100), v))) - xy(P)) * 100, dot(v, grad(xy)(P))) for v in (V(1, 0), V(0, 1), V(2, -1), V(1, 1))]
assert all(abs(a - b) <= Q(2, 100) for _, a, b in DF)

# ── beat 3: which forms are df ──────────────────────────────────────
ONE = [(s, along(lambda p, w=w: w(p)[0], P, (0, 1)), along(lambda p, w=w: w(p)[1], P, (1, 0)), g) for s, w, g in (("( y , x )", lambda p: (p[1], p[0]), "x y"), ("( 2 x , 1 )", lambda p: (2 * p[0], Q(1)), "x ² + y"), ("( 0 , x )", lambda p: (Q(0), p[0]), "—"), ("( − y , x )", lambda p: (-p[1], p[0]), "—"))]
assert [a == b for _, a, b, _ in ONE] == [True, True, False, False]

# ── beat 4: the angle form in u = tan(theta/2) and v = 1/u ──────────
ANG = []
for u in (Q(1, 2), Q(1), Q(2), Q(3)):
 v = 1 / u; wu, wv = 2 / (1 + u * u), -2 / (1 + v * v); assert wv == (-1 / v ** 2) * wu and wu * (1 + u * u) / 2 == 1 == wv * -(1 + v * v) / 2
 assert abs((2 * math.atan(float(u) + 1e-5) - 2 * math.atan(float(u) - 1e-5)) / 2e-5 - float(wu)) < 1e-8
 ANG.append((u, wu, v, wv))

# ── beat 5: pullback under the squaring map at (1, 1/2) ─────────────
sq = lambda p: (p[0] ** 2 - p[1] ** 2, 2 * p[0] * p[1])
P5 = V(1, Q(1, 2)); assert sq(P5) == (Q(3, 4), 1) and jac(sq, P5) == ((2, -1), (1, 2))
XI = V(1, 1); PX = mat(jac(sq, P5), XI)
PBF = [(s, w(sq(P5)), pull(sq, w)(P5)) for s, w in (("d x", lambda p: V(1, 0)), ("d y", lambda p: V(0, 1)), ("d x + d y", lambda p: V(1, 1)), ("x d y", lambda p: (Q(0), p[0])))]
assert all(dot(XI, b) == dot(PX, a) for _, a, b in PBF)

# ── beat 6: forms on the plane pulled back to a curve ───────────────
cir = lambda t: (math.cos(t), math.sin(t)); dcir = lambda t: (-math.sin(t), math.cos(t))
for t in (0.3, 1.1, 4.0):
 (x, y), d = cir(t), dcir(t); assert abs(dot((x, y), d)) < 1e-12 and abs(dot((-y, x), d) - 1) < 1e-12

# ── beat 7: d(m* f) = m* df for polar coordinates at r = 5 ──────────
C, S, R0 = Q(3, 5), Q(4, 5), Q(5); JP = ((C, -R0 * S), (S, R0 * C)); XP = (R0 * C, R0 * S)
POL = [(s, t, (a, b), mat(tr(JP), grad(f)(XP))) for s, t, f, a, b in (("x", "r cos θ", lambda p: p[0], C, -R0 * S), ("x ² + y ²", "r ²", lambda p: p[0] ** 2 + p[1] ** 2, 2 * R0, Q(0)), ("x y", "r ² sin 2θ / 2", xy, 2 * R0 * C * S, R0 ** 2 * (C * C - S * S)))]
assert all(a == b for *_, a, b in POL)

# ── beats 8, 9: along Y = (0, x), flow (x, y + t x), at (1, 2) ──────
Y = lambda p: (Q(0), p[0]); FY = lambda t: (lambda p: (p[0], p[1] + t * p[0])); P8 = V(1, 2)
ydy = lambda p: (Q(0), p[1])
LIM = [(t, pull(FY(t), ydy)(P8), scale(1 / t, sub(pull(FY(t), ydy)(P8), ydy(P8)))) for t in (Q(1), Q(1, 2), Q(1, 10), Q(1, 100))]
assert all(q == (2 + t, 1) for t, _, q in LIM)
RUL = []
for s, f, g in (("x d y", lambda p: p[0], lambda p: p[1]), ("y d x", lambda p: p[1], lambda p: p[0]), ("y d y", lambda p: p[1], lambda p: p[1]), ("x y d y", xy, lambda p: p[1])):
 a, b = scale(lie(Y, f)(P8), grad(g)(P8)), scale(f(P8), grad(lie(Y, g))(P8)); w = lambda p, f=f, g=g: scale(f(p), grad(g)(p))
 assert der(lambda t: pull(FY(t), w)(P8)) == add(a, b); RUL.append((s, a, b, add(a, b)))


class AdvCalcE114Base(FieldArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 114

 MODE_LABEL = {
  0: {"zh": "餘切空間：吃進切向量，吐出一個數", "en": "the cotangent space: vector in, number out"},
  1: {"zh": "(7.2)：換卡的方向相反", "en": "(7.2): charts change the other way"},
  2: {"zh": "函數的微分是餘切向量", "en": "the differential of a function is a covector"},
  3: {"zh": "線性微分形式", "en": "linear differential forms"},
  4: {"zh": "(7.4)：一張卡一張卡黏起來", "en": "(7.4): glued from chart to chart"},
  5: {"zh": "(7.5)：把形式拉回來", "en": "(7.5): pulling back a form"},
  6: {"zh": "不用倒著走，也能拉回來", "en": "no inverse is needed"},
  7: {"zh": "(7.10)：先拉回或先微分", "en": "(7.10): pull back first, or d first"},
  8: {"zh": "沿著流微分一個形式", "en": "differentiating a form along a flow"},
  9: {"zh": "(7.11)、(7.12)：實際的算法", "en": "(7.11), (7.12): how to compute it"},
  10: {"zh": "(7.13)：場與形式配在一起", "en": "(7.13): a field paired with a form"},
 }

 def _lines(self, w, l, box, ks, col, sw=1.8):
  """The level lines l = k of a covector, clipped to the box."""
  (x0, y0), (x1, y1) = box; out = []
  for k in ks:
   pts = []
   for x in (x0, x1):
    if l[1] and y0 - 1e-9 <= (k - l[0] * x) / l[1] <= y1 + 1e-9: pts.append((x, (k - l[0] * x) / l[1]))
   for y in (y0, y1):
    if l[0] and x0 + 1e-9 < (k - l[1] * y) / l[0] < x1 - 1e-9: pts.append(((k - l[1] * y) / l[0], y))
   if len(pts) >= 2: out.append(self._seg(w, pts[0], pts[1], INK if k == 0 else col, sw + (0.8 if k == 0 else 0)))
  return out

 def _b0(self):
  bx = ((-1.2, -1.3), (2.9, 1.4)); w = self._fig(*bx[0], *bx[1]); f = self._lines(w, (1.0, 2.0), bx, range(-3, 6), DIM)
  for (v, _), c in zip(COV, (ACCENT_A, ACCENT_A, WARN, ACCENT_B)): f += self._vec(w, (0, 0), tuple(map(float, v)), c, 2.8, 0.10)
  return self._page(f, [("l   =   ( 1 , 2 )", INK), ("⟨ ξ , l ⟩   =   ξ ₁  +  2 ξ ₂", INK), ("l   =   0 , ± 1 , ± 2 , …", DIM)],
   ("數一數箭頭穿過幾條線", "count the lines the arrow crosses"),
   ("每一點有切空間，它的對偶空間叫餘切空間。裡面的元素是餘切向量：線性地把切向量變成一個數",
    "each point has a tangent space; its dual is the cotangent space, whose members turn tangent vectors linearly into numbers",
    "畫法不是箭頭，而是一組平行線。無窮維的時候還要求連續，我們主要看有限維，自動成立",
    "the picture is not an arrow but a family of parallel lines. In infinite dimensions continuity is required as well"),
   grid=(("ξ", "⟨ ξ , l ⟩"), [((vec(v), frac(c)), k) for (v, c), k in zip(COV, (ACCENT_A, ACCENT_A, WARN, ACCENT_B))]))

 def _b1(self):
  ba, bb = ((-1.4, -1.4), (2.6, 2.2)), ((-1.4, -1.4), (2.6, 2.2)); a, b = self._two(ba, bb)
  f = self._lines(b, (1.0, 2.0), bb, range(-4, 8), DIM, 1.5) + self._lines(a, (2.0, 3.0), ba, range(-6, 12), DIM, 1.5) + self._vec(a, (0, 0), (0, 1), ACCENT_A, 3.0) + self._vec(b, (0, 0), (1, 1), ACCENT_A, 3.0) + self._tags("β", INK, "α", INK, w=0.5)
  return self._page(f, [("J   =   ( 2 , 1 ;  0 , 1 )", INK), ("ξ ₍ α ₎   =   J  ξ ₍ β ₎", ACCENT_A), ("l ₍ α ₎   =   ( 1 , 2 )", ACCENT_B), ("l ₍ β ₎   =   J *  l ₍ α ₎   =   ( 2 , 3 )", ACCENT_B)],
   ("座標都變了，配出來的數不變", "the coordinates change, the number does not"),
   ("換座標卡，切向量的座標乘上 J。配出來的數不能變，所以餘切向量要用 J 的對偶，往反方向走",
    "on changing charts a tangent vector is multiplied by J. The number must stay, so a covector uses the dual of J, the other way",
    "兩邊的箭頭是同一個切向量，兩邊的平行線是同一個餘切向量，穿過的線都是三條",
    "both arrows are the same tangent vector, both families of lines the same covector: three lines are crossed on each side"),
   grid=(("ξ ₍ β ₎", "ξ ₍ α ₎", "⟨ ξ ₍ β ₎ , l ₍ β ₎ ⟩", "⟨ ξ ₍ α ₎ , l ₍ α ₎ ⟩"), tab([(vec(v), vec(u), frac(a), frac(b)) for v, u, a, b in CHG])))

 def _b2(self):
  bx = ((0.6, -0.1), (4.2, 1.95)); w = self._fig(*bx[0], *bx[1]); f = []
  for c in (1.0, 1.5, 2.0, 2.5, 3.0):
   xs = [max(bx[0][0], c / 1.95) + (4.2 - max(bx[0][0], c / 1.95)) * k / 40 for k in range(41)]; f.append(self._path(w, [(x, c / x) for x in xs], ACCENT_B, 1.8 if c != 2 else 2.8))
  f += self._lines(w, (1.0, 2.0), bx, (3.0, 3.5, 4.0, 4.5, 5.0), DIM, 1.5) + self._vec(w, (2, 1), (1.0, -0.5), WARN, 3.0) + self._vec(w, (2, 1), (0.7, 0.7), ACCENT_A, 3.0) + [self._dot(self._pt(w, 2, 1), INK, 0.06)]
  return self._page(f, [("f   =   x y", ACCENT_B), ("p   =   ( 2 , 1 )", INK), ("d f ( p )   =   ( 1 , 2 )", INK)],
   ("沿著等高線走，答案是零", "along the level curve the answer is zero"),
   ("給一個函數 f 和一點，每個切向量都能作用在 f 上，得到一個數。這個對應是線性的，叫作 df",
    "given a function f and a point, every tangent vector acts on f and gives a number; this linear rule is called d f",
    "等高線在這一點附近放大來看，就是一組平行線。第二欄是走百分之一的實際變化率",
    "seen close up, the level curves near the point are parallel lines; the second column is the actual change over t = 0.01"),
   grid=(("ξ", "t   =   1 / 100", "⟨ ξ , d f ⟩"), tab([(vec(v), f"{float(a):g}".replace("-", "− "), frac(b)) for v, a, b in DF])), w=1.6)

 def _b3(self):
  a, b = self._two(((-1.5, -1.5), (1.5, 1.5)), ((-1.5, -1.5), (1.5, 1.5))); f = []
  for c in (0.3, 0.9):
   xs = [c / 1.45 + (1.45 - c / 1.45) * k / 30 for k in range(31)]
   for s, t in ((1, 1), (-1, -1), (1, -1), (-1, 1)): f.append(self._path(a, [(s * x, t * c / x) for x in xs], ACCENT_B, 1.8))
  f += [self._seg(a, (-1.45, 0), (1.45, 0), ACCENT_B, 1.8), self._seg(a, (0, -1.45), (0, 1.45), ACCENT_B, 1.8)]
  for r, n in ((0.45, 4), (0.9, 12), (1.35, 26)):
   for k in range(n):
    t = 2 * PI * k / n; f.append(self._seg(b, ((r - 0.16) * math.cos(t), (r - 0.16) * math.sin(t)), ((r + 0.16) * math.cos(t), (r + 0.16) * math.sin(t)), WARN, 1.8))
  f += self._tags("( y , x )", ACCENT_B, "( − y , x )", WARN)
  return self._page(f, [("ω   =   ( a , b )", INK), ("d f   ⇒   ∂ ₂ a   =   ∂ ₁ b", INK)],
   ("最後一欄：它是哪個函數的微分", "last column: d of which function"),
   ("每一點都給一個餘切向量，就叫線性微分形式。函數的微分是一個例子，但不是每個形式都來自函數",
    "a covector at each point makes a linear differential form. The differential of a function is one, but not all come so",
    "如果來自函數，兩個混合的二階導數要相等。右圖那個，平行線接不成等高線。這個檢查是我們補的",
    "if it does, the mixed second derivatives agree. On the right the lines do not join into level curves (our addition)"),
   grid=(("ω", "∂ ₂ a", "∂ ₁ b", "f"), [((s, frac(a), frac(b), g), ACCENT_B if a == b else WARN) for s, a, b, g in ONE]))

 def _b4(self):
  w = self._fig(-1.45, -1.45, 1.45, 1.45); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3.0)] + [self._seg(w, (0.86 * math.cos(PI * k / 12), 0.86 * math.sin(PI * k / 12)), (1.16 * math.cos(PI * k / 12), 1.16 * math.sin(PI * k / 12)), ACCENT_A, 1.8) for k in range(24)]
  f += [self._dot(self._pt(w, 1, 0), INK, 0.06), self._dot(self._pt(w, -1, 0), WARN, 0.06), self._sym(FIG[1], "d θ", ACCENT_A, 17, x=FIG[0], w=0.5)]
  return self._page(f, [("u   =   tan ( θ / 2 )", ACCENT_A), ("v   =   1 / u", ACCENT_B), ("ω ₍ u ₎   =   2 / ( 1 + u ² )", ACCENT_A), ("ω ₍ v ₎   =   − 2 / ( 1 + v ² )", ACCENT_B)],
   ("ω 換卡乘的是 d u / d v = − 1 / v ²", "the factor is d u / d v = − 1 / v ²"),
   ("在每張卡上，形式變成一個取值在對偶空間的函數。照 (7.4) 換得過去，就黏成一個；都光滑，它就光滑",
    "in each chart a form is a function with values in the dual space. If they match by (7.4) they glue to one form",
    "圓上的 dθ 到處都光滑，角度 θ 自己卻不是整個圓上的函數，繞一圈會差 2π。例子是我們補的",
    "on the circle d θ is smooth everywhere, though θ itself is no function on the whole circle: it jumps by 2π (our example)"),
   grid=(("u", "ω ₍ u ₎", "v", "ω ₍ v ₎"), tab([tuple(map(frac, r)) for r in ANG])))

 def _b5(self):
  x = FIG[0]; f = [self._box(x - 1.05, 0.45, "ξ", ACCENT_A, w=0.86, h=0.42), self._sbox(x + 1.05, 0.45, "ψ ₍ * ₎ ξ", ACCENT_A, w=0.86, h=0.42), self._box(x - 1.05, -0.50, "ψ * ω", ACCENT_B, w=0.86, h=0.42), self._box(x + 1.05, -0.50, "ω", ACCENT_B, w=0.86, h=0.42)]
  f += self._arrow((x - 0.55, 0.45), (x + 0.55, 0.45), ACCENT_A) + self._arrow((x + 0.55, -0.50), (x - 0.55, -0.50), ACCENT_B) + [self._sym(-0.02, "=", WARN, 22, x=x, w=0.4), self._sym(0.96, "M ₁", DIM, 15, x=x - 1.05, w=0.5), self._sym(0.96, "M ₂", DIM, 15, x=x + 1.05, w=0.5)]
  return self._page(f, [("ψ   =   ( u ² − v ² , 2 u v )", INK), ("p   =   ( 1 , 1 / 2 )", INK), ("ψ ( p )   =   ( 3 / 4 , 1 )", INK), ("J   =   ( 2 , − 1 ;  1 , 2 )", INK)],
   ("第三欄 = J 的轉置 × 第二欄", "third = transpose of J × second"),
   ("形式怎麼拉回來？要知道它在 ξ 上的值，就把 ξ 推過去，在那邊問原來的形式",
    "how does a form pull back? To learn its value on ξ, push ξ forward and ask the original form over there",
    "寫成座標，就是乘上導數的轉置。相加、乘函數都保持，兩個映射接起來，順序相反",
    "in coordinates, multiply by the transpose of the derivative. Sums and products are kept; composites reverse the order"),
   grid=(("ω", "ω ( ψ ( p ) )", "( ψ * ω ) ( p )"), tab([(s, vec(a), vec(b)) for s, a, b in PBF])), w=1.7)

 def _b6(self):
  w = self._fig(-1.7, -1.5, 1.7, 1.5); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2.6)] + self._field(w, lambda p: (-p[1], p[0]), [(math.cos(PI * k / 4), math.sin(PI * k / 4)) for k in range(8)], ACCENT_A, 0.5, 2.6)
  f += [self._sym(FIG[1], "c", ACCENT_B, 17, x=FIG[0], w=0.3)]
  return self._page(f, [("c   :   ℝ   →   ℝ ²", INK), ("c ( t )   =   ( cos t , sin t )", ACCENT_B), ("c ′ ( t )   =   ( − sin t , cos t )", ACCENT_A)],
   ("變成 t 軸上的形式", "forms on the t axis"),
   ("式子裡沒有反方向的映射，所以任何可微的映射都可以把形式拉回來，向量場就沒有這麼方便",
    "no inverse occurs in the formula, so any differentiable map pulls forms back; vector fields are not so obliging",
    "例子是把平面上的形式，拉回到繞圓的曲線。這條曲線連維數都不同，當然倒不回去",
    "here forms on the plane are pulled back to a curve round the circle, a map between different dimensions with no inverse"),
   grid=(("ω", "c * ω"), tab([("d x", "− sin t  d t"), ("d y", "cos t  d t"), ("x d x + y d y", "0"), ("x d y − y d x", "d t")], True)), w=2.3)

 def _b7(self):
  a, b = self._two(((-0.1, -0.1), (2.5, 1.7)), ((-0.1, -0.1), (2.1, 2.1))); f = self._cross(a, -0.1, 2.5, -0.1, 1.7) + self._cross(b, -0.1, 2.1, -0.1, 2.1)
  for r in (0.5, 1.0, 1.5, 2.0): f += [self._seg(a, (r, 0), (r, PI / 2), ACCENT_B, 2.0), self._arc(b, 0, PI / 2, ACCENT_B, 2.0, r=r)]
  f += self._tags("r ²", ACCENT_B, "x ² + y ²", ACCENT_B)
  return self._page(f, [("ψ ( r , θ )", INK), ("=   ( r cos θ , r sin θ )", INK), ("r   =   5 ,   cos θ   =   3 / 5", INK)],
   ("先拉回再微分，或先微分再拉回", "pull back then d, or d then pull back"),
   ("函數先拉回來再取微分，等於先取微分再把形式拉回來。這就是連鎖律，換了一個寫法",
    "pull a function back and take d, or take d and pull the form back: the same. This is the chain rule in another form",
    "實際上的好處：換座標的時候，把舊座標用新座標寫，直接微分就好，不必背公式",
    "in practice, to change coordinates, write the old ones in terms of the new and differentiate; no formula to remember"),
   grid=(("f", "ψ * f", "d ( ψ * f )", "ψ * d f"), tab([(s, t, vec(a), vec(b)) for s, t, a, b in POL])), xs=(1.35, 2.62, 4.10, 5.55), w=1.38)

 def _b8(self):
  a, b = self._two(((-1.5, -1.5), (1.5, 1.5)), ((-1.5, -1.5), (1.5, 1.5))); f = []
  for k in range(-4, 5):
   y = 0.33 * k; f.append(self._seg(a, (-1.4, y), (1.4, y), ACCENT_B, 1.8))
   q = [(x, y - 0.5 * x) for x in [-1.4 + 2.8 * j / 60 for j in range(61)] if abs(y - 0.5 * x) <= 1.42]
   if len(q) > 1: f.append(self._seg(b, q[0], q[-1], ACCENT_A, 1.8))
  f += self._tags("d y", ACCENT_B, "d y + t d x", ACCENT_A, w=1.4)
  return self._page(f, [("X   =   ( 0 , x )", INK), ("φ ₍ t ₎   =   ( x , y + t x )", INK), ("ω   =   y d y", INK), ("p   =   ( 1 , 2 )", INK)],
   ("走向 ( 2 , 1 )，也就是 y d x + x d y", "tends to ( 2 , 1 ), that is y d x + x d y"),
   ("跟函數、向量場一樣：沿著 X 的流拉回來，減掉原來的，除以 t，極限叫作形式的 Lie 導數",
    "as for functions and fields: pull back along the flow of X, subtract the original, divide by t: the limit is the Lie derivative",
    "左圖是 dy 的平行線，流把平面剪歪之後，拉回來的線也歪了。右表的數字是我們取的例子",
    "on the left the lines of d y; the flow shears the plane, and the lines pulled back are tilted (the table is our example)"),
   grid=(("t", "φ ₍ t ₎ * ω", "( φ ₍ t ₎ * ω − ω ) / t"), tab([(frac(t), "( " + " , ".join(f"{float(c):g}" for c in a) + " )", "( " + " , ".join(f"{float(c):g}" for c in b) + " )") for t, a, b in LIM])), w=1.8)

 def _b9(self):
  x = FIG[0]; f = [self._sbox(x, 0.55, "f  d g", INK, w=1.0), self._sbox(x - 0.85, -0.45, "( D ₍ X ₎ f )  d g", ACCENT_B, w=1.45), self._sbox(x + 0.85, -0.45, "f  d ( D ₍ X ₎ g )", ACCENT_A, w=1.45), self._sym(-0.02, "+", WARN, 22, x=x, w=0.3)]
  f += self._arrow((x - 0.3, 0.27), (x - 0.8, -0.16), ACCENT_B) + self._arrow((x + 0.3, 0.27), (x + 0.8, -0.16), ACCENT_A)
  return self._page(f, [("X   =   ( 0 , x )", INK), ("D ₍ X ₎ x   =   0", INK), ("D ₍ X ₎ y   =   x", INK), ("p   =   ( 1 , 2 )", INK)],
   ("兩項相加，和極限算的一樣", "the two parts add up to the limit"),
   ("不必每次取極限。兩條規則就夠了：乘積的規則，以及 D 和 d 可以交換",
    "no need for a limit each time. Two rules are enough: the product rule, and that D and d may be exchanged",
    "形式寫成 f dg 的和，每一項就變成兩項。推導裡書上有一處把 g 印成了 φ",
    "write a form as a sum of terms f d g and each becomes two terms. (In the derivation the book once prints φ for g)"),
   grid=(("ω", "( D ₍ X ₎ f ) d g", "f d ( D ₍ X ₎ g )", "D ₍ X ₎ ω"), tab([(s, vec(a), vec(b), vec(c)) for s, a, b, c in RUL])))

 def _b10(self):
  bx = ((-0.4, -0.4), (3.4, 1.8)); w = self._fig(*bx[0], *bx[1]); f = []
  for c in (0.4, 1.0, 1.8, 2.8): f.append(self._path(w, [(c / 1.78 + (3.35 - c / 1.78) * k / 40, c / (c / 1.78 + (3.35 - c / 1.78) * k / 40)) for k in range(41)], ACCENT_B, 1.8))
  f += self._field(w, lambda p: (0.5, 0.18), [(x, y) for x in (0.3, 1.2, 2.1) for y in (0.3, 0.8, 1.3)], ACCENT_A) + [self._top("⟨ X , d f ⟩", INK, w=1.0)]
  return self._page(f, [("⟨ X , ω ⟩ ( x )", INK), ("=   ⟨ X ( x ) , ω ( x ) ⟩", INK), ("⟨ X , d f ⟩   =   D ₍ X ₎ f", WARN)],
   ("只有向量場要用反矩陣", "only vector fields need an inverse"),
   ("向量場和形式在每一點配對，得到一個函數。形式如果是 df，配出來就是 f 沿著 X 的 Lie 導數",
    "a vector field and a form pair at each point to give a function; if the form is d f, it is the Lie derivative of f along X",
    "右表把三種東西放在一起比較，這個整理是我們做的。下一集，用座標把這些全部寫成算式",
    "the table, our own summary, compares the three. In the next episode, coordinates turn all this into calculation"),
   grid=(("", "ψ *", "D ₍ X ₎"), [(("f", "f ∘ ψ", "d f ( X )"), ACCENT_B), (("Y", "J ⁻ ¹  Y ∘ ψ", "[ X , Y ]"), WARN), (("ω", "J *  ω ∘ ψ", "(7.11) ,  (7.12)"), ACCENT_B)]), xs=(1.25, 2.90, 5.00), w=2.05)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE114ZH, AdvCalcE114EN = make(AdvCalcE114Base, "114", prefix="AdvCalcE")

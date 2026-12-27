"""advcalc E112 -- chapter 9, section 6, first part (book pp. 384 middle - 387 middle).

The Lie derivative of a function (6.1)-(6.3), the pullback of a vector field
under a diffeomorphism (6.4)-(6.6'), its rule (6.7), and Figure 9.15: the two
derivatives D_X Y and D_Y X for X = (1, 0), Y = (0, x).

Ours: every example except Figure 9.15. The exercise (6.6) is stated and
watched on one orbit, not proved. (p. 385 prints g for f in the linearity rule.)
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
X = lambda p: (Q(1), Q(0))
Y = lambda p: (Q(0), p[0])
FX = lambda t: (lambda p: (p[0] + t, p[1]))               # the flow of X
FY = lambda t: (lambda p: (p[0], p[1] + t * p[0]))        # the flow of Y
R = lambda p: (-p[1], p[0])
psi = lambda p: (p[0], p[1] + p[0] ** 2)
psi_1 = lambda p: (p[0], p[1] - p[0] ** 2)


def pull(m, F):
 """(6.4): the inverse of m_* applied to F at m(x)."""
 return lambda p: mat(inv2(jac(m, p)), F(m(p)))


# ── beat 0: the quotient (6.1) at (1, 2) for f = x^2 + y^2 ──────────
f0 = lambda p: p[0] ** 2 + p[1] ** 2
P0 = V(1, 2)
QUO = [(t, FY(t)(P0), f0(FY(t)(P0)), (f0(FY(t)(P0)) - 5) / t) for t in (Q(1), Q(1, 2), Q(1, 10), Q(1, 100))]
assert lie(Y, f0)(P0) == 4 and all(q == 4 + t for t, _, _, q in QUO)

# ── beat 1: along a rotation, at (2, 1) ─────────────────────────────
P1 = V(2, 1)
ROT = [(a, b, lie(R, f)(P1)) for a, b, f in (("x", "− y", lambda p: p[0]), ("y", "x", lambda p: p[1]), ("x ² + y ²", "0", f0), ("x y", "x ² − y ²", lambda p: p[0] * p[1]))]
assert [r[2] for r in ROT] == [-1, 2, 0, 3]

# ── beat 2: a constant field ────────────────────────────────────────
xy = lambda p: p[0] * p[1]
W = V(3, 1)
DIR = [(p, (xy((p[0] + W[0] / 10, p[1] + W[1] / 10)) - xy(p)) * 10, lie(lambda q: W, xy)(p)) for p in (V(0, 0), V(1, 0), V(0, 1), V(1, 1))]
assert all(d == 3 * p[1] + p[0] and q == d + Q(3, 10) for p, q, d in DIR)

# ── beat 3: linear in the field ─────────────────────────────────────
f3 = lambda p: p[0] ** 2 * p[1]
LIN = [(p, lie(X, f3)(p), lie(Y, f3)(p), lie(lambda q: (2 * X(q)[0] - Y(q)[0], 2 * X(q)[1] - Y(q)[1]), f3)(p)) for p in (V(1, 1), V(2, 1), V(1, 2), V(-1, 1))]
assert all(2 * a - b == c for _, a, b, c in LIN)

# ── beats 4, 7, 8: the pullback under (x, y + x^2) ──────────────────
PB = pull(psi, X)
PUL = [(p, psi(p), PB(p)) for p in (V(0, 0), V(1, 0), V(-1, 1), V(2, 1))]
assert all(r[2] == (1, -2 * r[0][0]) for r in PUL)
ORB = [(t, FX(t)(psi(V(-1, 1))), psi_1(FX(t)(psi(V(-1, 1))))) for t in (Q(0), Q(1, 2), Q(1), Q(2))]
for p in (V(-1, 1), V(2, 3)): assert der(lambda t: psi_1(FX(t)(psi(p)))) == PB(p)
NAT = [(p, lie(PB, lambda q: xy(psi(q)))(p), lie(X, xy)(psi(p))) for p in (V(1, 0), V(-1, 1), V(2, 1), V(Q(1, 2), 0))]
assert all(a == b for _, a, b in NAT)

# ── beat 6: (1, 0) in polar coordinates ─────────────────────────────
C, S = Q(3, 5), Q(4, 5)
POL = [(r, mat(inv2(((C, -r * S), (S, r * C))), (Q(1), Q(0)))) for r in (Q(1, 2), Q(1), Q(2), Q(4))]
assert all(v == (C, -S / r) for r, v in POL)

# ── beats 9, 10: Figure 9.15 ────────────────────────────────────────
T9 = Q(1, 2)
F15 = [(p, Y(p), pull(FX(T9), Y)(p), scale(1 / T9, sub(pull(FX(T9), Y)(p), Y(p)))) for p in (V(-1, 0), V(0, 0), V(1, 0), V(2, 0))]
assert all(r[3] == (0, 1) for r in F15)
G15 = [(t, pull(FY(t), X)(V(1, 2)), scale(1 / t, sub(pull(FY(t), X)(V(1, 2)), X(P0)))) for t in (Q(1), Q(1, 2), Q(1, 10))]
assert all(v == (1, -t) and d == (0, -1) for t, v, d in G15)


class AdvCalcE112Base(FieldArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 112

 MODE_LABEL = {
  0: {"zh": "(6.1)、(6.2)：沿著流微分一個函數", "en": "(6.1), (6.2): a function along a flow"},
  1: {"zh": "(6.3)：每一點都做，得到新函數", "en": "(6.3): at every point, a new function"},
  2: {"zh": "場是常數，就是方向導數", "en": "constant field: directional derivative"},
  3: {"zh": "對向量場是線性的", "en": "linear in the vector field"},
  4: {"zh": "(6.4)：把向量場拉回來", "en": "(6.4): pulling back a vector field"},
  5: {"zh": "映射一定要能倒著走", "en": "the map must be invertible"},
  6: {"zh": "(6.5)：在座標卡上計算", "en": "(6.5): computing in charts"},
  7: {"zh": "(6.6)：流也跟著拉回來", "en": "(6.6): the flow comes along"},
  8: {"zh": "(6.7)：先拉回或先微分", "en": "(6.7): pull back first, or differentiate first"},
  9: {"zh": "圖 9.15：沿著 X 微分 Y", "en": "Figure 9.15: Y along X"},
  10: {"zh": "圖 9.15 續：沿著 Y 微分 X", "en": "Figure 9.15 again: X along Y"},
 }

 def _b0(self):
  w = self._fig(-2.9, 0.2, 3.5, 3.6); f = [self._arc(w, math.asin(0.3 / r), PI - math.asin(0.3 / r) if r < 3 else PI - math.asin(1.2 / r), DIM if r != 5 ** .5 else ACCENT_B, 2.0, r=r) for r in (1.2, 5 ** .5, 3.05)]
  f += [self._seg(w, (1, 0.3), (1, 3.5), DIM, 1.6)] + self._vec(w, (1, 2), (0, 1), ACCENT_A, 3.0) + [self._dot(self._pt(w, 1, 2), INK, 0.065), self._top("f   =   x ² + y ²", ACCENT_B, w=1.5)]
  return self._page(f, [("φ ₍ t ₎ ( x , y )   =   ( x , y + t x )", ACCENT_A), ("p   =   ( 1 , 2 )", INK), ("f ( p )   =   5", ACCENT_B)],
   ("變化率走向 4", "the rate of change tends to 4"),
   ("有了流，就能問一個函數沿著流怎麼變：讓點走一小段時間 t，看函數值變了多少，再除以 t",
    "with a flow we can ask how a function changes along it: move for a short time t, take the change, and divide by t",
    "t 趨近零的極限，就是切向量 X ( x ) 作用在 f 上，正是第四節的運算。例子是我們取的",
    "the limit as t tends to zero is the tangent vector X ( x ) acting on f, the operation of section 4 (our example)"),
   grid=(("t", "φ ₍ t ₎ ( p )", "f ( φ ₍ t ₎ ( p ) )", "( f − 5 ) / t"), tab([(frac(t), f"( 1 , {float(a[1]):g} )", f"{float(b):g}", f"{float(c):g}") for t, a, b, c in QUO])), xs=(1.25, 2.45, 3.80, 5.35), w=1.6)

 def _b1(self):
  w = self._fig(-2.5, -2.5, 2.5, 2.5); f = [self._arc(w, 0, 2 * PI, DIM, 1.6, r=r) for r in (1.2, 5 ** .5)]
  f += self._field(w, R, [(r * math.cos(a), r * math.sin(a)) for r in (1.2, 5 ** .5) for a in [math.atan2(1, 2) + PI * k / 3 for k in range(1, 6)]], ACCENT_B, 0.42) + self._field(w, R, [(2, 1)], WARN, 0.42, 3.0) + [self._dot(self._pt(w, 2, 1), WARN)]
  return self._page(f, [("X   =   ( − y , x )", ACCENT_B), ("p   =   ( 2 , 1 )", WARN)],
   ("第三個不變：繞圈不改變半徑", "the third is constant on circles"),
   ("在每一點都做一次，就得到一個新的函數，叫作 f 對 X 的 Lie 導數，任何光滑的向量場都可以用",
    "do this at every point and get a new function, the Lie derivative of f with respect to X, for any smooth field",
    "沿著旋轉的場，x 的變化率是 − y，y 的變化率是 x，而半徑平方不變，所以導數是零",
    "along a rotation x changes at rate − y and y at rate x, while the square of the radius stays the same, giving zero"),
   grid=(("f", "D ₍ X ₎ f", "D ₍ X ₎ f ( p )"), [((a, b, frac(c)), ACCENT_A if c == 0 else ACCENT_B) for a, b, c in ROT]), w=1.6)

 def _b2(self):
  w = self._fig(-0.3, -0.25, 4.4, 2.0); f = self._cross(w, -0.3, 4.3, -0.25, 1.95)
  for c in (0.5, 1.5, 3.0): f.append(self._path(w, [(c / 1.95 + (4.3 - c / 1.95) * k / 40, c / (c / 1.95 + (4.3 - c / 1.95) * k / 40)) for k in range(41)], DIM, 1.8))
  f += self._field(w, lambda p: W, [p for p, _, _ in DIR], ACCENT_A, 0.36, 2.8) + [self._dot(self._pt(w, *p), INK, 0.045) for p, _, _ in DIR] + [self._top("f   =   x y", DIM, w=1.0)]
  return self._page(f, [("X   =   w   =   ( 3 , 1 )", ACCENT_A), ("D ₍ w ₎ f   =   3 y + x", INK)],
   ("差多少？剛好是 3 t = 0.3", "off by exactly 3 t = 0.3"),
   ("如果流形是向量空間裡的一塊，場又是常數向量 w，這就是第三章的方向導數",
    "if the manifold is an open piece of a vector space and the field a constant vector w, this is the old directional derivative",
    "所以記號是刻意取成一樣的：D 的下標，以前放一個向量，現在放一個向量場",
    "that is why the notation looks the same: the subscript of D used to hold a vector, and now holds a vector field"),
   grid=(("p", "t   =   1 / 10", "D ₍ w ₎ f ( p )"), tab([(vec(p), f"{float(a):.1f}", frac(b)) for p, a, b in DIR])), w=1.6)

 def _b3(self):
  w = self._fig(-0.2, -1.3, 4.6, 1.4); f = [self._seg(w, (-0.2, 0), (4.6, 0), DIM, 1.5), self._seg(w, (0, -1.3), (0, 1.4), DIM, 1.5)]
  f += self._vec(w, (2, 1), (2, 0), ACCENT_B, 2.8) + self._vec(w, (2, 1), (0, -2), WARN, 2.8) + self._vec(w, (2, 1), (2, -2), ACCENT_A, 3.2) + [self._dot(self._pt(w, 2, 1), INK, 0.06), self._dash(self._pt(w, 4, 1), self._pt(w, 4, -1), DIM, 9, 1.8), self._dash(self._pt(w, 2, -1), self._pt(w, 4, -1), DIM, 9, 1.8)]
  return self._page(f, [("X   =   ( 1 , 0 )", ACCENT_B), ("Y   =   ( 0 , x )", WARN), ("2 X  −  Y", ACCENT_A), ("f   =   x ² y", INK)],
   ("最後一欄 = 2 × 第二欄 − 第三欄", "last = 2 × second − third"),
   ("兩個向量場相加，導數也相加；乘上常數，導數也乘上常數，因為每一點上都只是切向量在作用",
    "add two fields and the derivatives add; multiply by a constant and so does the derivative: point by point it is a vector acting",
    "書上這條式子的右邊，把最後一個 f 印成了 g。同一個函數 f，兩個不同的向量場，才是原意",
    "the book prints g for the last f in this rule; one function f and two vector fields are what is meant"),
   grid=(("p", "D ₍ X ₎ f", "D ₍ Y ₎ f", "D ₍ 2X−Y ₎ f"), tab([(vec(p), frac(a), frac(b), frac(c)) for p, a, b, c in LIN])))

 def _b4(self):
  a, b = self._two(((-1.6, -1.9), (1.9, 1.9)), ((-1.6, -1.9), (1.9, 1.9))); f = []
  for c in (-0.9, 0.0, 0.9, 1.7):
   xs = [-1.5 + 3 * k / 40 for k in range(41)]; f += [self._path(a, [(x, c - x * x) for x in xs if c - x * x > -1.9], DIM, 1.6), self._seg(b, (-1.5, c), (1.7, c), DIM, 1.6)]
   pts = [x for x in (-0.95, -0.1, 0.55) if c - x * x > -1.2]
   f += self._field(a, lambda p: (1, -2 * p[0]), [(x, c - x * x) for x in pts], ACCENT_A, 0.42) + self._field(b, X, [(x, c) for x in pts], ACCENT_B, 0.42)
  f += self._tags("ψ * [ X ]", ACCENT_A, "X", ACCENT_B)
  return self._page(f, [("ψ ( x , y )   =   ( x , y + x ² )", INK), ("X   =   ( 1 , 0 )", ACCENT_B), ("ψ * [ X ]   =   ( 1 , − 2 x )", ACCENT_A)],
   ("直的場，拉回來變成彎的", "a straight field pulls back bent"),
   ("函數可以拉回來，向量場呢？先走到 ψ ( x )，拿那裡的向量，再用切映射的反方向送回來",
    "functions pull back; what about vector fields? Go to ψ ( x ), take the vector there, and send it back by the inverse",
    "左右兩邊的箭頭一一對應：左邊每個箭頭，被 ψ 的切映射送過去，就是右邊水平的箭頭",
    "the arrows match one by one: the tangent map of ψ carries each arrow on the left to a horizontal one on the right"),
   grid=(("p", "ψ ( p )", "ψ * [ X ] ( p )"), tab([(vec(p), vec(a), vec(b)) for p, a, b in PUL])), w=1.6)

 def _b5(self):
  at = self._graph(-1.3, 1.3, -1.4, 4.2); f = [self._axis(at, -1.3, 1.3), self._curve([at(0, -1.4), at(0, 4.2)], DIM, sw=1.6), self._plot(at, lambda x: x ** 3, -1.1, 1.3, ACCENT_B)]
  f += [self._plot(at, lambda x: 1 / (3 * x * x), a, b, WARN) for a, b in ((-1.3, -0.285), (0.285, 1.3))]
  return self._page(f, [("ψ ( x )   =   x ³", ACCENT_B), ("X   =   1", INK), ("ψ * [ X ]   =   1 / ( 3 x ² )", WARN)],
   ("函數拉得回來，向量場在 0 爆掉", "functions are fine, the field blows up"),
   ("式子裡有 ψ 的反方向，所以 ψ 一定要是微分同胚。函數就沒有這個限制，任何可微映射都行",
    "the inverse of ψ occurs in the definition, so ψ must be a diffeomorphism; for functions any differentiable map will do",
    "立方把 0 附近壓得太扁，切映射在那裡是零，沒有向量會被送到 1。例子是我們補的",
    "the cube flattens the line near 0, its tangent map there is zero, and no vector is sent to 1 (our example)"),
   grid=(("x", "f ∘ ψ", "ψ ₍ * ₎", "ψ * [ X ]"), [((frac(x), frac(x ** 3), frac(3 * x * x), frac(1 / (3 * x * x)) if x else "✗"), ACCENT_B if x else WARN) for x in (Q(1), Q(1, 2), Q(1, 10), Q(0))]))

 def _b6(self):
  a, b = self._two(((0.2, -0.45), (2.6, 1.6)), ((-0.1, -0.1), (2.4, 2.3))); f = [self._seg(a, (0.25, 0), (2.6, 0), DIM, 1.5), self._seg(a, (0.25, -0.4), (0.25, 1.6), DIM, 1.5)] + self._cross(b, -0.1, 2.4, -0.1, 2.3)
  pts = [(r, t) for r in (0.6, 1.2, 1.8) for t in (0.1, 0.65, 1.2)]
  f += self._field(a, lambda p: (math.cos(p[1]), -math.sin(p[1]) / p[0]), pts, ACCENT_A, 0.40) + self._field(b, X, [(r * math.cos(t), r * math.sin(t)) for r, t in pts], ACCENT_B, 0.40)
  f += self._tags("( r , θ )", ACCENT_A, "( x , y )", ACCENT_B)
  return self._page(f, [("ψ ( r , θ )", INK), ("=   ( r cos θ , r sin θ )", INK), ("X   =   ( 1 , 0 )", ACCENT_B), ("cos θ   =   3 / 5", INK)],
   ("得到 ( cos θ , − sin θ / r )", "the result is ( cos θ , − sin θ / r )"),
   ("在座標卡上，拉回就是乘上導數的反矩陣。反矩陣和場都光滑，乘起來就光滑",
    "in charts, pulling back means multiplying by the inverse of the derivative; both factors are smooth, so the product is",
    "例子是把水平的常數場換到極座標：越靠近原點，同樣的水平速度，角度轉得越快",
    "our example puts the constant horizontal field into polar coordinates: near the origin the same speed turns the angle faster"),
   grid=(("r", "ψ * [ X ] ( r , θ )"), tab([(frac(r), vec(v)) for r, v in POL])), w=2.4)

 def _b7(self):
  a, b = self._two(((-1.6, -0.6), (1.7, 2.6)), ((-1.6, -0.6), (1.7, 2.6))); xs = [-1.5 + 3 * k / 40 for k in range(41)]
  f = [self._path(a, [(x, 2 - x * x) for x in xs], ACCENT_A, 2.4), self._seg(b, (-1.5, 2), (1.5, 2), ACCENT_B, 2.4), self._seg(a, (-1.5, 0), (1.6, 0), DIM, 1.5), self._seg(b, (-1.5, 0), (1.6, 0), DIM, 1.5)]
  for t, q, p in ORB: f += [self._dot(self._pt(a, *p), INK, 0.055), self._dot(self._pt(b, *q), INK, 0.055)]
  f += self._tags("ψ ⁻ ¹ ∘ φ ₍ t ₎ ∘ ψ", ACCENT_A, "φ ₍ t ₎", ACCENT_B)
  return self._page(f, [("φ ₍ t ₎ ( x , y )   =   ( x + t , y )", ACCENT_B), ("p   =   ( − 1 , 1 )", INK), ("ψ ( p )   =   ( − 1 , 2 )", INK)],
   ("左邊的點沿著彎的場走", "on the left the point follows the bent field"),
   ("拉回來的場，它的流長什麼樣？走過去，在那邊流動一段時間，再走回來",
    "what is the flow of the pulled back field? Go across, flow there for a time, and come back",
    "書上把這件事留作習題，這裡不證明，只看一個點：同樣的時間，右邊走直線，左邊走拋物線",
    "the book leaves this as an exercise. We do not prove it, only watch one point: straight on the right, a parabola on the left"),
   grid=(("t", "φ ₍ t ₎ ( ψ ( p ) )", "ψ ⁻ ¹ φ ₍ t ₎ ψ ( p )"), tab([(frac(t), vec(q), vec(p)) for t, q, p in ORB])), w=1.8)

 def _b8(self):
  x = FIG[0]; f = [self._sbox(x - 0.90, 0.50, "X ,  f", ACCENT_B, w=1.38), self._sbox(x + 0.90, 0.50, "D ₍ X ₎ f", ACCENT_B, w=1.38), self._sbox(x - 0.90, -0.50, "ψ * X ,  ψ * f", ACCENT_A, w=1.38), self._sbox(x + 0.90, -0.50, "ψ * ( D ₍ X ₎ f )", ACCENT_A, w=1.38)]
  f += self._arrow((x - 0.17, 0.50), (x + 0.17, 0.50), INK) + self._arrow((x - 0.17, -0.50), (x + 0.17, -0.50), INK) + self._arrow((x - 0.90, 0.20), (x - 0.90, -0.20), WARN) + self._arrow((x + 0.90, 0.20), (x + 0.90, -0.20), WARN)
  return self._page(f, [("ψ ( x , y )   =   ( x , y + x ² )", INK), ("f   =   x y", INK), ("D ₍ X ₎ f   =   y", ACCENT_B)],
   ("兩條路，同一個數", "two routes, one number"),
   ("場和函數一起拉回來再微分，或者先微分再拉回來，結果一樣。因為推過去再送回來，剛好抵銷",
    "pull back field and function, then differentiate, or differentiate first and pull back: the same, as the two maps cancel",
    "另外，兩個微分同胚接起來，拉回的順序相反，和函數的情形一樣",
    "also, for a composite of two diffeomorphisms the pullbacks run in the opposite order, just as for functions"),
   grid=(("p", "D ₍ ψ*X ₎ ( ψ * f )", "( D ₍ X ₎ f ) ( ψ ( p ) )"), tab([(vec(p), frac(a), frac(b)) for p, a, b in NAT])), w=1.7)

 def _b9(self):
  a, b = self._two(((-1.35, -1.3), (2.35, 2.6)), ((-1.35, -1.3), (2.35, 2.6))); g = [(-1 + 0.5 * k, 0) for k in range(7)]
  f = self._cross(a, -1.35, 2.35, -1.3, 2.6) + self._cross(b, -1.35, 2.35, -1.3, 2.6) + self._field(a, lambda p: (0, p[0]), g, ACCENT_B, 1, 2.6, 0.07) + self._field(a, lambda p: (0, p[0] - 0.17 + 0.5), [(x + 0.17, 0) for x, _ in g], ACCENT_A, 1, 2.6, 0.07) + self._field(b, lambda p: (0, 1), g, WARN, 1, 2.6, 0.07)
  f += self._tags("Y ,  φ ₍ t ₎ * [ Y ]", ACCENT_A, "D ₍ X ₎ Y", WARN)
  return self._page(f, [("X   =   ( 1 , 0 )", INK), ("Y   =   ( 0 , x )", ACCENT_B), ("φ ₍ t ₎ * [ Y ]   =   ( 0 , x + t )", ACCENT_A), ("t   =   1 / 2", INK)],
   ("差除以 t，到處都是 ( 0 , 1 )", "difference over t: ( 0 , 1 ) everywhere"),
   ("現在微分一個向量場：沿著 X 的流把 Y 拉回來，減掉 Y，除以 t，再讓 t 趨近零",
    "now differentiate a field: pull Y back along the flow of X, subtract Y, divide by t, and let t tend to zero",
    "書上圖 9.15 的例子：X 的流只是平移，拉回來等於把整個圖往左移。會變，是因為 Y 本身不是常數",
    "in Figure 9.15 the flow of X is translation, so the picture just moves left. It changes because Y itself is not constant"),
   grid=(("p", "Y", "φ ₍ t ₎ * [ Y ]", "( φ ₍ t ₎ * Y − Y ) / t"), tab([(vec(p), vec(a), vec(b), vec(c)) for p, a, b, c in F15])), xs=(1.30, 2.50, 3.80, 5.35), w=1.6)

 def _b10(self):
  a, b = self._two(((-1.35, -1.6), (2.35, 1.9)), ((-1.35, -1.6), (2.35, 1.9))); g = [(x, y) for x in (-1.2, 0.2, 1.2) for y in (-0.6, 0.4, 1.4)]; h = [(-1 + 0.5 * k, y) for k in range(7) for y in (0, 1.4)]
  f = self._field(a, X, g, ACCENT_B, 0.8, 2.4, 0.07) + self._field(a, lambda p: (1, -0.5), g, ACCENT_A, 0.8, 2.4, 0.07) + self._field(b, lambda p: (0, -1), h, WARN, 1, 2.4, 0.07) + self._tags("X ,  ψ ₍ t ₎ * [ X ]", ACCENT_A, "D ₍ Y ₎ X", WARN)
  return self._page(f, [("ψ ₍ t ₎ ( x , y )   =   ( x , y + t x )", INK), ("ψ ₍ t ₎ * [ X ]   =   ( 1 , − t )", ACCENT_A), ("D ₍ X ₎ Y   =   ( 0 , 1 )", INK), ("D ₍ Y ₎ X   =   ( 0 , − 1 )", WARN)],
   ("剛好差一個負號", "exactly the opposite sign"),
   ("角色對調，沿著 Y 微分 X。X 是常數場，照理說不會變，可是 Y 的流把平面剪歪了，箭頭跟著歪",
    "now X along Y. The field X is constant and should not change, but the flow of Y shears the plane and tilts the arrows",
    "一次是場在變，一次是流在扭，原因完全不同，結果卻差一個負號。是巧合嗎？下一集做一般的計算",
    "once the field varies, once the flow distorts: different reasons, opposite results. A coincidence? The general case is next"),
   grid=(("t", "ψ ₍ t ₎ * [ X ]", "( ψ ₍ t ₎ * [ X ] − X ) / t"), tab([(frac(t), vec(a), vec(b)) for t, a, b in G15])), w=1.8)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE112ZH, AdvCalcE112EN = make(AdvCalcE112Base, "112", prefix="AdvCalcE")

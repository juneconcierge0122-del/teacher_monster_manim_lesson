"""advcalc E157 -- chapter 13, section 8 (book pp. 530 - 532).

Lagrange's equations: the metric carries the motion from the cotangent to the
tangent bundle, L = K - U, and the principle of mechanical similarity.

Ours: every example and number (the pendulum, polar coordinates, a mass
that depends on the position, periods for four potentials).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, der, flow, ham, track
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# beat 1: the metric m ( dr^2 + r^2 dt^2 ) , m = 2
R1 = []
for r, a, b in ((1.0, 1.0, 0.0), (2.0, 0.0, 1.0), (2.0, -1.0, 0.5)): p = (2 * a, 2 * r * r * b); k = (p[0] ** 2 + p[1] ** 2 / r ** 2) / 4; assert abs(k - (a * a + r * r * b * b)) < 1e-12; R1.append((f"{r:g}", V((a, b)), V(p), N(a * a + r * r * b * b, 2), N(k, 2)))
# beat 3: p = dL / dq' for L = v^2 / 2 + cos q ( pendulum ) and the polar kinetic energy
Lp = lambda s: s[2] ** 2 + s[0] ** 2 * s[3] ** 2 + 1 / s[0]; R3 = []
for r, a, b in ((1.0, 1.0, 0.0), (2.0, 0.0, 1.0), (2.0, -1.0, 0.5)): s = (r, 0.3, a, b); g = (der(Lp, s, 2), der(Lp, s, 3)); assert max(abs(g[0] - 2 * a), abs(g[1] - 2 * r * r * b)) < 1e-6; R3.append((f"{r:g}", V((a, b)), V(g), V((2 * a, 2 * r * r * b))))
# beat 4: p q' - L = K + U on the pendulum ( l = 1 , m = 1 , g = 1 )
LL = lambda s: s[1] ** 2 / 2 + math.cos(s[0]); HH = lambda s: s[1] ** 2 / 2 - math.cos(s[0]); R4 = []
for q, v in ((0.0, 1.0), (1.0, 2.0), (2.0, -0.5), (3.0, 0.0)): a = v * v - LL((q, v)); assert abs(a - HH((q, v))) < 1e-12; R4.append((f"{q:g}", f"{v:g}".replace("-", "−"), N(v * v, 3), N(LL((q, v)), 3), N(a, 3), N(HH((q, v)), 3)))
# beat 5: with a mass that depends on q : L = ( 1 + q^2 ) v^2 / 2 - q^4 / 4
g5 = lambda q: 1 + q * q; L5 = lambda s: g5(s[0]) * s[1] ** 2 / 2 - s[0] ** 4 / 4; H5 = lambda s: s[1] ** 2 / 2 / g5(s[0]) + s[0] ** 4 / 4; R5 = []
for q, v in ((0.5, 1.0), (1.0, 1.0), (1.0, -2.0), (2.0, 0.5)): p = g5(q) * v; a, b, c = der(H5, (q, p), 1), der(L5, (q, v), 0), der(H5, (q, p), 0); assert abs(a - v) < 1e-6 and abs(b + c) < 1e-6; R5.append((f"{q:g}", f"{v:g}".replace("-", "−"), N(a), N(c), N(b)))
# beat 7: both sides of Lagrange's equation along the computed motion of H5
X5 = ham(H5); R7 = []; h7 = 1e-3; s7 = (1.5, 0.0)
for t in (0.0, 1.0, 2.0, 3.0):
 a = flow(X5, s7, t, 1000) if t else s7; P = lambda s: (lambda v: g5(s[0]) * v)(X5(s)[0]); u, d = flow(X5, a, h7, 4), flow(X5, a, -h7, 4); l = (der(L5, (u[0], X5(u)[0]), 1) - der(L5, (d[0], X5(d)[0]), 1)) / 2 / h7; r = der(L5, (a[0], X5(a)[0]), 0); assert abs(l - r) < 1e-4, (l, r); R7.append((f"{t:g}", N(a[0], 3), N(X5(a)[0], 3), N(l), N(r)))
# beat 8: periods for homogeneous potentials, start at rest at q = a ( radial fall is avoided: p > 0 )
def per(p, a, n=20000):
 """4 * time from a to 0 for U = | q |^p / p, with q = a ( 1 - u^2 )."""
 return 4 * sum(2 * a * u / math.sqrt(2 * (a ** p - (a * (1 - u * u)) ** p) / p) / n for u in ((k + 0.5) / n for k in range(n)))
R8 = []
for p in (1.0, 2.0, 4.0): a, b = per(p, 1.0), per(p, 2.0); assert abs(b / a - 2 ** (1 - p / 2)) < 1e-4; R8.append((f"{p:g}", N(a), N(b), N(b / a), N(2 ** (1 - p / 2))))
kp = lambda a: 2 * PI * a ** 1.5; F8 = ham(lambda s: (s[2] ** 2 + s[3] ** 2) / 2 - 1 / math.hypot(s[0], s[1]))
def turnt(a, v):
 T = kp(1 / (2 / a - v * v)); tr = track(F8, (a, 0.0, 0.0, v), 1.05 * T, 6000); k = next(i for i in range(3000, 6000) if tr[i][1] < 0 <= tr[i + 1][1]); return (k + tr[k][1] / (tr[k][1] - tr[k + 1][1])) * 1.05 * T / 6000
a, b = turnt(1.0, 1.1), turnt(2.0, 1.1 / math.sqrt(2)); assert abs(b / a - 2 ** 1.5) < 1e-3; R8.insert(0, ("−1", N(a), N(b), N(b / a), N(2 ** 1.5)))


class AdvCalcE157Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 157

 MODE_LABEL = {
  0: {"zh": "從動量回到速度", "en": "from momentum back to velocity"},
  1: {"zh": "(8.1)：度量就是翻譯", "en": "(8.1): the metric translates"},
  2: {"zh": "(8.2)：動能減位能", "en": "(8.2): kinetic minus potential"},
  3: {"zh": "(8.3)：動量是 L 的導數", "en": "(8.3): momentum from L"},
  4: {"zh": "(8.5)：從 L 得到能量", "en": "(8.5): the energy from L"},
  5: {"zh": "(8.6)：另一組導數", "en": "(8.6): the other derivatives"},
  6: {"zh": "(8.7)：Lagrange 方程式", "en": "(8.7): Lagrange's equations"},
  7: {"zh": "沿著運動檢查", "en": "checked along a motion"},
  8: {"zh": "放大多少，時間變多少", "en": "how time scales with size"},
  9: {"zh": "位置和速度決定一切", "en": "position and velocity decide"},
  10: {"zh": "L 還有別的用途", "en": "L has another use"},
 }

 def _b0(self):
  X = FIG[0]; f = [self._sbox(X - 0.90, 0.10, "T ( M )", ACCENT_A, 1.1), self._sbox(X + 0.90, 0.10, "T * ( M )", ACCENT_B, 1.1)] + self._arrow((X - 0.28, 0.22), (X + 0.28, 0.22), INK) + self._arrow((X + 0.28, -0.04), (X - 0.28, -0.04), DIM) + [self._sym(0.50, "ℒ", INK, 17, x=X, w=0.5), self._sym(-0.34, "ℒ ⁻ ¹", DIM, 17, x=X, w=0.6)]
  return self._page(f, [("( q , q̇ )", ACCENT_A), ("( q , p )", ACCENT_B)],
   ("兩邊說的是同一個運動", "both describe the same motion"),
   ("Hamilton 方程式住在餘切叢，用位置和動量。可是我們看到的是位置和速度，那是切叢上的點",
    "Hamilton's equations live on the cotangent bundle, with position and momentum. What we see is position and velocity, a point of the tangent bundle",
    "動能的度量把兩個叢連起來，所以運動可以整個搬過去。這一集看它在切叢上長什麼樣子",
    "the metric of the kinetic energy links the two bundles, so the whole motion can be moved across. This episode looks at it on the tangent bundle"),
   rows=[("ℒ   :   T ( M ) → T * ( M )", INK), ("ℒ * Y   =   X", ACCENT_A)])

 def _b1(self):
  w = self._fig(-0.3, -0.4, 3.2, 2.0); p = (1.3, 0.75); r = math.hypot(*p); e, n = (p[0] / r, p[1] / r), (-p[1] / r, p[0] / r); f = [self._seg(w, (0, 0), p, DIM, 2)] + self._vec(w, p, tuple(0.9 * c for c in e), ACCENT_A, 3) + self._vec(w, p, tuple(0.9 * c for c in n), ACCENT_B, 3) + [self._dot(self._pt(w, 0, 0), DIM, 0.06), self._dot(self._pt(w, *p), WARN, 0.075)]
  return self._page(f, [("r ′", ACCENT_A), ("θ ′", ACCENT_B)],
   ("動能兩邊相同", "the kinetic energies agree"),
   ("速度乘上度量的矩陣，就得到動量：p ᶦ 是 g 的第 i 列乘上速度。這個翻譯在每一點都是線性的",
    "multiply the velocity by the matrix of the metric and get the momentum. At every point this translation is linear",
    "右表是平面的極座標，質量 2：p 是 ( 2 r ′ , 2 r ² θ ′ )。最後兩欄用速度和動量各算一次動能",
    "the table uses polar coordinates in the plane with mass 2: p is ( 2 r ′ , 2 r ² θ ′ ). The last columns compute K from velocity and from momentum"),
   grid=(("r", "( r ′ , θ ′ )", "( p ₍ r ₎ , p ₍ θ ₎ )", "K ( v )", "K ( l )"), tab(R1)), xs=(1.05, 2.15, 3.50, 4.70, 5.60), w=(0.4, 1.2, 1.25, 0.9, 0.9))

 def _b2(self):
  at = self._graph(-PI, PI, -1.5, 2.6); f = [self._axis(at, -PI, PI), self._plot(at, lambda q: 1 - math.cos(q), -PI, PI, ACCENT_B, 2.4), self._plot(at, lambda q: 1.0 - (1 - math.cos(q)), -PI, PI, ACCENT_A, 2.8)]
  return self._page(f, [("U = 1 − cos q", ACCENT_B), ("K = 1   :   L", ACCENT_A)],
   ("注意是減號", "mind the minus sign"),
   ("定義切叢上的函數 L = K − U，叫作 Lagrange 函數。能量是 K + U，這裡卻是相減",
    "define a function on the tangent bundle, L = K − U, the Lagrangian. The energy is K + U, but here we subtract",
    "L 本身沒有直接的物理意義，不過接下來會看到，動量、能量和運動方程式，都能從它得到",
    "L has no direct physical meaning, but momentum, energy and the equations of motion can all be read from it, as we shall see"),
   rows=[("K   =   Σ g ₍ ij ₎ q̇ ᶦ q̇ ʲ / 2", INK), ("L   =   K − U", ACCENT_A), ("H   =   K + U", ACCENT_B)])

 def _b3(self):
  at = self._graph(-2, 2, -0.6, 2.4); f = [self._axis(at, -2, 2), self._plot(at, lambda v: v * v / 2, -2, 2, ACCENT_A, 2.8), self._curve([at(0.3, 1.2 * 0.3 - 0.72), at(2, 1.2 * 2 - 0.72)], ACCENT_B, sw=2.4), self._dot(at(1.2, 0.72), WARN, 0.075)]
  return self._page(f, [("L ( q , q̇ )", ACCENT_A), ("p   =   ∂ L / ∂ q̇", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("位能跟速度無關，所以 L 對速度微分，只剩動能的部分，正好是動量。左圖：切線的斜率就是 p",
    "the potential does not involve velocities, so differentiating L in the velocity leaves the kinetic part, which is the momentum. On the left p is the slope",
    "右表還是極座標。第三欄對 L 做數值微分，第四欄用上一拍的矩陣",
    "the table is again in polar coordinates. The third column differentiates L numerically, the fourth uses the matrix of the last beat"),
   grid=(("r", "( r ′ , θ ′ )", "( ∂ L / ∂ r ′ , ∂ L / ∂ θ ′ )", "( p ₍ r ₎ , p ₍ θ ₎ )"), tab(R3)), xs=(1.05, 2.15, 3.80, 5.45), w=(0.4, 1.2, 1.9, 1.25))

 def _b4(self):
  at = self._graph(-2, 2, -0.9, 2.1); f = [self._axis(at, -2, 2), self._plot(at, lambda v: v * v / 2, -2, 2, ACCENT_A, 2.8), self._curve([at(-0.1, 1.2 * -0.1 - 0.72), at(2, 1.2 * 2 - 0.72)], ACCENT_B, sw=2.2), self._curve([at(0, 0), at(0, -0.72)], WARN, sw=4), self._dot(at(1.2, 0.72), INK, 0.07)]
  return self._page(f, [("L", ACCENT_A), ("p   :", ACCENT_B), ("p q̇ − L", WARN)],
   ("最後兩欄相同", "the last two columns agree"),
   ("動量乘速度，再減掉 L，就是能量：p q̇ 等於 2 K，減掉 K − U，剩下 K + U。這叫作 Legendre 變換",
    "momentum times velocity minus L is the energy: p q̇ equals 2 K, and subtracting K − U leaves K + U. This is called the Legendre transformation",
    "右表是單擺，L = v ² / 2 + cos q。左圖：切線在 v = 0 的高度是 − ( p v − L )",
    "the table is for the pendulum, L = v ² / 2 + cos q. In the picture the tangent meets v = 0 at the height − ( p v − L )"),
   grid=(("q", "v", "p v", "L", "p v − L", "K + U"), tab(R4)), xs=(0.95, 1.65, 2.60, 3.70, 4.75, 5.75), w=(0.4, 0.5, 0.95, 0.95, 0.95, 0.95))

 def _b5(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("H   =   Σ p ᶦ q̇ ᶦ − L", INK), ("∂ H / ∂ p ᶦ   =   q̇ ᶦ", ACCENT_B), ("∂ H / ∂ q ᶦ   =   − ∂ L / ∂ q ᶦ", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("L = ( 1 + q ² ) v ² / 2 − q ⁴ / 4", INK)],
   ("最後兩欄差一個負號", "the last two differ by sign"),
   ("反過來，H 對動量微分得到速度。H 對位置微分時 p 固定，L 對位置微分時速度固定，結果差一個負號",
    "conversely, the derivative of H in p is the velocity. In q, H is differentiated with p fixed and L with the velocity fixed: the results differ by a sign",
    "右表的質量跟位置有關，是 1 + q ²，所以這件事並不明顯。全部用數值微分",
    "in the table the mass depends on the position, 1 + q ², so this is not obvious. All derivatives are numerical"),
   grid=(("q", "v", "∂ H / ∂ p", "∂ H / ∂ q", "∂ L / ∂ q"), tab(R5)), xs=(1.05, 1.95, 3.05, 4.30, 5.50), w=(0.4, 0.6, 1.1, 1.1, 1.1))

 def _b6(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("d p / d t   =   − ∂ H / ∂ q", ACCENT_B), ("p   =   ∂ L / ∂ q̇", INK), ("d ( ∂ L / ∂ q̇ ) / d t = ∂ L / ∂ q", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("( 5.1 )", ACCENT_B), ("( 8.7 )", ACCENT_A)],
   ("在任何座標都成立", "valid in any coordinates"),
   ("把 Hamilton 方程式的兩條都翻譯過來：第一條說 q̇ 就是位置的變化率，第二條變成 Lagrange 方程式",
    "translate both of Hamilton's equations: the first says that q̇ is the rate of change of the position, the second becomes Lagrange's equation",
    "它是二階的微分方程式。好處是只要寫出 L，代任何座標都行，不用自己分析加速度",
    "it is a differential equation of second order. Its advantage: write down L in any coordinates you like, with no need to work out accelerations"),
   rows=[("d q ᶦ / d t   =   q̇ ᶦ", INK), ("d ( ∂ L / ∂ q̇ ᶦ ) / d t − ∂ L / ∂ q ᶦ   =   0", ACCENT_A), ("2 n      :      n", DIM)])

 def _b7(self):
  tr = track(X5, s7, 8.0, 400); at = self._graph(0, 8, -2, 2); f = [self._axis(at, 0, 8), self._curve([at(0.02 * k, tr[k][0]) for k in range(0, 401, 4)], ACCENT_A, sw=2.8), self._curve([at(0.02 * k, X5(tr[k])[0]) for k in range(0, 401, 4)], ACCENT_B, sw=2)]
  return self._page(f, [("q ( t )", ACCENT_A), ("q̇ ( t )", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("用上一個例子檢查：先在餘切叢解 Hamilton 方程式，得到運動，再回到切叢，看 Lagrange 方程式對不對",
    "check with the same example: solve Hamilton's equations on the cotangent bundle, go back to the tangent bundle, and test Lagrange's equation",
    "右表第四欄把 ∂ L / ∂ v 沿著運動對時間微分，第五欄是 ∂ L / ∂ q。從 q = 1.5 靜止開始",
    "the fourth column differentiates ∂ L / ∂ v in time along the motion, the fifth is ∂ L / ∂ q. The start is q = 1.5 at rest"),
   grid=(("t", "q", "v", "d ( ∂ L / ∂ v ) / d t", "∂ L / ∂ q"), tab(R7)), xs=(1.00, 1.95, 2.95, 4.25, 5.55), w=(0.4, 0.95, 0.95, 1.45, 1.0))

 def _b8(self):
  w = self._fig(-4.9, -2.1, 2.2, 2.1); f = []
  for a, c in ((1.0, ACCENT_A), (2.0, ACCENT_B)): tr = track(F8, (a, 0.0, 0.0, 1.1 / math.sqrt(a)), 8.9483 * a ** 1.5, 400); f.append(self._path(w, [x[:2] for x in tr][::4], c, 2.6))
  return self._page(f + [self._dot(self._pt(w, 0, 0), WARN, 0.07)], [("1", ACCENT_A), ("α = 2", ACCENT_B)],
   ("第一列就是第三定律", "the first row is the third law"),
   ("把 L 乘上常數，方程式不變。位能如果是 p 次齊次，把長度放大 α 倍、時間放大 α ¹⁻ᵖᐟ ² 倍，就又是一個解",
    "multiplying L by a constant changes nothing. If the potential is homogeneous of degree p, scaling lengths by α and time by α ¹⁻ᵖᐟ ² gives another solution",
    "右表把大小放大兩倍，量週期的比。p = − 1 是 Kepler 第三定律；p = 2 的振子，週期跟大小無關",
    "the table doubles the size and compares periods. For p = − 1 this is Kepler's third law; for p = 2, the oscillator, the period does not depend on size"),
   grid=(("p", "T ( 1 )", "T ( 2 )", "T ( 2 ) / T ( 1 )", "2 ¹ ⁻ ᵖ ᐟ ²"), tab(R8)), xs=(1.05, 2.15, 3.25, 4.45, 5.60), w=(0.5, 1.05, 1.05, 1.15, 0.95))

 def _b9(self):
  w = self._fig(-0.3, -1.3, 3.2, 1.3); f = []
  for v, c in ((1.2, ACCENT_A), (0.0, ACCENT_B), (-1.0, INK)): f += [self._path(w, [(0.3 + 0.03 * k, v * (0.03 * k) - 0.25 * (0.03 * k) ** 2) for k in range(0, 76) if -1.3 <= v * (0.03 * k) - 0.25 * (0.03 * k) ** 2 <= 1.3], c, 2.6)]
  return self._page(f + [self._dot(self._pt(w, 0.3, 0), WARN, 0.085)], [("x", WARN), ("ξ", ACCENT_A)],
   ("這是切叢上的流", "this is a flow on T ( M )"),
   ("方程式是二階的，所以在一點 x，給定一個速度 ξ，就恰好有一條軌道從那裡出發。這是微分方程的存在唯一定理",
    "the equation is of second order, so for a point x and a velocity ξ exactly one trajectory starts there. This is the existence and uniqueness theorem",
    "回答了這一章開頭的問題：只有位置不夠，位置加上速度，或是位置加上動量，就夠了",
    "this answers the question at the start of the chapter: position is not enough, but position with velocity, or with momentum, is"),
   rows=[("∀ x ∈ M   ,   ξ ∈ T ₍ x ₎ ( M )", INK), ("∃ !   C   :   C ( 0 ) = x   ,   C ′ ( 0 ) = ξ", ACCENT_A)])

 def _b10(self):
  X = FIG[0]; f = [self._sbox(X, 0.56, "L   =   K − U", ACCENT_A, 1.5), self._sbox(X - 0.85, -0.46, "p = ∂ L / ∂ q̇", ACCENT_B, 1.3), self._sbox(X + 0.85, -0.46, "H = p q̇ − L", INK, 1.3)] + self._arrow((X - 0.25, 0.30), (X - 0.72, -0.20), DIM) + self._arrow((X + 0.25, 0.30), (X + 0.72, -0.20), DIM)
  return self._page(f, [("T ( M )", ACCENT_A), ("T * ( M )", ACCENT_B)],
   ("哪一條曲線最省", "which curve is cheapest?"),
   ("整理一下：度量把動量換成速度，一個函數 L 就包含全部：對速度微分是動量，Legendre 變換給出能量",
    "to sum up: the metric turns momenta into velocities, and one function L contains everything: momentum is its derivative, and the energy its Legendre transform",
    "下一集把 L 沿著曲線積分。在所有連接兩點的曲線裡，真正的運動有特別的性質",
    "the next episode integrates L along curves. Among all curves that join two points, the actual motion is special"),
   rows=[("d ( ∂ L / ∂ q̇ ᶦ ) / d t   =   ∂ L / ∂ q ᶦ", ACCENT_A), ("I [ C ]   =   ∫ L ( C ′ ( t ) ) d t", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE157ZH, AdvCalcE157EN = make(AdvCalcE157Base, "157", prefix="AdvCalcE")

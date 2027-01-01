"""advcalc E147 -- chapter 12, section 11 (book pp. 499 - 500).

Dirichlet's principle: among all functions with the same boundary values the
harmonic one has the smallest integral of the squared gradient (Theorem 11.1).

Ours: every function and number, the case of one variable, and beats 7 to 9
(a minimum that is not reached, an isolated point, and continuous boundary
values for which the integral is infinite).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import circle, disc, dot, gauss, grad, lap
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
r2 = lambda p: p[0] ** 2 + p[1] ** 2
u = lambda p: p[0] ** 2 - p[1] ** 2
D = lambda a, b, R=1.0: disc(lambda p: dot(grad(a, p), grad(b, p)), R)
DU = D(u, u); assert abs(DU - 2 * PI) < 1e-6
# beat 0: four functions equal to x^2 - y^2 on the unit circle
W0 = (("x ² − y ²", u), ("u + ( 1 − r ² ) / 2", lambda p: u(p) + (1 - r2(p)) / 2), ("u + x ( 1 − r ² )", lambda p: u(p) + p[0] * (1 - r2(p))), ("r ² u", lambda p: r2(p) * u(p)))
R0 = []
for s, w in W0:
 assert all(abs(w((math.cos(t), math.sin(t))) - math.cos(2 * t)) < 1e-12 for t in (0.3, 1.1, 4.0)); d = D(w, w); assert d >= DU - 1e-9; R0.append((s, N(d), N(d - DU)))
# beat 1: one variable, w ( 0 ) = 0 , w ( 1 ) = 1
R1 = []
for s, dw in (("x", lambda x: 1.0), ("x ²", lambda x: 2 * x), ("x ³", lambda x: 3 * x * x), ("sin ( π x / 2 )", lambda x: PI / 2 * math.cos(PI * x / 2))):
 assert abs(gauss(dw, 0, 1) - 1) < 1e-12; R1.append((s, N(gauss(lambda x: dw(x) ** 2, 0, 1))))
# beat 3: D[u + t v, u + t v] with v = 1 - r^2
V = lambda p: 1 - r2(p); DV = D(V, V); R3 = []
for t in (-1.0, -0.5, 0.0, 0.5, 1.0):
 w = lambda p: u(p) + t * V(p); d = D(w, w); assert abs(d - DU - t * t * DV) < 1e-6; R3.append((ms(t, "g"), N(d), N(DU + t * t * DV)))
# beat 4: (11.3), both sides separately
R4 = []
for s, v, e in (("1 − r ²", V, 0), ("x ( 1 − r ² )", lambda p: p[0] * V(p), 0), ("u ( 1 − r ² )", lambda p: u(p) * V(p), 0), ("u", u, 1)):
 a = D(u, v); b = circle(lambda p, n: v(p) * dot(grad(u, p), n)) - disc(lambda p: v(p) * lap(u, p)); assert abs(a - b) < 1e-5 and (abs(a) < 1e-5) == (e == 0); R4.append((s, N(a), N(b)))
# beat 6: the same on smaller discs
v6 = lambda p: u(p) * V(p); R6 = [(s, N(D(u, v6, 1 - a), 5)) for s, a in (("0.1", 0.1), ("0.01", 0.01), ("0.001", 0.001), ("0.0001", 0.0001))]
# beat 7: integral of ( x w' )^2 over [ -1 , 1 ] , w = arctan ( x / e ) / arctan ( 1 / e )
def J(e): A = math.atan(1 / e); return e / A ** 2 * (A - math.sin(A) * math.cos(A))
for e in (1.0, 0.5): assert abs(J(e) - gauss(lambda x: (x * e / (x * x + e * e) / math.atan(1 / e)) ** 2, -1, 1)) < 1e-8
R7 = [(s, N(J(e), 5)) for s, e in (("1", 1.0), ("0.1", 0.1), ("0.01", 0.01), ("0.001", 0.001))]
# beat 8: 1 on the circle of radius q, 0 on the unit circle: u = ln r / ln q
ann = lambda q: gauss(lambda s: 2 * PI / math.log(q) ** 2, math.log(q), 0)
R8 = [(s, N(ann(q))) for s, q in (("0.1", 0.1), ("10 ⁻ ³", 1e-3), ("10 ⁻ ⁶", 1e-6), ("10 ⁻ ¹²", 1e-12))]
# beat 9: f = sum cos ( k! t ) / k^2 : D = pi sum k! / k^4
c3 = lambda p: (p[0] ** 3 - 3 * p[0] * p[1] ** 2); assert abs(D(c3, c3) - 3 * PI) < 1e-5
fac = math.factorial; R9 = [(str(m), N(sum(1 / k ** 2 for k in range(1, m + 1)), 3), N(PI * sum(fac(k) / k ** 4 for k in range(1, m + 1)), 2)) for m in (2, 4, 6, 8, 10)]


class AdvCalcE147Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 147

 MODE_LABEL = {
  0: {"zh": "誰的梯度最省", "en": "the most economical gradient"},
  1: {"zh": "一維：直線最省", "en": "one variable: the straight line"},
  2: {"zh": "定理 11.1：Dirichlet 原理", "en": "Theorem 11.1: Dirichlet's principle"},
  3: {"zh": "(11.2)：展開", "en": "(11.2): expand"},
  4: {"zh": "(11.3)：交叉項是零", "en": "(11.3): the cross term is zero"},
  5: {"zh": "所以最小，而且只有一個", "en": "so it is the minimum, and the only one"},
  6: {"zh": "先在小一點的區域上算", "en": "first on a smaller region"},
  7: {"zh": "最小值不一定達得到", "en": "a minimum may not be reached"},
  8: {"zh": "孤立點又出問題", "en": "an isolated point again"},
  9: {"zh": "連續還不夠", "en": "continuity is not enough"},
  10: {"zh": "兩種看法，同一個解", "en": "two views, one solution"},
 }

 def _b0(self):
  S = lambda r, t: (r * math.cos(t), r * math.sin(t), 0.7 * r * r * math.cos(2 * t)); from_ = (math.radians(-62), math.radians(32)); th = [2 * PI * k / 12 for k in range(13)]
  from manim_lessons.lessons.advcalc.space import iso
  w = self._win([[iso(S(1, t), from_) for t in th]], FIG[0], FIG[1], 3.0, 1.70)
  return self._page(self._mesh(w, S, [0.25, 0.5, 0.75], th, DIM, 1.2, 40, from_) + [self._space(w, [S(1, 2 * PI * k / 80) for k in range(81)], ACCENT_B, 3, from_)],
   [("∂ U   :   f", ACCENT_B), ("u   =   x ² − y ²", DIM)],
   ("調和的那一個最小", "the harmonic one is smallest"),
   ("固定邊界上的值，裡面有很多種填法。對每一種算梯度平方的積分，記作 D [ w , w ]：哪一個最小？",
    "fix the values on the boundary; there are many ways to fill the inside. For each one integrate the squared gradient and call it D [ w , w ]. Which is smallest?",
    "右表在單位圓盤上，四個函數在圓周上完全相同。只有第一個調和，最後一欄是比它多出來的量",
    "the table has four functions on the unit disc with the same values on the circle. Only the first is harmonic; the last column is the excess over it"),
   grid=(("w", "D [ w , w ]", "D [ w , w ] − D [ u , u ]"), tab(R0, False)), xs=(1.70, 3.60, 5.25), w=(1.9, 1.3, 1.6))

 def _b1(self):
  at = self._graph(0, 1, 0, 1.05); f = [self._axis(at, 0, 1)] + [self._plot(at, g, 0, 1, c, s) for g, c, s in ((lambda x: x * x, ACCENT_B, 2), (lambda x: x ** 3, ACCENT_B, 2), (lambda x: math.sin(PI * x / 2), ACCENT_B, 2), (lambda x: x, ACCENT_A, 3.2))]
  return self._page(f + [self._dot(at(0, 0), WARN, 0.07), self._dot(at(1, 1), WARN, 0.07)], [("w ( 0 ) = 0 , w ( 1 ) = 1", WARN), ("w   =   x", ACCENT_A)],
   ("直線的積分最小", "the line has the least"),
   ("先看一個變數：兩端的值固定，把斜率的平方積分。平均斜率一定是 1，起伏越多，平方的積分越大，所以直線最小",
    "first one variable: fix both end values and integrate the squared slope. The average slope is always 1, and variation only adds to the integral of the square, so the line wins",
    "直線正是一維的調和函數。這個例子是我們加的",
    "and lines are exactly the harmonic functions of one variable. This example is ours"),
   grid=(("w", "∫ ( w ′ ) ² d x"), tab(R1, False)), xs=(2.10, 4.70), w=2.2)

 def _b2(self):
  f = [self._poly(self._fig(-1.3, -1, 1.3, 1), [(1.15 * math.cos(t) + 0.12 * math.cos(2 * t), 0.85 * math.sin(t) + 0.08 * math.sin(3 * t)) for t in [2 * PI * k / 60 for k in range(60)]], ACCENT_B, 3)]
  f += [self._sym(0.15, "Δ u   =   0", ACCENT_A, 18, x=FIG[0], w=1.6)]
  return self._page(f, [("∂ U   :   w = u", ACCENT_B), ("U   :   Δ u = 0", ACCENT_A)],
   ("等號只在 w = u", "equality only for w = u"),
   ("定理 11.1：u 在 U 裡調和，在閉包的附近可微。w 在邊界上跟 u 相同，那麼 D [ u , u ] ≤ D [ w , w ]",
    "Theorem 11.1: let u be harmonic in U and differentiable in a neighbourhood of the closure. If w equals u on the boundary, then D [ u , u ] ≤ D [ w , w ]",
    "而且等號成立的時候，w 就是 u。這就是 Dirichlet 原理",
    "and if equality holds, then w is u itself. This is Dirichlet's principle"),
   rows=[("D [ u , v ]   =   ∫ ₍ U ₎ ( grad u , grad v )", INK), ("D [ u , u ]   ≤   D [ w , w ]", ACCENT_A), ("=      ⇔      w   =   u", ACCENT_B)])

 def _b3(self):
  at = self._graph(-1.1, 1.1, 0, 14); f = [self._axis(at, -1.1, 1.1), self._plot(at, lambda t: DU + t * t * DV, -1.1, 1.1, ACCENT_A, 3), self._dot(at(0, DU), WARN, 0.075)]
  return self._page(f, [("D [ u + t v , u + t v ]", ACCENT_A), ("t   =   0", WARN)],
   ("兩欄相同，谷底在 t = 0", "equal columns, lowest at t = 0"),
   ("寫 w = u + v，那麼 v 在邊界上是零。把平方展開，得到三項：u 的、v 的，和兩倍的交叉項 D [ u , v ]",
    "write w = u + v, so v vanishes on the boundary. Expand the square into three terms: one for u, one for v, and twice the cross term D [ u , v ]",
    "右表 v = 1 − r ²，乘上不同的 t。最右一欄沒有放交叉項，卻跟直接積分相同",
    "the table takes v = 1 − r ² times various t. The last column leaves out the cross term, and still agrees with direct integration"),
   grid=(("t", "D [ u + t v , u + t v ]", "D [ u , u ] + t ² D [ v , v ]"), tab(R3)), xs=(1.20, 3.05, 5.15), w=(0.6, 1.9, 2.0))

 def _b4(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("D [ u , v ]", INK), ("∫ ₍ ∂U ₎ v * d u − ∫ ₍ U ₎ v Δ u", ACCENT_B), ("0 − 0", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("∂ U   :   v = 0", ACCENT_B), ("U   :   Δ u = 0", ACCENT_A)],
   ("最後一列的 v 在邊界不是零", "the last v is not 0 on the circle"),
   ("用第二節的 Green 公式，交叉項等於邊界上的一項減去裡面的一項。邊界上 v 是零，裡面 Δ u 是零，所以兩項都沒有了",
    "by Green's formula of section 2 the cross term is a boundary term minus an inside term. On the boundary v is zero, inside Δ u is zero, so both vanish",
    "右表 u = x ² − y ²，兩欄分別積分。最後一列取 v = u，在圓周上不是零，交叉項就不會消失",
    "the table has u = x ² − y ², each column integrated separately. The last row takes v = u, which is not zero on the circle, and the cross term stays"),
   grid=(("v", "D [ u , v ]", "∫ v * d u − ∫ v Δ u"), tab(R4)), xs=(1.50, 3.25, 5.10), w=(1.6, 1.3, 1.9))

 def _b5(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("D [ v , v ]   =   0", INK), ("grad v   =   0", ACCENT_B), ("v   =   0", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("w   =   u + v", INK), ("∂ U   :   v = 0", ACCENT_B)],
   ("多出來的就是 D [ v , v ]", "the excess is D [ v , v ]"),
   ("所以 w 的積分，等於 u 的積分加上 v 的積分。後者是平方的積分，不會是負的，因此 u 最小",
    "so the integral of w equals that of u plus that of v. The latter is an integral of squares and never negative; hence u is the minimum",
    "相等的時候，v 的梯度處處是零，v 在每一塊上是常數；而邊界上 v 是零，所以 v 就是零",
    "when they are equal, the gradient of v is zero everywhere and v is constant on each piece; it is zero on the boundary, so v is zero"),
   rows=[("D [ w , w ]   =   D [ u , u ] + D [ v , v ]", ACCENT_A), ("D [ v , v ]   ≥   0", INK), ("D [ v , v ] = 0      ⇒      w = u", ACCENT_B)])

 def _b6(self):
  w = self._fig(-1.1, -1.05, 1.1, 1.05); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._arc(w, 0, 2 * PI, ACCENT_A, 2.4, r=0.8)]
  return self._page(f, [("U", ACCENT_B), ("U ᵃ", ACCENT_A)],
   ("交叉項慢慢消失", "the cross term dies out"),
   ("如果 u 的導數只在裡面有，就先在小一點的區域上算，再讓它慢慢放大到 U。邊界那一項會趨近零",
    "if the derivatives of u are only available inside, compute on a slightly smaller region and let it grow to U. The boundary term then tends to zero",
    "右表在半徑 1 − a 的圓盤上，算 u = x ² − y ² 和 v = u ( 1 − r ² ) 的交叉項，a 越小越接近零",
    "the table uses the disc of radius 1 − a and the cross term of u = x ² − y ² with v = u ( 1 − r ² ). It tends to zero with a"),
   grid=(("a", "D [ u , v ]   :   r < 1 − a"), tab(R6)), xs=(2.00, 4.50), w=2.4)

 def _b7(self):
  at = self._graph(-1, 1, -1.05, 1.05); f = [self._axis(at, -1, 1)] + [self._plot(at, lambda x: math.atan(x / e) / math.atan(1 / e), -1, 1, c, s, 200) for e, c, s in ((1.0, DIM, 2), (0.1, ACCENT_B, 2.4), (0.01, ACCENT_A, 3))]
  return self._page(f + [self._dot(at(-1, -1), WARN, 0.07), self._dot(at(1, 1), WARN, 0.07)], [("w ( ± 1 ) = ± 1", WARN), ("e = 0.1", ACCENT_B), ("e = 0.01", ACCENT_A)],
   ("趨近零，卻達不到零", "it tends to 0, never reaching it"),
   ("能不能反過來，直接取積分最小的函數當作答案？要小心，最小值不一定存在。這裡改成 ( x w ′ ) ² 的積分，兩端固定",
    "can we reverse this and define the solution as the function with the least integral? Careful: a minimum need not exist. Here we integrate ( x w ′ ) ² with fixed ends",
    "右表的積分可以任意接近零，可是等於零就要 w 是常數，跟兩端的值矛盾。這是 Weierstrass 的例子，書上沒有",
    "the integral can be as near zero as we like, but zero would force w to be constant, against the end values. This example is due to Weierstrass and is not in the book"),
   grid=(("e", "∫ ( x w ′ ) ² d x"), tab(R7)), xs=(2.10, 4.60), w=2.2)

 def _b8(self):
  w = self._fig(-1.1, -1.05, 1.1, 1.05); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._arc(w, 0, 2 * PI, WARN, 2.6, r=0.12)]
  return self._page(f, [("f = 0", ACCENT_B), ("f = 1   ,   r = q", WARN)],
   ("一點的值不花力氣", "one point costs nothing"),
   ("前兩集說過，孤立的邊界點不能指定值。從積分看也一樣：小圓上取 1，大圓上取 0，讓小圓縮成一點",
    "two episodes ago we saw that no value can be prescribed at an isolated point. The integral says the same: take 1 on a small circle, 0 on the large one, and shrink the small one",
    "最小的積分是 2 π 除以 ln ( 1 / q )，慢慢趨近零。所以有洞的圓盤上，這個問題沒有最小值。例子是我們加的",
    "the least integral is 2 π over ln ( 1 / q ), slowly tending to zero. So on the disc without its centre the problem has no minimum. The example is ours"),
   grid=(("q", "D [ u , u ]"), tab(R8)), xs=(2.10, 4.60), w=2.0)

 def _b9(self):
  at = self._graph(0, 2 * PI, -1.5, 1.7); f = [self._axis(at, 0, 2 * PI), self._plot(at, lambda t: sum(math.cos(fac(k) * t) / k ** 2 for k in range(1, 6)), 0, 2 * PI, ACCENT_A, 1.8, 900)]
  return self._page(f, [("f   =   Σ cos ( k ! t ) / k ²", ACCENT_A)],
   ("中欄有界，右欄沒有上限", "the middle is bounded, the right is not"),
   ("定理假設 u 可微到邊界附近。如果邊界值只有連續，調和的解還是存在，可是積分可能是無限大，比較大小就沒有意義",
    "the theorem assumes that u is differentiable up to the boundary. If f is only continuous, the harmonic solution still exists, but its integral may be infinite, and there is nothing to compare",
    "右表在單位圓上加到第 m 項：中欄是係數的和，右欄是 D [ u , u ]。這是 Hadamard 的例子，書上沒有",
    "the table sums m terms on the unit circle: the middle column is the sum of the coefficients, the right one is D [ u , u ]. This example is due to Hadamard and is not in the book"),
   grid=(("m", "Σ 1 / k ²", "D [ u , u ]"), tab(R9)), xs=(1.60, 3.45, 5.30), w=1.6)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("Δ u   =   0", ACCENT_A), ("∂ U   :   u = f", INK), ("min   D [ w , w ]", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("11.1", ACCENT_A), ("D [ u , v ] = 0", INK)],
   ("方程式和最小值", "an equation and a minimum"),
   ("整理一下：邊界值固定時，調和函數的梯度平方積分最小，而且是唯一的。理由是交叉項由 Green 公式變成零",
    "to sum up: for given boundary values the harmonic function has the least integral of the squared gradient, and it is the only one. The reason is that Green's formula kills the cross term",
    "這個積分在物理上常常是能量。下一集就看電場、熱和流體，同一條方程式怎麼出現在三個地方",
    "in physics this integral is often an energy. The next episode looks at electric fields, heat and fluids, and how one equation appears in all three"),
   rows=[("D [ w , w ] = D [ u , u ] + D [ v , v ]", ACCENT_A), ("Δ u = 0   ⇔   D [ u , v ] = 0", INK), ("∂ U   :   v = 0", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE147ZH, AdvCalcE147EN = make(AdvCalcE147Base, "147", prefix="AdvCalcE")

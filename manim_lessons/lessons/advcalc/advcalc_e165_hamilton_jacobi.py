"""advcalc E165 -- chapter 13, section 15, second part (book pp. 562 - 567).

Generating functions, the Hamilton - Jacobi equation, and the three examples:
central forces, the oscillator, two fixed centres. End of the book.

Misprints: p. 564 the lower limit 0 (the turning point is needed); p. 565 arccos
with lower limit 0, and a sign; p. 567 eta^2 - 1 for 1 - eta^2, beta = B - A,
and the factor 2 m in front of alpha xi + beta eta. Ours: all numbers.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, flow
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

def jac(F, a, b, h=1e-5):
 x = [(u - v) / 2 / h for u, v in zip(F(a + h, b), F(a - h, b))]; y = [(u - v) / 2 / h for u, v in zip(F(a, b + h), F(a, b - h))]; return x[0] * y[1] - x[1] * y[0]
# beat 0: V = q P + q^2 P / 4 : p = P + q P / 2 , Q = q + q^2 / 4
GEN = lambda Q, P: (2 * (math.sqrt(1 + Q) - 1), P * math.sqrt(1 + Q)); R0 = []
for Q, P in ((0.5, 1.0), (1.0, 1.0), (2.0, -1.0), (3.0, 0.5)): q, p = GEN(Q, P); assert abs(q + q * q / 4 - Q) < 1e-12 and abs(P + q * P / 2 - p) < 1e-12; j = jac(GEN, Q, P); assert abs(j - 1) < 1e-8; R0.append((V((Q, P)), V((q, p), ".4f"), N(j)))
# beat 1: free fall ; H = p^2 / 2 + q , V = - E t - ( 2 ( E - q ) )^(3/2) / 3
VF = lambda q, E, t: -E * t - (2 * (E - q)) ** 1.5 / 3; R1 = []
for q, E, t in ((0.0, 1.0, 0.0), (0.5, 1.0, 2.0), (-1.0, 0.5, 1.0), (1.0, 3.0, 5.0)): h = 1e-5; a = (VF(q, E, t + h) - VF(q, E, t - h)) / 2 / h; b = (VF(q + h, E, t) - VF(q - h, E, t)) / 2 / h; assert abs(a + b * b / 2 + q) < 1e-7; R1.append((V((q, E, t)), N(a), N(b * b / 2 + q), N(a + b * b / 2 + q)))
# beat 2: along a fall from q = 0 , p = 1 : Q = dV/dE = - t - sqrt( 2 ( E - q ) ) for p > 0 is constant
R2 = []
for t in (0.0, 0.25, 0.5, 0.75): s = flow(lambda s: (s[1], -1.0), (0.0, 1.0), t, 100) if t else (0.0, 1.0); E = s[1] ** 2 / 2 + s[0]; h = 1e-5; d = (VF(s[0], E + h, t) - VF(s[0], E - h, t)) / 2 / h; b = (VF(s[0] + h, E, t) - VF(s[0] - h, E, t)) / 2 / h; assert abs(d + 1) < 1e-6 and abs(b - s[1]) < 1e-6; R2.append((f"{t:g}", V(s, ".4g"), N(E), N(d)))
# beats 3, 4: oscillator ; m = 1 , k = 4 , E = 2 : amplitude 1 , frequency 2
def quad(f, a, b, n=2000): h = (b - a) / n; return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))
R3 = []
for q in (0.2, 0.5, 0.8): i = quad(lambda s: 1 / math.sqrt(1 - s * s), 0.0, q) / 2; assert abs(i - math.asin(q) / 2) < 1e-8; R3.append((f"{q:g}", N(i), N(math.asin(q) / 2), N(math.acos(q) / 2)))
R4 = []
for t in (0.25, 0.5, 1.0, 2.0): s = flow(lambda s: (s[1], -4 * s[0]), (0.0, 2.0), t, 2000); assert abs(s[0] - math.sin(2 * t)) < 1e-9; R4.append((f"{t:g}", N(s[0]), N(math.sin(2 * t)), N(s[1] ** 2 / 2 + 2 * s[0] ** 2)))
# beats 5, 6: U = - 1 / r , m = 1 , A = 1.2 , start at the nearest point r = 1
AK, EK = 1.2, 1.2 ** 2 / 2 - 1; KF = lambda s: (s[2], AK / s[0] ** 2, AK ** 2 / s[0] ** 3 - 1 / s[0] ** 2); g5 = lambda r: 2 * (EK + 1 / r) - (AK / r) ** 2
def qr(r, c): return quad(lambda u: 2 * c(1 + u * u) / math.sqrt(g5(1 + u * u) / u ** 2) if u > 1e-4 else 2 * c(1.0) / math.sqrt((g5(1 + 1e-6) - g5(1.0)) / 1e-6), 0.0, math.sqrt(r - 1))
R5, R6 = [], []
for t in (1.0, 2.0, 4.0, 6.0): s = flow(KF, (1.0, 0.0, 0.0), t, 4000); a, b = qr(s[0], lambda r: 1.0), qr(s[0], lambda r: AK / r ** 2); assert abs(a - t) < 1e-4 and abs(b - s[1]) < 1e-4, (a, t, b, s[1]); R5.append((f"{t:g}", N(s[0]), N(a))); R6.append((N(s[0]), N(s[1]), N(b)))
# beats 7 - 9: two centres at ( 1 , 0 ) and ( -1 , 0 )
AC, BC = -1.0, -0.6; AL, BE = AC + BC, BC - AC
def xe(x, y): a, b = math.hypot(x - 1, y), math.hypot(x + 1, y); return (a + b) / 2, (a - b) / 2
R7 = []
for x, y in ((0.0, 1.0), (1.0, 1.0), (2.0, 0.5), (-0.5, 2.0)): c, e = xe(x, y); u = AC / math.hypot(x - 1, y) + BC / math.hypot(x + 1, y); z = (AL * c + BE * e) / (c * c - e * e); w = (AL * c - BE * e) / (c * c - e * e); assert abs(x * x - c * c * e * e) < 1e-12 and abs(y * y - (c * c - 1) * (1 - e * e)) < 1e-12 and abs(u - z) < 1e-12; R7.append((V((x, y)), V((c, e), ".3f"), N(u), N(z), N(w)))
R8 = []
for c, e, p in ((1.5, 0.3, (0.5, 0.2, 0.0)), (2.0, -0.5, (0.0, 1.0, 0.5)), (1.2, 0.0, (1.0, -1.0, 1.0)), (3.0, 0.8, (0.3, 0.4, 2.0))):
 X = lambda c, e: (-c * e, math.sqrt((c * c - 1) * (1 - e * e))); h = 1e-6; dc, de = [tuple((u - v) / 2 / h for u, v in zip(X(*a), X(*b))) for a, b in (((c + h, e), (c - h, e)), ((c, e + h), (c, e - h)))]; x, r = X(c, e); Pc, Pe, Pt = p[0] * dc[0] + p[1] * dc[1], p[0] * de[0] + p[1] * de[1], p[2] * r; D = c * c - e * e
 k = sum(u * u for u in p) / 2 + AC / math.hypot(x - 1, r) + BC / math.hypot(x + 1, r); T = lambda s: ((c * c - 1) * Pc ** 2 + s * (1 - e * e) * Pe ** 2 + (1 / (c * c - 1) + 1 / (1 - e * e)) * Pt ** 2); z = (T(1) + 2 * (AL * c + BE * e)) / 2 / D; assert abs(k - z) < 1e-7; R8.append((V((c, e)), V(p), N(k), N(z)))
def TC(s): a, b = math.hypot(s[0] - 1, s[1]) ** 3, math.hypot(s[0] + 1, s[1]) ** 3; return (s[2], s[3], AC * (s[0] - 1) / a + BC * (s[0] + 1) / b, AC * s[1] / a + BC * s[1] / b)
ORB = [(0.0, 1.5, 0.9, 0.2)]
for _ in range(1200): ORB.append(flow(TC, ORB[-1], 0.02, 20))
def sep(s):
 x, y, u, v = s; c, e = xe(x, y); a, b = math.hypot(x - 1, y), math.hypot(x + 1, y); da, db = ((x - 1) * u + y * v) / a, ((x + 1) * u + y * v) / b; D = c * c - e * e; Pc, Pe = D / (c * c - 1) * (da + db) / 2, D / (1 - e * e) * (da - db) / 2; E = (u * u + v * v) / 2 + AC / a + BC / b
 return E, (c * c - 1) * Pc ** 2 + 2 * AL * c - 2 * E * c * c, -((1 - e * e) * Pe ** 2 + 2 * BE * e + 2 * E * e * e)
R9 = []
for t in (0, 4, 8, 16, 24): E, a, b = sep(ORB[50 * t]); assert abs(a - b) < 1e-5 and abs(a - sep(ORB[0])[1]) < 1e-4, (t, E, a, b); R9.append((f"{t}", V(ORB[50 * t][:2], ".2f"), N(E), N(a), N(b)))


class AdvCalcE165Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 165

 MODE_LABEL = {
  0: {"zh": "一個函數造出變換", "en": "one function gives the map"},
  1: {"zh": "(15.9)：Hamilton–Jacobi 方程式", "en": "(15.9): the Hamilton–Jacobi equation"},
  2: {"zh": "新座標都是常數", "en": "the new coordinates are constant"},
  3: {"zh": "例題 2：振盪器", "en": "example 2: the oscillator"},
  4: {"zh": "解出位置", "en": "solving for the position"},
  5: {"zh": "例題 1：中心力", "en": "example 1: central forces"},
  6: {"zh": "對 A 微分得到軌道", "en": "the orbit: differentiate by A"},
  7: {"zh": "例題 3：兩個固定的中心", "en": "example 3: two fixed centres"},
  8: {"zh": "橢圓座標裡的 H", "en": "H in elliptical coordinates"},
  9: {"zh": "多出來的守恆量", "en": "one more conserved quantity"},
  10: {"zh": "全書的最後", "en": "the end of the book"},
 }

 def _b0(self):
  X = FIG[0]; f = [self._sbox(X, 0.60, "V ( q , P )", WARN, 1.5), self._sbox(X - 0.95, -0.46, "( Q , P )", ACCENT_A, 1.2), self._sbox(X + 0.95, -0.46, "( q , p )", ACCENT_B, 1.2)] + self._arrow((X - 0.25, 0.34), (X - 0.80, -0.20), DIM) + self._arrow((X + 0.25, 0.34), (X + 0.80, -0.20), DIM) + self._arrow((X - 0.28, -0.46), (X + 0.28, -0.46), INK)
  return self._page(f, [("Q , P", ACCENT_A), ("q , p", ACCENT_B)],
   ("Jacobi 行列式是 1", "the Jacobian is 1"),
   ("拿一個函數 V，變數是舊的位置 q 和新的動量 P。對 q 微分當作 p，對 P 微分當作 Q，就得到一個正則變換",
    "take a function V of the old position q and the new momentum P. Call its derivative in q the old p and its derivative in P the new Q: this gives a canonical map",
    "右表 V = q P + q ² P / 4。一個函數就決定整個變換，不用另外檢查 Ω。書上把 Q、P 也寫成 q、p",
    "the table has V = q P + q ² P / 4. One function determines the whole map, and Ω needs no further check. The book writes q and p for Q and P too"),
   grid=(("( Q , P )", "( q , p )", "∂ ( q , p ) / ∂ ( Q , P )"), tab(R0)), xs=(1.45, 3.30, 5.20), w=(1.2, 1.8, 1.7))

 def _b1(self):
  w = self._win([((-1.3, -0.1), (1.3, 1.5))], FIG[0], FIG[1], 2.8, 1.7); f = []
  for c, s in ((-0.25, DIM), (-0.5, ACCENT_A), (-0.8, DIM), (-1.1, DIM)): f.append(self._path(w, [(-1.2 + 2.4 * k / 40, 1.45 - (1.5 * abs(c)) ** (2 / 3) - 0.12 * math.cos(1.3 * (-1.2 + 2.4 * k / 40))) for k in range(41)], s, 2.4 if s == ACCENT_A else 1.6))
  for k in range(5): x = -1.0 + 0.5 * k; f += self._vec(w, (x, 1.45 - 0.75 ** (2 / 3) - 0.12 * math.cos(1.3 * x)), (-0.045 * math.sin(1.3 * x) * 3, 0.33), ACCENT_B, 2.4)
  return self._page(f, [("V = c", ACCENT_A), ("p = ∂ V / ∂ q", ACCENT_B)],
   ("最後一欄都是零", "the last column is zero"),
   ("上一集說，要找讓新的 H 等於零的變換。用 V 來寫，這個條件就是一個偏微分方程",
    "the last episode asked for a map that makes the new H zero. Written in terms of V, this condition is one partial differential equation",
    "左圖是示意圖：動量垂直於 V 的等高面。右表是往上拋的球，H = p ² / 2 + q，V 可以直接寫出來",
    "the picture is a sketch: momentum is orthogonal to the level surfaces of V. The table takes a ball thrown upwards, H = p ² / 2 + q, where V is explicit"),
   grid=(("( q , E , t )", "∂ V / ∂ t", "H ( q , ∂ V / ∂ q )", "+"), tab(R1)), xs=(1.35, 2.90, 4.35, 5.60), w=(1.4, 1.1, 1.5, 1.0))

 def _b2(self):
  at = self._graph(0, 1, -0.05, 0.62); f = [self._axis(at, 0, 1), self._plot(at, lambda t: t - t * t / 2, 0, 1, ACCENT_A, 2.8)] + [self._dot(at(t, t - t * t / 2), WARN, 0.065) for t in (0, 0.25, 0.5, 0.75)]
  return self._page(f, [("q ( t )", ACCENT_A)],
   ("最後兩欄不變", "the last two columns stay"),
   ("新的 H 是零，所以新座標都不動。E 是新的動量，∂ V / ∂ E 是新的位置，兩個都是常數，運動就解開了",
    "the new H is zero, so the new coordinates do not move. E is the new momentum and ∂ V / ∂ E the new position: both are constant, and the motion is solved",
    "右表是同一顆球，從 q = 0、p = 1 出發。把 ∂ V / ∂ E = − 1 這個式子解出 q，就是 q = t − t ² / 2",
    "the table follows the ball from q = 0, p = 1. Solving ∂ V / ∂ E = − 1 for q gives q = t − t ² / 2"),
   grid=(("t", "( q , p )", "E", "∂ V / ∂ E"), tab(R2)), xs=(1.05, 2.60, 4.15, 5.50), w=(0.5, 1.7, 1.0, 1.1))

 def _b3(self):
  w = self._win([((-1.3, -1.1), (1.3, 1.1))], FIG[0], FIG[1], 2.5, 1.75); f = [self._path(w, [(math.cos(PI * k / 40), 0.95 * math.sin(PI * k / 40)) for k in range(81)], ACCENT_A, 2.4), self._seg(w, (-1.3, 0), (1.3, 0), DIM, 1.4), self._seg(w, (0, -1.1), (0, 1.1), DIM, 1.4)]
  for k in range(1, 12): x = 0.05 * k; f.append(self._seg(w, (x, 0), (x, 0.95 * math.sqrt(1 - x * x)), ACCENT_B, 1.8))
  return self._page(f, [("E = c", ACCENT_A), ("W ( q )", ACCENT_B)],
   ("積分是 arcsin", "the integral is arcsin"),
   ("H 跟時間無關，所以設 V = − E t + W，只剩一個變數的積分：W 就是左圖曲線底下的面積",
    "H does not contain time, so put V = − E t + W, and an integral in one variable remains: W is the area under the curve on the left",
    "右表 m = 1、k = 4、E = 2。書上從 0 開始積，卻寫成 − arccos。要從最遠的點開始積，才會是 − arccos",
    "the table has m = 1, k = 4, E = 2. The book integrates from 0 but writes − arccos; that belongs to an integral starting at the farthest point"),
   grid=(("q", "∂ W / ∂ E", "arcsin ( q ) / 2", "arccos ( q ) / 2"), tab(R3)), xs=(1.10, 2.55, 4.05, 5.55), w=(0.5, 1.1, 1.4, 1.4))

 def _b4(self):
  at = self._graph(0, 4, -1.15, 1.15); f = [self._axis(at, 0, 4), self._plot(at, lambda t: math.sin(2 * t), 0, 4, ACCENT_A, 2.8)]
  return self._page(f, [("q ( t )", ACCENT_A)],
   ("中間兩欄相同", "the middle columns agree"),
   ("新座標是常數，所以時間就是那個積分。反過來解，q 是時間的 sin 或 cos，差別只在從哪裡開始算時間",
    "the new coordinate is constant, so time is that integral. Solve it for q, and q is a sine or cosine of time; the two differ only in where time starts",
    "右表從 q = 0、p = 2 出發，真的解運動，再代公式，能量也不變。這題早就會解，這裡是用來練習方法",
    "the table solves the motion from q = 0, p = 2 and compares the formula; energy stays. We could solve this long ago: here it serves to practise the method"),
   grid=(("t", "q ( t )", "sin 2 t", "E"), tab(R4)), xs=(1.10, 2.60, 4.05, 5.45), w=(0.5, 1.1, 1.1, 1.1))

 def _orb(self):
  w = self._win([((-2.7, -1.75), (1.25, 1.75))], FIG[0], FIG[1], 2.5, 1.78); s = (1.0, 0.0, 0.0); P = [(1.0, 0.0)]
  for _ in range(151): s = flow(KF, s, 0.1, 20); P.append((s[0] * math.cos(s[1]), s[0] * math.sin(s[1])))
  return w, [self._path(w, P, ACCENT_A, 2.6), self._dot(self._pt(w, 0, 0), WARN, 0.085)]

 def _b5(self):
  w, f = self._orb()
  for r in (1.0, 1 / (-2 * EK) * 2 - 1): f.append(self._path(w, [(r * math.cos(a), r * math.sin(a)) for a in (PI * (0.72 + 0.56 * k / 30) if r > 1.5 else 2 * PI * k / 30 for k in range(31))], DIM, 1.4))
  return self._page(f, [("r ( t )", ACCENT_A), ("r ₍ 1 ₎ , r ₍ 2 ₎", DIM)],
   ("第三欄就是時間", "the third column is time"),
   ("用極座標，t 和 θ 都不出現在 H 裡，所以 V 是三個函數相加，只有 r 的部分要積分。對 E 微分，就得到時間",
    "in polar coordinates neither t nor θ occurs in H, so V is a sum of three functions, and only the part in r needs an integral. Its derivative in E gives the time",
    "右表 U = − 1 / r、A = 1.2，從最近點出發。書上從 r = 0 開始積，可是那裡根號裡是負的，要從最近點開始",
    "the table has U = − 1 / r, A = 1.2, starting at the nearest point. The book integrates from r = 0, where the root is of a negative number; start at the nearest point"),
   grid=(("t", "r ( t )", "∫ d s / √ …"), tab(R5)), xs=(1.45, 3.30, 5.15), w=1.3)

 def _b6(self):
  w, f = self._orb(); s = flow(KF, (1.0, 0.0, 0.0), 4.0, 2000); p = (s[0] * math.cos(s[1]), s[0] * math.sin(s[1]))
  return self._page(f + [self._seg(w, (0, 0), (1, 0), DIM, 1.8), self._seg(w, (0, 0), p, ACCENT_B, 2.4), self._arc(w, 0, s[1], ACCENT_B, 1.8, r=0.45, c=(0, 0))], [("θ", ACCENT_B), ("r", ACCENT_A)],
   ("最後兩欄相同", "the last two columns agree"),
   ("對另一個常數 A 微分，就直接得到軌道：角度是距離的積分，裡面沒有時間",
    "differentiate by the other constant A, and we get the orbit directly: the angle as an integral over the distance, with no time in it",
    "一個函數 V，對每個常數微分一次，就得到全部的答案。這跟第 6 節得到的，是同一個積分",
    "one function V, differentiated once by each constant, gives the whole answer. It is the same integral as in section 6"),
   grid=(("r", "θ ( t )", "∫ A d s / s ² √ …"), tab(R6)), xs=(1.45, 3.20, 5.15), w=(1.1, 1.1, 1.7))

 def _ell(self, w):
  f = []
  for c in (1.15, 1.5, 2.0): f.append(self._path(w, [(c * math.cos(PI * k / 40), math.sqrt(c * c - 1) * math.sin(PI * k / 40)) for k in range(81)], ACCENT_A, 1.6))
  for e in (0.3, 0.7):
   for s in (1, -1): f.append(self._path(w, [(s * e * math.cosh(u), math.sqrt(1 - e * e) * math.sinh(u)) for u in (-1.25 + 2.5 * k / 40 for k in range(41))], ACCENT_B, 1.6))
  return f + [self._dot(self._pt(w, x, 0), WARN, 0.08) for x in (-1, 1)]

 def _b7(self):
  w = self._win([((-2.1, -1.75), (2.1, 1.75))], FIG[0], FIG[1], 2.5, 1.78)
  return self._page(self._ell(w), [("ξ = c", ACCENT_A), ("η = c", ACCENT_B), ("A , B", WARN)],
   ("中間兩欄相同，右欄不同", "the last column is different"),
   ("粒子被兩個固定的點吸引。用到兩點距離的和與差當座標，等值線是橢圓和雙曲線，位能就變得很整齊",
    "two fixed points attract a particle. Take half the sum and difference of the distances as coordinates: level curves are ellipses and hyperbolas, and U becomes tidy",
    "右表 A = − 1、B = − 0.6。書上寫 β = A − B，應該是 B − A；最後一欄照書上的符號，就對不起來",
    "the table has A = − 1, B = − 0.6. The book writes β = A − B, but it should be B − A; the last column follows the printed sign and fails"),
   grid=(("( x , y )", "( ξ , η )", "U", "β = B − A", "β = A − B"), tab(R7)), xs=(1.05, 2.30, 3.55, 4.65, 5.75), w=(0.9, 1.35, 0.9, 1.0, 1.0))

 def _b8(self):
  w = self._win([((-2.1, -1.75), (2.1, 1.75))], FIG[0], FIG[1], 2.5, 1.78); c, e = 1.5, -0.7; p = (1.05, math.sqrt(1.25 * 0.51)); f = self._ell(w)
  return self._page(f + [self._dot(self._pt(w, *p), INK, 0.06)] + self._vec(w, p, (0.55, 0.62), ACCENT_A, 3, 0.1) + self._vec(w, p, (-0.62, 0.30), ACCENT_B, 3, 0.1), [("P ₍ ξ ₎", ACCENT_A), ("P ₍ η ₎", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("繞 x 軸轉一圈，就是空間的座標 ξ、η、θ。算出度量，再寫出 H：除了前面的因子，ξ 和 η 是分開的",
    "turn about the x axis to get coordinates ξ, η, θ in space. Compute the metric and then H: apart from a common factor, ξ and η are separated",
    "567 頁的 H 有兩處印錯：η ² − 1 應該是 1 − η ²，而且最後的 α ξ + β η 前面少了 2 m",
    "on page 567 two things in H are wrong: η ² − 1 should be 1 − η ², and the last terms α ξ + β η lack a factor 2 m"),
   grid=(("( ξ , η )", "( p ₍ x ₎ , p ₍ ρ ₎ , p ₍ θ ₎ / ρ )", "H", "H ( ξ , η )"), tab(R8)), xs=(1.15, 2.90, 4.50, 5.60), w=(1.0, 1.9, 1.0, 1.0))

 def _b9(self):
  P = [s[:2] for s in ORB]; w = self._win([((min(x for x, y in P), min(y for x, y in P)), (max(x for x, y in P), max(y for x, y in P)))], FIG[0], FIG[1], 2.7, 1.72)
  return self._page([self._path(w, P, ACCENT_A, 1.8)] + [self._dot(self._pt(w, x, 0), WARN, 0.085) for x in (-1, 1)], [("x ( t )", ACCENT_A), ("A , B", WARN)],
   ("最後兩欄不變，而且相等", "the last two stay and agree"),
   ("把 W 寫成 ξ 的函數加 η 的函數，方程式就分成兩邊，兩邊都是同一個常數 γ。於是各自積分，問題就解開了",
    "write W as a function of ξ plus a function of η: the equation splits into two sides equal to one constant γ. Integrate each, and the problem is solved",
    "左圖的軌道看起來沒有規則。可是右表除了 E，從 ξ 算的 γ 和從 η 算的 γ 也都不變。這個檢查是我們加的",
    "the path looks irregular. Yet besides E, the value of γ from ξ and the one from η stay constant in the table. This check is ours"),
   grid=(("t", "( x , y )", "E", "γ ( ξ )", "γ ( η )"), tab(R9)), xs=(0.95, 2.05, 3.35, 4.50, 5.65), w=(0.4, 1.3, 1.0, 1.0, 1.0))

 def _b10(self):
  X = FIG[0]; L = (("V , W", DIM), ("d F", INK), ("∫", ACCENT_B), ("M", ACCENT_A), ("d ω", ACCENT_A), ("Δ", ACCENT_B), ("Ω , H", WARN)); f = []
  for k, (s, c) in enumerate(L): f.append(self._sbox(X - 1.20 + 0.80 * (k % 4) + (0.40 if k > 3 else 0), 0.42 if k < 4 else -0.38, s, c, 0.66))
  for k in range(3): f += self._arrow((X - 0.85 + 0.80 * k, 0.42), (X - 0.75 + 0.80 * k, 0.42), DIM)
  return self._page(f, [("1", DIM), ("13", WARN)],
   ("從向量空間到天體", "from vector spaces to planets"),
   ("整理一下：找一個函數 V 解 Hamilton–Jacobi 方程式，再對常數微分，運動就解開了。到這裡，全書講完了",
    "to sum up: find a function V that solves the Hamilton–Jacobi equation, differentiate by its constants, and the motion is solved. This is the end of the book",
    "我們從向量空間和微分出發，經過積分、流形、微分形式、位勢論，最後到力學，用的都是同一套語言",
    "we began with vector spaces and differentials, went through integration, manifolds, forms and potential theory, and ended with mechanics, all in one language"),
   rows=[("∂ V / ∂ t + H ( q , ∂ V / ∂ q , t )   =   0", ACCENT_A), ("∂ V / ∂ P   =   Q   =   c", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE165ZH, AdvCalcE165EN = make(AdvCalcE165Base, "165", prefix="AdvCalcE")

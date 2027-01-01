"""advcalc E146 -- chapter 12, section 10 (book pp. 495 - 499).

The derivatives of the solution of Dirichlet's problem extend to a regular
boundary (Theorem 10.1, proof by Ahlfors).

Three points in the book are changed here. In (10.6) the second term lacks the
factor - n. In (10.7) the sign must be + 2 / A, checked with u = height. And
(10.2) needs second derivatives of f: with f only continuously differentiable
the theorem fails, f = sum cos k t / ( k^2 ln k ) on the circle (beat 9, ours).
Ours too: every other function and number, and the corner in beat 1.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import circle, gauss, grad, lap, poisson
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

import numpy as np

PI = math.pi
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
# ── beat 1: a corner of opening 3 pi / 2, u = r^(2/3) sin ( 2 t / 3 ) 
def cor(p):
 r, t = math.hypot(*p), math.atan2(p[1], p[0]) % (2 * PI); return r ** (2 / 3) * math.sin(2 * t / 3)
R1 = []
for r in (1.0, 0.1, 0.01, 0.001):
 p = (r * math.cos(2.0), r * math.sin(2.0)); g = math.hypot(*grad(cor, p, r * 1e-4)); assert abs(g - 2 / 3 * r ** (-1 / 3)) < 1e-4 and abs(lap(cor, p, r * 1e-3)) * r < 1e-2; R1.append((f"{r:g}", N(cor(p)), N(g, 3)))
# ── the working example: the unit disc about ( 0 , 1 ), touching the line y = 0 at p = 0
# f = e^x cos y , so u = f ; minus 1 and x it vanishes at p with its first derivatives
U = lambda p: math.exp(p[0]) * math.cos(p[1]) - 1 - p[0]; rim = lambda t: (math.sin(t), 1 - math.cos(t)); assert abs(U((0, 0))) < 1e-12 and math.hypot(*grad(U, (0, 0))) < 1e-7
# beat 2: the boundary near p as a graph
R2 = [(f"{x:g}", N(1 - math.sqrt(1 - x * x), 5), N((1 - math.sqrt(1 - x * x)) / x ** 2)) for x in (0.1, 0.2, 0.4, 0.8)]
# beat 4: f against x^2 on the boundary
R4 = [(f"{t:g}", N(U(rim(t)), 5), N(U(rim(t)) / math.sin(t) ** 2)) for t in (0.1, 0.2, 0.4, -0.4)]
# beat 5: b = ln ( |x - z| / R ) , z = ( 0 , -R ) , R = 0.4 ; |u| <= A b in the disc
RR = 0.4; B = lambda p: math.log(math.hypot(p[0], p[1] + RR) / RR); T = [k / 500 for k in range(-1570, 1571) if k]; A = max(abs(U(rim(t))) / B(rim(t)) for t in T)
R5 = []
for p in ((0.0, 0.1), (0.3, 0.2), (0.0, 1.0), (-0.5, 0.5)):
 assert abs(U(p)) <= A * B(p); R5.append((f"( {p[0]:g} , {p[1]:g} )".replace("-", "− "), N(abs(U(p))), N(A * B(p))))
# beat 6: on the inner circle of radius 0.4 about ( 0 , 0.4 )
inn = lambda t: (RR * math.sin(t), RR * (1 - math.cos(t))); R6 = [(s, N(abs(U(inn(t))), 5), N(math.hypot(*inn(t)) ** 2, 5), N(abs(U(inn(t))) / math.hypot(*inn(t)) ** 2, 3)) for s, t in (("0.1", 0.1), ("0.5", 0.5), ("π / 2", PI / 2), ("π", PI))]
# beats 7, 8: (10.7) with the sign + , on circles and on a sphere
def nd(u, n, R):
 if n == 2: return 2 / (2 * PI) * circle(lambda y, _: (u(y) - u((0.0, 0.0))) / max(y[0] ** 2 + y[1] ** 2, 1e-30), R, (0.0, R), 4001)
 # in space: polar angle counted from p, so the singular point is an end point of the integral
 g = lambda t, q: (lambda y: (u(y) - u((0.0, 0.0, 0.0))) / sum(c * c for c in y) ** 1.5)((R * math.sin(t) * math.cos(q), R * math.sin(t) * math.sin(q), R * (1 - math.cos(t)))) * R * R * math.sin(t)
 return 2 / (4 * PI) * sum(gauss(lambda t: g(t, 2 * PI * k / 24), 0, PI) for k in range(24)) * 2 * PI / 24
R8 = []
for s, n, R, u, e in (("y", 2, 0.4, lambda p: p[1], 1.0), ("e ʸ cos x", 2, 0.4, lambda p: math.exp(p[1]) * math.cos(p[0]), 1.0), ("x ² − y ² − y", 2, 1.0, lambda p: p[0] ** 2 - p[1] ** 2 - p[1], -1.0), ("z + x ² − y ²", 3, 1.0, lambda p: p[2] + p[0] ** 2 - p[1] ** 2, 1.0)):
 v = nd(u, n, R); assert abs(v - e) < 3e-3, (s, v); R8.append((s, str(n), N(v, 2), N(-v, 2), N(e, 2)))
# second term of (10.6): numerical derivative of the kernel against both versions
ker = lambda x, y: poisson(x, y, 1.0); xx, yy = (0.3, 0.2), (math.cos(1.0), math.sin(1.0)); d2 = (xx[0] - yy[0]) ** 2 + (xx[1] - yy[1]) ** 2
T1 = -2 * xx[0] / (2 * PI * d2); T2 = (1 - 0.13) * (xx[0] - yy[0]) / (2 * PI * d2 ** 2); G1 = grad(lambda x: ker(x, yy), xx)[0]; assert abs(T1 - 2 * T2 - G1) < 1e-6 and abs(T1 + T2 - G1) > 1e-2
# beat 9: f = sum cos kt / ( k^2 ln k ) , k >= 2
def tang(m):
 k = np.arange(2, m + 1, dtype=float); return max(abs(float((np.sin(k * t) / (k * np.log(k))).sum())) for t in np.linspace(0.001, PI, 60))
def norml(m): k = np.arange(2, m + 1, dtype=float); return float((1 / (k * np.log(k))).sum())
R9 = [(s, N(tang(min(m, 10 ** 5)), 3), N(norml(m), 3)) for s, m in (("10 ²", 100), ("10 ⁴", 10 ** 4), ("10 ⁶", 10 ** 6), ("10 ⁷", 10 ** 7))]


class AdvCalcE146Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 146

 MODE_LABEL = {
  0: {"zh": "導數能不能到邊界", "en": "do derivatives reach the boundary?"},
  1: {"zh": "有角就不行", "en": "a corner spoils it"},
  2: {"zh": "把切平面放平", "en": "lay the tangent plane flat"},
  3: {"zh": "裡外各放一個球", "en": "a ball inside, a ball outside"},
  4: {"zh": "(10.2)：減掉線性的部分", "en": "(10.2): remove the linear part"},
  5: {"zh": "(10.4)：用 b 蓋住 u", "en": "(10.4): b covers u"},
  6: {"zh": "(10.5)：在內球面上是二次的", "en": "(10.5): quadratic on the inner sphere"},
  7: {"zh": "(10.6)：對 Poisson 公式微分", "en": "(10.6): differentiate Poisson"},
  8: {"zh": "(10.7)：法向導數的公式", "en": "(10.7): the normal derivative"},
  9: {"zh": "f 要有二階導數", "en": "f needs second derivatives"},
  10: {"zh": "Green 函數可以用了", "en": "Green's function is ready"},
 }

 def _geo(self, balls=True):
  w = self._fig(-1.25, -0.95, 1.25, 2.1); f = [self._seg(w, (-1.25, 0), (1.25, 0), DIM, 1.5), self._arc(w, 0, 2 * PI, ACCENT_B, 3, c=(0, 1))]
  if balls: f += [self._arc(w, 0, 2 * PI, ACCENT_A, 2.4, r=RR, c=(0, RR)), self._arc(w, 0, 2 * PI, DIM, 2.2, r=RR, c=(0, -RR)), self._dot(self._pt(w, 0, -RR), DIM, 0.045)]
  return w, f + [self._dot(self._pt(w, 0, 0), WARN, 0.075)]

 def _b0(self):
  w, f = self._geo(False); f += self._vec(w, (0, 0), (0, 0.7), ACCENT_A, 3) + self._vec(w, (0, 0), (0.7, 0), INK, 2.6)
  return self._page(f, [("∂ u / ∂ n", ACCENT_A), ("⟨ ξ , d u ⟩", INK), ("p", WARN)],
   ("沿邊界的方向已經知道", "along the boundary it is known"),
   ("上一集的解連續到邊界，可是 Green 函數的公式裡有 *d G，要在邊界上用導數。所以要問：導數也能延續到邊界嗎？",
    "the solution of the last episode is continuous up to the boundary. But the formulas with Green's function contain * d G on the boundary. So: do the derivatives extend as well?",
    "定理 10.1：邊界夠平滑、f 夠平滑，就可以；而且沿著邊界的方向，導數就是 f 的導數。證明來自 Ahlfors",
    "Theorem 10.1: yes, if the boundary and f are smooth enough, and along the boundary the derivative is that of f. The proof in the book is due to Ahlfors"),
   rows=[("x → p      ⇒      ∂ u / ∂ x ᶦ   →   a ₍ i ₎", ACCENT_A), ("ξ ∈ T ₍ p ₎ ( ∂ U )   :   ⟨ ξ , d u ⟩   =   ⟨ ξ , d f ⟩", INK)])

 def _b1(self):
  w = self._fig(-1.3, -1.25, 1.3, 1.25); f = [self._path(w, [(1, 0), (0, 0), (0, -1)], ACCENT_B, 3), self._arc(w, 0, 1.5 * PI, ACCENT_B, 2.4)]
  for c in (0.25, 0.5, 0.75):
   pts = [((c / math.sin(2 * t / 3)) ** 1.5, t) for t in [1.5 * PI * k / 200 for k in range(1, 200)]]; f.append(self._path(w, [(r * math.cos(t), r * math.sin(t)) for r, t in pts if r <= 1], ACCENT_A, 1.8))
  return self._page(f + [self._dot(self._pt(w, 0, 0), WARN, 0.08)], [("u = 0", ACCENT_B), ("u = r ²ᐟ ³ sin ( 2 θ / 3 )", ACCENT_A), ("p", WARN)],
   ("值到零，導數卻爆炸", "values go to 0, slopes explode"),
   ("先看邊界有角的例子。區域在 p 有一個往裡凹的直角，兩條邊上 u 都是零。u 連續到 p，可是梯度的長度趨近無限大",
    "first a boundary with a corner. The region has a right angle pointing inward at p, with u zero on both edges. Then u is continuous at p, yet its gradient tends to infinity there",
    "所以定理要求正則的邊界：每一點附近，邊界是平滑函數的圖形。這個例子是我們加的，右表沿著一條射線走到 p",
    "so the theorem asks for a regular boundary: near every point it is the graph of a smooth function. The example is ours; the table moves to p along a ray"),
   grid=(("r", "u", "‖ grad u ‖"), tab(R1)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b2(self):
  w, f = self._geo(False); f.append(self._path(w, [(x / 20, 0.5 * (x / 20) ** 2 * 1.9) for x in range(-18, 19)], ACCENT_A, 2))
  return self._page(f, [("x ⁿ   =   φ ( x ′ )", ACCENT_B), ("C ‖ x ′ ‖ ²", ACCENT_A), ("x ⁿ   =   0", DIM)],
   ("離開切平面是二次的", "it leaves the plane quadratically"),
   ("移動座標，讓 p 在原點、切平面是 xⁿ = 0。附近的邊界是一個函數 φ 的圖形，φ 在原點是零，一階導數也是零",
    "move the coordinates so that p is the origin and the tangent plane is xⁿ = 0. Nearby the boundary is the graph of a function φ which vanishes at 0 with its first derivatives",
    "所以 φ 的大小不超過 C 乘上距離平方。右表是我們的例子：圓心在 ( 0 , 1 ) 的單位圓盤",
    "so φ is at most C times the distance squared. The table shows our running example, the unit disc with centre ( 0 , 1 )"),
   grid=(("x", "φ ( x )", "φ ( x ) / x ²"), tab(R2)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b3(self):
  w, f = self._geo()
  return self._page(f, [("∂ U", ACCENT_B), ("B", ACCENT_A), ("z   =   − R", DIM), ("p", WARN)],
   ("兩個球在 p 相切", "the two balls touch at p"),
   ("因為邊界離開切平面很慢，半徑 R 夠小的時候，上面的球整個在 U 裡，下面的球整個在外面，兩個都在 p 相切",
    "since the boundary leaves the tangent plane slowly, for small R the upper ball lies inside U and the lower one outside, and both touch the plane at p",
    "外面的球用來蓋住 u，跟上一集一樣；裡面的球用來寫 Poisson 公式。取 R 小於 1 / 2C 就夠",
    "the outer ball serves to cover u, as in the last episode; the inner one carries the Poisson formula. It is enough to take R less than 1 / 2C"),
   rows=[("R   <   1 / 2 C", INK), ("B ₍ R ₎ ( 0 , R )   ⊂   U", ACCENT_A), ("B ₍ R ₎ ( 0 , − R )   ∩   U   =   ∅", DIM)])

 def _b4(self):
  w = self._fig(-0.95, -0.2, 0.95, 0.6); f = [self._seg(w, (-0.9, 0), (0.9, 0), DIM, 1.5), self._path(w, [(t / 20, U(rim(t / 20))) for t in range(-16, 17)], ACCENT_A, 3), self._path(w, [(t / 20, 0.6 * (t / 20) ** 2) for t in range(-18, 19)], DIM, 1.8), self._path(w, [(t / 20, -0.3 * (t / 20) ** 2) for t in range(-16, 17)], DIM, 1.8), self._dot(self._pt(w, 0, 0), WARN, 0.07)]
  return self._page(f, [("f", ACCENT_A), ("± c ‖ x ′ ‖ ²", DIM)],
   ("最後一欄有界", "the last column stays bounded"),
   ("從 u 減掉常數和一次的部分，它們本來就調和，不影響結果。剩下的 f 在 p 是零，沿邊界的導數也是零",
    "subtract the constant and the linear part of f; both are harmonic, so nothing is lost. What remains of f vanishes at p, and so do its derivatives along the boundary",
    "於是在 p 附近，| f | 不超過 c 乘上距離平方。右表 f = e ˣ cos y − 1 − x，在圓周上角度 t 的點",
    "so near p we have | f | at most c times the distance squared. The table has f = e ˣ cos y − 1 − x at the point of the circle with angle t"),
   grid=(("t", "f ( q )", "f ( q ) / x ²"), [(tuple(c.replace("-", "− ") for c in r), k) for r, k in tab(R4)]), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b5(self):
  w, f = self._geo()
  return self._page(f, [("| f |   ≤   A | b |   :   ∂ U", ACCENT_B), ("| u |   ≤   A | b |   :   U", ACCENT_A)],
   ("右欄一直比較大", "the right column is always larger"),
   ("用外面的球造 b，跟上一集一樣。在邊界上，| b | 至少也是距離平方的倍數，所以 | f | ≤ A | b |",
    "from the outer ball build b as before. On the boundary | b | is at least a multiple of the distance squared as well, so | f | ≤ A | b | there",
    "b 在 U 裡調和，由極大值原理，裡面也有 | u | ≤ A | b |。右表 R = 0.4，A 取邊界上最大的比值",
    "b is harmonic in U, so by the maximum principle | u | ≤ A | b | holds inside too. The table has R = 0.4, and A is the largest ratio found on the boundary"),
   grid=(("x", "| u ( x ) |", "A | b ( x ) |"), tab(R5)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b6(self):
  w, f = self._geo(); q = inn(1.9); f += [self._dot(self._pt(w, *q), INK, 0.065), self._seg(w, (0, 0), q, INK, 2.2)]
  return self._page(f, [("y ∈ S", INK), ("S = ∂ B", ACCENT_A), ("p", WARN)],
   ("最後一欄不會變大", "the last column does not grow"),
   ("兩個球在 p 相切，所以內球面上的點 y，離外球面的距離也是 ‖ y − p ‖ ² 的倍數。於是 | u ( y ) | ≤ L ‖ y − p ‖ ²",
    "the two balls touch at p, so a point y of the inner sphere is at a distance from the outer one of order ‖ y − p ‖ ². Hence | u ( y ) | ≤ L ‖ y − p ‖ ²",
    "這是整個證明的關鍵：下一步的積分裡，分母在 p 有奇點，這個二次的估計剛好壓得住它",
    "this is the key to the whole proof: the integrals of the next step have a singular denominator at p, and this quadratic bound is just enough to control it"),
   grid=(("t", "| u ( y ) |", "‖ y − p ‖ ²", "/"), tab(R6)), xs=(1.25, 2.75, 4.30, 5.70), w=1.3)

 def _b7(self):
  w = self._fig(-0.6, -0.12, 0.6, 0.9); f = [self._seg(w, (-0.6, 0), (0.6, 0), DIM, 1.5), self._arc(w, 0, 2 * PI, ACCENT_A, 3, r=RR, c=(0, RR)), self._dot(self._pt(w, 0, 0), WARN, 0.075), self._dot(self._pt(w, 0, 0.2), INK, 0.065)] + self._vec(w, (0, 0.2), (0, -0.13), INK, 2.4)
  return self._page(f, [("x   =   ( 0 , x ⁿ )", INK), ("S", ACCENT_A), ("p", WARN)],
   ("一項留下，一項消失", "one term stays, one disappears"),
   ("在內球上寫 Poisson 公式，對 x 微分，得到兩項。讓 x 沿著法線走到 p，第一項由二次的估計收斂",
    "write the Poisson formula on the inner ball and differentiate in x: two terms appear. Let x move to p along the normal. The first term converges by the quadratic bound",
    "第二項有因子 R ² − ‖ x + z ‖ ²，趨近零，所以消失。書上 (10.6) 的第二項漏了因子 − n，不影響結論",
    "the second has the factor R ² − ‖ x + z ‖ ², which tends to 0, and it disappears. In (10.6) the book leaves out a factor − n there, which does not affect the conclusion"),
   rows=[("− 2 ( x ᶦ + z ᶦ ) / A R   ·   ∫ u ( y ) d S / ‖ x − y ‖ ⁿ", ACCENT_A), ("− n ( R ² − ‖ x + z ‖ ² ) / A R   ·   ∫ u ( y ) ( x ᶦ − y ᶦ ) d S / ‖ x − y ‖ ⁿ ⁺ ²", DIM)])

 def _b8(self):
  w = self._fig(-1.25, -0.2, 1.25, 2.1); f = [self._seg(w, (-1.2, 0), (1.2, 0), DIM, 1.5), self._arc(w, 0, 2 * PI, ACCENT_B, 2.8, c=(0, 1))] + [self._seg(w, (0, 0), (math.sin(t), 1 - math.cos(t)), DIM, 1.1) for t in [0.5 + 0.48 * k for k in range(12)]] + self._vec(w, (0, 0), (0, 0.75), ACCENT_A, 3.2) + [self._dot(self._pt(w, 0, 0), WARN, 0.075)]
  return self._page(f, [("∂ u / ∂ n", ACCENT_A), ("y ∈ S", ACCENT_B), ("p", WARN)],
   ("正號才對", "the plus sign is right"),
   ("極限就是法向導數：把 u ( y ) − u ( p ) 除以距離的 n 次方，在內球面上積分，再乘 2 / A。換不同的 R，答案相同",
    "the limit is the normal derivative: divide u ( y ) − u ( p ) by the n-th power of the distance, integrate over the inner sphere, multiply by 2 / A. Any R gives the same",
    "書上 498 頁 (10.7) 的係數是 − 2 / A。用 u = y 一試就知道，往裡的導數是 1，所以應該是正的",
    "on page 498 the factor in (10.7) is − 2 / A. Trying u = y settles it: the derivative into the region is 1, so the sign must be plus"),
   grid=(("u", "n", "+ 2 / A", "− 2 / A", "∂ u / ∂ n"), tab(R8)), xs=(1.45, 2.65, 3.60, 4.70, 5.75), w=(1.6, 0.4, 0.9, 0.9, 1.0))

 def _b9(self):
  at = self._graph(-PI, PI, -0.8, 1.0); k = np.arange(2, 400, dtype=float); g = lambda t: float((np.cos(k * t) / (k * k * np.log(k))).sum()); f = [self._axis(at, -PI, PI), self._plot(at, g, -PI, PI, ACCENT_A, 3, 160), self._dot(at(0, g(0)), WARN, 0.07)]
  return self._page(f, [("f", ACCENT_A), ("p", WARN)],
   ("中欄有界，右欄沒有上限", "the middle is bounded, the right is not"),
   ("書上只假設 f 有連續的一階導數，可是 (10.2) 用到了二階。只有一階時，定理會失敗，例子是 f = Σ cos k t / ( k ² ln k )",
    "the book assumes only continuous first derivatives of f, but (10.2) uses second ones. With first derivatives alone the theorem fails, as for f = Σ cos k t / ( k ² ln k )",
    "右表在單位圓上加到 m 項：沿邊界的導數有界，f ′ 連續；在 t = 0 的法向導數卻慢慢發散。這個例子是我們加的",
    "the table sums m terms on the unit circle: the derivative along the boundary is bounded, f ′ is continuous, but the normal one at t = 0 slowly diverges. The example is ours"),
   grid=(("m", "max | f ′ |", "∂ u / ∂ r   :   t = 0"), tab(R9)), xs=(1.50, 3.25, 5.15), w=(0.9, 1.5, 1.9))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("| u | ≤ A | b | ≤ L ‖ y − p ‖ ²", ACCENT_B), ("∂ u / ∂ x ᶦ   →   a ₍ i ₎", ACCENT_A), ("* d G   :   ∂ U", INK)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("R   ,   L", DIM), ("p ∈ ∂ U", WARN)],
   ("第四節的公式都成立了", "the formulas of section 4 now hold"),
   ("整理一下：常數 R 和 L 可以對所有的 p 取相同的，所以收斂是均勻的，導數連續到邊界。Green 函數也就有了邊界上的導數",
    "to sum up: R and L can be chosen the same for all p, so the convergence is uniform and the derivatives are continuous up to the boundary. Green's function gets them too",
    "f 無限次可微的時候，各階導數都能延續。下一集換一個角度看同一個解：它讓梯度平方的積分最小",
    "if f has derivatives of all orders, so does u up to the boundary. The next episode looks at the same solution from another side: it minimizes the integral of the squared gradient"),
   rows=[("∂ u / ∂ x ᶦ   ∈   C ( U ∪ ∂ U )", ACCENT_A), ("u ( x )   =   ∫ ₍ U ₎ G Δ u + ∫ ₍ ∂U ₎ u * d G", INK), ("min   ∫ ‖ grad u ‖ ²   :   ?", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE146ZH, AdvCalcE146EN = make(AdvCalcE146Base, "146", prefix="AdvCalcE")

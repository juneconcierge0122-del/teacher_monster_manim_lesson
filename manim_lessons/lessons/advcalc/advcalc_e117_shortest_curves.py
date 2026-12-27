"""advcalc E117 -- chapter 9, section 9, second half (book pp. 400 bottom - 402).

The tangent vector of a curve, its norm in a chart, length (9.11), independence of
the parametrisation (9.12), corners, and the shortest curves in the plane and on
the sphere. Ends chapter 9. The exercise on p. 402 is not solved.

Ours: the curve (t - t^3/3, t^2) of length 4/3, the four reparametrisations, the
broken line, the bent and overshooting paths, the comparison with latitude circles.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX, der
from manim_lessons.lessons.advcalc.panel import FIG, frac, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt, iso, sph
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi


def quad(f, a=0.0, b=1.0, n=20000):
 """Midpoint rule; every integrand here is bounded and piecewise smooth."""
 h = (b - a) / n
 return h * sum(f(a + (k + 0.5) * h) for k in range(n))


vel = lambda C, t: der(lambda s: C(t + s))

# ── beats 0, 1: the parabola in two charts ──────────────────────────
PAR = lambda t: (t, t * t)
SPD = []
for t in (Q(0), Q(1, 2), Q(1), Q(2)):
 a, b = vel(PAR, t), vel(lambda s: (s, s * s - s * s), t); g = (1 + 4 * t * t, 2 * t, 1)
 assert a == (1, 2 * t) and b == (1, 0) and a[0] ** 2 + a[1] ** 2 == g[0] * b[0] ** 2 + 2 * g[1] * b[0] * b[1] + g[2] * b[1] ** 2; SPD.append((t, PAR(t), a, b, g[0]))

# ── beats 2 to 4: C = (t - t^3/3, t^2), speed 1 + t^2, length 4/3 ───
C = lambda t: (t - t ** 3 / 3, t * t)
for t in (Q(0), Q(1, 3), Q(1)): assert sum(c * c for c in vel(C, t)) == (1 + t * t) ** 2
LEN = Q(4, 3); L = lambda t: t + t ** 3 / 3; assert L(Q(1)) == LEN
POLY = [(n, sum(math.dist(C(k / n), C((k + 1) / n)) for k in range(n))) for n in (1, 2, 4, 8)]
assert all(a < b < 4 / 3 for (_, a), (_, b) in zip(POLY, POLY[1:])) and all(3.9 < (4 / 3 - a) / (4 / 3 - b) < 4.1 for (_, a), (_, b) in zip(POLY, POLY[1:]))
REP = []
for s, p, dp in (("τ", lambda x: x, lambda x: 1), ("τ ²", lambda x: x * x, lambda x: 2 * x), ("1 − τ", lambda x: 1 - x, lambda x: -1), ("4 τ ( 1 − τ )", lambda x: 4 * x * (1 - x), lambda x: 4 - 8 * x)):
 h = Q(1, 2); REP.append((s, p(h), abs(dp(h)) * (1 + p(h) ** 2), quad(lambda x: abs(dp(x)) * (1 + p(x) ** 2))))
assert [r[2] for r in REP] == [Q(5, 4), Q(17, 16), Q(5, 4), 0] and all(abs(a - b) < 1e-6 for a, b in zip([r[3] for r in REP], (4 / 3, 4 / 3, 4 / 3, 8 / 3)))
CUM = [(x, x * x, L(x * x)) for x in (Q(1, 4), Q(1, 2), Q(3, 4), Q(1))]
assert all(abs(quad(lambda y: 2 * y * (1 + y ** 4), 0, float(x)) - float(v)) < 1e-6 for x, _, v in CUM)

# ── beat 5: a broken line ───────────────────────────────────────────
KN = [(0, 0), (2, 0), (2, 1), (-2, -2)]; LEG = [math.dist(a, b) for a, b in zip(KN, KN[1:])]; assert LEG == [2, 1, 5]

# ── beats 6, 7: from 0 to (1, 0) along (t, k t (1 - t)) ─────────────
def bend(k):
 r = lambda t: t * math.sqrt(1 + (k * (1 - t)) ** 2)
 dr = lambda t: (1 + k * k * (1 - t) * (1 - 2 * t)) / math.sqrt(1 + (k * (1 - t)) ** 2)
 assert abs((r(0.3001) - r(0.2999)) / 2e-4 - dr(0.3)) < 1e-6
 return quad(lambda t: math.hypot(1, k * (1 - 2 * t))), quad(lambda t: abs(dr(t))), min(dr(j / 1000) for j in range(1001))
BND = [(k, *bend(k)) for k in (0, 1, 2, 4)]
assert all(a >= b - 1e-9 and b >= 1 - 1e-9 for _, a, b, _ in BND) and BND[1][3] > 0 > BND[3][3]

# ── beat 8: on the sphere, theta = pi t / 2 and phi = a sin(pi t) ───
SPH = [(a, quad(lambda t: math.hypot(PI / 2, math.sin(PI * t / 2) * a * PI * math.cos(PI * t)))) for a in (0, 0.5, 1, 2)]
assert abs(SPH[0][1] - PI / 2) < 1e-9 and all(x < y for (_, x), (_, y) in zip(SPH, SPH[1:]))

# ── beat 9: theta / theta_1 = 4 t - 3 t^2 passes 1 first at 1/3 ─────
H = lambda t: 4 * t - 3 * t * t
VAR = [(a, b, abs(H(b) - H(a))) for a, b in ((Q(0), Q(1, 3)), (Q(1, 3), Q(2, 3)), (Q(2, 3), Q(1)))]
assert [v for *_, v in VAR] == [1, Q(1, 3), Q(1, 3)] and H(Q(1, 3)) == H(Q(1)) == 1

# ── beat 10: a quarter turn along the latitude, or the great circle ─
LAT = []
for s, d in (("π / 6", 30), ("π / 4", 45), ("π / 3", 60), ("π / 2", 90)):
 t = math.radians(d); LAT.append((s, PI / 2 * math.sin(t), math.acos(math.cos(t) ** 2)))
assert all(a > b for _, a, b in LAT[:3]) and abs(LAT[3][1] - LAT[3][2]) < 1e-12


class AdvCalcE117Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 117

 MODE_LABEL = {
  0: {"zh": "曲線的切向量", "en": "the tangent vector of a curve"},
  1: {"zh": "有了度量，速度才有大小", "en": "a metric gives the velocity a size"},
  2: {"zh": "(9.11)：曲線的長度", "en": "(9.11): the length of a curve"},
  3: {"zh": "走快走慢，長度一樣", "en": "fast or slow, the same length"},
  4: {"zh": "(9.12)：變數變換", "en": "(9.12): change of variable"},
  5: {"zh": "有轉角也可以", "en": "corners are allowed"},
  6: {"zh": "平面：丟掉轉的那一份", "en": "the plane: drop the turning part"},
  7: {"zh": "什麼時候剛好相等", "en": "when equality holds"},
  8: {"zh": "球面：從北極出發", "en": "the sphere: starting at the north pole"},
  9: {"zh": "第一次走到那個緯度", "en": "the first time at that latitude"},
  10: {"zh": "最短的是大圓", "en": "the shortest is a great circle"},
 }

 def _cv(self, w, f, col, sw=2.8, a=0.0, b=1.0, n=60):
  return self._path(w, [f(a + (b - a) * k / n) for k in range(n + 1)], col, sw)

 def _b0(self):
  w = self._win([((-0.3, -0.2), (3.0, 5.2))], FIG[0], FIG[1], 3.2, 1.75); f = [self._cv(w, PAR, ACCENT_B, 2.8, -0.3, 2.25)]
  for t in (0.0, 1.0, 1.8): f += self._vec(w, PAR(t), (0.5, t), ACCENT_A, 3.0) + [self._dot(self._pt(w, *PAR(t)), INK, 0.05)]
  return self._page(f, [("C   :   I   →   M", INK), ("C ( t )   =   ( t , t ² )", ACCENT_B), ("C ′ ( t )   =   ( 1 , 2 t )", ACCENT_A)],
   ("在卡上，就是每個座標各自微分", "in a chart, differentiate each coordinate"),
   ("曲線是從區間到流形的映射。區間上只有一個座標場 ∂/∂t，切映射把它送過去，就是曲線的切向量",
    "a curve is a map from an interval to the manifold. The interval has one field, ∂ / ∂ t, and the tangent map sends it to the tangent vector",
    "這個定義不需要座標，也不需要長度。圖上的箭頭縮短了一半，數字是我們取的例子",
    "the definition needs neither coordinates nor lengths. Arrows are drawn at half their length, and the example is ours"),
   grid=(("t", "C ( t )", "C ′ ( t )"), tab([(frac(t), vec(p), vec(a)) for t, p, a, *_ in SPD])))

 def _b1(self):
  a, b = self._two(((-0.2, -0.3), (2.2, 4.6)), ((-0.2, -1.2), (2.2, 1.2))); f = self._cross(a, -0.2, 2.2, -0.3, 4.6) + self._cross(b, -0.2, 2.2, -1.2, 1.2)
  f += [self._cv(a, PAR, ACCENT_B, 2.8, 0, 2.1), self._seg(b, (0, 0), (2.1, 0), ACCENT_A, 3.2)] + [self._dot(self._pt(w, *p), WARN, 0.05) for w, q in ((a, PAR), (b, lambda t: (t, 0))) for p in map(q, (0, 0.5, 1, 1.5, 2))]
  f += self._tags("( x , y )", ACCENT_B, "( u , v )", ACCENT_A)
  return self._page(f, [("g   =   d x ²  +  d y ²", ACCENT_B), ("g   =   ( 1 + 4 u ² ) d u ²", ACCENT_A), ("+  4 u d u d v  +  d v ²", ACCENT_A)],
   ("最後一欄：兩張卡算的一樣", "last column: both charts agree"),
   ("向量有了內積，就有大小，這是曲線的速率。用任何一張卡的 g 去算，答案都相同",
    "with a scalar product a vector has a size, the speed of the curve, and the g of any chart gives the same answer",
    "用前兩集的卡 v = y − x ²，拋物線變成一條直的座標線，速度永遠是 ( 1 , 0 )，速率卻不是 1",
    "in our earlier chart v = y − x ² the parabola becomes a straight coordinate line with velocity ( 1 , 0 ), yet its speed is not 1"),
   grid=(("t", "( x ′ , y ′ )", "( u ′ , v ′ )", "‖ C ′ ‖ ²"), tab([(frac(t), vec(a), vec(b), frac(g)) for t, _, a, b, g in SPD])))

 def _b2(self):
  w = self._fig(-0.05, -0.05, 0.95, 1.05); f = [self._cv(w, C, ACCENT_B, 3.2), self._path(w, [C(k / 2) for k in range(3)], WARN, 2.0), self._path(w, [C(k / 1) for k in range(2)], DIM, 1.8)] + [self._dot(self._pt(w, *C(k / 2)), INK, 0.05) for k in range(3)]
  return self._page(f, [("C ( t )   =   ( t − t ³ / 3 , t ² )", ACCENT_B), ("‖ C ′ ( t ) ‖   =   1 + t ²", INK), ("1  +  1 / 3   =   4 / 3", ACCENT_A)],
   ("折線越細，越接近 4 / 3", "finer polygons approach 4 / 3"),
   ("把速率對時間積分，就是曲線的長度。只要速率可以積分就有定義，例如時間和速率都有界的時候",
    "the integral of the speed over time is the length of the curve, defined whenever the speed can be integrated",
    "右表是另一種量法：在曲線上取 n + 1 點，連成折線。這個例子的速率剛好是多項式，是我們挑的",
    "the table measures differently: join n + 1 points of the curve by segments. We chose a curve whose speed is a polynomial"),
   grid=(("n", "Σ", "4 / 3  −  Σ"), tab([(str(n), f"{s:.5f}", f"{4 / 3 - s:.5f}") for n, s in POLY])), w=1.6)

 def _b3(self):
  a, b = self._two(((-0.05, -0.05), (0.75, 1.05)), ((-0.05, -0.05), (0.75, 1.05))); f = [self._cv(w, C, ACCENT_B, 2.4) for w in (a, b)]
  f += [self._dot(self._pt(a, *C(k / 6)), ACCENT_A, 0.05) for k in range(7)] + [self._dot(self._pt(b, *C((k / 6) ** 2)), WARN, 0.05) for k in range(7)] + self._tags("t   =   τ", ACCENT_A, "t   =   τ ²", WARN)
  return self._page(f, [("C ₁   =   C ∘ φ", INK), ("t   =   φ ( τ )", INK), ("τ   =   1 / 2", DIM)],
   ("紅色那一列走過去又走回來", "the red row goes there and back"),
   ("同一條路，換一個時鐘來走。圖上每隔同樣的時間點一點：右邊起步慢，後來快，路還是同一條",
    "the same road with another clock. Dots mark equal times: on the right the start is slow and the end fast, but the road is the same",
    "只要 φ 是一對一，長度就一樣，倒著走也可以。不是一對一，同一段路會重複算",
    "as long as φ is one-to-one the length is the same, even backwards. If it is not, parts of the road are counted twice"),
   grid=(("φ ( τ )", "t", "‖ C ₁ ′ ( τ ) ‖", "∫ ‖ C ₁ ′ ‖"), [((s, frac(p), frac(v), "4 / 3" if n < 2 else "8 / 3"), ACCENT_B if n < 2 else WARN) for s, p, v, n in REP]), xs=(1.40, 2.75, 4.05, 5.50), w=1.42)

 def _b4(self):
  f = []
  for cx, h, col, top in ((LX, lambda x: 1 + x * x, ACCENT_A, "‖ C ′ ‖"), (RX, lambda x: 2 * x * (1 + x ** 4), WARN, "‖ C ₁ ′ ‖")):
   at = self._graph(0, 1, 0, 4, cx=cx, cy=FIG[1], w=1.35, h=1.6)
   f += [self._axis(at, 0, 1), self._plot(at, h, 0, 1, col)] + [self._curve([at(x, 0), at(x, h(x))], col, sw=1.1) for x in [k / 24 for k in range(25)] if h(x) > 0.02]
   f.append(self._top(top, col, x=cx, w=1.2))
  return self._page(f, [("t   =   τ ²", INK), ("d t / d τ   =   2 τ", INK), ("‖ C ′ ‖   =   1 + t ²", ACCENT_A), ("‖ C ₁ ′ ‖   =   2 τ ( 1 + τ ⁴ )", WARN)],
   ("走到同一點，面積相同", "the same area up to the same point"),
   ("連鎖律：換了時鐘，切向量乘上 dt/dτ，速率乘上它的絕對值，這是 (9.12)",
    "by the chain rule another clock multiplies the tangent vector by d t / d τ and the speed by its absolute value: this is (9.12)",
    "積分的變數變換剛好也乘上同一個絕對值，所以兩塊面積相等。長度是路的性質，不是走法的",
    "change of variable in an integral brings in the same absolute value, so the areas agree. Length belongs to the road, not the walk"),
   grid=(("τ", "t   =   τ ²", "∫ ‖ C ′ ‖  d t", "∫ ‖ C ₁ ′ ‖  d τ"), tab([(frac(x), frac(t), f"{float(v):.5f}", f"{quad(lambda y: 2 * y * (1 + y ** 4), 0, float(x)):.5f}") for x, t, v in CUM])), xs=(1.25, 2.35, 3.80, 5.45), w=1.5)

 def _b5(self):
  w = self._fig(-2.2, -2.2, 2.3, 1.2); f = [self._path(w, KN[k:k + 2], c, 3.2) for k, c in enumerate((ACCENT_A, ACCENT_B, WARN))] + [self._dot(self._pt(w, *p), INK, 0.055) for p in KN]
  return self._page(f, [("I   =   I ₁ ∪ I ₂ ∪ I ₃", INK), ("[ 0 , 1 ] ,  [ 1 , 2 ] ,  [ 2 , 3 ]", DIM), ("2 + 1 + 5   =   8", INK)],
   ("速率在轉角跳了兩次", "the speed jumps at two corners"),
   ("曲線可以有有限個轉角：每一段都是可微曲線的一部分，接起來連續就好，這叫分段可微",
    "a curve may have finitely many corners: each piece is part of a differentiable curve, and together they are continuous",
    "在轉角上速度沒有定義，速率會跳。但只有有限個點，不影響積分，所以長度還是有定義",
    "at a corner the velocity is undefined and the speed jumps. Finitely many points do not affect the integral, so the length exists"),
   grid=(("I ₍ j ₎", "C ′", "‖ C ′ ‖", "∫"), [((i, vec((b[0] - a[0], b[1] - a[1])), f"{l:g}", f"{l:g}"), c) for i, a, b, l, c in zip(("[ 0 , 1 ]", "[ 1 , 2 ]", "[ 2 , 3 ]"), KN, KN[1:], LEG, (ACCENT_A, ACCENT_B, WARN))]))

 def _b6(self):
  w = self._fig(-0.05, -0.05, 1.1, 0.62); K = lambda k: (lambda t: (t, k * t * (1 - t))); c = K(2); t = 0.36; p, v = c(t), (1, 2 * (1 - 2 * t)); r = math.hypot(*p); e = (p[0] / r, p[1] / r); a = v[0] * e[0] + v[1] * e[1]; h = 0.30
  f = [self._cv(w, c, ACCENT_B, 2.8), self._seg(w, (0, 0), (1, 0), DIM, 2.0), self._dot(self._pt(w, 0, 0), INK, 0.055), self._dot(self._pt(w, 1, 0), INK, 0.055), self._seg(w, (0, 0), p, DIM, 1.4)]
  q = (p[0] + h * a * e[0], p[1] + h * a * e[1]); f += self._vec(w, p, (h * a * e[0], h * a * e[1]), ACCENT_A, 3.0) + self._vec(w, q, (p[0] + h * v[0] - q[0], p[1] + h * v[1] - q[1]), WARN, 2.6, 0.08) + self._vec(w, p, (h * v[0], h * v[1]), INK, 2.2)
  return self._page(f, [("‖ C ′ ‖ ²", INK), ("=   r ′ ²  +  ( r θ ′ ) ²", INK), ("r ′", ACCENT_A), ("r θ ′", WARN)],
   ("右邊越來越小，最後是 1", "smaller to the right, down to 1"),
   ("從原點到 v，哪條路最短？用極座標：速度分成往外和轉彎兩份，互相垂直。丟掉轉彎，只會變短",
    "which path from the origin to v is shortest? In polar coordinates the velocity splits into outward and turning parts; drop the turning",
    "再把絕對值拿掉，就是半徑增加了多少，也就是 v 的長度。右表是我們取的四條拋物線，v = ( 1 , 0 )",
    "then drop the absolute value: what remains is the gain in radius, the length of v. The table has four of our own arcs, v = ( 1 , 0 )"),
   grid=(("C ( t )", "∫ ‖ C ′ ‖", "∫ | r ′ |", "‖ v ‖"), tab([("( t , 0 )" if k == 0 else f"( t , {'' if k == 1 else str(k) + ' '}t ( 1 − t ) )", f"{a:.4f}", f"{b:.4f}", "1") for k, a, b, _ in BND])), xs=(1.55, 3.15, 4.40, 5.50), w=1.7)

 def _b7(self):
  w = self._fig(-0.1, -0.35, 1.6, 0.55); f = [self._seg(w, (0, 0.02), (1, 0.02), ACCENT_B, 3.2), self._cv(w, lambda t: (t, t * (1 - t)), ACCENT_A, 2.6)] + self._arrow(self._pt(w, 0, -0.18), self._pt(w, 1.5, -0.18), WARN, 2.4) + self._arrow(self._pt(w, 1.5, -0.28), self._pt(w, 1.0, -0.28), WARN, 2.4)
  f += [self._dot(self._pt(w, 0, 0.02), INK, 0.055), self._dot(self._pt(w, 1, 0.02), INK, 0.055)]
  return self._page(f, [("θ ′   ≡   0", INK), ("r ′   ≥   0", INK), ("⇒   [ 0 , v ]", ACCENT_B)],
   ("走快走慢沒關係，回頭才有關係", "pace does not matter, turning back does"),
   ("要剛好相等，兩個地方都不能浪費：不轉彎，也不回頭。所以在所有的路裡，直線段最短",
    "for equality nothing may be wasted: no turning and no going back. So among all paths the straight segment is the shortest",
    "小細節是我們補的：r 在原點不能微分。如果路又經過原點，就從最後一次離開原點開始算",
    "a detail we add: r is not differentiable at the origin. If the path returns there, start from the last time it leaves"),
   grid=(("r ( t )", "θ ′ ≡ 0", "r ′ ≥ 0", "∫ ‖ C ′ ‖"), [(("t", "✓", "✓", "1"), ACCENT_B), (("t ²", "✓", "✓", "1"), ACCENT_B), (("t √( 1 + ( 1 − t ) ² )", "✗", "✓", f"{BND[1][1]:.4f}"), ACCENT_A), (("0  →  3 / 2  →  1", "✓", "✗", "2"), WARN)]), xs=(1.55, 3.20, 4.30, 5.50), w=1.8)

 def _b8(self):
  w = self._win([((-1.05, -1.05), (1.05, 1.05))], FIG[0], FIG[1], 3.2, 1.78); f = self._ball(w, (90,), (0, 90)); p0 = math.radians(45)
  f += [self._space(w, [sph(PI * k / 120, p0) for k in range(61)], ACCENT_A, 3.2), self._space(w, [sph(PI * k / 160, p0 + math.sin(PI * k / 80) * 0.8) for k in range(81)], WARN, 2.8)]
  f += [self._dot(self._pt(w, *iso(sph(0, 0))), INK, 0.055), self._dot(self._pt(w, *iso(sph(PI / 2, p0))), INK, 0.055)]
  return self._page(f, [("θ ( t )   =   π t / 2", INK), ("φ ( t )   =   a sin π t", WARN), ("a   =   0", ACCENT_A)],
   ("搖得越大，路越長", "the wider the swing, the longer"),
   ("球面上同樣的手法。從北極走到 p，速度分成沿著經線和沿著緯線兩份，丟掉緯線那一份",
    "the same trick on the sphere. From the north pole to p the velocity has a part along the meridian and one along the latitude: drop that",
    "右表的路都從北極走到赤道上同一點，搖擺的幅度 a 不同。沒有搖擺的那條，長度是 π/2",
    "the paths in the table all run from the pole to one point of the equator, with swing a. The one with no swing has length π / 2"),
   grid=(("a", "∫ ‖ C ′ ‖", "∫ | θ ′ |"), tab([(f"{a:g}", f"{v:.4f}", "π / 2" + "  =  1.5708") for a, v in SPH])), w=1.7)

 def _dash(self, at):
  """The dropped line at t = 1/3, in pieces."""
  return self._steps(lambda a, v: at(1 / 3, a), [(0.05 + 0.2 * k, 0.15 + 0.2 * k, 0) for k in range(5)], DIM, 1.6)

 def _b9(self):
  at = self._graph(0, 1, 0, 1.5, w=3.0, h=1.55); f = [self._axis(at, 0, 1), self._axis(at, 0, 1, 1), self._plot(at, H, 0, 1 / 3, ACCENT_A, 3.4), self._plot(at, H, 1 / 3, 2 / 3, WARN, 2.8), self._plot(at, H, 2 / 3, 1, WARN, 2.8), self._dash(at)]
  f += [self._dot(at(1 / 3, 1), INK, 0.06), self._dot(at(1, 1), INK, 0.06), self._sym(at(0, 1.16)[1], "θ ₁", INK, 15, x=at(0.10, 0)[0], w=0.4), self._sym(at(0, 0.16)[1], "t ₁", INK, 15, x=at(0.40, 0)[0], w=0.4)]
  return self._page(f, [("θ   =   θ ₁  ( 4 t − 3 t ² )", INK), ("t ₁   =   1 / 3", ACCENT_A), ("θ ( t ₁ )   =   θ ( 1 )   =   θ ₁", INK)],
   ("金色那一段已經夠長了", "the gold stretch is already enough"),
   ("設 p 離北極的角度是 θ₁。只看第一次走到這個角度之前，那一段的長度就至少是 θ₁",
    "let p lie at angle θ₁ from the pole. Look only at the time before that angle is first reached: that stretch alone has length θ₁ or more",
    "為什麼要停在第一次？後來的路可能經過南極，θ 在那裡不能微分。停得早就碰不到。這個理由是我們補的",
    "why stop at the first time? Later the path may cross the south pole, where θ is not differentiable. (This reason is our addition)"),
   grid=(("t", "| Δ θ |  /  θ ₁"), [((f"[ {frac(a)} , {frac(b)} ]", frac(v)), ACCENT_A if k == 0 else WARN) for k, (a, b, v) in enumerate(VAR)] + [(("Σ", "5 / 3"), INK)]), w=2.2)

 def _b10(self):
  w = self._win([((-1.05, -1.05), (1.05, 1.05))], FIG[0], FIG[1], 3.2, 1.78); t = math.radians(45); a, b = sph(t, math.radians(-15)), sph(t, math.radians(75)); f = self._ball(w, (90,), (0, 90)); om = math.acos(sum(x * y for x, y in zip(a, b)))
  sl = [[(math.sin((1 - k / 50) * om) * x + math.sin(k / 50 * om) * y) / math.sin(om) for x, y in zip(a, b)] for k in range(51)]
  f += [self._space(w, [sph(t, math.radians(-15 + 90 * k / 50)) for k in range(51)], WARN, 2.8), self._space(w, sl, ACCENT_A, 3.2)] + [self._dot(self._pt(w, *iso(p)), INK, 0.055) for p in (a, b)]
  return self._page(f, [("Δ φ   =   π / 2", INK), ("( π / 2 )  sin θ", WARN), ("cos d   =   cos ² θ", ACCENT_A)],
   ("赤道本身就是大圓，所以相同", "the equator is itself a great circle"),
   ("等號只在沿著經線直走的時候成立。球面轉一轉，任何一點都能當北極，所以最短的路是大圓的弧",
    "equality holds only straight down a meridian. Turn the sphere so that any point is the pole: the shortest path is a great circle arc",
    "要取比較短的那段弧；兩點正好相對時有無限多條。一般的流形上，書上第 13 章第 11 節會再談",
    "take the shorter arc; between opposite points there are infinitely many. For general manifolds see section 11 of chapter 13"),
   grid=(("θ", "( π / 2 ) sin θ", "d"), [((s, f"{x:.4f}", f"{y:.4f}"), INK if k == 3 else ACCENT_B) for k, (s, x, y) in enumerate(LAT)]), w=1.7)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE117ZH, AdvCalcE117EN = make(AdvCalcE117Base, "117", prefix="AdvCalcE")

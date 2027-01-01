"""advcalc E159 -- chapter 13, section 10 (book pp. 537 - 541).

Geodesics as the motions without potential: the map exp, normal coordinates,
rays orthogonal to spheres, and Theorem 10.1 (locally the shortest curves).

Misprint, not on screen: on p. 541 equality in the second inequality belongs to
Theorem 10.1, not to D' proportional to C'. Ours: the saddle and the sphere,
all numbers, and the geodesic that is no longer the shortest (beat 10).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, dd, flow, ham, track
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

from manim_lessons.lessons.advcalc.space import SADDLE, iso
# the surface z = ( x^2 - y^2 ) / 2 in the coordinates ( x , y ) ; no potential ; start at P
P0 = (0.3, 0.2); G = lambda x: (x[0], -x[1]); dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def met(x, u, v): g = G(x); return dot(u, v) + dot(g, u) * dot(g, v)
def low(x, v): g = G(x); c = dot(g, v); return (v[0] + g[0] * c, v[1] + g[1] * c)
def up(x, p): g = G(x); c = dot(g, p) / (1 + dot(g, g)); return (p[0] - g[0] * c, p[1] - g[1] * c)
FS = ham(lambda s: dot(s[2:], up(s[:2], s[2:])) / 2)
def geo(xi, t, n=200): return flow(FS, P0 + low(P0, xi), t, n) if t else P0 + low(P0, xi)
ex = lambda xi, n=100: geo(xi, 1.0, n)[:2]
S3 = lambda x: (x[0], x[1], (x[0] ** 2 - x[1] ** 2) / 2)
# beat 1: ( 10.1 )
R1 = []
for s, t in ((0.5, 1.0), (0.5, 2.0), (2.0, 0.6), (3.0, 0.5)): a, b = geo((1.0, 0.5), s * t)[:2], geo((s, 0.5 * s), t)[:2]; assert max(abs(x - y) for x, y in zip(a, b)) < 1e-6; R1.append((f"{s:g}", f"{t:g}", V(a, ".4f"), V(b, ".4f")))
# beat 2: the unit sphere near the north pole, as the graph of z = sqrt( 1 - x^2 - y^2 )
FB = ham(lambda s: (s[2] ** 2 + s[3] ** 2 - (s[0] * s[2] + s[1] * s[3]) ** 2) / 2); R2 = []
for r in (0.3, 0.6, 0.9, 1.2): a = flow(FB, (0.0, 0.0, 0.6 * r, 0.8 * r), 1.0, 400)[:2]; b = (0.6 * math.sin(r), 0.8 * math.sin(r)); assert max(abs(x - y) for x, y in zip(a, b)) < 1e-6; R2.append((V((0.6 * r, 0.8 * r), ".2f"), V(a, ".4f"), V(b, ".4f")))
# beat 3: the differential of exp at 0
R3 = []
for h in (1.0, 0.1, 0.01, 0.001): a = ex((h, 0.5 * h)); R3.append((f"{h:g}", V(a, ".5f"), V([(x - y) / h for x, y in zip(a, P0)], ".4f")))
# beat 4: circles round the pole, on the map and on the sphere
R4 = [(f"{r:g}", N(2 * PI * r), N(2 * PI * math.sin(r)), N(math.sin(r) / r)) for r in (0.1, 0.5, 1.0, 1.5)]
# beat 5: ( 10.5 )
R5 = []
for xi in ((1.0, 0.0), (1.0, 0.5), (0.0, 1.5), (-1.0, 1.0)):
 tr = track(FS, P0 + low(P0, xi), 1.0, 200); sp = [met(s[:2], up(s[:2], s[2:]), up(s[:2], s[2:])) for s in tr]; I = sum((a + b) / 4 / 200 for a, b in zip(sp, sp[1:])); m = met(P0, xi, xi) / 2; assert abs(I - m) < 1e-6; R5.append((V(xi), N(math.sqrt(sp[0])), N(math.sqrt(sp[-1])), N(I), N(m)))
# beat 6: rays against circles ; unit vectors at P in the metric
E1 = tuple(x / math.sqrt(met(P0, (1, 0), (1, 0))) for x in (1.0, 0.0)); _c = met(P0, E1, (0, 1)); _q = (-_c * E1[0], 1 - _c * E1[1]); E2 = tuple(x / math.sqrt(met(P0, _q, _q)) for x in _q)
ray = lambda r, w: tuple(r * (math.cos(w) * a + math.sin(w) * b) for a, b in zip(E1, E2)); R6 = []
for s, w in (("0", 0.0), ("π / 4", PI / 4), ("π / 2", PI / 2), ("π", PI)):
 e = geo(ray(1.0, w), 1.0); v = up(e[:2], e[2:]); n = tuple((a - b) / 2e-3 for a, b in zip(ex(ray(1.0, w + 1e-3)), ex(ray(1.0, w - 1e-3)))); assert abs(met(e[:2], n, v)) < 1e-5; R6.append((s, V(v, ".3f"), V(n, ".3f"), N(dot(n, v)), N(met(e[:2], n, v))))
CIR = {r: [ex(ray(r, PI * k / 24), 30) for k in range(49)] for r in (0.4, 0.8, 1.2)}; RAY = [[s[:2] for s in track(FS, P0 + low(P0, ray(1.2, PI * k / 6)), 1.0, 20)] for k in range(12)]
# beat 7: ( 10.6 ) on the sphere at distance 1 from the pole ; r = arccos z
q7 = (math.sin(1.0), 0.0, math.cos(1.0)); er, et = (math.cos(1.0), 0.0, -math.sin(1.0)), (0.0, 1.0, 0.0); R7 = []
for a, b in ((1.0, 0.0), (1.0, 1.0), (-2.0, 0.5), (0.0, 1.0)): z = tuple(a * x + b * y for x, y in zip(er, et)); d = dd(lambda p: math.acos(p[2] / math.sqrt(dot(p, p))), q7, z); R7.append((N(a, 1), N(b, 1), N(math.sqrt(dot(z, z))), N(d)))
# beats 8, 9: curves on the sphere from ( pi / 4 , 0 ) to ( pi / 4 , pi / 2 )
Q = math.sqrt(0.5); A8, B8 = (Q, 0.0, Q), (0.0, Q, Q); L8 = PI / 3
unit = lambda p: tuple(x / math.sqrt(dot(p, p)) for x in p)
gc = lambda t: tuple((math.sin(L8 * (1 - t)) * a + math.sin(L8 * t) * b) / math.sin(L8) for a, b in zip(A8, B8))
lat = lambda t: (Q * math.cos(PI * t / 2), Q * math.sin(PI * t / 2), Q)
wig = lambda t: unit(tuple(x + 0.15 * math.sin(3 * PI * t) * y for x, y in zip(gc(t), unit((1.0, 1.0, -1.0)))))
pole = lambda t: (Q * 0 + math.sin(PI / 4 * (1 - 2 * t)), 0.0, math.cos(PI / 4 * (1 - 2 * t))) if t < 0.5 else (0.0, math.sin(PI / 4 * (2 * t - 1)), math.cos(PI / 4 * (2 * t - 1)))
def speeds(c, n=2000): p = [c(k / n) for k in range(n + 1)]; return [n * math.dist(a, b) for a, b in zip(p, p[1:])]
R8 = []
for s, c in (("1", gc), ("2", wig), ("3", lat), ("4", pole)): L = sum(speeds(c)) / 2000; R8.append((s, N(L), N(L - L8)))
assert R8[0][2] == "0.0000"
R9 = []
for s, c in (("t", gc), ("t ²", lambda t: gc(t * t)), ("( 1 − cos π t ) / 2", lambda t: gc((1 - math.cos(PI * t)) / 2)), ("( 3 )", lat)): v = speeds(c); L = sum(v) / 2000; I = sum(x * x for x in v) / 4000; assert I > L * L / 2 - 1e-9 and L > L8 - 1e-6; R9.append((s, N(I), N(L * L / 2), N(L8 * L8 / 2)))


class AdvCalcE159Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 159

 MODE_LABEL = {
  0: {"zh": "沒有力的時候怎麼走", "en": "motion without forces"},
  1: {"zh": "(10.1)：快慢不影響路線", "en": "(10.1): speed does not change the path"},
  2: {"zh": "(10.2)：指數映射", "en": "(10.2): the map exp"},
  3: {"zh": "(10.4)：在原點是恆等", "en": "(10.4): the identity at 0"},
  4: {"zh": "測地法座標", "en": "geodesic normal coordinates"},
  5: {"zh": "(10.5)：能量就是長度", "en": "(10.5): energy and length"},
  6: {"zh": "射線和球面垂直", "en": "rays meet spheres at right angles"},
  7: {"zh": "(10.6)：離開得最快", "en": "(10.6): moving away fastest"},
  8: {"zh": "定理 10.1：最短的路", "en": "Theorem 10.1: the shortest path"},
  9: {"zh": "命題 10.1：能量也最小", "en": "Proposition 10.1: least energy too"},
  10: {"zh": "只在小範圍裡最短", "en": "shortest only locally"},
 }

 def _sad(self, pts=()):
  w = self._win([[iso(S3((a, b)), SADDLE) for a in (-1.3, 1.6) for b in (-1.3, 1.5)]], FIG[0], FIG[1], 3.1, 1.75); k = [-1.3, -0.6, 0.1, 0.8, 1.6]; h = [-1.3, -0.6, 0.1, 0.8, 1.5]
  return w, self._mesh(w, lambda u, v: S3((u, v)), k, h, DIM, 0.9, view=SADDLE)

 def _on(self, w, pts, col, sw):
  return self._space(w, [S3(p) for p in pts], col, sw, SADDLE)

 def _globe(self):
  w = self._win([((-1, -1), (1, 1))], FIG[0], FIG[1], 1.72, 1.72); return w, self._ball(w, sw=0.8)

 def _b0(self):
  w, f = self._sad(); p = [s[:2] for s in track(FS, P0 + low(P0, (-1.2, -0.9)), 1.1, 40)]; q = [s[:2] for s in track(FS, P0 + low(P0, (1.0, 0.5)), 1.1, 40)]
  return self._page(f + [self._on(w, p, ACCENT_A, 3), self._on(w, q, ACCENT_B, 3), self._dot(self._pt(w, *iso(S3(P0), SADDLE)), WARN, 0.08)], [("p", WARN), ("C ₍ ξ ₎", ACCENT_B)],
   ("軌道只由度量決定", "the metric alone decides"),
   ("有度量的流形，就是一個沒有位能的力學系統。每一點 p、每一個速度 ξ，恰好有一條軌道，叫作測地線",
    "a manifold with a metric is a mechanical system without potential. For each point p and velocity ξ there is exactly one trajectory, a geodesic",
    "左圖是馬鞍面 z = ( x ² − y ² ) / 2 上的兩條。這一集的例子都是這個曲面，或單位球面",
    "on the left are two of them on the saddle z = ( x ² − y ² ) / 2. All examples of this episode use this surface or the unit sphere"),
   rows=[("L ( v )   =   ‖ v ‖ ² / 2", INK), ("C ₍ ξ ₎ ( 0 ) = p   ,   C ₍ ξ ₎ ′ ( 0 ) = ξ", ACCENT_A)])

 def _b1(self):
  w, f = self._sad(); q = [s[:2] for s in track(FS, P0 + low(P0, (1.0, 0.5)), 1.5, 60)]
  return self._page(f + [self._on(w, q, ACCENT_A, 3)] + [self._dot(self._pt(w, *iso(S3(q[k]), SADDLE)), c, 0.07) for k, c in ((0, WARN), (20, ACCENT_B), (40, ACCENT_B))], [("p", WARN), ("C ₍ ξ ₎", ACCENT_A)],
   ("最後兩欄相同", "the last two columns agree"),
   ("沒有位能時，用 s 倍的速度出發，走的是同一條路，只是快 s 倍。有位能就不是這樣，丟球的路線會隨速度改變",
    "without a potential, starting with s times the velocity follows the same path, s times as fast. With a potential this fails: a thrown ball changes its path",
    "右表在馬鞍面上，從 p = ( 0.3 , 0.2 ) 以 ξ = ( 1 , 0.5 ) 出發，兩邊都直接解方程式",
    "the table is on the saddle, starting at p = ( 0.3 , 0.2 ) with ξ = ( 1 , 0.5 ); both columns solve the equations of motion"),
   grid=(("s", "t", "C ₍ ξ ₎ ( s t )", "C ₍ s ξ ₎ ( t )"), tab(R1)), xs=(1.05, 1.75, 3.35, 5.35), w=(0.4, 0.5, 1.8, 1.8))

 def _b2(self):
  w, f = self._globe(); u = [(0.6 * math.sin(1.2 * k / 30), 0.8 * math.sin(1.2 * k / 30), math.cos(1.2 * k / 30)) for k in range(31)]
  return self._page(f + [self._space(w, u, ACCENT_A, 3.4), self._dot(self._pt(w, *iso((0, 0, 1))), WARN, 0.075), self._dot(self._pt(w, *iso(u[-1])), ACCENT_B, 0.075)], [("p", WARN), ("exp ( ξ )", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("把 ξ 送到「以 ξ 出發、走一單位時間」的終點，這就是 exp。它把切空間的一小塊，貼到流形上",
    "send ξ to the point reached after one unit of time when starting with velocity ξ. This is exp, and it wraps a piece of the tangent space onto M",
    "右表是單位球面的北極。第二欄解方程式，第三欄是公式：沿大圓走 ‖ ξ ‖ 那麼遠，( sin ‖ ξ ‖ ) ξ / ‖ ξ ‖",
    "the table is at the north pole of the unit sphere. The second column solves the equations, the third uses ( sin ‖ ξ ‖ ) ξ / ‖ ξ ‖, a great circle of length ‖ ξ ‖"),
   grid=(("ξ", "C ₍ ξ ₎ ( 1 )", "( sin ‖ ξ ‖ ) ξ / ‖ ξ ‖"), tab(R2)), xs=(1.45, 3.35, 5.35), w=(1.3, 1.75, 1.8))

 def _b3(self):
  w, f = self._sad(); pts = [s[:2] for s in track(FS, P0 + low(P0, (1.0, 0.5)), 1.0, 40)]; d3 = (1.0, 0.5, P0[0] * 1.0 - P0[1] * 0.5)
  return self._page(f + [self._on(w, pts, ACCENT_A, 3)] + self._vec3(w, S3(P0), d3, ACCENT_B, 3, view=SADDLE) + [self._dot(self._pt(w, *iso(S3(P0), SADDLE)), WARN, 0.075)], [("ξ", ACCENT_B), ("exp ( t ξ )", ACCENT_A)],
   ("趨近 ( 1 , 0.5 )", "approaches ( 1 , 0.5 )"),
   ("直線 t ξ 在 exp 之下變成測地線，出發的速度還是 ξ。所以 exp 在原點的微分是恆等映射，不是奇異的",
    "the line t ξ becomes a geodesic under exp, and it starts with velocity ξ. So the differential of exp at the origin is the identity, hence non-singular",
    "由反函數定理，exp 在原點附近是可微同胚，可以拿來當座標。右表 ξ = ( 1 , 0.5 )，看差商趨近 ξ",
    "by the inverse function theorem, exp is a diffeomorphism near the origin and can serve as a chart. In the table the quotient approaches ξ = ( 1 , 0.5 )"),
   grid=(("h", "exp ( h ξ )", "( exp ( h ξ ) − p ) / h"), tab(R3)), xs=(1.15, 2.95, 5.15), w=(0.7, 1.9, 1.9))

 def _b4(self):
  X = FIG[0]; w = self._win([((-1.5, -1.5), (1.5, 1.5))], X - 0.85, FIG[1], 1.5, 1.5); v = self._win([((-1, -1), (1, 1))], X + 0.85, FIG[1], 1.5, 1.5); f = self._ball(v, lats=(), lons=())
  for r, c in ((0.5, ACCENT_A), (1.0, ACCENT_B), (1.5, INK)): f += [self._arc(w, 0, 2 * PI, c, 2.2, r=r)] + self._split(v, [(math.sin(r) * math.cos(PI * k / 36), math.sin(r) * math.sin(PI * k / 36), math.cos(r)) for k in range(73)], c, 2.2)
  for k in range(4): a = PI * k / 4; c, d = math.cos(a), math.sin(a); f += [self._seg(w, (-1.5 * c, -1.5 * d), (1.5 * c, 1.5 * d), DIM, 1.2)] + self._split(v, [(math.sin(u) * c, math.sin(u) * d, math.cos(u)) for u in [1.5 * (2 * j / 40 - 1) for j in range(41)]], DIM, 1.2)
  return self._page(f, [("r = 0.5", ACCENT_A), ("r = 1", ACCENT_B), ("r = 1.5", INK)],
   ("離中心越遠，變形越多", "farther out, more distortion"),
   ("用 exp 的反函數當座標，經過 p 的測地線，在地圖上都是通過原點的直線，而且到 p 的距離是對的",
    "use the inverse of exp as a chart: on this map the geodesics through p are straight lines through the origin, and distances from p are correct",
    "別的東西就不一定對。右表比較半徑 r 的圓周長，在地圖上和在球面上。這是從北極看的方位等距地圖，例子是我們的",
    "other things are not. The table compares the circumference of a circle of radius r on the map and on the sphere. The example is ours"),
   grid=(("r", "2 π r", "2 π sin r", "( sin r ) / r"), tab(R4)), xs=(1.20, 2.55, 4.00, 5.45), w=(0.6, 1.2, 1.2, 1.2))

 def _b5(self):
  w, f = self._sad(); cs = (ACCENT_A, ACCENT_B, INK, WARN)
  for xi, c in zip(((1.0, 0.0), (1.0, 0.5), (0.0, 1.5), (-1.0, 1.0)), cs): f.append(self._on(w, [s[:2] for s in track(FS, P0 + low(P0, xi), 0.85, 30)], c, 3))
  return self._page(f + [self._dot(self._pt(w, *iso(S3(P0), SADDLE)), DIM, 0.08)], [("( 1 , 0 )", ACCENT_A), ("( 1 , 0.5 )", ACCENT_B), ("( 0 , 1.5 )", INK), ("( − 1 , 1 )", WARN)],
   ("兩對都相同", "both pairs agree"),
   ("沒有位能，能量就是動能，所以測地線的速率不變。走一單位時間，長度就是 ‖ ξ ‖，作用量是 ‖ ξ ‖ ² / 2",
    "without a potential the energy is kinetic, so a geodesic has constant speed. In unit time its length is ‖ ξ ‖ and its action ‖ ξ ‖ ² / 2",
    "右表在馬鞍面上，四個方向：開始和結束的速率，接著是積分出來的作用量和公式",
    "the table is on the saddle with four directions: speed at the start and at the end, then the integrated action and the formula"),
   grid=(("ξ", "‖ C ′ ( 0 ) ‖", "‖ C ′ ( 1 ) ‖", "I [ C ₍ ξ ₎ ]", "‖ ξ ‖ ² / 2"), tab(R5)), xs=(1.20, 2.45, 3.60, 4.70, 5.75), w=(1.0, 1.05, 1.05, 1.0, 0.95))

 def _b6(self):
  w, f = self._sad(); f = [self._on(w, r, DIM, 1.6) for r in RAY] + [self._on(w, CIR[r], c, 2.5) for r, c in ((0.4, ACCENT_A), (0.8, ACCENT_A), (1.2, ACCENT_B))]
  return self._page(f + [self._dot(self._pt(w, *iso(S3(P0), SADDLE)), WARN, 0.07)], [("exp S ₍ r ₎", ACCENT_A), ("exp ( t ξ )", DIM)],
   ("最後一欄是零", "the last column is zero"),
   ("讓 ξ 在球面上轉動，測地線的長度都不變，由上一集的 (9.10)，它就和球面的像垂直。這裡不需要兩端滑動",
    "turn ξ on a sphere: all these geodesics have the same length, so by the end-point term of the last episode they are orthogonal to the image of the sphere",
    "右表在馬鞍面上，r = 1。η 是圓的切向量。普通的內積不是零，用曲面的度量算才是零",
    "the table is on the saddle with r = 1, and η is tangent to the circle. The ordinary product of the coordinates is not zero, the one of the metric is"),
   grid=(("ω", "C ′ ( 1 )", "η", "η · C ′", "( η , C ′ )"), tab(R6)), xs=(0.95, 2.10, 3.60, 4.85, 5.75), w=(0.5, 1.45, 1.45, 0.9, 0.85))

 def _b7(self):
  w, f = self._globe(); cap = [(math.sin(1.0) * math.cos(PI * k / 36), math.sin(1.0) * math.sin(PI * k / 36), math.cos(1.0)) for k in range(73)]; u = 0.9; q = (math.sin(1.0) * math.cos(u), math.sin(1.0) * math.sin(u), math.cos(1.0)); a = (math.cos(1.0) * math.cos(u), math.cos(1.0) * math.sin(u), -math.sin(1.0)); b = (-math.sin(u), math.cos(u), 0.0)
  f += self._split(w, cap, DIM, 2) + self._vec3(w, q, tuple(0.55 * x for x in a), ACCENT_A, 3) + self._vec3(w, q, tuple(0.55 * x for x in b), ACCENT_B, 3) + self._vec3(w, q, tuple(0.55 * (x + y) for x, y in zip(a, b)), INK, 3)
  return self._page(f + [self._dot(self._pt(w, *iso((0, 0, 1))), WARN, 0.07)], [("ζ ₍ 1 ₎", ACCENT_A), ("ζ ₍ 2 ₎", ACCENT_B), ("ζ", INK)],
   ("第三欄不小於第四欄", "column three is never smaller"),
   ("r 是到 p 的距離。把切向量分成沿著測地線和沿著球面的兩份，互相垂直，只有第一份會改變 r",
    "r is the distance from p. Split a tangent vector into a part along the geodesic and a part along the sphere. They are orthogonal, and only the first changes r",
    "所以 r 增加的速度不會超過 ‖ ζ ‖，只有沿著測地線才相等。右表是球面上離北極 1 的點，用數值微分",
    "so r cannot grow faster than ‖ ζ ‖, with equality only along the geodesic. The table is at distance 1 from the pole of the sphere, by numerical derivatives"),
   grid=(("ζ ₍ 1 ₎", "ζ ₍ 2 ₎", "‖ ζ ‖", "⟨ ζ , d r ⟩"), tab(R7)), xs=(1.20, 2.55, 4.00, 5.45), w=(0.8, 0.8, 1.2, 1.2))

 def _b8(self):
  w = self._win([[iso(c(t / 20)) for c in (gc, lat, pole, wig) for t in range(21)]], FIG[0], FIG[1], 2.9, 1.5); f = []
  for c, k, s in ((lat, ACCENT_B, 2.6), (pole, DIM, 2.6), (wig, WARN, 2.2), (gc, ACCENT_A, 3.6)): f.append(self._space(w, [c(t / 60) for t in range(61)], k, s))
  return self._page(f + [self._dot(self._pt(w, *iso(q)), INK, 0.075) for q in (A8, B8)], [("1", ACCENT_A), ("2", WARN), ("3", ACCENT_B), ("4", DIM)],
   ("測地線最短", "the geodesic is shortest"),
   ("長度是速率的積分，不小於 r 的變化率的積分，而那就是 ‖ ξ ‖。所以在小範圍裡，測地線比別的曲線都短",
    "length is the integral of speed, which is at least the integral of the change of r, and that is ‖ ξ ‖. So nearby a geodesic is shorter than any other curve",
    "右表是球面上的兩點，都在離北極 45 度：1 是大圓，2 是搖晃的路，3 沿著緯線，4 經過北極",
    "the table joins two points of the sphere, both 45 degrees from the pole: 1 the great circle, 2 a wavy path, 3 the circle of latitude, 4 over the pole"),
   grid=(("", "∫ ‖ D ′ ( t ) ‖ d t", "− ‖ ξ ‖"), tab(R8)), xs=(1.50, 3.40, 5.30), w=(0.5, 1.7, 1.3))

 def _b9(self):
  at = self._graph(0, 1, 0, 1); f = [self._axis(at, 0, 1, 0), self._plot(at, lambda t: t, 0, 1, ACCENT_A, 3), self._plot(at, lambda t: t * t, 0, 1, ACCENT_B, 2.4), self._plot(at, lambda t: (1 - math.cos(PI * t)) / 2, 0, 1, INK, 2.4)]
  return self._page(f, [("t", ACCENT_A), ("t ²", ACCENT_B), ("( 1 − cos π t ) / 2", INK)],
   ("三欄由大到小", "from larger to smaller"),
   ("長度不管走得快慢，能量的積分卻會管。由 Schwarz 不等式，I 不小於長度平方的一半，速率固定時才相等",
    "length ignores how fast we go, but the energy integral does not. By Schwarz's inequality I is at least half the squared length, with equality for constant speed",
    "所以均勻地走測地線，I 是絕對的最小。右表前三列是同一條大圓，用三種快慢；最後一列是上一拍的緯線",
    "so the geodesic at constant speed is the absolute minimum of I. The first three rows run along the great circle in three ways, the last is the circle of latitude"),
   grid=(("", "I [ D ]", "L ² / 2", "‖ ξ ‖ ² / 2"), tab(R9)), xs=(1.60, 3.20, 4.45, 5.65), w=(1.7, 1.1, 1.0, 1.05))

 def _b10(self):
  w, f = self._globe(); u, v = (0.0, 0.0, 1.0), (math.cos(1.1), math.sin(1.1), 0.0); c = lambda t: tuple(math.cos(t) * a + math.sin(t) * b for a, b in zip(u, v)); e = PI + 0.9
  f += self._split(w, [c(e * k / 90) for k in range(91)], ACCENT_A, 3.4, back=ACCENT_A, bsw=1.5) + self._split(w, [c(e + (2 * PI - e) * k / 50) for k in range(51)], ACCENT_B, 3.4, back=ACCENT_B, bsw=1.5)
  return self._page(f + [self._dot(self._pt(w, *iso(c(0))), WARN, 0.08), self._dot(self._pt(w, *iso(c(e))), INK, 0.08)], [("‖ ξ ‖ > π", ACCENT_A), ("2 π − ‖ ξ ‖", ACCENT_B)],
   ("下一集：更好的座標", "next: a better frame"),
   ("整理一下：沒有位能的運動就是測地線，exp 把直線變成測地線，它們和球面垂直，所以在附近是最短的路",
    "to sum up: motions without potential are geodesics, exp makes them from straight lines, they are orthogonal to spheres, and hence locally the shortest",
    "為什麼只在附近？球面上走超過半圈，從另一邊回去就比較近。下一集看有對稱的流形，方程式會更簡單",
    "why only locally? After more than half a turn of the sphere the other way round is shorter. Next we look at manifolds where the equations become simpler"),
   rows=[("‖ ξ ‖ < ε      ⇒      min", ACCENT_A), ("‖ ξ ‖ > π      ⇒      2 π − ‖ ξ ‖ < ‖ ξ ‖", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE159ZH, AdvCalcE159EN = make(AdvCalcE159Base, "159", prefix="AdvCalcE")

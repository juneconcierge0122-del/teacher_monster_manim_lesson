"""advcalc E135 -- chapter 11, appendix II, second part (book pp. 464 bottom - 470 middle).

Parallel vectors, w12 as a property of the metric, K from the metric alone,
parallel translation, geodesic curvature and geodesics.

Ours: every surface, curve and number (cone, latitude circles, cylinder).
Exercises II.3 - II.10 are not solved.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.space import SpaceArt, iso, sph
from manim_lessons.lessons.advcalc.surf import ball, conn, cross, dot, ext, tube, unit, wed
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI, R3 = math.pi, math.sqrt(3)
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))
add = lambda a, b, k=1.0: tuple(p + k * q for p, q in zip(a, b))
mulv = lambda k, a: tuple(k * p for p in a)


def diff(f, t, h=1e-4):
 return tuple((a - b) / 2 / h for a, b in zip(f(t + h), f(t - h)))


def carry(c, n, v, a, b, N=4000):
 """Parallel translation along c: v' has no tangential part, so v' = - ( v , n' ) n (midpoint rule)."""
 h = (b - a) / N; F = lambda t, v: mulv(-dot(v, diff(lambda s: n(c(s)), t)), n(c(t)))
 for k in range(N):
  t = a + k * h; m = add(v, F(t, v), h / 2); v = add(v, F(t + h / 2, m), h)
 return v


# ── beat 0: unit fields along two circles of the unit sphere ────────
LAT = lambda T: (lambda p: sph(T, p))
E1 = lambda T: (lambda p: ball(1)(T, p)[1]); E2 = lambda T: (lambda p: ball(1)(T, p)[2])
def tang(f, c, p):
 d, n = diff(f, p), c(p); return math.sqrt(max(0, dot(d, d) - dot(d, n) ** 2))
R0 = [tang(f, LAT(T), 0.7) for T, f in ((PI / 2, E2(PI / 2)), (PI / 2, E1(PI / 2)), (PI / 3, E2(PI / 3)), (PI / 3, E1(PI / 3)))]
assert near(R0, (0, 0, 0.5, 0.5), 1e-4)

# ── beats 2, 4: the plane in polar coordinates, a cone and a sphere ─
PLANE = lambda s, t: ((s * math.cos(t), s * math.sin(t), 0.0), (math.cos(t), math.sin(t), 0.0), (-math.sin(t), math.cos(t), 0.0), (0.0, 0.0, 1.0))
def CONE(s, t):
 """The same polar coordinates ( r , theta ), rolled up with half angle 30 degrees."""
 f = 2 * t; c, d = math.cos(f), math.sin(f)
 return (s * c / 2, s * d / 2, s * R3 / 2), (c / 2, d / 2, R3 / 2), (-d, c, 0.0), (R3 / 2 * c, R3 / 2 * d, -0.5)
for p in ((0.8, 0.4), (1.5, 2.0)):
 a, b = conn(PLANE), conn(CONE)
 for k, u, v in (("1", (1, 0), (1, 0)), ("2", (0, p[0]), (0, p[0])), ("12", (0, 1), (0, 1)), ("31", (0, 0), (0, 0)), ("32", (0, 0), (0, R3))): assert near(a[k](*p), u) and near(b[k](*p), v), (k, b[k](*p))
# K from w12 = g'(r) d theta and the area g(r) dr ^ d theta, metric dr^2 + g^2 d theta^2
GS = [(lambda r: r, lambda r: 1, 0), (math.sin, math.cos, 1), (math.sinh, math.cosh, -1)]
for g, dg, K in GS:
 for r in (0.4, 1.0): assert abs((g(r + 1e-4) - g(r - 1e-4)) / 2e-4 - dg(r)) < 1e-6 and abs(-(dg(r + 1e-4) - dg(r - 1e-4)) / 2e-4 / g(r) - K) < 1e-6
S = conn(ball(1)); assert near(S["12"](0.9, 0.3), (0, math.cos(0.9)))

# ── beats 5, 6: carrying vectors round latitude circles ─────────────
def turn(T, a0, p):
 c, n = LAT(T), lambda x: x; v = carry(c, n, add(mulv(math.cos(a0), E1(T)(0)), mulv(math.sin(a0), E2(T)(0))), 0, p); return math.atan2(dot(v, E2(T)(p)), dot(v, E1(T)(p)))
mod = lambda x: (x + PI) % (2 * PI) - PI
R5 = [(s, turn(PI / 3, 0, p), turn(PI / 3, PI / 6, p)) for s, p in (("0", 1e-9), ("π / 3", PI / 3), ("2 π / 3", 2 * PI / 3), ("π", PI))]
for (_, a, b), p in zip(R5, (0, PI / 3, 2 * PI / 3, PI)): assert abs(mod(a + p / 2)) < 1e-4 and abs(mod(b - a - PI / 6)) < 1e-4
DEG = lambda x: f"{round(math.degrees(x))}°".replace("-", "− ") if round(math.degrees(x)) else "0°"
T6 = [("π / 6", PI / 6), ("π / 4", PI / 4), ("π / 3", PI / 3), ("π / 2", PI / 2)]; R6 = []
for s, T in T6:
 a = turn(T, 0, 2 * PI) % (2 * PI); A = 2 * PI * (1 - math.cos(T)); assert abs(mod(a - A)) < 1e-3; R6.append((s, -2 * PI * math.cos(T), A))

# ── beat 7: round the cone, flat but with a tip ─────────────────────
def cone_turn():
 c = lambda t: CONE(1.0, t)[0]; fr = lambda t: CONE(1.0, t); N = 4000; h = PI / N; v = fr(0)[1]
 F = lambda t, v: mulv(-dot(v, diff(lambda s: fr(s)[3], t)), fr(t)[3])
 for k in range(N): t = k * h; m = add(v, F(t, v), h / 2); v = add(v, F(t + h / 2, m), h)
 return math.atan2(dot(v, fr(PI)[2]), dot(v, fr(PI)[1]))
assert abs(abs(cone_turn()) - PI) < 1e-3

# ── beat 8: geodesic curvature ( g1' , g2 ) ─────────────────────────
def kg(c, n, t):
 T = lambda s: unit(diff(c, s)); d = diff(T, t, 1e-3); v = math.sqrt(dot(diff(c, t), diff(c, t))); return dot(d, cross(n(c(t)), T(t))) / v
up, cyl = lambda x: (0.0, 0.0, 1.0), lambda x: (x[0], x[1], 0.0)
R8 = [kg(lambda t: (2 * math.cos(t), 2 * math.sin(t), 0.0), up, 0.4), kg(LAT(PI / 3), lambda x: x, 0.4), kg(LAT(PI / 2), lambda x: x, 0.4), kg(lambda t: (math.cos(t), math.sin(t), 0.5 * t), cyl, 0.4)]
assert near(R8, (0.5, 1 / R3, 0, 0), 1e-4)

# ── beat 9: integrate the geodesic equation on the sphere ───────────
def geo(s, N=4000):
 """theta' = cos tau , phi' = sin tau / sin theta , tau' = - cos theta phi'; from the equator at 45 degrees."""
 y = (PI / 2, 0.0, 3 * PI / 4); h = s / N
 F = lambda y: (math.cos(y[2]), math.sin(y[2]) / math.sin(y[0]), -math.cos(y[0]) * math.sin(y[2]) / math.sin(y[0]))
 for _ in range(N): m = add(y, F(y), h / 2); y = add(y, F(m), h)
 return sph(y[0], y[1])
GC = lambda s: (math.cos(s), math.sin(s) / math.sqrt(2), math.sin(s) / math.sqrt(2))
R9 = [(t, geo(s)) for t, s in (("π / 4", PI / 4), ("π / 2", PI / 2), ("π", PI), ("2 π", 2 * PI))]
assert all(near(r, GC(s), 1e-4) for (_, r), s in zip(R9, (PI / 4, PI / 2, PI, 2 * PI)))
M3 = lambda v: ms(v + 0.0 if abs(v) > 5e-4 else 0.0, ".3f")


class AdvCalcE135Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 135

 MODE_LABEL = {
  0: {"zh": "沿著曲線，方向不變", "en": "keeping a direction along a curve"},
  1: {"zh": "ω ₁₂ 量的就是這件事", "en": "this is what ω ₁₂ measures"},
  2: {"zh": "ω ₁₂ 只看度量", "en": "ω ₁₂ sees only the metric"},
  3: {"zh": "曲率也只看度量", "en": "so does the curvature"},
  4: {"zh": "(II.11)：不用空間也能定義", "en": "(II.11): no space needed"},
  5: {"zh": "定理：平行移動", "en": "theorem: parallel translation"},
  6: {"zh": "繞一圈，回來轉了一個角", "en": "once round, and it has turned"},
  7: {"zh": "圓錐：平的也會轉", "en": "a cone: flat, yet it turns"},
  8: {"zh": "測地曲率", "en": "geodesic curvature"},
  9: {"zh": "測地線", "en": "geodesics"},
  10: {"zh": "曲面自己知道的事", "en": "what a surface knows by itself"},
 }

 def _globe(self, lats=(90,), lons=(0, 90), h=1.70):
  w = self._win([((-1.3, -1.2), (1.3, 1.3))], FIG[0], FIG[1], 3.0, h); return w, self._ball(w, lats=lats, lons=lons, sw=1.0)

 def _b0(self):
  w, f = self._globe(lats=(), lons=(0, 90)); P = [-0.35 + 0.42 * k for k in range(5)]
  for T, c, k in ((PI / 2, ACCENT_B, 1), (PI / 3, WARN, 0)):
   f += self._split(w, [sph(T, 2 * PI * j / 72) for j in range(73)], c, 2.2)
   for p in P: f += self._vec3(w, sph(T, p), mulv(0.34, E2(T)(p)), c, 2.4, 0.08)
  return self._page(f, [("θ   =   π / 2", ACCENT_B), ("θ   =   π / 3", WARN)],
   ("赤道可以，高的緯線不行", "the equator will do, a higher circle will not"),
   ("沿著曲線，每一點放一個單位切向量 f ₁。如果它的變化完全垂直於曲面，就說這些向量是平行的",
    "put a unit tangent vector f ₁ at each point of a curve. If it changes only perpendicularly to the surface, the vectors are called parallel",
    "住在曲面上的人，看不到垂直方向的變化，所以覺得方向沒有變。右表最後一欄是切向的變化量",
    "someone living on the surface cannot see a change along the normal, so the direction seems constant. The last column is the tangential part"),
   grid=(("θ", "f ₁", "| f ₁ ′ | ₍ T ₎"), [((a, b, ms(r, ".1f")), ACCENT_B if r < 0.1 else WARN) for (a, b), r in zip((("π / 2", "∂ / ∂ φ"), ("π / 2", "∂ / ∂ θ"), ("π / 3", "∂ / ∂ φ"), ("π / 3", "∂ / ∂ θ")), R0)]), xs=(1.35, 3.35, 5.35), w=1.6)

 def _b1(self):
  w = self._win([((-1.5, -0.9), (1.6, 1.35))], FIG[0], FIG[1], 3.0, 1.70); V = lambda x, y, z: (x + 0.35 * y, 0.45 * y + z)
  f = [self._path(w, [V(*p) for p in ((-1.1, -1, 0), (1.1, -1, 0), (1.1, 1, 0), (-1.1, 1, 0), (-1.1, -1, 0))], DIM, 1.4)]
  for v, c in ((V(0.95, 0, 0), ACCENT_A), (V(0, 1.05, 0), ACCENT_B), (V(0, 0, 1.1), INK)): f += self._vec(w, (0, 0), v, c, 3)
  a = V(0, 0.75, 0.85); f += self._vec(w, (0, 0), a, WARN, 3) + [self._seg(w, a, V(0, 0.75, 0), DIM, 1.4)]
  return self._page(f, [("e ₁", ACCENT_A), ("e ₂", ACCENT_B), ("n", INK), ("d e ₁ / d s", WARN)],
   ("沒有 e ₂ 分量，就是平行", "no e ₂ part means parallel"),
   ("e ₁ 長度固定，所以它的變化只有兩個分量：沿著 e ₂，和沿著法向量 n。沿著 e ₂ 的那一份，就是 ω ₁₂",
    "e ₁ has constant length, so its change has two components only: along e ₂ and along the normal n. The part along e ₂ is ω ₁₂",
    "所以平行的條件是 ω ₁₂ 沿著標架的曲線是零。上一集剩下的那個形式，現在有意思了",
    "so parallel means that ω ₁₂ vanishes along the curve of frames. The form left over last time now has a meaning"),
   rows=[("( d e ₁ / d s , e ₁ )   =   0", DIM), ("( d e ₁ / d s , e ₂ )   =   ⟨ ξ , ω ₁₂ ⟩", ACCENT_B), ("( d e ₁ / d s , n )   =   ⟨ ξ , ω ₁₃ ⟩", INK)])

 def _b2(self):
  a = self._win([((-1.1, -0.1), (1.1, 1.1))], LX, FIG[1], 1.5, 1.2); A = [PI * k / 30 for k in range(31)]
  f = [self._path(a, [(r * math.cos(t), r * math.sin(t)) for t in A], ACCENT_B, 1.8) for r in (0.35, 0.7, 1.05)] + [self._seg(a, (0, 0), (1.05 * math.cos(t), 1.05 * math.sin(t)), ACCENT_B, 1.8) for t in (0, PI / 4, PI / 2, 3 * PI / 4, PI)]
  K = lambda r, t: CONE(r, t)[0]; b = self._win([[iso(K(1.05, t)) for t in A] + [(0, 0)]], RX, FIG[1], 1.35, 1.25)
  f += [self._space(b, [K(r, t) for t in A], ACCENT_A, 1.8) for r in (0.35, 0.7, 1.05)] + [self._space(b, [(0, 0, 0), K(1.05, t)], ACCENT_A, 1.8) for t in (0, PI / 4, PI / 2, 3 * PI / 4)]
  return self._page(f, [("ℝ ²", ACCENT_B), ("x ² + y ²   =   z ² / 3", ACCENT_A)],
   ("前三列相同，最後一列不同", "three rows agree, the last does not"),
   ("兩個曲面如果等距，ω ₁、ω ₂ 相同。由 (II.3)，兩邊 ω ₁₂ 的差，跟 ω ₁ 和 ω ₂ 外積都是零，所以差是零",
    "on isometric surfaces ω ₁ and ω ₂ agree. By (II.3) the difference of the two ω ₁₂ has zero wedge with both, so it is zero",
    "把平面剪一塊捲成圓錐，右表用 ( r , θ ) 比較。書上 465 頁的 ω ₁ ∧ ω ₂₁，應該是 ω ₂ ∧ ω ₂₁",
    "cut a piece of the plane and roll it into a cone; the table uses ( r , θ ). On page 465, ω ₁ ∧ ω ₂₁ should be ω ₂ ∧ ω ₂₁"),
   grid=(("", "ℝ ²", "x ² + y ² = z ² / 3"), [(r, c) for r, c in ((("ω ₁", "d r", "d r"), ACCENT_B), (("ω ₂", "r d θ", "r d θ"), ACCENT_B), (("ω ₁₂", "d θ", "d θ"), ACCENT_A), (("ω ₃₂", "0", "√3 d θ"), WARN))]), xs=(1.35, 3.10, 5.10), w=(1.0, 1.5, 1.9))

 def _b3(self):
  a = self._win([[iso((u, v, 0)) for u in (-1, 1) for v in (-1, 1)]], LX, FIG[1], 1.4, 1.2); b = self._win([((-1.05, -1.05), (1.05, 1.05))], RX, FIG[1], 1.35, 1.25); K = [-1, -0.5, 0, 0.5, 1]
  f = self._mesh(a, lambda u, v: (u, v, 0), K, K, ACCENT_B, 1.5) + self._ball(b, col=ACCENT_A, sw=1.3) + self._tags("K   =   0", ACCENT_B, "K   =   1", ACCENT_A)
  return self._page(f, [("ω ₁₂", INK), ("d ω ₁₂   =   − K Ω", ACCENT_A)],
   ("只給度量，就算得出 K", "K, from the metric alone"),
   ("d ω ₁₂ 等於 − K 乘上面積。左邊只跟度量有關，所以 K 也是：不管怎麼放進空間，曲率都一樣",
    "d ω ₁₂ is − K times the area form. The left side depends on the metric only, hence so does K, however the surface sits in space",
    "所以球面的地圖，不可能每一段長度都按比例。書上 465 頁這一行的 ω ₂₃，應該是 ω ₃₂",
    "so no map of a sphere on flat paper can keep all lengths in proportion. On page 465 the ω ₂₃ in this line should be ω ₃₂"),
   grid=(("‖ ζ ‖ ²", "ω ₁₂", "d ω ₁₂", "K"), tab([("d r ² + r ² d θ ²", "d θ", "0", "0"), ("d r ² + sin ² r d θ ²", "cos r d θ", "− sin r d r ∧ d θ", "1"), ("d r ² + sinh ² r d θ ²", "cosh r d θ", "sinh r d r ∧ d θ", "− 1")])), xs=(1.60, 3.30, 4.80, 5.95), w=(1.6, 1.1, 1.5, 0.5))

 def _b4(self):
  w = self._fig(-1.5, -0.95, 1.5, 1.45); t = PI / 5; f = [self._path(w, [(-1.35, -0.85), (1.35, -0.85), (1.35, 1.35), (-1.35, 1.35), (-1.35, -0.85)], DIM, 1.4)]
  for v, c, s in (((1, 0), ACCENT_A, 2.6), ((0, 1), ACCENT_A, 2.6), ((math.cos(t), math.sin(t)), ACCENT_B, 3.2), ((-math.sin(t), math.cos(t)), ACCENT_B, 3.2)): f += self._vec(w, (0, 0), (1.1 * v[0], 1.1 * v[1]), c, s, 0.11)
  f += [self._arc(w, 0, t, WARN, 2.4, r=0.5), self._dot(self._pt(w, 0, 0), INK, 0.06)]
  return self._page(f, [("f ₁ , f ₂", ACCENT_A), ("e ₁ , e ₂", ACCENT_B), ("τ", WARN)],
   ("τ 是標架對 f 轉的角度", "τ is the angle from f to e"),
   ("曲面不必放在空間裡，有度量就好。先在每一點選一組標架 f，其他標架用角度 τ 表示，再從 (II.3) 解出 ω ₁₂",
    "the surface need not lie in space: a metric is enough. Choose one frame f at each point, give the others by an angle τ, and solve (II.3)",
    "(II.3) 只有一個解，所以換一組 f，結果還是同一個形式。書上 466 頁這裡寫成 (II.4)",
    "(II.3) has only one solution, so another choice of f gives the same form. Page 466 refers to it as (II.4)"),
   grid=(("‖ ζ ‖ ²", "ω ₁₂"), tab([("d x ² + d y ²", "d τ"), ("d r ² + r ² d θ ²", "d τ + d θ"), ("d θ ² + sin ² θ d φ ²", "d τ + cos θ d φ"), ("d r ² + sinh ² r d θ ²", "d τ + cosh r d θ")])), w=2.4)

 def _b5(self):
  w = self._fig(-0.3, -1.75, 3.35, 0.75); f = self._cross(w, 0, 3.3, -1.7, 0.7)
  f += [self._seg(w, (0, 0), (PI, -PI / 2), ACCENT_B, 3), self._seg(w, (0, PI / 6), (PI, PI / 6 - PI / 2), ACCENT_A, 3)] + [self._seg(w, (p, -p / 2), (p, PI / 6 - p / 2), DIM, 1.6) for p in (PI / 3, 2 * PI / 3, PI)]
  return self._page(f, [("→   φ", DIM), ("↑   τ", DIM), ("τ ( 0 )   =   0°", ACCENT_B), ("τ ( 0 )   =   30°", ACCENT_A)],
   ("兩欄永遠差 30°", "always 30° apart"),
   ("給一條曲線和起點的向量，平行移動只有一種結果，因為 τ 的導數已經給定。兩個向量之間的角度，一路保持",
    "given a curve and a vector at its start, there is exactly one way to move it in parallel, since the derivative of τ is given. Angles are kept",
    "例子是球面 θ = π / 3 的緯線，直接在空間裡算。書上 467 頁的正負號，前後不一致",
    "the example is the circle θ = π / 3 on the sphere, computed directly in space. On page 467 the signs are not consistent"),
   grid=(("φ", "τ", "τ"), tab([(s, DEG(a), DEG(b)) for s, a, b in R5])), xs=(1.45, 3.35, 5.25), w=1.4)

 def _b6(self):
  w, f = self._globe(lats=(), lons=(0, 90)); T = PI / 4; c = LAT(T); f += self._split(w, [sph(T, 2 * PI * j / 72) for j in range(73)], DIM, 2.0)
  P0 = -1.2; v0 = E1(T)(P0)
  for k in range(7):
   p = P0 + 2 * PI * k / 6; v = carry(c, lambda x: x, v0, P0, p, 800) if k else v0; f += self._vec3(w, c(p), mulv(0.42, v), ACCENT_A if k == 0 else WARN if k == 6 else ACCENT_B, 3.2 if k in (0, 6) else 2.0, 0.09)
  return self._page(f, [("φ   =   0", ACCENT_A), ("φ   =   2 π", WARN)],
   ("差 2 π 的整數倍，就是面積", "up to 2 π, the turn is the area"),
   ("在球面上沿著緯線繞一圈，向量一路平行，回到起點卻轉了一個角。這個角剛好等於圍住的面積",
    "carry a vector in parallel once round a circle on the sphere. Back at the start it has turned, by an angle equal to the area enclosed",
    "赤道圍住 2 π，等於沒有轉。這不是巧合，下一集會看到，轉多少就是曲率的積分",
    "the equator encloses 2 π, which is no turn at all. Next time we see why: the turn is the integral of the curvature"),
   grid=(("θ", "Δ τ", "Δ τ + 2 π", "A"), tab([(s, ms(a, ".3f"), ms(a + 2 * PI, ".3f"), ms(A, ".3f")) for s, a, A in R6])), xs=(1.25, 2.75, 4.30, 5.70), w=1.3)

 def _b7(self):
  a = self._win([((-1.15, -0.15), (1.15, 1.15))], LX, FIG[1], 1.5, 1.2); A = [PI * k / 30 for k in range(31)]
  f = [self._path(a, [(1.05 * math.cos(t), 1.05 * math.sin(t)) for t in A], ACCENT_B, 1.6), self._seg(a, (-1.05, 0), (1.05, 0), ACCENT_B, 1.6), self._path(a, [(0.7 * math.cos(t), 0.7 * math.sin(t)) for t in A], DIM, 1.4)]
  for t in (0.12, PI / 3, 2 * PI / 3, PI - 0.12): f += self._vec(a, (0.7 * math.cos(t), 0.7 * math.sin(t)), (0.32, 0), ACCENT_A, 2.6, 0.08)
  K = lambda r, t: CONE(r, t)[0]; b = self._win([[iso(K(1.05, t)) for t in A] + [(0, 0)]], RX, FIG[1], 1.35, 1.25)
  f += [self._space(b, [K(1.05, t) for t in A], ACCENT_B, 1.6), self._space(b, [K(0.7, t) for t in A], DIM, 1.4)] + [self._space(b, [(0, 0, 0), K(1.05, t)], ACCENT_B, 1.3) for t in (0, PI / 4, PI / 2, 3 * PI / 4)]
  for t, c in ((0.12, ACCENT_A), (PI - 0.12, WARN)):
   x, e, g, _ = CONE(0.7, t); f += self._vec3(b, x, mulv(0.34, add(mulv(math.cos(t), e), mulv(-math.sin(t), g))), c, 2.8, 0.08)
  return self._page(f, [("K   =   0", ACCENT_B), ("Δ τ   =   − π", WARN)],
   ("尖點藏著曲率", "the tip hides curvature"),
   ("左邊的半圓捲起來，兩條直邊黏成一條，就是上面那個圓錐。攤平看，向量一路都朝右，可是黏起來之後方向相反",
    "roll up the half disc and glue its straight edges: the same cone as before. Flat, the vector always points right; once glued, it is reversed",
    "圓錐處處是平的，沒有繞過尖點就不會轉。繞過尖點，會轉掉攤平時缺少的那個角度",
    "a cone is flat everywhere, so a loop that avoids the tip gives no turn. Round the tip, the turn is the angle missing from the flat picture"),
   rows=[("ω ₁₂   =   d τ + d θ   =   0", INK), ("θ   :   0   →   π", ACCENT_B), ("τ   :   0   →   − π", WARN), ("2 π − π   =   π", DIM)])

 def _b8(self):
  w, f = self._globe(lats=(), lons=(0, 90)); f += self._split(w, [sph(PI / 2, 2 * PI * j / 72) for j in range(73)], ACCENT_B, 3.0) + self._split(w, [sph(PI / 3, 2 * PI * j / 72) for j in range(73)], WARN, 3.0)
  for T, c in ((PI / 2, ACCENT_B), (PI / 3, WARN)): f += self._vec3(w, sph(T, 0.5), mulv(0.45, E2(T)(0.5)), c, 3)
  return self._page(f, [("θ   =   π / 2", ACCENT_B), ("θ   =   π / 3", WARN)],
   ("零，就是在曲面上直走", "zero means going straight"),
   ("把曲線自己的單位切向量當成 e ₁，拉回 ω ₁₂，就是測地曲率：曲線在曲面上轉彎有多快",
    "take the unit tangent of the curve itself as e ₁ and pull back ω ₁₂: this is the geodesic curvature, the rate of turning within the surface",
    "在平面上就是普通的曲率。圓柱上的螺旋線在空間裡是彎的，在圓柱上卻沒有轉彎",
    "in the plane it is the ordinary curvature. A helix on a cylinder is curved in space, yet within the cylinder it never turns"),
   grid=(("M", "γ", "κ"), tab([(m, g, M3(k)) for (m, g), k in zip((("ℝ ²", "r   =   2"), ("S ²", "θ   =   π / 3"), ("S ²", "θ   =   π / 2"), ("S ¹ × ℝ", "z   =   φ / 2")), R8)])), xs=(1.45, 3.45, 5.35), w=1.6)

 def _b9(self):
  w, f = self._globe(lats=(90,), lons=(0, 90)); f += self._split(w, [GC(2 * PI * j / 72) for j in range(73)], ACCENT_A, 3.2) + self._vec3(w, (1, 0, 0), (0, 0.42, 0.42), WARN, 3.2) + [self._dot(self._pt(w, *iso((1, 0, 0))), INK, 0.06)]
  return self._page(f, [("γ ( s )", ACCENT_A), ("γ ′ ( 0 )", WARN)],
   ("走 2 π，回到起點", "after 2 π it is back"),
   ("測地曲率是零的曲線，叫測地線。它滿足二階微分方程，所以給一個起點和一個方向，就只有一條",
    "a curve with zero geodesic curvature is a geodesic. It solves a second-order differential equation: one point and one direction fix it",
    "右表在球面上用方程一步一步算，走出來的是大圓。短距離內它最短，書上把證明放在習題裡",
    "the table follows the equation step by step on the sphere, and a great circle comes out. Locally it is shortest: the book proves this in exercises"),
   grid=(("s", "x", "y", "z"), tab([(s, *map(M3, r)) for s, r in R9])), xs=(1.30, 2.85, 4.25, 5.65), w=1.25)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("ω ₁ , ω ₂", ACCENT_B), ("ω ₁₂", INK), ("K , κ , γ", ACCENT_A)))] + self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("‖ ζ ‖ ²", ACCENT_B), ("∥", INK), ("K", ACCENT_A)],
   ("全都從度量來", "all of it from the metric"),
   ("整理一下：度量決定 ω ₁₂，ω ₁₂ 決定什麼叫平行、什麼叫直走，還有曲率",
    "to sum up: the metric determines ω ₁₂, and ω ₁₂ decides what is parallel, what is straight, and how large the curvature is",
    "這些都不需要外面的空間。下一集把曲率積分起來，會得到跟形狀無關的整數",
    "none of this needs a surrounding space. Next we integrate the curvature, and find a whole number that does not depend on the shape"),
   rows=[("ω ₁₂   =   0      ∥", INK), ("γ * ω ₁₂   =   κ d s", ACCENT_A), ("d ω ₁₂   =   − K Ω", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE135ZH, AdvCalcE135EN = make(AdvCalcE135Base, "135", prefix="AdvCalcE")

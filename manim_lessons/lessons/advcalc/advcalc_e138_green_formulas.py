"""advcalc E138 -- chapter 12, section 2 (book pp. 476 - 477).

The Laplacian as d * d u, Green's two formulas, the representation of u ( 0 )
by boundary values, (2.3) and (2.4), and the mean value property (2.5).

Ours: every function, region and number; both sides of each formula are
integrated separately in `potential.py`.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.forms import gens
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import circle, cube, disc, dot, grad, lap, norm, solid, sphere
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))

# ── beat 0: d * d u, exact ──────────────────────────────────────────
(x, y), (dx, dy) = gens(2); vol = dx * dy; U0 = [x * x * y, x * x + y * y, x * y, x * x - y * y]
R0 = [(u.show(), u.d().star().show(), u.d().star().d().show()) for u in U0]
assert U0[0].d().star().d() == 2 * y * vol and U0[1].d().star().d() == 4 * vol and not U0[2].d().star().d().t and not U0[3].d().star().d().t

# ── beats 1, 2, 3: Green's formulas on the unit disc ────────────────
F = {"1": lambda p: 1.0, "x": lambda p: p[0], "x y": lambda p: p[0] * p[1], "x ²": lambda p: p[0] ** 2, "x ² + y ²": lambda p: p[0] ** 2 + p[1] ** 2, "x ² − y ²": lambda p: p[0] ** 2 - p[1] ** 2, "r ⁴": lambda p: dot(p, p) ** 2}
bd = lambda u, v: circle(lambda p, n: u(p) * dot(grad(v, p), n)); D = lambda u, v: disc(lambda p: dot(grad(u, p), grad(v, p))); ul = lambda u, v: disc(lambda p: u(p) * lap(v, p))
def q(v):
 """A multiple of pi, as it is written."""
 for d in (1, 2, 3, 4, 6, 8):
  k = v / PI * d
  if abs(k - round(k)) < 1e-4:
   k = round(k)
   if k == 0: return "0"
   return ("− " if k < 0 else "") + ("" if abs(k) == 1 else f"{abs(k)} ") + "π" + (f" / {d}" if d > 1 else "")
 raise ValueError(v)
R1 = []
for a, b in (("1", "x ² + y ²"), ("x ²", "x ²"), ("x ²", "x ² + y ²"), ("x ²", "x ² − y ²")):
 u, v = F[a], F[b]; l, d, r = bd(u, v), D(u, v), ul(u, v); assert abs(l - d - r) < 1e-4; R1.append((a, b, q(l), q(d), q(r)))
R2 = [(a, q(D(F[a], F[a]))) for a in ("1", "x", "x y", "x ² + y ²")]; assert [r[1] for r in R2] == ["0", "π", "π / 2", "2 π"]
R3 = []
for a, b in (("1", "x ² + y ²"), ("1", "x ²"), ("x ²", "r ⁴"), ("x y", "x ² − y ²")):
 u, v = F[a], F[b]; l, r = bd(u, v) - bd(v, u), ul(u, v) - ul(v, u); assert abs(l - r) < 1e-4; R3.append((a, b, q(l), q(r)))

# ── beat 4: the Laplacian of r^k and of log r ───────────────────────
for n in (2, 3, 4):
 p = (0.6, 0.5, -0.3, 0.4)[:n]; r = norm(p)
 for k in (-3, -2, -1, 1, 2): assert abs(lap(lambda w: norm(w) ** k, p) - k * (k + n - 2) * r ** (k - 2)) < 2e-3
assert abs(lap(lambda w: math.log(norm(w)), (0.6, 0.5))) < 1e-5

# ── beats 5, 6: u = ( 1 + x )^2 and others, n = 3 ───────────────────
TAU = lambda p, n: dot(p, n) / norm(p) ** 3
W = [("( 1 + x ) ²", lambda p: (1 + p[0]) ** 2), ("2 + x y + z", lambda p: 2 + p[0] * p[1] + p[2]), ("x ² + y ² + z ²", lambda p: dot(p, p)), ("1 − x ⁴", lambda p: 1 - p[0] ** 4)]
def small(u, e):
 """The two integrals over the sphere of radius e, both divided by A = 4 pi."""
 return sphere(lambda p, n: u(p) * TAU(p, n), e) / 4 / PI, sphere(lambda p, n: dot(grad(u, p), n) / e, e) / 4 / PI
R5 = [(e, *small(W[0][1], e)) for e in (0.5, 0.1, 0.01)]; assert all(near(r[1:], (1 + r[0] ** 2 / 3, 2 * r[0] ** 2 / 3)) for r in R5)
R6 = []
for s, u in W:
 b = sphere(lambda p, n: u(p) * TAU(p, n) + dot(grad(u, p), n) / norm(p)) / 4 / PI; i = -solid(lambda p: lap(u, p) / norm(p)) / 4 / PI
 assert abs(b + i - u((0.0, 0.0, 0.0))) < 1e-3; R6.append((s, b, i, b + i))

# ── beat 7: harmonic functions, over the surface of a cube ──────────
H = [("1 + x", lambda p: 1 + p[0]), ("2 + x ² − y ²", lambda p: 2 + p[0] ** 2 - p[1] ** 2), ("e ˣ cos y", lambda p: math.exp(p[0]) * math.cos(p[1])), ("x ⁴ − 6 x ² y ² + y ⁴", lambda p: p[0] ** 4 - 6 * p[0] ** 2 * p[1] ** 2 + p[1] ** 4)]; R7 = []
for s, u in H:
 assert abs(lap(u, (0.3, -0.4, 0.2))) < 1e-4
 a, b = cube(lambda p, n: u(p) * TAU(p, n)) / 4 / PI, cube(lambda p, n: dot(grad(u, p), n) / norm(p)) / 4 / PI; assert abs(a + b - u((0.0, 0.0, 0.0))) < 1e-4; R7.append((s, a, b, a + b))

# ── beats 8, 9: averages over spheres about ( 1 , 0 , 0 ) and 0 ─────
avg = lambda u, c, a: sphere(lambda p, n: u(p), a, c) / 4 / PI / a / a
R8 = [(a, avg(H[2][1], (1.0, 0.0, 0.0), a), avg(H[1][1], (1.0, 0.0, 0.0), a)) for a in (0.5, 1.0, 2.0)]; assert all(near(r[1:], (math.e, 3)) for r in R8)
Z3 = (0.0, 0.0, 0.0); R9 = [(a, avg(lambda p: p[0] ** 2, Z3, a), avg(lambda p: p[0] ** 2 - p[1] ** 2, Z3, a), avg(lambda p: -dot(p, p), Z3, a)) for a in (0.5, 1.0, 2.0)]
assert all(near(r[1:], (r[0] ** 2 / 3, 0, -r[0] ** 2)) for r in R9)
N4 = lambda v: ms(v if abs(v) > 5e-5 else 0.0, ".4f")


class AdvCalcE138Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 138

 MODE_LABEL = {
  0: {"zh": "Laplace 算子", "en": "the Laplacian"},
  1: {"zh": "(2.1)：第一條 Green 公式", "en": "(2.1): Green's first formula"},
  2: {"zh": "D 是對稱的", "en": "D is symmetric"},
  3: {"zh": "(2.2)：交換再相減", "en": "(2.2): swap and subtract"},
  4: {"zh": "一個特別的函數", "en": "one special function"},
  5: {"zh": "挖掉原點，再把洞縮小", "en": "cut out the origin, then shrink"},
  6: {"zh": "(2.3)：還原原點的值", "en": "(2.3): recovering u ( 0 )"},
  7: {"zh": "(2.4)：調和函數只看邊界", "en": "(2.4): harmonic means boundary only"},
  8: {"zh": "(2.5)：平均值性質", "en": "(2.5): the mean value property"},
  9: {"zh": "不調和，就有偏差", "en": "not harmonic, not the mean"},
  10: {"zh": "一個點，一整圈", "en": "one point, all around it"},
 }

 def _blob(self, hole=0.0):
  w = self._fig(-1.75, -1.15, 1.75, 1.15); B = lambda t: ((1.55 + 0.16 * math.cos(3 * t)) * math.cos(t), (0.98 + 0.10 * math.sin(2 * t)) * math.sin(t)); f = [self._path(w, [B(2 * PI * k / 90) for k in range(91)], ACCENT_B, 3)]
  return w, f + ([self._arc(w, 0, 2 * PI, WARN, 2.8, r=hole)] if hole else []) + [self._dot(self._pt(w, 0, 0), INK, 0.055)]

 def _b0(self):
  w = self._fig(-0.1, -0.1, 2.3, 2.1); f = self._cross(w, 0, 2.2, 0, 2.0); c = (1.1, 1.0)
  for k, d in enumerate(((0.75, 0), (-0.75, 0), (0, 0.75), (0, -0.75))): f += [self._seg(w, c, (c[0] + d[0], c[1] + d[1]), DIM, 1.6), self._dot(self._pt(w, c[0] + d[0], c[1] + d[1]), ACCENT_B, 0.06)]
  f += [self._dot(self._pt(w, *c), WARN, 0.07)]
  return self._page(f, [("u ( x ± h )", ACCENT_B), ("u ( x )", WARN), ("Δ u   =   Σ ∂ ² u / ∂ x ᶦ ²", INK), ("n   =   2", DIM)],
   ("後兩個的 Δ u 是 0", "Δ u = 0 in the last two rows"),
   ("先取 d u，用星算子變成 n − 1 次形式，再取 d，得到函數乘上體積。這個函數就是 Δ u，所有二階偏導數的和",
    "take d u, star it into a form of degree n − 1, and apply d again: a function times the volume form. That function is Δ u, the sum of second partials",
    "它比較一點的值和周圍鄰居的平均。Δ u = 0 的函數叫調和函數，是這一章的主角",
    "it compares the value at a point with its neighbours. Functions with Δ u = 0 are called harmonic, and this chapter is about them"),
   grid=(("u", "* d u", "d * d u"), [(r, ACCENT_A if r[2] == "0" else ACCENT_B) for r in R0]), xs=(1.20, 3.30, 5.40), w=(1.3, 2.4, 1.5))

 def _b1(self):
  w, f = self._blob(); f = f[:1]
  for k in range(9):
   t = 2 * PI * k / 9 + 0.2; B = lambda t: ((1.55 + 0.16 * math.cos(3 * t)) * math.cos(t), (0.98 + 0.10 * math.sin(2 * t)) * math.sin(t)); a, b = B(t - 0.01), B(t + 0.01); n = (b[1] - a[1], a[0] - b[0]); m = math.hypot(*n); f += self._vec(w, B(t), (0.24 * n[0] / m, 0.24 * n[1] / m), ACCENT_A, 2.4, 0.07)
  return self._page(f, [("∂ U", ACCENT_B), ("* d v", ACCENT_A)],
   ("第三欄 = 第四欄 + 第五欄", "third = fourth + fifth"),
   ("對 u * d v 用 Stokes 定理。乘積法則給出兩項：一項是兩個梯度的內積，積分記作 D；另一項有 Δ v",
    "apply Stokes' theorem to u * d v. The product rule gives two terms: the scalar product of the gradients, whose integral is called D, and one with Δ v",
    "這就是高維的分部積分。右表在平面的單位圓盤上，三個積分各自用數值計算",
    "this is integration by parts in higher dimension. The table is on the unit disc in the plane, with the three integrals computed separately"),
   grid=(("u", "v", "∫ ₍ ∂U ₎ u * d v", "D", "∫ ₍ U ₎ u Δ v"), tab(R1)), xs=(1.05, 2.10, 3.60, 4.75, 5.75), w=(0.7, 1.0, 1.4, 0.8, 1.0))

 def _b2(self):
  w = self._fig(-1.4, -1.25, 1.4, 1.25); f = [self._arc(w, 0, 2 * PI, DIM, 1.8, r=1.1)]
  for a in (-0.7, -0.35, 0, 0.35, 0.7):
   for b in (-0.7, -0.35, 0, 0.35, 0.7):
    if math.hypot(a, b) < 0.9: f += self._vec(w, (a, b), (0.26 * b + 1e-9, 0.26 * a), ACCENT_A, 2.0, 0.05) if math.hypot(a, b) > 0.1 else [self._dot(self._pt(w, a, b), ACCENT_A, 0.035)]
  return self._page(f, [("u   =   x y", INK), ("grad u   =   ( y , x )", ACCENT_A)],
   ("只有常數得到 0", "only constants give 0"),
   ("D 是兩個梯度內積的積分，所以 u 和 v 可以交換。取 u = v，就是梯度長度平方的積分，不會是負的",
    "D is the integral of the scalar product of two gradients, so u and v may be exchanged. With u = v it is the integral of the squared gradient, never negative",
    "它量函數起伏有多大，在物理上常常就是能量。這一章後面，會用它來找調和函數",
    "it measures how much a function varies, and in physics it is often an energy. Later in the chapter it is used to find harmonic functions"),
   grid=(("u", "D [ u , u ]"), tab(R2)), w=1.9)

 def _b3(self):
  f = [self._sbox(FIG[0], 0.62, "u * d v", ACCENT_A, 1.5), self._sbox(FIG[0], -0.02, "v * d u", ACCENT_B, 1.5), self._sbox(FIG[0], -0.72, "D   −   D   =   0", DIM, 2.0), self._mid2("−", FIG[0], 0.30, DIM)]
  f += self._arrow((FIG[0], -0.27), (FIG[0], -0.47), DIM)
  return self._page(f, [("D [ u , v ]   =   D [ v , u ]", DIM)],
   ("兩欄分開算，完全相同", "computed apart, and equal"),
   ("把 (2.1) 的 u 和 v 交換，再相減，D 就消掉了。剩下的式子，邊界上一項，裡面一項，兩邊都是反對稱的",
    "swap u and v in (2.1) and subtract: D cancels. What remains has one term on the boundary and one inside, both changing sign under the swap",
    "如果 u 和 v 都是調和的，右邊是零，邊界上的積分就互相抵銷。右表還是單位圓盤",
    "if both u and v are harmonic the right side is zero, and the boundary integrals cancel. The table again uses the unit disc"),
   grid=(("u", "v", "∫ ₍ ∂U ₎", "∫ ₍ U ₎"), tab(R3)), xs=(1.25, 2.80, 4.30, 5.60), w=1.2)

 def _b4(self):
  at, f = self._curve4()
  return self._page(f, [("1 / r", ACCENT_A), ("− log r", ACCENT_B)],
   ("最後一欄，處處是 0", "the last column is 0 throughout"),
   ("取 v 等於 r 的 2 − n 次方。它的 * d v 剛好是 τ 的倍數，而 d τ = 0，所以 v 除了原點以外是調和的",
    "take v to be r to the power 2 − n. Its * d v is a multiple of τ, and d τ = 0, so v is harmonic away from the origin",
    "n = 2 的時候這個次方是零，要改用 log r。在原點它變成無限大，這正是接下來有用的地方",
    "for n = 2 that power is zero, and log r takes its place. At the origin v becomes infinite, which is exactly what will make it useful"),
   grid=(("n", "v", "* d v", "Δ v"), tab([("2", "log r", "τ", "0"), ("3", "1 / r", "− τ", "0"), ("4", "1 / r ²", "− 2 τ", "0"), ("n", "r ² ⁻ ⁿ", "− ( n − 2 ) τ", "0")], True)), xs=(1.15, 2.60, 4.25, 5.75), w=(0.6, 1.2, 1.7, 0.7))

 def _curve4(self):
  w = self._fig(-0.1, -1.0, 3.1, 3.3); f = self._cross(w, 0, 3.0, -0.9, 3.2)
  return w, f + [self._path(w, [(r / 40, 40 / r) for r in range(13, 121)], ACCENT_A, 3), self._path(w, [(r / 40, -math.log(r / 40)) for r in range(2, 99)], ACCENT_B, 3)]

 def _b5(self):
  w, f = self._blob(0.42)
  return self._page(f, [("∂ U", ACCENT_B), ("∂ B ₍ ε ₎", WARN), ("O", INK)],
   ("一個趨近 u(0)，一個消失", "one tends to u(0), one fades"),
   ("v 在原點不能用，所以先挖掉半徑 ε 的小球。(2.2) 在剩下的區域成立，小球面上多出兩個積分",
    "v fails at the origin, so first remove a small ball of radius ε. Then (2.2) holds on the rest, with two extra integrals over the small sphere",
    "例子是 u = ( 1 + x ) ²，n = 3，都除以 4 π。書上 477 頁的 ε ⁿ ⁻ ²，應該是 ε ² ⁻ ⁿ",
    "the example is u = ( 1 + x ) ² with n = 3, divided by 4 π. On page 477 the factor ε ⁿ ⁻ ² should be ε ² ⁻ ⁿ"),
   grid=(("ε", "∫ u τ / 4 π", "∫ * d u / 4 π ε"), tab([(f"{e:g}", ms(a, ".6f"), ms(b, ".6f")) for e, a, b in R5])), xs=(1.35, 3.25, 5.25), w=1.6)

 def _b6(self):
  w, f = self._blob(); f += [self._arc(w, 0, 2 * PI, DIM, 1.1, r=r) for r in (0.25, 0.5, 0.75)]
  return self._page(f, [("∂ U   :   u , * d u", ACCENT_B), ("U   :   Δ u", DIM), ("u ( 0 )", INK)],
   ("兩欄相加，就是 u(0)", "the two add up to u(0)"),
   ("讓 ε 趨近零，就得到 (2.3)：u 在原點的值，等於一個邊界上的積分，再減去裡面 Δ u 的積分",
    "let ε tend to zero and we have (2.3): the value of u at the origin is an integral over the boundary, minus an integral of Δ u inside",
    "右表用空間的單位球，中間兩欄是邊界項和內部項，都已經除以 4 π",
    "the table uses the unit ball in space. The middle columns are the boundary term and the interior term, both divided by 4 π"),
   grid=(("u", "∂ U", "U", "u ( 0 )"), tab([(s, N4(a), N4(b), ms(c if abs(c) > 1e-3 else 0.0, ".3f")) for s, a, b, c in R6])), xs=(1.50, 3.25, 4.55, 5.75), w=(1.6, 1.2, 1.2, 0.9))

 def _b7(self):
  from manim_lessons.lessons.advcalc.space import iso
  w = self._win([((-1.55, -1.45), (1.55, 1.5))], FIG[0], FIG[1], 3.0, 1.70); P = [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; f = []
  for i in range(8):
   for j in range(i):
    if sum(u != v for u, v in zip(P[i], P[j])) == 1: h = (-1, -1, -1) in (P[i], P[j]); f += [self._space(w, [P[i], P[j]], DIM if h else ACCENT_B, 1.2 if h else 2.8)]
  f += [self._dot(self._pt(w, *iso((0, 0, 0))), WARN, 0.08)]
  return self._page(f, [("∂ U", ACCENT_B), ("u ( 0 )", WARN)],
   ("只積表面，就知道中心", "the surface alone gives the centre"),
   ("如果 u 是調和的，裡面那一項消失。只要知道 u 和它的法向導數在邊界上的值，就知道原點的值",
    "if u is harmonic the interior term is gone. Knowing u and its normal derivative on the boundary is enough to know u at the origin",
    "邊界不必是球面。右表用立方體 | x | , | y | , | z | ≤ 1 的六個面，兩項分開積分再相加",
    "the boundary need not be a sphere. The table integrates over the six faces of the cube | x | , | y | , | z | ≤ 1, term by term, and adds"),
   grid=(("u", "∫ u τ / 4 π", "∫ * d u / 4 π r", "Σ"), tab([(s, N4(a), N4(b), N4(c)) for s, a, b, c in R7])), xs=(1.50, 3.20, 4.65, 5.80), w=(1.7, 1.2, 1.4, 0.9))

 def _b8(self):
  w = self._fig(-2.3, -1.15, 2.3, 1.15); f = [self._path(w, [(2.15 * math.cos(2 * PI * k / 80), 1.1 * math.sin(2 * PI * k / 80)) for k in range(81)], DIM, 1.6)]
  for c, rs in (((-0.85, 0.05), (0.3, 0.55, 0.78)), ((1.0, -0.1), (0.3, 0.6))): f += [self._arc(w, 0, 2 * PI, ACCENT_A, 2.2, r=r, c=c) for r in rs] + [self._dot(self._pt(w, *c), WARN, 0.06)]
  return self._page(f, [("S ₍ a ₎", ACCENT_A), ("x", WARN)],
   ("半徑換了，平均不變", "other radii, the same average"),
   ("邊界是球面的時候，第二項也是零。所以調和函數在一點的值，等於以它為中心、任何球面上的平均",
    "over a sphere the second term vanishes too. So a harmonic function at a point equals its average over any sphere about that point",
    "只要整個球都在定義域裡。右表的中心是 ( 1 , 0 , 0 )，值是 e 和 3。書上把半徑 a 印成了 ε",
    "the whole ball must lie in the domain. The table is centred at ( 1 , 0 , 0 ), with values e and 3. The book prints the radius a as ε here"),
   grid=(("a", "e ˣ cos y", "2 + x ² − y ²"), tab([(f"{a:g}", ms(p, ".5f"), ms(q_, ".5f")) for a, p, q_ in R8])), xs=(1.35, 3.25, 5.25), w=1.6)

 def _b9(self):
  w = self._fig(-1.3, -1.35, 1.3, 1.35); f = self._cross(w, -1.2, 1.2, -1.2, 1.2); T = [k / 20 for k in range(-20, 21)]
  f += [self._path(w, [(t, t * t) for t in T], ACCENT_B, 3), self._path(w, [(t, 0) for t in T], ACCENT_A, 3), self._path(w, [(t, -t * t) for t in T], WARN, 3)]
  return self._page(f, [("Δ u   >   0", ACCENT_B), ("Δ u   =   0", ACCENT_A), ("Δ u   <   0", WARN)],
   ("三個函數在原點都是 0", "all three are 0 at the origin"),
   ("如果 Δ u 是正的，周圍的平均比中心大；是負的，就比中心小。(2.3) 的內部項，就是這個偏差",
    "where Δ u is positive the average around is larger than the value at the centre, and where it is negative, smaller. The interior term is this difference",
    "所以調和函數是剛剛好平衡的函數。第八節會研究平均永遠比較大的那一種",
    "so harmonic functions are the perfectly balanced ones. Section 8 will study functions whose averages are never smaller than the centre"),
   grid=(("a", "x ²", "x ² − y ²", "− r ²"), tab([(f"{a:g}", N4(p), N4(r), N4(s)) for a, p, r, s in R9])), xs=(1.25, 2.80, 4.30, 5.70), w=1.25)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("∫ ₍ ∂U ₎ ω   =   ∫ ₍ U ₎ d ω", DIM), ("v   =   r ² ⁻ ⁿ", ACCENT_B), ("u ( 0 )", ACCENT_A)))] + self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("Δ u   =   0", INK)],
   ("中心就是平均", "the centre is the average"),
   ("整理一下：Green 公式配上 r 的 2 − n 次方，就把邊界的值變成中心的值。對球面來說，就是平均",
    "to sum up: Green's formula with r to the power 2 − n turns boundary values into the value at the centre. For a sphere it is the average",
    "下一集看它的後果：調和函數在區域裡面，不可能有最大值，除非是常數",
    "next come the consequences: a harmonic function cannot have a maximum inside its region, unless it is constant"),
   rows=[("∫ ₍ ∂U ₎ u * d v − v * d u   =   ∫ ₍ U ₎ u Δ v − v Δ u", INK), ("Δ u = 0   :   ∂ U   →   u ( 0 )", ACCENT_B), ("u ( 0 )   =   ∫ u d S / ∫ d S", ACCENT_A)])

 def _mid2(self, s, x, y, col):
  return self._sym(y, s, col, x=x, w=0.6)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE138ZH, AdvCalcE138EN = make(AdvCalcE138Base, "138", prefix="AdvCalcE")

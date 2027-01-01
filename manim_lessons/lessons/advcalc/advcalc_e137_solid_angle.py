"""advcalc E137 -- chapter 12, section 1 (book pp. 474 - 476 top).

r dr and its star, the volumes of balls and spheres, and the element of solid
angle tau = * r dr / r^n: closed, and equal to dS / R^(n-1) on spheres.

Ours: every surface, curve and number. The integrals are computed numerically
with the formula for tau.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.forms import gens
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import area, ball_vol, cube, dot, gauss, grad, norm, sphere
from manim_lessons.lessons.advcalc.space import SpaceArt, iso, sph
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))

# ── beat 1: * r dr is E put into the volume form; exact ─────────────
def star_r(n):
 X, D = gens(n); om = D[0]
 for d in D[1:]: om = om * d
 return om.inner(list(X)), om
R1 = []
for n in (2, 3):
 w, om = star_r(n); assert w.d() == n * om; R1.append((str(n), w.show(), w.d().show()))

# ── beat 2: volumes and areas ───────────────────────────────────────
R2 = [(2, "π", "2 π"), (3, "4 π / 3", "4 π"), (4, "π ² / 2", "2 π ²"), (5, "8 π ² / 15", "8 π ² / 3")]
VAL = {2: (PI, 2 * PI), 3: (4 * PI / 3, 4 * PI), 4: (PI ** 2 / 2, 2 * PI ** 2), 5: (8 * PI ** 2 / 15, 8 * PI ** 2 / 3)}
for n, (v, a) in VAL.items():
 assert near((ball_vol(n), area(n)), (v, a)) and abs(gauss(lambda r: r ** (n - 1) * a, 0, 1) - v) < 1e-9
 if n > 2: assert abs(2 * gauss(lambda t: math.sin(t) * ball_vol(n - 1) * math.sin(t) ** (n - 1), 0, PI / 2) - v) < 1e-6     # slices

# ── beats 3, 7: solid angle through surfaces in space ───────────────
TAU = lambda p, n: dot(p, n) / norm(p) ** 3
CUBE = cube(TAU); assert abs(CUBE - 4 * PI) < 1e-6
PLANE = 2 * PI * gauss(lambda t: math.sin(t), 0, PI / 2); assert abs(PLANE - 2 * PI) < 1e-9
SQUARE = gauss(lambda u: gauss(lambda v: (u * u + v * v + 1) ** -1.5, -1, 1), -1, 1); assert abs(SQUARE - 2 * PI / 3) < 1e-6
R7 = []
for c in (0.0, 0.5, 2.0, 3.0): v = sphere(TAU, 1.0, (c, 0.0, 0.0)); R7.append((c, v)); assert abs(v - (4 * PI if c < 1 else 0)) < 1e-4

# ── beat 4: two ways to evaluate tau on two vectors ─────────────────
def det3(a, b, c): return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])
def push(x, v):
 """rho_* v for rho ( x ) = x / | x |."""
 r = norm(x); return tuple(v[i] / r - x[i] * dot(x, v) / r ** 3 for i in range(3))
R4 = []
for x, a, b in (((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((0, 0, 2), (1, 0, 0), (0, 1, 0)), ((2, 0, 0), (0, 4, 0), (0, 0, 2)), ((0, 0, 2), (0, 0, 1), (0, 1, 0))):
 r = norm(x); one = det3(tuple(c / r for c in x), push(x, a), push(x, b)); two = det3(x, a, b) / r ** 3; assert abs(one - two) < 1e-12; R4.append((x, a, b, two))

# ── beat 5: the divergence of x / r^k in space ──────────────────────
def div(k, p):
 return sum(grad(lambda q: q[i] / norm(q) ** k, p)[i] for i in range(3))
for k in (0, 1, 2, 3, 4):
 for p in ((0.6, 0.3, 0.8), (1.5, -0.4, 0.2)): assert abs(div(k, p) - (3 - k) / norm(p) ** k) < 1e-5

# ── beat 6: caps of the same cone on spheres of radius R ────────────
CAP = 2 * PI * (1 - math.cos(PI / 6)); R6 = [(R, CAP * R * R, CAP) for R in (1, 2, 3)]
for R, A, _ in R6: assert abs(gauss(lambda t: 2 * PI * R * R * math.sin(t), 0, PI / 6) - A) < 1e-9

# ── beat 8: closed curves in the plane, tau = ( x dy - y dx ) / r^2 ─
def turns(c, n=4000):
 s = 0.0
 for k in range(n):
  t = 2 * PI * (k + 0.5) / n; h = 1e-5; (x, y), (a, b), (p, q) = c(t), c(t + h), c(t - h); s += (x * (b - q) - y * (a - p)) / 2 / h / (x * x + y * y)
 return s * 2 * PI / n
FOLD = lambda t: ((1 + 0.2 * math.cos(3 * t)) * math.cos(t + 0.9 * math.sin(2 * t)), (1 + 0.2 * math.cos(3 * t)) * math.sin(t + 0.9 * math.sin(2 * t)))
CV = [("1", lambda t: (math.cos(t), math.sin(t)), 1), ("2", FOLD, 1), ("3", lambda t: ((0.75 + 0.35 * math.cos(t)) * math.cos(2 * t), (0.75 + 0.35 * math.cos(t)) * math.sin(2 * t)), 2), ("4", lambda t: (math.sin(t) * 1.0, 0.6 * math.sin(2 * t) + 0.35), None)]
W8 = [turns(c) / 2 / PI for _, c, _ in CV]; assert near(W8[:3], (1, 1, 2), 1e-4) and abs(W8[3] - round(W8[3])) < 1e-4
I = lambda v: str(v).replace("-", "− ")
V3 = lambda p: "( " + " , ".join(I(c) for c in p) + " )"


class AdvCalcE137Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 137

 MODE_LABEL = {
  0: {"zh": "從原點看出去，佔多少", "en": "how much of the view it fills"},
  1: {"zh": "r d r 和它的星", "en": "r d r and its star"},
  2: {"zh": "球和球面", "en": "balls and spheres"},
  3: {"zh": "立體角元素 τ", "en": "the element of solid angle, τ"},
  4: {"zh": "τ 的公式", "en": "a formula for τ"},
  5: {"zh": "d τ 是零", "en": "d τ is zero"},
  6: {"zh": "放大 R 倍", "en": "R times as large"},
  7: {"zh": "有沒有包住原點", "en": "is the origin inside?"},
  8: {"zh": "重疊的地方，正負抵銷", "en": "overlaps cancel by sign"},
  9: {"zh": "剛好是這個次方", "en": "exactly this power"},
  10: {"zh": "整理：立體角", "en": "to sum up: solid angle"},
 }

 def _b0(self):
  w = self._fig(-0.1, -0.35, 3.0, 1.75); a, b = 0.12, 0.72; f = [self._seg(w, (0, 0), (2.9 * math.cos(t), 2.9 * math.sin(t)), DIM, 1.6) for t in (a, b)]
  C = lambda t: 2.15 + 0.28 * math.sin(7 * t) + 0.25 * t; T = [a + (b - a) * k / 40 for k in range(41)]
  f += [self._path(w, [(math.cos(t), math.sin(t)) for t in T], ACCENT_A, 4), self._path(w, [(C(t) * math.cos(t), C(t) * math.sin(t)) for t in T], ACCENT_B, 3), self._path(w, [(math.cos(k / 40 * 1.5 - 0.3), math.sin(k / 40 * 1.5 - 0.3)) for k in range(41)], DIM, 1.2), self._dot(self._pt(w, 0, 0), INK, 0.06)]
  return self._page(f, [("S", ACCENT_B), ("ρ ( S )", ACCENT_A), ("r   =   1", DIM)],
   ("投影到單位球面，量它的大小", "project to the unit sphere and measure"),
   ("站在原點看一塊曲面 S，它擋住多少視野？把 S 沿著半徑投影到單位球面，投影的面積就叫立體角",
    "stand at the origin and look at a surface S. How much of the view does it block? Project it along the radii to the unit sphere: that area is the solid angle",
    "平面上就是普通的角度，投影到單位圓的弧長。這一章在 n 維空間做位勢論，先準備這個工具",
    "in the plane it is the ordinary angle, an arc of the unit circle. This chapter is potential theory in dimension n, and this is its first tool"),
   rows=[("n   =   2   :   2 π", ACCENT_A), ("n   =   3   :   4 π", ACCENT_B), ("n   :   A ₍ n−1 ₎", INK)])

 def _b1(self):
  w = self._fig(-1.35, -1.25, 1.35, 1.25); f = [self._arc(w, 0, 2 * PI, DIM, 1.6, r=0.8), self._dot(self._pt(w, 0, 0), INK, 0.05)]
  for k in range(8): t = PI / 4 * k; f += self._vec(w, (0.8 * math.cos(t), 0.8 * math.sin(t)), (0.38 * math.cos(t), 0.38 * math.sin(t)), ACCENT_A, 2.6, 0.08)
  return self._page(f, [("r d r   =   Σ x ᶦ d x ᶦ", ACCENT_A), ("* r d r", ACCENT_B)],
   ("d 之後，是 n 倍的體積", "after d: n times the volume"),
   ("r 是到原點的距離。把 r ² 微分，得到 r d r。再用星算子，變成 n − 1 次形式，可以在球面上積分",
    "r is the distance to the origin. Differentiating r ² gives r d r, and the star operator turns it into a form of degree n − 1, ready for spheres",
    "它其實就是把徑向的向量場放進體積形式。右邊是精確計算",
    "it is the radial vector field put into the volume form. The right side is computed exactly"),
   rows=[(f"n = {n}   :   {s}", c) for (n, a, b), c in zip(R1, (ACCENT_A, ACCENT_B)) for s in (a, "d   →   " + b)])

 def _b2(self):
  w = self._fig(-1.35, -1.25, 1.35, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_A, 3.2, r=1.1)] + [self._arc(w, 0, 2 * PI, ACCENT_B, 1.4, r=r) for r in (0.22, 0.44, 0.66, 0.88)]
  return self._page(f, [("V ₍ n ₎", ACCENT_B), ("A ₍ n−1 ₎", ACCENT_A)],
   ("右欄是中欄的 n 倍", "the right is n times the middle"),
   ("把球切成一層一層的球面，每一層的面積是 r 的 n − 1 次方乘上 A。從 0 積到 1，就得到 V 等於 A 除以 n",
    "slice the ball into spheres. The one of radius r has area A times r to the power n − 1. Integrating from 0 to 1 gives V, which is A over n",
    "用 Stokes 定理也得到同一件事，所以 * r d r 限制在單位球面上，就是面積形式",
    "Stokes' theorem gives the same, and so * r d r restricted to the unit sphere is exactly its area form"),
   grid=(("n", "V ₍ n ₎", "A ₍ n−1 ₎"), tab([(str(n), a, b) for n, a, b in R2])), xs=(1.45, 3.35, 5.25), w=1.5)

 def _b3(self):
  w = self._win([((-1.55, -1.45), (1.55, 1.5))], FIG[0], FIG[1], 3.0, 1.70); P = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; f = []
  for i in range(8):
   for j in range(i):
    if sum(u != v for u, v in zip(P[i], P[j])) == 1: h = (-1, -1, -1) in (P[i], P[j]); f += [self._space(w, [P[i], P[j]], DIM if h else ACCENT_B, 1.2 if h else 2.2)]
  E = [(1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1), (1, -1, -1)]; pr = []
  for a, b in zip(E, E[1:]):
   for k in range(13): q = tuple(u + (v - u) * k / 12 for u, v in zip(a, b)); r = norm(q); pr.append(tuple(c / r for c in q))
  f += [self._space(w, pr, ACCENT_A, 3.4)] + [self._space(w, [(0, 0, 0), e], DIM, 1.1) for e in E[:4]] + [self._dot(self._pt(w, 0, 0), INK, 0.05)]
  return self._page(f, [("x   =   1", ACCENT_B), ("ρ ( S )", ACCENT_A)],
   ("六個面一樣，各佔六分之一", "six equal faces, a sixth each"),
   ("ρ 把每一點沿半徑送到單位球面。把球面的面積形式用 ρ 拉回來，就是立體角元素 τ",
    "ρ sends each point along its radius to the unit sphere. Pulling the area form of the sphere back by ρ gives the element of solid angle, τ",
    "所以在任何曲面上積 τ，得到投影的面積，方向和重複次數都算進去。右表都用積分算過",
    "so integrating τ over a surface gives the area of its projection, counting orientation and repetition. The table was integrated"),
   grid=(("S", "∫ ₍ S ₎ τ", ""), tab([("r   =   1", "4 π", ms(4 * PI, ".4f")), ("| x | , | y | , | z |   ≤   1", "4 π", ms(CUBE, ".4f")), ("x = 1 ,  | y | , | z | ≤ 1", "2 π / 3", ms(SQUARE, ".4f")), ("x   =   1", "2 π", ms(PLANE, ".4f"))])), xs=(1.95, 4.20, 5.60), w=(2.3, 1.1, 1.2))

 def _b4(self):
  w = self._fig(-0.15, -0.2, 2.75, 1.65); f = [self._seg(w, (0, 0), (2.5, 0.95), DIM, 1.5), self._arc(w, -0.12, 1.25, DIM, 1.5)]; d = (2.5 / norm((2.5, 0.95)), 0.95 / norm((2.5, 0.95))); x = (2 * d[0], 2 * d[1]); g = (-d[1], d[0])
  f += self._vec(w, (0, 0), x, INK, 2.2) + self._vec(w, x, (0.75 * g[0], 0.75 * g[1]), ACCENT_B, 3) + self._vec(w, d, (0.375 * g[0], 0.375 * g[1]), ACCENT_A, 3) + self._vec(w, x, (0.5 * d[0], 0.5 * d[1]), WARN, 3)
  return self._page(f, [("x", INK), ("ξ", ACCENT_B), ("ρ ₍ * ₎ ξ", ACCENT_A), ("ρ ₍ * ₎ ξ   =   0", WARN)],
   ("遠兩倍，只剩四分之一", "twice as far, a quarter of it"),
   ("τ 就是 * r d r 除以 r 的 n 次方。理由：與球面相切的向量，投影後縮小 r 倍；沿著半徑的向量，投影後是零",
    "τ is * r d r divided by r to the power n. Vectors tangent to the sphere shrink by the factor r when projected; radial ones become zero",
    "兩邊在這兩種向量上都相同，所以處處相同。右表兩種算法都做過，n = 3，最後一列有一個徑向的向量",
    "the two sides agree on both kinds of vectors, hence everywhere. The table was computed in both ways for n = 3; its last row has a radial vector"),
   grid=(("x", "ξ ₁", "ξ ₂", "τ"), tab([(V3(x), V3(a), V3(b), "1 / 4" if abs(t - 0.25) < 1e-9 else str(int(round(t)))) for x, a, b, t in R4])), xs=(1.35, 2.90, 4.45, 5.75), w=1.35)

 def _b5(self):
  w = self._fig(-0.1, -0.35, 3.0, 1.75); a, b = 0.15, 0.7; T = [a + (b - a) * k / 30 for k in range(31)]; f = []
  for r, c in ((1.3, ACCENT_A), (2.5, ACCENT_B)): f += [self._path(w, [(r * math.cos(t), r * math.sin(t)) for t in T], c, 3.6)]
  f += [self._seg(w, (1.3 * math.cos(t), 1.3 * math.sin(t)), (2.5 * math.cos(t), 2.5 * math.sin(t)), WARN, 2.2) for t in (a, b)] + [self._seg(w, (0, 0), (1.3 * math.cos(t), 1.3 * math.sin(t)), DIM, 1.2) for t in (a, b)] + [self._dot(self._pt(w, 0, 0), INK, 0.05)]
  return self._page(f, [("− ∫ τ", ACCENT_A), ("+ ∫ τ", ACCENT_B), ("0", WARN)],
   ("進去多少，出來多少", "what enters also leaves"),
   ("τ 是從 n − 1 維的球面拉回來的。在球面上，n − 1 次形式的 d 一定是零，拉回來也是零",
    "τ is pulled back from the sphere, which has dimension n − 1. There any form of degree n − 1 has d equal to zero, and so does its pullback",
    "左圖是一段圓錐：近的一面和遠的一面投影相同，側面投影沒有面積，總和是零",
    "the picture is a piece of a cone: the near and the far face have the same projection, and the sides project to no area. The total is zero"),
   rows=[("τ   =   ρ * i * ( * r d r )", INK), ("d τ   =   ρ * ( d i * ( * r d r ) )", ACCENT_A), ("d τ   =   ρ * ( 0 )   =   0", ACCENT_B)])

 def _b6(self):
  a = PI / 6
  w = self._fig(-0.15, -1.75, 3.45, 1.75); f = [self._seg(w, (0, 0), (3.3 * math.cos(s * a), 3.3 * math.sin(s * a)), DIM, 1.5) for s in (-1, 1)] + [self._arc(w, -a, a, c, 3.4, r=R) for R, c in ((1, ACCENT_A), (2, ACCENT_B), (3, WARN))] + [self._dot(self._pt(w, 0, 0), INK, 0.05)]
  return self._page(f, [("R   =   1", ACCENT_A), ("R   =   2", ACCENT_B), ("R   =   3", WARN)],
   ("面積變大，立體角不變", "larger area, same solid angle"),
   ("在半徑 R 的球面上，τ 就是面積形式除以 R 的 n − 1 次方。同一個圓錐切出來的帽子，立體角都一樣",
    "on a sphere of radius R, τ is the area form divided by R to the power n − 1. Caps cut out by one cone all have the same solid angle",
    "例子是 n = 3，圓錐的半頂角 30 度。R 變成三倍，面積變成九倍，除以 R ² 之後不變",
    "the example is n = 3 with a cone of half angle 30 degrees. Three times the radius gives nine times the area, and the quotient stays"),
   grid=(("R", "∫ d S ₍ R ₎", "∫ τ"), tab([(str(R), ms(A, ".4f"), ms(c, ".4f")) for R, A, c in R6])), xs=(1.45, 3.35, 5.25), w=1.5)

 def _b7(self):
  w = self._fig(-1.3, -1.15, 3.3, 1.15); f = [self._arc(w, 0, 2 * PI, ACCENT_A, 2.8, r=1.0, c=(0.4, 0)), self._arc(w, 0, 2 * PI, ACCENT_B, 2.8, r=0.72, c=(2.45, 0)), self._dot(self._pt(w, 0, 0), INK, 0.07)]
  for t in (-0.298, 0.298): f += [self._seg(w, (0, 0), (3.25 * math.cos(t), 3.25 * math.sin(t)), DIM, 1.1)]
  return self._page(f, [("O   ∈   U", ACCENT_A), ("O   ∉   U", ACCENT_B)],
   ("只有兩種答案", "only two answers"),
   ("封閉的曲面，如果沒有包住原點，由 Stokes 定理，τ 的積分是零。包住原點，就是整個單位球面",
    "for a closed surface that does not enclose the origin, Stokes' theorem makes the integral of τ zero. If it does, we get the whole unit sphere",
    "右表是半徑 1 的球面，球心在 ( c , 0 , 0 )，直接積分。一離開原點，4 π 就變成零",
    "the table integrates over spheres of radius 1 with centre ( c , 0 , 0 ). As soon as the origin is outside, 4 π turns into zero"),
   grid=(("c", "∫ τ", "∫ τ / 4 π"), tab([(f"{c:g}", ms(v if abs(v) > 1e-4 else 0.0, ".4f"), ms(v / 4 / PI if abs(v) > 1e-4 else 0.0, ".4f")) for c, v in R7])), xs=(1.45, 3.35, 5.25), w=1.5)

 def _b8(self):
  f = []
  for (s, c, k), (cx, cy), col in zip(CV, ((FIG[0] - 0.80, 0.46), (FIG[0] + 0.80, 0.46), (FIG[0] - 0.80, -0.52), (FIG[0] + 0.80, -0.52)), (ACCENT_A, ACCENT_B, WARN, INK)):
   w = self._win([((-1.25, -1.25), (1.25, 1.25))], cx, cy, 1.3, 0.90); f += [self._path(w, [c(2 * PI * j / 160) for j in range(161)], col, 2.4), self._dot(self._pt(w, 0, 0), INK, 0.04)]
  return self._page(f, [("1", ACCENT_A), ("2", ACCENT_B), ("3", WARN), ("4", INK)],
   ("繞了幾圈，就是幾個 2 π", "2 π for each time round"),
   ("同一條射線可能穿過曲面好幾次。往外穿算正，往裡穿算負，所以折回來的部分會抵銷",
    "a ray may cross the surface several times. Crossing outward counts as plus and inward as minus, so parts that fold back cancel out",
    "這裡看平面上的封閉曲線，左圖照順序是 1 到 4。第二條來回折疊，仍然只算一圈",
    "here are closed curves in the plane, numbered 1 to 4 in the order of the pictures. The second folds back and forth, yet counts once only"),
   grid=(("C", "∫ ₍ C ₎ τ", "∫ ₍ C ₎ τ / 2 π"), [((s, ms(v * 2 * PI if abs(v) > 1e-4 else 0.0, ".4f"), ms(v if abs(v) > 1e-4 else 0.0, ".4f")), c) for (s, _, _), v, c in zip(CV, W8, (ACCENT_A, ACCENT_B, WARN, INK))]), xs=(1.45, 3.35, 5.25), w=1.5)

 def _b9(self):
  w = self._fig(-1.75, -1.6, 1.75, 1.6); f = [self._dot(self._pt(w, 0, 0), INK, 0.06)] + [self._arc(w, 0, 2 * PI, DIM, 1.3, r=r) for r in (0.6, 1.1)]
  for r, l in ((0.35, 0.42), (0.85, 0.22), (1.35, 0.13)):
   for k in range(10): t = PI / 5 * k; f += self._vec(w, (r * math.cos(t), r * math.sin(t)), (l * math.cos(t), l * math.sin(t)), ACCENT_A, 2.2, 0.06)
  return self._page(f, [("X   =   x / r ⁿ", ACCENT_A), ("| X |   =   1 / r ⁿ ⁻ ¹", DIM)],
   ("n = 3：只有 k = 3 得到零", "n = 3: zero only for k = 3"),
   ("把 τ 看成流量，向量場是 x 除以 r 的 n 次方。d τ = 0 就是說，除了原點以外，散度處處是零",
    "read τ as a flux: the vector field is x divided by r to the power n. Then d τ = 0 says that its divergence is zero away from the origin",
    "換成別的次方就不是零。在空間裡，這正是與距離平方成反比的力，像重力和靜電力",
    "any other power fails. In space this is precisely the force that falls off with the square of the distance, as gravity and electrostatics do"),
   grid=(("k", "X", "div X"), [(r, c) for r, c in ((("1", "x / r", "2 / r"), DIM), (("2", "x / r ²", "1 / r ²"), DIM), (("3", "x / r ³", "0"), ACCENT_A), (("4", "x / r ⁴", "− 1 / r ⁴"), DIM))]), xs=(1.45, 3.35, 5.25), w=1.5)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("ρ   :   𝔼 ⁿ − { 0 }   →   S", DIM), ("τ   =   * r d r / r ⁿ", ACCENT_A), ("d τ   =   0", ACCENT_B)))] + self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("τ", ACCENT_A), ("O", INK)],
   ("τ 只認得原點", "τ only notices the origin"),
   ("整理一下：τ 量投影的面積，微分是零。封閉曲面上的積分，只看它有沒有包住原點",
    "to sum up: τ measures the area of the projection, and its d is zero. Over a closed surface its integral only tells whether the origin is inside",
    "下一集把 τ 放進 Green 公式，會得到一件驚人的事：函數在一點的值，可以從邊界讀出來",
    "next we put τ into Green's formulas, with a surprising result: the value of a function at a point can be read off from the boundary"),
   rows=[("O ∈ U   :   ∫ ₍ ∂U ₎ τ   =   A ₍ n−1 ₎", ACCENT_A), ("O ∉ U   :   ∫ ₍ ∂U ₎ τ   =   0", ACCENT_B), ("r = R   :   τ   =   d S ₍ R ₎ / R ⁿ ⁻ ¹", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE137ZH, AdvCalcE137EN = make(AdvCalcE137Base, "137", prefix="AdvCalcE")

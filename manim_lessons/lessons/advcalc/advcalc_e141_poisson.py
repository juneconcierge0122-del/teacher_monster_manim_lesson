"""advcalc E141 -- chapter 12, section 5 (book pp. 482 - 485 top).

Green's function of a ball by inversion, the Poisson integral formula (5.3),
and the proof that it solves Dirichlet's problem for the ball (Theorem 5.1).

Ours: every number, the kernel pictures, the corner and the jump examples.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import dot, gauss, grad, green, image, lap, norm, poisson, sphere
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
I = lambda v: f"{v:g}".replace("-", "− ")
V = lambda p: "( " + " , ".join(I(c) for c in p) + " )"
dist = lambda a, b: norm(tuple(p - q for p, q in zip(a, b)))
cs = lambda t: (math.cos(t), math.sin(t))

# ── beats 0, 1: inversion, R = 1 ────────────────────────────────────
X = (0.5, 0.0); XI = image(X); assert near(XI, (2, 0))
R1 = []
for s, t in (("0", 0), ("π / 3", PI / 3), ("π / 2", PI / 2), ("π", PI)):
 a, b = dist(cs(t), XI), dist(cs(t), X); assert abs(a / b - 2) < 1e-12; R1.append((s, N(a), N(b), N(a / b, 3)))
# ── beat 2: G is zero on the sphere, n = 3 ──────────────────────────
X3 = (0.5, 0.0, 0.0); d3 = (0.6, 0.0, 0.8); R2 = []
for r in (0.7, 0.9, 1.0):
 y = tuple(r * c for c in d3); a = -1 / 4 / PI / dist(X3, y); b = 2 / 4 / PI / dist(image(X3), y); assert abs(a + b - green(X3, y)) < 1e-12; R2.append((f"{r:g}", N(a, 5), N(b, 5), N(a + b, 5)))
assert abs(float(R2[-1][3])) < 1e-9
# ── beat 3: the normal derivative is the kernel ─────────────────────
R3 = []
for y in ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (-1.0, 0.0, 0.0)):
 a, b = dot(grad(lambda q: green(X3, q), y), y), poisson(X3, y); assert abs(a - b) < 1e-5; R3.append((V(y), N(a, 5), N(b, 5)))
# ── beat 4: the formula, n = 3 ──────────────────────────────────────
P0 = (0.3, 0.2, -0.4); W = [("1", lambda p: 1.0), ("x y", lambda p: p[0] * p[1]), ("x ² − z ²", lambda p: p[0] ** 2 - p[2] ** 2), ("e ˣ cos y", lambda p: math.exp(p[0]) * math.cos(p[1]))]; R4 = []
for s, u in W:
 v = sphere(lambda p, n: u(p) * poisson(P0, p), 1.0, n=64); assert abs(v - u(P0)) < 1e-4, (s, v, u(P0)); R4.append((s, N(v), N(u(P0))))
# ── beat 5: shape of the kernel in the plane ────────────────────────
def arc(f, a=0.0, b=2 * PI, n=40):
 return sum(gauss(f, a + (b - a) * k / n, a + (b - a) * (k + 1) / n) for k in range(n))
R5 = []
for r in (0.0, 0.5, 0.9, 0.99):
 m = [poisson((r, 0.0), y) for y in ((1.0, 0.0), (-1.0, 0.0))]; i = arc(lambda t: poisson((r, 0.0), cs(t)), 0, 0.5) * 2 + arc(lambda t: poisson((r, 0.0), cs(t)), 0.5, PI) * 2; assert abs(i - 1) < 1e-8; R5.append((f"{r:g}", N(m[0], 3), N(m[1], 5), N(i, 3)))
# ── beat 6: harmonic in x ───────────────────────────────────────────
for y in ((1.0, 0.0), (0.6, 0.8)): assert abs(lap(lambda p: poisson(p, y), (0.2, -0.3))) < 1e-4
for y in ((1.0, 0.0, 0.0), (0.0, 0.6, 0.8)): assert abs(lap(lambda p: poisson(p, y), P0)) < 1e-4
# ── beat 7: u ( y ) = | theta | at the corner theta = 0 ─────────────
CUT = (0, 0.002, 0.02, 0.2, 1, PI)
pieces = lambda f: sum(arc(f, a, b, 20) for a, b in zip(CUT, CUT[1:]))
R7 = []
for r in (0.5, 0.9, 0.99, 0.999):
 k = lambda t: 2 * t * poisson((r, 0.0), cs(t)); far = arc(k, 0.2, PI, 60); near_ = sum(arc(k, a, b, 20) for a, b in zip(CUT[:3], CUT[1:4])); assert near_ <= 0.2; R7.append((f"{r:g}", N(far), N(near_), N(far + near_)))
# ── beat 8: a jump from − 1 to 1 ────────────────────────────────────
def jump(r, t0):
 x = (r * math.cos(t0), r * math.sin(t0)); return 2 / PI * math.atan2(2 * x[1], 1 - r * r)
for r, t0 in ((0.5, 1.0), (0.9, 0.3)):
 x = (r * math.cos(t0), r * math.sin(t0)); v = arc(lambda t: poisson(x, cs(t)), 0, PI, 60) - arc(lambda t: poisson(x, cs(t)), PI, 2 * PI, 60); assert abs(v - jump(r, t0)) < 1e-6
R8 = [(f"{r:g}", N(jump(r, 0.0), 3), N(jump(r, 0.1), 3), N(jump(r, PI / 2), 3)) for r in (0.5, 0.9, 0.99, 0.999)]


class AdvCalcE141Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 141

 MODE_LABEL = {
  0: {"zh": "對球面作反演", "en": "inversion in a sphere"},
  1: {"zh": "(5.2)：固定的比例", "en": "(5.2): a constant ratio"},
  2: {"zh": "(5.1)：球的 Green 函數", "en": "(5.1): Green's function of a ball"},
  3: {"zh": "算出 * d G", "en": "computing * d G"},
  4: {"zh": "(5.3)：Poisson 積分公式", "en": "(5.3): the Poisson integral formula"},
  5: {"zh": "(5.4)：總和是 1 的權重", "en": "(5.4): weights with total 1"},
  6: {"zh": "證明 (a)：裡面是調和的", "en": "proof (a): harmonic inside"},
  7: {"zh": "證明 (b)：接得上邊界的值", "en": "proof (b): it meets the boundary values"},
  8: {"zh": "f 跳一下會怎樣", "en": "what if f jumps?"},
  9: {"zh": "定理 5.1", "en": "Theorem 5.1"},
  10: {"zh": "球的問題解決了", "en": "the ball is settled"},
 }

 def _inv(self, t=None):
  w = self._fig(-1.15, -1.1, 2.2, 1.1); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._seg(w, (0, 0), (2, 0), DIM, 1.5)]
  if t is not None: y = cs(t); f += [self._seg(w, (0, 0), y, INK, 2), self._seg(w, y, X, ACCENT_A, 2.4), self._seg(w, y, XI, WARN, 2.4), self._dot(self._pt(w, *y), INK, 0.055)]
  return w, f + [self._dot(self._pt(w, 0, 0), DIM, 0.05), self._dot(self._pt(w, *X), ACCENT_A, 0.07), self._dot(self._pt(w, *XI), WARN, 0.07)]

 def _b0(self):
  w, f = self._inv()
  return self._page(f, [("x", ACCENT_A), ("x ′", WARN), ("‖ y ‖   =   R", ACCENT_B)],
   ("裡面換到外面", "inside goes outside"),
   ("這一集把球的 Green 函數明確寫出來。上一集在半平面用鏡射；對球面，鏡射換成反演：同一條射線上，兩個距離相乘是 R ²",
    "here we write down Green's function of a ball. For the half plane we used a mirror. For a sphere, inversion takes its place: on the same ray, the distances multiply to R ²",
    "球面上的點不動，球心沒有像。x ′ 在球的外面，所以放在 x ′ 的奇點，不會影響球裡面",
    "points of the sphere stay fixed, and the centre has no image. Since x ′ is outside, a singularity placed at x ′ does no harm inside the ball"),
   grid=(("R", "‖ x ‖", "‖ x ′ ‖"), tab([("1", "0.5", "2"), ("1", "0.1", "10"), ("2", "0.5", "8"), ("2", "2", "2")])), w=1.5)

 def _b1(self):
  w, f = self._inv(PI / 2.4)
  return self._page(f, [("‖ y − x ‖", ACCENT_A), ("‖ y − x ′ ‖", WARN), ("R", INK)],
   ("比值一直是 2", "the ratio is always 2"),
   ("球面上任何一點 y，到 x ′ 和到 x 的距離，比例是固定的 R / ‖ x ‖。理由是 O 、x 、y 和 O 、y 、x ′ 是相似三角形",
    "for every point y of the sphere the distances to x ′ and to x have the fixed ratio R / ‖ x ‖, because the triangles O , x , y and O , y , x ′ are similar",
    "它們共用 O 的角，夾角兩邊的比例也相同。右表取 R = 1、‖ x ‖ = 1 / 2，y 在角度 θ",
    "they share the angle at O, and the sides next to it are in proportion. In the table R = 1, ‖ x ‖ = 1 / 2, and y is at the angle θ"),
   grid=(("θ", "‖ y − x ′ ‖", "‖ y − x ‖", "/"), tab(R1)), xs=(1.25, 2.85, 4.40, 5.70), w=1.25)

 def _b2(self):
  w, f = self._inv(PI / 3)
  return self._page(f, [("K ( x , y )", ACCENT_A), ("x ′   :   R / ‖ x ‖", WARN)],
   ("r = 1 的時候剛好抵銷", "exact cancellation at r = 1"),
   ("所以把第二個奇點放在 x ′，乘上適當的倍數，就能在球面上抵銷第一個。這樣得到的 G，滿足 Green 函數的所有條件",
    "so a second singularity at x ′, with the right factor, cancels the first one on the sphere. The resulting G has all the properties of Green's function",
    "右表 n = 3，x = ( 1 / 2 , 0 , 0 )，y 沿著一條半徑走到球面。x = 0 時，第二項換成常數",
    "the table has n = 3, x = ( 1 / 2 , 0 , 0 ), with y moving along a radius to the sphere. For x = 0 the second term is a constant"),
   grid=(("r", "K ( x , y )", "h ( x , y )", "G ( x , y )"), tab(R2)), xs=(1.15, 2.70, 4.25, 5.70), w=1.3)

 def _b3(self):
  w = self._fig(-1.35, -1.25, 1.35, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2.6), self._dot(self._pt(w, 0.5, 0), ACCENT_A, 0.07)]
  for k in range(16): t = PI / 8 * k; c = cs(t); L = 0.06 + 0.55 * poisson((0.5, 0.0), c); f += self._vec(w, c, (L * c[0], L * c[1]), WARN, 2.2, 0.06)
  return self._page(f, [("x", ACCENT_A), ("* d G", WARN)],
   ("兩種算法相同", "both ways agree"),
   ("要用上一集的公式，就要算 * d G。在球面上，兩項的分母由 (5.2) 化成一樣，x 的分量全部消掉，只剩下 y 的方向",
    "to use the formula of the last episode we need * d G. On the sphere (5.2) makes the two denominators equal, the parts along x cancel, and only the direction of y is left",
    "結果很簡單，而且是正的。右表 n = 3，x = ( 1 / 2 , 0 , 0 )，中欄用數值微分",
    "the result is simple, and positive. In the table n = 3 and x = ( 1 / 2 , 0 , 0 ); the middle column is a numerical derivative"),
   grid=(("y", "∂ G / ∂ n", "( R ² − ‖ x ‖ ² ) / R A ‖ y − x ‖ ³"), tab(R3)), xs=(1.25, 2.85, 4.95), w=(1.5, 1.3, 2.3))

 def _b4(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3)]; x = (0.35, 0.25)
  for k in range(20): f += [self._seg(w, cs(PI / 10 * k), x, DIM, 0.6 + 2.2 * poisson(x, cs(PI / 10 * k)) * 2)]
  return self._page(f + [self._dot(self._pt(w, *x), WARN, 0.075)], [("u ( y )", ACCENT_B), ("u ( x )", WARN)],
   ("積分的結果就是 u(x)", "the integral gives u(x)"),
   ("代進去就得到 Poisson 公式：裡面任何一點的值，是球面上的值的加權平均。x 在中心時，就是平均值性質",
    "substituting gives the Poisson formula: the value at any inside point is a weighted average over the sphere. At the centre it is the mean value property",
    "只要 u 在閉球上連續、裡面調和就行：先用小一點的球，再讓半徑趨近 R。右表 x = ( 0.3 , 0.2 , − 0.4 )",
    "it is enough that u is continuous on the closed ball and harmonic inside: use a smaller ball and let it grow. The table has x = ( 0.3 , 0.2 , − 0.4 )"),
   grid=(("u", "∫ ₍ S ₎ …", "u ( x )"), tab(R4)), xs=(1.45, 3.35, 5.25), w=1.6)

 def _b5(self):
  w = self._fig(-3.3, -0.2, 3.3, 3.2); f = self._cross(w, -3.14, 3.14, 0, 3.1); T = [PI * k / 120 for k in range(-120, 121)]
  f += [self._path(w, [(t, poisson((r, 0.0), cs(t))) for t in T], c, 2.6) for r, c in ((0.0, DIM), (0.5, ACCENT_B), (0.9, ACCENT_A))]
  return self._page(f, [("‖ x ‖   =   0.9", ACCENT_A), ("‖ x ‖   =   0.5", ACCENT_B), ("x   =   0", DIM)],
   ("越靠近邊界，越尖", "sharper and sharper near the edge"),
   ("常數 1 是調和函數，所以這些權重的總和一定是 1。x 靠近邊界時，權重集中在最近的那一點，其他地方幾乎是零",
    "the constant 1 is harmonic, so the weights always add up to 1. As x nears the boundary they concentrate at the nearest point, and almost vanish elsewhere",
    "這就是證明的關鍵。右表在平面上，最近點和最遠點的權重，還有總和",
    "that is the key to the proof. The table is for the plane: the weight at the nearest and at the farthest point, and the total"),
   grid=(("‖ x ‖", "max", "min", "∫"), tab(R5)), xs=(1.20, 2.80, 4.30, 5.65), w=1.2)

 def _b6(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("G ( x , y )   =   G ( y , x )", DIM), ("Δ ₍ x ₎ G   =   0", ACCENT_B), ("Δ ₍ x ₎ * d G   =   0", ACCENT_A)))] + self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("y   ∈   S ₍ R ₎", INK)],
   ("積分號裡面微分", "differentiate under the integral"),
   ("反過來，任意給球面上的連續函數，用 (5.3) 定義 u，要證明它真的是解。第一步：u 是調和的",
    "now the converse: given any continuous function on the sphere, define u by (5.3) and prove that it is a solution. First, that u is harmonic",
    "由 G 的對稱性，G 對 x 也是調和的，對 y 微分以後還是。再把 Laplace 算子搬進積分裡",
    "by symmetry G is harmonic in x as well, and it stays so after differentiating in y. Then move the Laplacian inside the integral"),
   rows=[("u ( x )   =   ∫ ₍ S ₎ u ( y ) * d G ( x , y )", INK), ("Δ u ( x )   =   ∫ ₍ S ₎ u ( y ) Δ ₍ x ₎ ( * d G )", ACCENT_B), ("Δ u ( x )   =   0", ACCENT_A)])

 def _b7(self):
  w = self._fig(-1.3, -1.25, 1.55, 1.25); f = [self._arc(w, 0.5, 2 * PI - 0.5, ACCENT_B, 3), self._arc(w, -0.5, 0.5, ACCENT_A, 4.2), self._dot(self._pt(w, 1, 0), WARN, 0.07), self._dot(self._pt(w, 0.8, 0.06), INK, 0.06)]
  return self._page(f, [("Z ₁", ACCENT_B), ("Z ₂", ACCENT_A), ("y ₀", WARN), ("x", INK)],
   ("兩份都趨近 0", "both parts tend to 0"),
   ("第二步：x 趨近球面上的 y ₀ 時，u ( x ) 趨近 u ( y ₀ )。把球面分成遠的 Z ₁ 和近的 Z ₂：遠的權重消失，近的值差不多",
    "second, u ( x ) tends to u ( y ₀ ) as x tends to y ₀. Split the sphere into a far part Z ₁ and a near part Z ₂: far weights vanish, and near values are close",
    "右表在平面，u ( y ) = | θ |，y ₀ 在 θ = 0，Z ₂ 是 | θ | ≤ 0.2。近的那份，不會超過 0.2",
    "the table is for the plane with u ( y ) = | θ |, y ₀ at θ = 0, and Z ₂ the arc | θ | ≤ 0.2. The near part never exceeds 0.2"),
   grid=(("‖ x ‖", "Z ₁", "Z ₂", "Σ"), tab(R7)), xs=(1.20, 2.80, 4.30, 5.65), w=1.2)

 def _b8(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, PI, ACCENT_A, 3.4), self._arc(w, PI, 2 * PI, ACCENT_B, 3.4)]
  for v, c in ((0.25, ACCENT_A), (0.5, ACCENT_A), (0.75, ACCENT_A), (-0.25, ACCENT_B), (-0.5, ACCENT_B), (-0.75, ACCENT_B)):
   k = math.tan(PI * v / 2); q = [(x / 40, (-1 + math.sqrt(1 + k * k * (1 - (x / 40) ** 2))) / k) for x in range(-40, 41)]; f += [self._path(w, q, c, 1.5)]
  f += [self._seg(w, (-1, 0), (1, 0), DIM, 1.5)] + [self._dot(self._pt(w, a, 0), WARN, 0.065) for a in (-1, 1)]
  return self._page(f, [("f   =   1", ACCENT_A), ("f   =   − 1", ACCENT_B), ("θ   =   0 , π", WARN)],
   ("同一點，走法不同，極限不同", "one point, different limits"),
   ("連續性用在哪裡？讓 f 在上半圓是 1、下半圓是 − 1。公式還是給出調和函數，除了兩個跳躍點以外，邊界值也都對",
    "where was continuity used? Let f be 1 on the upper half circle and − 1 on the lower. The formula still gives a harmonic function, with the right values except at the jumps",
    "在跳躍點，沿不同方向走近，極限會不同：左圖的等高線全部擠進同一點。這是我們加的例子",
    "at a jump the limit depends on the direction of approach: in the picture all level lines run into the same point. This example is ours"),
   grid=(("r", "θ = 0", "θ = 0.1", "θ = π / 2"), tab(R8)), xs=(1.20, 2.75, 4.20, 5.65), w=1.25)

 def _b9(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3.2)] + [self._arc(w, 0, 2 * PI, ACCENT_A, 1.3, r=r) for r in (0.25, 0.5, 0.75)]
  return self._page(f, [("S ₍ R ₎   :   f", ACCENT_B), ("‖ x ‖ < R   :   u", ACCENT_A)],
   ("存在，而且唯一", "existence and uniqueness"),
   ("定理 5.1：球面上任意的連續函數，恰好有一種方法延伸成閉球上的連續函數，而且在裡面調和。它就是 (5.3)",
    "Theorem 5.1: a continuous function on the sphere extends in exactly one way to a continuous function on the closed ball, harmonic inside. It is given by (5.3)",
    "存在性來自剛才的兩步，唯一性來自極大值原理。書上 484 頁最後一式，分母的距離少印了 n 次方",
    "existence comes from the two steps, uniqueness from the maximum principle. In the last formula of page 484 the power n of the distance is missing"),
   rows=[("‖ x ‖ < R   :   Δ u   =   0", ACCENT_A), ("x   →   y      ⇒      u ( x )   →   f ( y )", ACCENT_B), ("f   →   u   :   1 − 1", INK)])

 def _b10(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("x ′   =   R ² x / ‖ x ‖ ²", DIM), ("G   =   K + h", ACCENT_B), ("* d G   >   0", ACCENT_A)))] + self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("B ₍ R ₎", INK)],
   ("球是以後的積木", "balls are the building blocks"),
   ("整理一下：反演給出 Green 函數，再給出 Poisson 公式。對球來說，Dirichlet 問題完全解決",
    "to sum up: inversion gives Green's function, and that gives the Poisson formula. For a ball Dirichlet's problem is completely solved",
    "任何區域裡都放得下小球，所以這條公式能告訴我們每一個調和函數的性質。下一集就來收成",
    "every region contains small balls, so the formula tells us about every harmonic function. The next episode reaps the harvest"),
   rows=[("x   =   0   :   u ( 0 )   =   ∫ u d S / ∫ d S", ACCENT_B), ("‖ x ‖ < R   :   u ( x )   =   ∫ u ( y ) P ( x , y ) d S", ACCENT_A), ("P   =   ( R ² − ‖ x ‖ ² ) / R A ‖ y − x ‖ ⁿ", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE141ZH, AdvCalcE141EN = make(AdvCalcE141Base, "141", prefix="AdvCalcE")

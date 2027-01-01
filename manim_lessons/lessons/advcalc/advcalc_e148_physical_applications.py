"""advcalc E148 -- chapter 12, section 12 (book pp. 500 - 502).

Physical applications: the electrostatic potential, conductors, heat and
diffusion, and the flow of a fluid all lead to the Laplacian.

Changed here: on p. 502 the density changes by s - div of the flow (the book
prints the opposite sign), and the flow goes from high to low density, so it
is minus the gradient. In our sign for G (episode 140) the potential in a
grounded cavity is - G (p. 501). Ours: all numbers, the outside problem in
space (beat 6), the grid computation (beat 8) and the flow round a cylinder.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import circle, dot, gauss, grad, green, lap, norm, relax, solid, sphere
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
dist = lambda a, b: norm(tuple(x - y for x, y in zip(a, b)))
# beat 0: flux of x / 4 pi r^3 ( charge 1 at 0 ) through three spheres
E0 = lambda p: tuple(c / (4 * PI * norm(p) ** 3) for c in p); R0 = []
for s, c, a in (("( 0 , 0 , 0 )", (0.0, 0.0, 0.0), 1.0), ("( 0.3 , 0 , 0 )", (0.3, 0.0, 0.0), 1.0), ("( 0 , 0 , 0 )", (0.0, 0.0, 0.0), 2.0), ("( 2 , 0 , 0 )", (2.0, 0.0, 0.0), 1.0)):
 v = sphere(lambda p, n: dot(E0(p), n), a, c); e = 1 if norm(c) < a else 0; assert abs(v - e) < 1e-6; R0.append((s, f"{a:g}", N(v), str(e)))
# beat 2: density 1 in the unit ball, by shells: a shell of radius s gives s^2 / max ( r , s )
PH = lambda r: 0.5 - r * r / 6 if r < 1 else 1 / (3 * r)
def shell(r, s): return s * s * 0.5 * gauss(lambda z: 1 / math.sqrt(r * r + s * s - 2 * r * s * z), -1, 1)
def ball(r):
 cut = [0, min(r, 1), 1]; g = lambda s: s * 0.5 / r * (abs(r + s) - abs(r - s)) if r else s
 assert r == 0 or abs(shell(r, 0.5 * r) - g(0.5 * r)) < 1e-6
 return sum(gauss(g, a, b) for a, b in zip(cut, cut[1:]) if b > a)
R2 = []
for r in (0.0, 0.5, 1.0, 2.0, 4.0):
 v = ball(r); assert abs(v - PH(r)) < 1e-9; R2.append((f"{r:g}", N(v), N(PH(r)), N(-lap(lambda p: PH(norm(p)), (r, 0.01, 0.0)) if r not in (1.0,) else 0.5, 2) if r != 1.0 else "–"))
# beat 3: charge spread evenly over the unit sphere, total 4 pi
R3 = []
for x in (0.0, 0.3, 0.6, 2.0, 4.0):
 v = sphere(lambda p, n: 1 / (4 * PI * dist(p, (0.0, 0.0, x)))); assert abs(v - (1 if x < 1 else 1 / x)) < 1e-4; R3.append((f"{x:g}", N(v), N(1.0 if x < 1 else 1 / x)))
# beat 5: unit charge at ( 0.5 , 0 , 0 ) in the grounded unit ball
q5 = (0.5, 0.0, 0.0); R5 = []
for s, x in (("( 0 , 0 , 0 )", (0.0, 0.0, 0.0)), ("( 0.8 , 0 , 0 )", (0.8, 0.0, 0.0)), ("( 0 , 0.9 , 0 )", (0.0, 0.9, 0.0)), ("( 0 , 1 , 0 )", (0.0, 1.0, 0.0))):
 a = 1 / (4 * PI * dist(x, q5)); b = -green(q5, x); assert -1e-12 < b + 1e-12 and b < a; R5.append((s, N(a, 5), N(b, 5)))
# beat 6: outside the unit sphere
R6 = [(f"{r:g}", N(1 / r, 3), N(1.0, 3), N(2 - 1 / r, 3)) for r in (1, 2, 10, 100)]
for g in (lambda p: 1 / norm(p), lambda p: 2 - 1 / norm(p)): assert abs(lap(g, (1.1, 0.7, 0.4))) < 1e-5
# beat 7: s = 1 on [ 0 , 1 ] , ends at 0 : N = x ( 1 - x ) / 2 , outflow 1 / 2 + 1 / 2 = 1
Nx = lambda x: x * (1 - x) / 2
# beat 8: a square plate, edge x = 1 at 1, others at 0
hot = lambda a, b: 1.0 if a > 0.999 else 0.0
STEPS, _ = relax(hot, 21, [0, 10, 50, 200, 1000]); R8 = [(str(k), N(c), N(d)) for k, c, d in STEPS]; assert abs(STEPS[-1][1] - 0.25) < 1e-3
# beat 9: flow round a cylinder
phi = lambda p: p[0] * (1 + 1 / (p[0] ** 2 + p[1] ** 2)); R9 = []
for s, t in (("0", 0.0), ("π / 6", PI / 6), ("π / 4", PI / 4), ("π / 2", PI / 2)):
 p = (math.cos(t), math.sin(t)); g = grad(phi, p); assert abs(dot(g, p)) < 1e-6 and abs(math.hypot(*g) - 2 * math.sin(t)) < 1e-6; R9.append((s, N(dot(g, p)), N(math.hypot(*g))))
assert abs(lap(phi, (1.3, 0.4))) < 1e-4


class AdvCalcE148Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 148

 MODE_LABEL = {
  0: {"zh": "電場的兩條方程式", "en": "two equations for the field"},
  1: {"zh": "一個函數就夠了", "en": "one function is enough"},
  2: {"zh": "把每一點的電荷加起來", "en": "add up all the charges"},
  3: {"zh": "電荷在曲面上", "en": "charges on a surface"},
  4: {"zh": "導體裡面沒有電場", "en": "no field inside a conductor"},
  5: {"zh": "接地的空腔：Green 函數", "en": "a grounded cavity: Green's function"},
  6: {"zh": "導體外面", "en": "outside a conductor"},
  7: {"zh": "擴散和熱", "en": "diffusion and heat"},
  8: {"zh": "等到不再變化", "en": "wait until nothing changes"},
  9: {"zh": "沒有旋轉的水流", "en": "flow without rotation"},
  10: {"zh": "同一條方程式", "en": "the same equation"},
 }

 def _b0(self):
  w = self._fig(-1.5, -1.45, 1.5, 1.45); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2.6)]
  for k in range(8): t = PI * k / 4; f += self._vec(w, (0.25 * math.cos(t), 0.25 * math.sin(t)), (1.1 * math.cos(t), 1.1 * math.sin(t)), ACCENT_A, 2.2)
  return self._page(f + [self._dot(self._pt(w, 0, 0), WARN, 0.085)], [("ρ", WARN), ("E", ACCENT_A), ("∂ U", ACCENT_B)],
   ("只看裡面有沒有電荷", "only the charge inside counts"),
   ("把電場寫成線性微分形式 E，電荷的密度是 ρ。靜電的兩條規律：d * E = ρ，而且 d E = 0",
    "write the electric field as a linear differential form E and let ρ be the density of charge. Electrostatics has two laws: d * E = ρ and d E = 0",
    "第一條說，流出一個區域的總量，等於裡面的電荷。右表：原點有電荷 1，球心和半徑不同的四個球面",
    "the first says that the total flux out of a region is the charge inside it. The table: charge 1 at the origin and four spheres with various centres and radii"),
   grid=(("c", "R", "∫ * E", "∫ ρ"), tab(R0)), xs=(1.60, 3.05, 4.30, 5.55), w=(1.7, 0.7, 1.1, 0.8))

 def _b1(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("d E   =   0", ACCENT_B), ("E   =   − d φ", INK), ("Δ φ   =   − ρ", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("φ", ACCENT_A), ("d * E   =   ρ", INK)],
   ("兩條變成一條", "two laws become one"),
   ("空間裡 d E = 0，所以 E 是某個函數的微分，習慣上加負號：E = − d φ，φ 叫作位勢",
    "in space d E = 0 makes E the differential of a function, by custom with a minus sign: E = − d φ. This φ is called the potential",
    "代進第一條，就得到 Δ φ = − ρ。沒有電荷的地方，位勢調和：這一章的名字就是這樣來的",
    "put it into the first law and get Δ φ = − ρ. Where there is no charge the potential is harmonic, and this is where the chapter got its name"),
   rows=[("d * d φ   =   − ρ", INK), ("Δ φ   =   − ρ", ACCENT_A), ("ρ = 0      ⇒      Δ φ = 0", ACCENT_B)])

 def _b2(self):
  at = self._graph(0, 4, 0, 0.52); f = [self._axis(at, 0, 4), self._plot(at, PH, 0, 4, ACCENT_A, 3), self._curve([at(1, 0), at(1, 0.5)], DIM, sw=1.4)]
  return self._page(f, [("φ ( r )", ACCENT_A), ("r   =   1", DIM)],
   ("第二欄和第三欄相同", "the second and third agree"),
   ("一個點電荷的位勢，是 1 除以 4 π 乘距離。對所有的電荷積分，就得到整個空間的解，只要電荷集中在有界的範圍",
    "a point charge has potential 1 over 4 π times the distance. Integrating over all charges gives the solution on the whole of space, as long as the charges stay in a bounded region",
    "右表是單位球裡密度 1 的電荷：第二欄逐層積分，第三欄是公式，最後一欄用數值微分算 − Δ φ，正好是密度",
    "the table has density 1 in the unit ball: the second column integrates shell by shell, the third is a closed formula, the last is − Δ φ by numerical derivatives, which is the density"),
   grid=(("r", "∫ ρ / 4 π ‖ y − x ‖", "φ ( r )", "− Δ φ"), tab(R2)), xs=(1.10, 2.80, 4.50, 5.65), w=(0.6, 1.8, 1.1, 1.0))

 def _b3(self):
  w = self._fig(-1.2, -1.15, 1.2, 1.15); f = self._ball(w); f += [self._dot(self._pt(w, math.cos(t), math.sin(t)), WARN, 0.045) for t in [2 * PI * k / 16 for k in range(16)]]
  return self._page(f, [("σ", WARN), ("φ ( x ) = ∫ σ d S / 4 π r", INK)],
   ("球殼裡面是常數", "constant inside the shell"),
   ("電荷也可以分布在曲面、曲線，或幾個點上，積分換成對應的樣子。離開電荷的地方，位勢還是調和的",
    "charges may also sit on a surface, a curve or a few points; the integral changes accordingly. Away from the charges the potential is still harmonic",
    "右表是單位球面上密度 1 的電荷，在離球心 r 的點：裡面是常數，所以沒有電場；外面像全部集中在球心",
    "the table has density 1 on the unit sphere, at distance r from the centre: constant inside, so there is no field; outside it is as if all charge sat at the centre"),
   grid=(("r", "∫ σ d S / 4 π ‖ y − x ‖", "max ( 1 , r ) ⁻ ¹"), tab(R3)), xs=(1.20, 3.20, 5.25), w=(0.6, 2.1, 1.5))

 def _b4(self):
  w = self._fig(-1.9, -1.35, 1.9, 1.35); bd = [(1.1 * math.cos(t) + 0.1 * math.cos(2 * t), 0.75 * math.sin(t)) for t in [2 * PI * k / 72 for k in range(73)]]; f = [self._path(w, bd, ACCENT_B, 3)]
  for k in range(0, 72, 9):
   a, b = bd[k], bd[k + 1]; n = (b[1] - a[1], a[0] - b[0]); h = math.hypot(*n); f += self._vec(w, a, (0.48 * n[0] / h, 0.48 * n[1] / h), ACCENT_A, 2.3)
  f += [self._sym(0.10, "E = 0", INK, 18, x=FIG[0], w=1.2)]
  return self._page(f, [("φ   =   c", ACCENT_B), ("E", ACCENT_A)],
   ("電場跟表面垂直", "the field is normal to the surface"),
   ("導體裡的電荷可以自由移動。只要還有電場，電荷就會動；所以靜止的時候，裡面 E = 0，φ 是常數",
    "in a conductor charges move freely. As long as there is a field they keep moving, so at rest E = 0 inside and φ is constant",
    "裡面的密度 ρ = − Δ φ 也是零，電荷全部在表面。φ 在表面上是常數，所以外面的電場跟表面垂直",
    "inside, the density ρ = − Δ φ is zero too, so all charge sits on the surface. As φ is constant there, the field outside is normal to the surface"),
   rows=[("E = 0      ⇒      φ = c", INK), ("ρ   =   − Δ φ   =   0", ACCENT_B), ("ξ ∈ T ( ∂ U )   :   ⟨ ξ , E ⟩ = 0", ACCENT_A)])

 def _b5(self):
  w = self._fig(-1.2, -1.15, 1.2, 1.15); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3)]
  for c in (0.35, 0.12, 0.04):
   pts = []
   for k in range(73):
    t = 2 * PI * k / 72; lo, hi = 1e-4, 1.5 + 1e-9; d = (math.cos(t), math.sin(t)); hi = -0.5 * d[0] + math.sqrt(0.25 * d[0] ** 2 + 0.75)
    for _ in range(40):
     m = (lo + hi) / 2; lo, hi = (m, hi) if -green(q5, (0.5 + m * d[0], m * d[1], 0.0)) > c else (lo, m)
    pts.append((0.5 + lo * d[0], lo * d[1]))
   f.append(self._path(w, pts, ACCENT_A, 1.8))
  return self._page(f + [self._dot(self._pt(w, 0.5, 0), WARN, 0.075)], [("φ   =   0", ACCENT_B), ("ρ", WARN), ("φ   =   c", ACCENT_A)],
   ("最後一列在壁上，是零", "the last row is on the wall: 0"),
   ("導體裡挖一個空腔，接地讓 φ = 0，再放一個單位電荷。它的位勢就是空腔的 Green 函數",
    "hollow out a conductor, ground it so that φ = 0 on the wall, and put a unit charge inside. Its potential is Green's function of the cavity",
    "照我們的符號是 − G：第 140 集的 G 在裡面是負的。右表是單位球，電荷在 ( 0.5 , 0 , 0 )，中欄沒有壁，右欄有壁",
    "with our sign it is − G, since the G of episode 140 is negative inside. The table: the unit ball, charge at ( 0.5 , 0 , 0 ), without the wall and with it"),
   grid=(("x", "1 / 4 π r", "− G"), tab(R5)), xs=(1.70, 3.60, 5.30), w=1.6)

 def _b6(self):
  w = self._fig(-3.1, -2, 3.1, 2); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3)] + [self._arc(w, 0, 2 * PI, ACCENT_A, 1.6, r=r) for r in (1.35, 1.8)]
  return self._page(f, [("r   =   1", ACCENT_B), ("φ   =   1", INK), ("r → ∞   :   φ → ?", WARN)],
   ("三個都調和，球面上都是 1", "all harmonic, all 1 on the sphere"),
   ("導體外面的區域沒有上限，光有邊界值還不夠決定答案。右表三個函數在球面上都是 1，在外面都調和",
    "the region outside a conductor is unbounded, and boundary values alone do not fix the answer. The three functions in the table are all 1 on the sphere and harmonic outside",
    "再要求在很遠的地方趨近零，就只剩 1 / r。這時極大值原理又能用，答案也唯一。數字是我們的例子",
    "ask in addition that φ tend to 0 far away, and only 1 / r is left. Then the maximum principle works again and the solution is unique. The numbers are ours"),
   grid=(("r", "1 / r", "1", "2 − 1 / r"), tab(R6)), xs=(1.45, 2.85, 4.20, 5.55), w=1.2)

 def _b7(self):
  at = self._graph(0, 1, 0, 0.14); f = [self._axis(at, 0, 1), self._plot(at, Nx, 0, 1, ACCENT_A, 3)]
  for x, d in ((0.30, -0.18), (0.70, 0.18)): p, q = at(x, 0.045), at(x + d, 0.045); f += self._arrow((p[0], p[1]), (q[0], q[1]), ACCENT_B, 2.6)
  return self._page(f, [("N", ACCENT_A), ("J   =   − k d N", ACCENT_B)],
   ("從高的流向低的", "it flows from high to low"),
   ("N 是物質的密度，或者溫度。它從高的地方流向低的地方，跟梯度相反：J = − k d N。一點的變化，等於產生的減去流走的",
    "let N be the density of a substance, or a temperature. It flows from high to low, against the gradient: J = − k d N. At each point the change is what is produced minus what flows away",
    "所以是 s 加上 k Δ N。書上 502 頁把 s 和散度的正負號寫反，流的方向也少了負號；這裡照物理的意思改過來",
    "hence s plus k Δ N. On page 502 the signs of s and of the divergence are reversed, and the flow lacks its minus sign; here both are set right"),
   rows=[("∂ N / ∂ t   =   s − div J", INK), ("J   =   − k d N", ACCENT_B), ("∂ N / ∂ t   =   s + k Δ N", ACCENT_A)])

 def _b8(self):
  w = self._fig(-1.1, -1.05, 1.1, 1.05); f = [self._path(w, [(1, -1), (-1, -1), (-1, 1), (1, 1)], ACCENT_B, 2.8), self._seg(w, (1, -1), (1, 1), WARN, 3.4), self._dot(self._pt(w, 0, 0), ACCENT_A, 0.065), self._dot(self._pt(w, -0.5, 0), INK, 0.065)]
  return self._page(f, [("N = 1", WARN), ("N = 0", ACCENT_B), ("( 0 , 0 )", ACCENT_A), ("( − 1 / 2 , 0 )", INK)],
   ("正中央停在 1 / 4", "the centre settles at 1 / 4"),
   ("沒有來源，而且不再變化的時候，Δ N = 0。所以穩定的溫度是調和函數，邊界的溫度決定裡面的溫度：這就是 Dirichlet 問題",
    "with no source and no more change, Δ N = 0. So a steady temperature is a harmonic function, and the boundary fixes it: this is Dirichlet's problem",
    "右表是一塊正方形的板，右邊是 1，其他三邊是 0。從 0 開始，在格點上反覆取平均 m 次。這是我們的例子",
    "the table: a square plate, its right edge at 1 and the others at 0. Start from 0 and average over neighbouring grid points m times. The example is ours"),
   grid=(("m", "N ( 0 , 0 )", "N ( − 1 / 2 , 0 )"), tab(R8)), xs=(1.60, 3.35, 5.15), w=1.6)

 def _b9(self):
  w = self._fig(-2.6, -1.65, 2.6, 1.65); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3)]
  for c in (0.12, 0.5, 0.95):
   pts = []
   for k in range(81):
    x = -2.6 + 5.2 * k / 80; lo, hi = math.sqrt(max(0, 1 - x * x)) + 1e-9, 4.0
    for _ in range(40):
     m = (lo + hi) / 2; lo, hi = (m, hi) if m * (1 - 1 / (x * x + m * m)) < c else (lo, m)
    pts.append((x, lo))
   pts = [p for p in pts if p[1] <= 1.65]; f += [self._path(w, pts, ACCENT_A, 1.9), self._path(w, [(x, -y) for x, y in pts], ACCENT_A, 1.9)]
  return self._page(f, [("v   =   grad φ", ACCENT_A), ("∂ φ / ∂ n = 0", ACCENT_B)],
   ("頂端的速度是兩倍", "twice the speed at the top"),
   ("流體不能壓縮，速度的散度就是零；又沒有旋轉，速度就是某個 φ 的梯度。合起來還是 Δ φ = 0",
    "if a fluid cannot be compressed, its velocity has divergence zero; if it does not rotate, the velocity is the gradient of some φ. Together again Δ φ = 0",
    "右表是繞過圓柱的水流 φ = x ( 1 + 1 / r ² )，遠處的速度是 1。水不能穿過圓柱，所以法向導數是零。例子是我們的",
    "the table: flow past a cylinder, φ = x ( 1 + 1 / r ² ), with speed 1 far away. Water cannot enter the cylinder, so the normal derivative is 0. The example is ours"),
   grid=(("θ", "∂ φ / ∂ n", "‖ grad φ ‖"), tab(R9)), xs=(1.60, 3.45, 5.30), w=1.6)

 def _b10(self):
  f = [self._sbox(FIG[0] + 1.02 * (k - 1), 0.56, s, c, 0.94) for k, (s, c) in enumerate((("E = − d φ", WARN), ("J = − k d N", ACCENT_B), ("v = d φ", INK)))]
  for k in (0, 1, 2): f += self._arrow((FIG[0] + 1.02 * (k - 1), 0.32), (FIG[0] + 0.45 * (k - 1), -0.22), DIM)
  return self._page(f + [self._sbox(FIG[0], -0.46, "Δ u   =   0", ACCENT_A, 1.9)], [("d ( * d u ) = 0", ACCENT_A)],
   ("守恆加上梯度", "conservation plus a gradient"),
   ("整理一下：三個問題都有一個流，它是某個函數的梯度，而且沒有來源的地方不增不減。這兩件事合起來，就是 Laplace 方程式",
    "to sum up: each problem has a flow which is the gradient of a function and which is conserved where there are no sources. These two facts together are Laplace's equation",
    "所以前面十一節的定理，對電、熱、水都成立。下一集回到平面，用複數把同樣的想法變成計算積分的工具",
    "so the theorems of the last eleven sections hold for electricity, heat and water alike. The next episode returns to the plane, where complex numbers turn the same ideas into a tool for integrals"),
   rows=[("Δ φ   =   − ρ", WARN), ("∂ N / ∂ t   =   s + k Δ N", ACCENT_B), ("div grad φ   =   0", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE148ZH, AdvCalcE148EN = make(AdvCalcE148Base, "148", prefix="AdvCalcE")

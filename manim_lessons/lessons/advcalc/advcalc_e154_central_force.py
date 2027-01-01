"""advcalc E154 -- chapter 13, section 6, first part (book pp. 523 - 526).

A particle in a central force field: angular momentum, motion in a plane,
Kepler's second law, and the one-dimensional problem with the potential Q.

Misprints: on p. 526 the lower limit in (6.10) is r0, not t0, and the
derivative at the turning point is - Q' / m. Ours: all numbers, and the angle
per half period for three forces (beat 9).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, flow, ham, step, track
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

from manim_lessons.lessons.advcalc.space import iso
KEP = lambda s: (-1.0) / math.sqrt(sum(c * c for c in s))
def cen(P):
 """H in the plane or in space, m = 1."""
 return lambda z: sum(c * c for c in z[len(z) // 2:]) / 2 + P(math.sqrt(sum(c * c for c in z[:len(z) // 2])))
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]); dot = lambda a, b: sum(x * y for x, y in zip(a, b))
grav = lambda r: -1 / r
# beats 1, 2: a trajectory in space
s1 = (1.0, 0.0, -0.4, 0.0, 1.0, 0.0); F3 = ham(cen(grav)); L0 = cross(s1[:3], s1[3:]); R1 = []
for t in (0.0, 1.0, 3.0, 6.0):
 a = flow(F3, s1, t, 1500); L = cross(a[:3], a[3:]); assert max(abs(x - y) for x, y in zip(L, L0)) < 1e-5 and abs(dot(a[:3], L0)) < 1e-5; R1.append((f"{t:g}", V(a[:3], ".2f"), V(L, ".3f"), N(dot(a[:3], L0))))
# beat 3: no angular momentum: outward along ( 1 , 1 ) , speed 1 at r = 1
q3 = math.sqrt(0.5); s3 = (q3, q3, q3, q3); F2 = ham(cen(grav)); F1 = lambda s: (s[1], -1 / s[0] ** 2); R3 = []
for t in (0.0, 0.5, 1.0, 2.0): a, b = flow(F2, s3, t, 800), flow(F1, (1.0, 1.0), t, 800); r = math.hypot(*a[:2]); assert abs(r - b[0]) < 1e-5; R3.append((f"{t:g}", V((a[0] / r, a[1] / r), ".4f"), N(r), N(b[0])))
# beats 4 - 6: equal areas, three forces, from ( 1 , 0 ) with velocity ( 0 , 1.2 )
s5 = (1.0, 0.0, 0.0, 1.2); FO = (("− 1 / r", grav), ("r ² / 2", lambda r: r * r / 2), ("ln r", math.log)); A5 = 1.2
def swept(F, s, a, b, n=800):
 tr = track(F, flow(F, s, a, 600) if a else s, b - a, n); return sum(x[0] * y[1] - y[0] * x[1] for x, y in zip(tr, tr[1:])) / 2
R5 = [(f"{a} – {a + 1}", N(math.hypot(*flow(F2, s5, a, 600)[:2]) if a else 1.0, 3), N(swept(F2, s5, a, a + 1))) for a in (0, 2, 4, 6)]; assert all(abs(float(r[2]) - 0.6) < 1e-3 for r in R5)
R6 = [(s, *[N(swept(ham(cen(P)), s5, a, a + 1)) for a in (0, 2, 4)], N(A5 / 2, 1)) for s, P in FO]
R4 = []
for t in (0.0, 1.0, 2.0, 4.0): a = flow(F2, s5, t, 800) if t else s5; r = math.hypot(*a[:2]); pr = (a[0] * a[2] + a[1] * a[3]) / r; R4.append((f"{t:g}", N(r), N(pr), N(a[0] * a[3] - a[1] * a[2]), N(pr * pr / 2 + A5 ** 2 / 2 / r ** 2 - 1 / r)))
# beat 8: turning points of Q against the trajectory
def turn(P, A, E):
 """Inner and outer turning point, by bisection from the minimum of Q."""
 Q = lambda r: P(r) + A * A / 2 / r ** 2; rs = [0.05 * 1.01 ** k for k in range(700)]; m = min(rs, key=Q); out = []
 for lo, hi in ((m, 0.02), (m, 60.0)):
  for _ in range(80): c = (lo + hi) / 2; lo, hi = (c, hi) if Q(c) < E else (lo, c)
  out.append(lo)
 return out
def half(P, A, E, n=400):
 """Time and angle from one turning point to the other, r = m - h cos u."""
 a, b = turn(P, A, E); m, h = (a + b) / 2, (b - a) / 2; T = W = 0.0
 for k in range(n):
  u = PI * (k + 0.5) / n; r = m - h * math.cos(u); g = h * math.sin(u) / math.sqrt(2 * (E - P(r) - A * A / 2 / r ** 2)) * PI / n; T += g; W += A / r ** 2 * g
 return a, b, T, W
R8, R9 = [], []
for s, P in FO:
 E = 1.2 ** 2 / 2 + P(1.0); a, b, T, W = half(P, 1.2, E); tr = track(ham(cen(P)), s5, 2.2 * T, 3000); rr = [math.hypot(*c[:2]) for c in tr]; assert abs(min(rr) - a) < 1e-3 and abs(max(rr) - b) < 1e-3, (a, b, min(rr), max(rr)); R8.append((s, N(a), N(min(rr)), N(b), N(max(rr))))
 k = max(range(len(rr)), key=lambda i: rr[i]); th = 0.0
 for x, y in zip(tr[:k], tr[1:k + 1]): th += math.atan2(x[0] * y[1] - x[1] * y[0], x[0] * y[0] + x[1] * y[1])
 assert abs(th - W) < 5e-3, (th, W); R9.append((s, N(T), N(k * 2.2 * T / 3000, 2), N(W / PI)))


class AdvCalcE154Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 154

 MODE_LABEL = {
  0: {"zh": "只跟距離有關的位能", "en": "a potential of the distance"},
  1: {"zh": "(6.1)：角動量守恆", "en": "(6.1): angular momentum"},
  2: {"zh": "運動留在一個平面", "en": "the motion stays in a plane"},
  3: {"zh": "角動量是零：沿著射線", "en": "zero angular momentum: a ray"},
  4: {"zh": "(6.5)：換成極座標", "en": "(6.5): polar coordinates"},
  5: {"zh": "Kepler 第二定律", "en": "Kepler's second law"},
  6: {"zh": "任何中心力都成立", "en": "true for every central force"},
  7: {"zh": "(6.8)：變成一維問題", "en": "(6.8): a one-dimensional problem"},
  8: {"zh": "在兩個距離之間來回", "en": "back and forth between two radii"},
  9: {"zh": "軌道會不會接起來", "en": "does the orbit close?"},
  10: {"zh": "剩下一個積分", "en": "one integral is left"},
 }

 def _b0(self):
  w = self._fig(-1.7, -1.35, 1.7, 1.35); f = [self._arc(w, 0, 2 * PI, DIM, 1.4, r=r) for r in (0.5, 0.9, 1.3)]
  for k in range(8): t = PI * k / 4 + 0.2; f += self._vec(w, (1.1 * math.cos(t), 1.1 * math.sin(t)), (-0.42 * math.cos(t), -0.42 * math.sin(t)), ACCENT_A, 2.6, 0.08)
  return self._page(f + [self._dot(self._pt(w, 0, 0), WARN, 0.09)], [("0", WARN), ("F   =   − d U", ACCENT_A), ("U   =   P ( r )", DIM)],
   ("所有的旋轉都是對稱", "every rotation is a symmetry"),
   ("一個粒子在空間裡運動，力永遠指向或背向原點，位能只跟距離有關。行星受到太陽吸引，就是這樣",
    "a particle moves in space, and the force always points to or from the origin: the potential depends on the distance only. A planet attracted by the sun is an example",
    "度量是 m 乘普通的度量，對旋轉不變；位能也是。所以上一集的命題 5.2 可以用在每一種旋轉",
    "the metric is m times the usual one, unchanged by rotations, and so is the potential. So Proposition 5.2 of the last episode applies to every rotation"),
   rows=[("M   =   ℝ ³ − { 0 }", INK), ("H   =   ‖ p ‖ ² / 2 m + P ( r )", ACCENT_A)])

 def _b1(self):
  pts = [a[:3] for a in track(F3, s1, 9.0, 900)][::6]; w = self._win([[iso(p) for p in pts + [(0, 0, 0), L0]]], FIG[0], FIG[1], 3.0, 1.7)
  f = [self._space(w, pts, ACCENT_A, 2.8), self._dot(self._pt(w, *iso((0, 0, 0))), WARN, 0.085)] + self._vec3(w, (0, 0, 0), L0, ACCENT_B, 3)
  return self._page(f, [("x ( t )", ACCENT_A), ("x ∧ p", ACCENT_B)],
   ("位置一直變，角動量不變", "x moves, x ∧ p does not"),
   ("繞三個軸旋轉，得到三個守恆量，合起來就是 x ∧ p = 常數，這叫作角動量守恆",
    "rotations about the three axes give three conserved quantities. Together they say that x ∧ p is constant: conservation of angular momentum",
    "右表取 P = − 1 / r、m = 1，在空間裡一步一步解運動方程式。第三欄把 x ∧ p 寫成向量",
    "the table takes P = − 1 / r and m = 1 and solves the equations step by step in space. The third column writes x ∧ p as a vector"),
   grid=(("t", "x", "x ∧ p"), [(r[:3], k) for r, k in tab(R1)]), xs=(1.00, 2.75, 5.00), w=(0.4, 2.0, 2.1))

 def _b2(self):
  pts = [a[:3] for a in track(F3, s1, 9.0, 900)][::6]; n = math.sqrt(dot(L0, L0)); e1 = s1[:3]; k = math.sqrt(dot(e1, e1)); e1 = tuple(c / k for c in e1); e2 = cross(tuple(c / n for c in L0), e1)
  sq = [tuple(a * x + b * y for x, y in zip(e1, e2)) for a, b in ((1.3, 1.3), (-2.1, 1.3), (-2.1, -1.3), (1.3, -1.3), (1.3, 1.3))]; w = self._win([[iso(p) for p in sq + pts]], FIG[0], FIG[1], 3.0, 1.7)
  return self._page([self._space(w, sq, ACCENT_B, 2), self._space(w, pts, ACCENT_A, 2.8), self._dot(self._pt(w, *iso((0, 0, 0))), WARN, 0.085)], [("x ( t )", ACCENT_A), ("x · ( x ∧ p ) = 0", ACCENT_B)],
   ("最後一欄一直是零", "the last column stays 0"),
   ("如果 x ∧ p 不是零，x 和 p 張成的平面就固定不變，所以整個運動都留在這個平面裡",
    "if x ∧ p is not zero, the plane spanned by x and p does not change, and the whole motion stays inside it",
    "右表是同一個運動：把位置跟一開始的角動量向量取內積，永遠是零。所以接下來只要看平面",
    "the table follows the same motion: the scalar product of the position with the initial angular momentum vector is always zero. From now on the plane is enough"),
   grid=(("t", "x", "x · L ( 0 )"), [((r[0], r[1], r[3]), k) for r, k in tab(R1)]), xs=(1.20, 3.10, 5.25), w=(0.5, 2.1, 1.5))

 def _b3(self):
  w = self._fig(-0.5, -0.3, 2.9, 2.0); d = (q3, q3); f = [self._seg(w, (0, 0), (2.0, 2.0), DIM, 1.5)] + self._vec(w, (0, 0), (d[0], d[1]), ACCENT_B, 2.4) + self._vec(w, d, (0.75, 0.75), ACCENT_A, 3) + [self._dot(self._pt(w, 0, 0), WARN, 0.085), self._dot(self._pt(w, *d), INK, 0.075)]
  return self._page(f, [("0", WARN), ("x", ACCENT_B), ("ẋ   =   λ x", ACCENT_A)],
   ("方向不變，只有距離在變", "only the distance changes"),
   ("如果 x ∧ p = 0，速度就跟位置平行，x / ‖ x ‖ 不變：粒子沿著一條射線運動，距離滿足 m r ″ = − P ′ ( r )",
    "if x ∧ p = 0, the velocity is parallel to the position and x / ‖ x ‖ is constant: the particle moves along a ray, and the distance satisfies m r ″ = − P ′ ( r )",
    "右表從距離 1 的地方往外射，速度是 1，P = − 1 / r。第三欄在平面上解，第四欄只解一維的方程式",
    "the table starts at distance 1, outward with speed 1, and P = − 1 / r. The third column is solved in the plane, the fourth from the one-dimensional equation"),
   grid=(("t", "x / ‖ x ‖", "‖ x ‖", "r ″ = − P ′"), tab(R3)), xs=(1.10, 2.75, 4.35, 5.60), w=(0.5, 1.8, 1.1, 1.2))

 def _b4(self):
  w = self._fig(-0.4, -0.3, 2.9, 2.1); p = (1.7, 1.0); r = math.hypot(*p); e, n = (p[0] / r, p[1] / r), (-p[1] / r, p[0] / r)
  f = [self._seg(w, (0, 0), (2.8, 0), DIM, 1.5), self._seg(w, (0, 0), p, DIM, 2)] + self._vec(w, p, (0.8 * e[0], 0.8 * e[1]), ACCENT_B, 3) + self._vec(w, p, (0.8 * n[0], 0.8 * n[1]), ACCENT_A, 3) + [self._arc(w, 0, math.atan2(p[1], p[0]), DIM, 1.6, r=0.6), self._dot(self._pt(w, 0, 0), WARN, 0.08), self._dot(self._pt(w, *p), INK, 0.07)]
  return self._page(f, [("p ₍ r ₎   =   m ṙ", ACCENT_B), ("p ₍ θ ₎   =   m r ² d θ / d t", ACCENT_A)],
   ("後兩欄不變", "the last two columns stay"),
   ("在平面上用極座標。旋轉就是 ∂ / ∂ θ，它的動量函數是 pθ，所以 pθ = m r ² d θ / d t 是常數，記作 A",
    "in the plane use polar coordinates. Rotation is ∂ / ∂ θ and its momentum function is pθ. So pθ = m r ² d θ / d t is a constant, which we call A",
    "右表從 ( 1 , 0 ) 出發，速度 ( 0 , 1.2 )，P = − 1 / r。距離和 r 方向的動量都在變，角動量和能量不變",
    "the table starts at ( 1 , 0 ) with velocity ( 0 , 1.2 ) and P = − 1 / r. Distance and radial momentum change, angular momentum and energy do not"),
   grid=(("t", "r", "p ₍ r ₎", "p ₍ θ ₎", "H"), tab(R4)), xs=(1.10, 2.15, 3.35, 4.50, 5.60), w=(0.5, 1.0, 1.0, 1.0, 1.0))

 def _b5(self):
  tr = [a[:2] for a in track(F2, s5, 7.0, 700)]; w = self._win([[a[:2] for a in track(F2, s5, 15.0, 500)]], FIG[0], FIG[1], 3.0, 1.7)
  f = [self._path(w, [a[:2] for a in track(F2, s5, 15.0, 500)][::3], ACCENT_A, 2.2)]
  for a, c in ((0, ACCENT_B), (4, WARN)): f.append(self._path(w, [(0, 0)] + tr[100 * a:100 * (a + 1) + 1:5] + [(0, 0)], c, 2.8))
  return self._page(f + [self._dot(self._pt(w, 0, 0), INK, 0.075)], [("t   :   0 – 1", ACCENT_B), ("t   :   4 – 5", WARN)],
   ("一樣的時間，一樣的面積", "equal times, equal areas"),
   ("從原點連到粒子的線段，掃過的面積是 r ² d θ / 2 的積分。因為 r ² d θ / d t 是常數，所以相等的時間掃過相等的面積",
    "the segment from the origin to the particle sweeps an area, the integral of r ² d θ / 2. Since r ² d θ / d t is constant, equal times give equal areas",
    "近的時候走得快，扇形又短又寬；遠的時候走得慢，又長又窄。右表的每一列都是 1 秒",
    "near the centre the particle is fast and the sector short and wide; far away it is slow, and the sector long and thin. Each row of the table is one second"),
   grid=(("t", "r", "∫ r ² d θ / 2"), tab(R5)), xs=(1.60, 3.35, 5.20), w=1.5)

 def _b6(self):
  f = []
  for j, (s, P) in enumerate(FO):
   T = (15.0, 2 * PI, 22.0)[j]; pts = [a[:2] for a in track(ham(cen(P)), s5, T, 700)][::3]; w = self._win([pts], FIG[0] + (j - 1) * 1.08, FIG[1], 0.98, 1.5); f += [self._path(w, pts, (ACCENT_A, ACCENT_B, WARN)[j], 1.7), self._dot(self._pt(w, 0, 0), INK, 0.05)]
  return self._page(f, [("P = − 1 / r", ACCENT_A), ("P = r ² / 2", ACCENT_B), ("P = ln r", WARN)],
   ("每一格都是 A / 2 m", "every entry is A / 2 m"),
   ("這個定律沒有用到 P 是什麼，只用到它對旋轉對稱。所以平方反比、彈力，或者別的中心力，都一樣",
    "this law never used what P is, only its symmetry under rotation. So it holds for the inverse square, for springs, and for any other central force",
    "右表是三種位能，從同樣的起點出發，不同的 1 秒裡掃過的面積。最後一欄是 A / 2 m。例子是我們的",
    "the table has three potentials with the same start and the area swept in different seconds. The last column is A / 2 m. The examples are ours"),
   grid=(("P", "t : 0 – 1", "t : 2 – 3", "t : 4 – 5", "A / 2 m"), tab(R6)), xs=(1.25, 2.40, 3.55, 4.70, 5.70), w=(0.9, 1.05, 1.05, 1.05, 0.9))

 def _b7(self):
  at = self._graph(0.3, 4, -1.3, 1.3); Q = lambda r: max(-9, min(1.3, -1 / r + 0.72 / r ** 2)); f = [self._axis(at, 0.3, 4)]
  f += [self._plot(at, lambda r: 0.72 / r ** 2, 0.745, 4, DIM, 2), self._plot(at, lambda r: -1 / r, 0.77, 4, ACCENT_B, 2), self._plot(at, lambda r: -1 / r + 0.72 / r ** 2, 0.452, 4, ACCENT_A, 3)]
  return self._page(f, [("A ² / 2 m r ²", DIM), ("P ( r )", ACCENT_B), ("Q ( r )", ACCENT_A)],
   ("多一項把粒子推開", "an extra term pushes outward"),
   ("固定 A，把 d θ / d t 換成 A / m r ²，能量就只剩 r：m ṙ ² / 2 + Q ( r )，其中 Q = P + A ² / 2 m r ²",
    "fix A and replace d θ / d t by A / m r ². The energy then involves r alone: m ṙ ² / 2 + Q ( r ) with Q = P + A ² / 2 m r ²",
    "看起來就像一維的運動，位能是 Q。多出來的一項叫作離心位能，讓粒子靠近不了原點",
    "this looks like motion in one dimension with potential Q. The extra term is called the centrifugal potential, and keeps the particle away from the origin"),
   rows=[("m ṙ ² / 2 + A ² / 2 m r ² + P ( r )   =   E", INK), ("Q ( r )   =   P ( r ) + A ² / 2 m r ²", ACCENT_A), ("m r ″   =   − Q ′ ( r )", ACCENT_B)])

 def _b8(self):
  a, b, T, W = half(grav, 1.2, -0.28); at = self._graph(0.4, 3.4, -0.45, 0.15); f = [self._axis(at, 0.4, 3.4), self._plot(at, lambda r: -1 / r + 0.72 / r ** 2, 0.64, 3.4, ACCENT_A, 3), self._curve([at(0.5, -0.28), at(3.3, -0.28)], ACCENT_B, sw=2.2)] + [self._dot(at(c, -0.28), WARN, 0.075) for c in (a, b)]
  return self._page(f, [("Q ( r )", ACCENT_A), ("E", ACCENT_B), ("a   ,   b", WARN)],
   ("交點就是最近和最遠", "crossings are the extremes"),
   ("動能不會是負的，所以 Q ( r ) ≤ E。Q 的圖形跟高度 E 的水平線相交在 a 和 b，粒子就在 a 和 b 之間來回",
    "kinetic energy is never negative, so Q ( r ) ≤ E. The graph of Q meets the level E at a and b, and the particle moves back and forth between them",
    "如果 Q ≤ E 的範圍沒有上限，粒子就會飛到無限遠。右表的 a、b 由 Q 求根，旁邊是真正軌道的最小和最大距離",
    "if the region Q ≤ E is unbounded, the particle may escape. In the table a and b are roots of Q = E; next to them are the extreme distances on the actual orbit"),
   grid=(("P", "a", "min r", "b", "max r"), tab(R8)), xs=(1.25, 2.40, 3.55, 4.65, 5.70), w=(0.9, 1.0, 1.0, 1.0, 1.0))

 def _b9(self):
  f = []
  for j, (s, P) in enumerate(FO):
   T = (15.0, 2 * PI, 32.0)[j]; pts = [a[:2] for a in track(ham(cen(P)), s5, T, 900)][::3]; w = self._win([pts], FIG[0] + (j - 1) * 1.08, FIG[1], 0.98, 1.5); f += [self._path(w, pts, (ACCENT_A, ACCENT_B, WARN)[j], 1.7), self._dot(self._pt(w, 0, 0), INK, 0.05)]
  return self._page(f, [("P = − 1 / r", ACCENT_A), ("P = r ² / 2", ACCENT_B), ("P = ln r", WARN)],
   ("轉過的角度是不是 π 的分數", "is the angle a fraction of π?"),
   ("從 a 到 b 要多少時間 T，是一個積分；書上 526 頁的下限 t₀ 應該是 r₀。這段時間轉過的角度 Δ θ，決定軌道會不會接起來",
    "the time T from a to b is an integral; on page 526 its lower limit should be r₀, not t₀. The angle Δ θ turned in that time decides whether the orbit closes",
    "右表：平方反比剛好轉 π，彈力剛好轉 π / 2，軌道都接得起來。第三種就接不起來，變成花瓣。例子是我們加的",
    "the inverse square turns exactly π, the spring exactly π / 2, and both orbits close. The third does not, and draws petals. The examples are ours"),
   grid=(("P", "T   :   ∫", "T   :   x ( t )", "Δ θ / π"), tab(R9)), xs=(1.35, 2.85, 4.30, 5.60), w=(1.0, 1.2, 1.3, 1.1))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("T * ( ℝ ³ )   :   6", DIM), ("( r , θ , p ₍ r ₎ , p ₍ θ ₎ )   :   4", ACCENT_B), ("( r , p ₍ r ₎ )   :   2", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("x ∧ p", ACCENT_B), ("E", ACCENT_A)],
   ("每個守恆量都省一點力氣", "every conserved quantity helps"),
   ("整理一下：旋轉對稱讓角動量守恆，運動就留在平面裡，掃過的面積跟時間成正比，最後只剩距離 r 的一維問題",
    "to sum up: rotational symmetry conserves angular momentum, so the motion stays in a plane, sweeps area at a constant rate, and reduces to a one-dimensional problem for r",
    "解法是兩個積分：先求 r，再求 θ。下一集把平方反比代進去，就得到行星的橢圓軌道",
    "two integrals solve it: first for r, then for θ. The next episode puts in the inverse square law and finds the elliptic orbits of the planets"),
   rows=[("t   =   ∫ d r / √ ( 2 ( E − Q ) / m )", ACCENT_A), ("θ   =   ∫ A d t / m r ²", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE154ZH, AdvCalcE154EN = make(AdvCalcE154Base, "154", prefix="AdvCalcE")

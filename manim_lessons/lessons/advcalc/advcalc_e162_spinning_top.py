"""advcalc E162 -- chapter 13, section 12, second part (book pp. 547 - 550).

The symmetric top in gravity: Euler angles, two conserved momenta, the
one-dimensional problem for theta, nutation and precession.

Misprints: p. 549, first line of 2K, cos phi instead of cos theta; p. 550, the
square is missing in E and C2 is missing in C1 - C2 cos theta2. Ours: all
numbers (M1 = 1 , M2 = 1/2 , k = 1) and the fast top of beat 9.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

from manim_lessons.lessons.advcalc.rigid import R_of, axis, cross, dot, euler, mul, run, tr
from manim_lessons.lessons.advcalc.space import iso
M1, M2, KG = 1.0, 0.5, 1.0; JT = (M1, M1, M2)
# beat 1: b3 from the angles
R1 = []
for s, th, ps in (("0.5 , 0", 0.5, 0.0), ("0.5 , π / 2", 0.5, PI / 2), ("1 , π / 2", 1.0, PI / 2), ("1 , π", 1.0, PI)): R = euler(th, ps, 0.4); b = tr(R)[2]; assert abs(dot(b, b) - 1) < 1e-12 and max(abs(x - y) for x, y in zip(mul(tr(R), R)[0], (1, 0, 0))) < 1e-12; R1.append((s, V(b, ".3f"), N(b[2]), N(math.cos(th))))
# beat 2: the three rotations in the axes of the body, by differences
def spin(f, h=1e-5): A, B, R = f(h), f(-h), f(0.0); return axis(mul(tr(R), tuple(tuple((x - y) / 2 / h for x, y in zip(r, q)) for r, q in zip(A, B))))
T2, P2, F2 = 1.0, 0.7, 0.5; FO = ((math.cos(F2), -math.sin(F2), 0.0), (math.sin(T2) * math.sin(F2), math.sin(T2) * math.cos(F2), math.cos(T2)), (0.0, 0.0, 1.0)); NU = (spin(lambda h: euler(T2 + h, P2, F2)), spin(lambda h: euler(T2, P2 + h, F2)), spin(lambda h: euler(T2, P2, F2 + h))); R2 = []
for s, a, b in zip(("∂ / ∂ θ", "∂ / ∂ ψ", "∂ / ∂ φ"), NU, FO): assert max(abs(x - y) for x, y in zip(a, b)) < 1e-8; R2.append((s, V(a, ".3f"), V(b, ".3f")))
# beat 3: ( 12.5 )
def avec(th, ph, dth, dps, dph): return (dth * math.cos(ph) + dps * math.sin(th) * math.sin(ph), -dth * math.sin(ph) + dps * math.sin(th) * math.cos(ph), dph + dps * math.cos(th))
R3 = []
for th, ph, d in ((1.0, 0.0, (1.0, 0.0, 0.0)), (1.0, 0.5, (0.0, 1.0, 0.0)), (0.6, 2.0, (0.5, 1.0, 3.0)), (2.0, 1.0, (1.0, -1.0, 2.0))): a = avec(th, ph, *d); k = sum(j * x * x for j, x in zip(JT, a)) / 2; z = M1 * (d[0] ** 2 + d[1] ** 2 * math.sin(th) ** 2) / 2 + M2 * (d[2] + d[1] * math.cos(th)) ** 2 / 2; assert abs(k - z) < 1e-12; R3.append((f"{th:g} , {ph:g}", V(d), N(k), N(z)))
# the motion: start at theta = 0.7 , spin a3 = 4 , so C2 = 2 ; three values of psi' at the start
TH0, A3 = 0.7, 4.0
def top(dps, a3=A3, t=12.0, n=6000, th=TH0): R = euler(th, 0.0, 0.0); return run(JT, (0.0, dps * math.sin(th), a3) + R[0] + R[1] + R[2], t, n, KG)
def read(s): R = R_of(s); a = s[:3]; L = R[2]; return math.acos(R[2][2]), sum(j * x * y for j, x, y in zip(JT, a, L)), M2 * a[2], sum(j * x * x for j, x in zip(JT, a)) / 2 + KG * R[2][2]
RUN = {c: top(c) for c in (0.3, -0.5, 0.0)}; c1 = lambda d: M1 * d * math.sin(TH0) ** 2 + M2 * A3 * math.cos(TH0)
R5 = []
for t in (0, 1, 2, 4): v = read(RUN[0.3][500 * t]); w = read(RUN[0.3][0]); assert max(abs(x - y) for x, y in zip(v[1:], w[1:])) < 1e-7; R5.append((f"{t}", N(v[0]), N(v[1]), N(v[2]), N(v[3])))
# beat 6: psi' along the motion, from the curve of b3
def psi(s): return math.atan2(s[5], -s[8])
R6 = []
for t in (0.5, 1.0, 2.0, 3.0): i = int(500 * t); q = RUN[0.3]; d = math.remainder(psi(q[i + 1]) - psi(q[i - 1]), 2 * PI) / (2 * 12.0 / 6000); th = read(q[i])[0]; f = (c1(0.3) - 2.0 * math.cos(th)) / math.sin(th) ** 2; assert abs(d - f) < 1e-4; R6.append((f"{t:g}", N(th), N(d), N(f)))
# beat 7: turning points from ( 12.9 ) and from the motion
Ve = lambda th, d: (c1(d) - 2.0 * math.cos(th)) ** 2 / 2 / math.sin(th) ** 2 + math.cos(th); R7 = []; TP = {}
for d in (0.3, -0.5, 0.0):
 ths = [read(s)[0] for s in RUN[d]]; lo, hi = TH0 + 1e-3, 2.5
 while Ve(lo + 1e-3, d) < Ve(TH0, d): lo += 1e-3
 hi = lo + 2e-3
 for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if Ve(m, d) < Ve(TH0, d) else (lo, m)
 assert abs(min(ths) - TH0) < 1e-5 and abs(max(ths) - lo) < 1e-5, (d, min(ths), max(ths), lo); TP[d] = lo; R7.append((N(d, 1), N(TH0, 4), N(min(ths)), N(lo), N(max(ths))))
# beat 8: psi' at both ends
R8 = [(N(d, 1), *[N((c1(d) - 2.0 * math.cos(t)) / math.sin(t) ** 2) for t in (TH0, TP[d])]) for d in (0.3, -0.5, 0.0)]; assert R8[2][1] == "0.0000" and R8[1][1][0] == "−"
# beat 9: released at rest, faster and faster
R9 = []
for a3 in (4.0, 8.0, 16.0, 32.0):
 q = top(0.0, a3, 12.0, 12000); ths = [read(s)[0] for s in q]; ks = [i for i in range(1, 12000) if ths[i - 1] > ths[i] <= ths[i + 1]]; i = ks[-1]; tot = sum(math.remainder(psi(q[j + 10]) - psi(q[j]), 2 * PI) for j in range(0, i - i % 10, 10)); R9.append((f"{a3:g}", f"{M2 * a3:g}", N(max(ths) - TH0), N(tot / (0.001 * (i - i % 10))), N(KG / M2 / a3)))


class AdvCalcE162Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 162

 MODE_LABEL = {
  0: {"zh": "對稱的陀螺", "en": "the symmetric top"},
  1: {"zh": "三個 Euler 角", "en": "the three Euler angles"},
  2: {"zh": "角度在變，剛體怎麼轉", "en": "angles change, the body turns"},
  3: {"zh": "(12.5)：動能", "en": "(12.5): the kinetic energy"},
  4: {"zh": "(12.7)：Lagrange 函數", "en": "(12.7): the Lagrangian"},
  5: {"zh": "三個守恆量", "en": "three conserved quantities"},
  6: {"zh": "(12.8)：進動的速度", "en": "(12.8): the speed of precession"},
  7: {"zh": "(12.9)：又是一維問題", "en": "(12.9): one dimension again"},
  8: {"zh": "三種花樣", "en": "three patterns"},
  9: {"zh": "轉得越快，點頭越小", "en": "the faster, the smaller the nod"},
  10: {"zh": "剛體講完了", "en": "the end of rigid bodies"},
 }

 def _cone(self, w, R, col, sw=2.2):
  b = tr(R); c = lambda u, z=1.0, r=0.45: tuple(z * b[2][i] + r * (math.cos(u) * b[0][i] + math.sin(u) * b[1][i]) for i in range(3))
  q = iso(b[2]); g = lambda u: (lambda p: math.atan2(q[0] * p[1] - q[1] * p[0], q[0] * p[0] + q[1] * p[1]))(iso(c(u))); us = [PI * k / 180 for k in range(360)]
  return [self._space(w, [c(PI * k / 20) for k in range(41)], col, sw)] + [self._space(w, [(0, 0, 0), c(u)], col, sw) for u in (max(us, key=g), min(us, key=g))]

 def _b0(self):
  w = self._win([((-0.9, -0.05), (0.9, 1.3))], FIG[0], FIG[1], 2.3, 1.75); R = euler(0.5, 1.9, 0.0); f = self._cone(w, R, ACCENT_A) + self._vec3(w, (0, 0, 0), (0, 0, 1.4), DIM, 2.2) + self._vec3(w, (0, 0, 0), tuple(1.4 * x for x in tr(R)[2]), ACCENT_B, 2.6)
  return self._page(f + [self._dot(self._pt(w, 0, 0), WARN, 0.08)], [("δ ₍ z ₎", DIM), ("b ₍ 3 ₎", ACCENT_B), ("0", WARN)],
   ("為什麼不會倒", "why does it not fall?"),
   ("陀螺的尖端固定，形狀對軸對稱，所以 I₁ = I₂。重力作用在重心上，重心就在對稱軸 b₃ 上",
    "the tip of the top is fixed, and its shape is symmetric about an axis, so I₁ = I₂. Gravity acts at the centre of mass, which lies on the axis b₃",
    "上一集沒有位能，轉速自己就有方程式。現在重力跟傾斜有關，位置和轉速要一起解",
    "in the last episode there was no potential and the spin had its own equation. Now gravity depends on the tilt, and position and spin must be solved together"),
   rows=[("I ₍ 1 ₎   =   I ₍ 2 ₎", ACCENT_A), ("U   =   k cos θ", ACCENT_B)])

 def _b1(self):
  w = self._win([((-1.1, -0.65), (1.15, 1.25))], FIG[0], FIG[1], 2.2, 1.75); th, ps, ph = 0.75, 0.8, 0.9; R = euler(th, ps, ph); b = tr(R); n = (math.cos(ps), math.sin(ps), 0.0); m = cross(b[2], n); z = (0, 0, 0)
  f = self._vec3(w, z, (0, 0, 1.1), DIM, 2) + self._vec3(w, z, (1.1, 0, 0), DIM, 2) + self._vec3(w, z, b[2], ACCENT_A, 3) + self._vec3(w, z, n, WARN, 2.6) + self._vec3(w, z, b[0], ACCENT_B, 2.6)
  f += [self._space(w, [(0.5 * math.cos(ps * k / 12), 0.5 * math.sin(ps * k / 12), 0) for k in range(13)], WARN, 1.8), self._space(w, [tuple(0.55 * (math.cos(ph * k / 12) * x + math.sin(ph * k / 12) * y) for x, y in zip(n, m)) for k in range(13)], ACCENT_B, 1.8), self._space(w, [(0.6 * math.sin(th * k / 12) * math.sin(ps), -0.6 * math.sin(th * k / 12) * math.cos(ps), 0.6 * math.cos(th * k / 12)) for k in range(13)], ACCENT_A, 1.8)]
  return self._page(f, [("θ   :   δ ₍ z ₎ , b ₍ 3 ₎", ACCENT_A), ("ψ   :   δ ₍ x ₎ , n", WARN), ("φ   :   n , b ₍ 1 ₎", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("θ 是軸的傾斜。軸的赤道面跟水平面交於一條線 n，叫作節線；ψ 量 n 的方向，φ 量剛體從 n 再轉多少",
    "θ is the tilt of the axis. The plane of b₁ and b₂ meets the horizontal plane in the line of nodes n; ψ gives the direction of n, φ how far the body turns from n",
    "右表由角度算出 b₃，它的高度就是 cos θ。θ 是 0 或 π 時節線沒有意義，要排除",
    "the table computes b₃ from the angles, and its height is cos θ. At θ = 0 or π there is no line of nodes, and these positions are excluded"),
   grid=(("θ , ψ", "b ₍ 3 ₎", "( b ₍ 3 ₎ , δ ₍ z ₎ )", "cos θ"), tab(R1)), xs=(1.20, 2.90, 4.55, 5.65), w=(0.9, 2.0, 1.1, 0.9))

 def _b2(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.0) for k, (s, c) in enumerate((("∂ / ∂ θ   :   n", ACCENT_A), ("∂ / ∂ ψ   :   δ ₍ z ₎", WARN), ("∂ / ∂ φ   :   b ₍ 3 ₎", ACCENT_B)))]
  return self._page(f, [("θ = 1", INK), ("ψ = 0.7", INK), ("φ = 0.5", INK)],
   ("兩欄相同", "the two columns agree"),
   ("每次只讓一個角度變，剛體就繞一條軸轉：θ 繞節線 n，ψ 繞鉛直線，φ 繞自己的對稱軸",
    "let one angle change at a time and the body turns about an axis: θ about the line of nodes n, ψ about the vertical, φ about its own axis of symmetry",
    "右表把這三個轉動，寫成上一集剛體上的座標 ( a₁ , a₂ , a₃ )。中欄用數值微分，右欄用 sin 和 cos 的公式",
    "the table writes these three rotations in the body coordinates ( a₁ , a₂ , a₃ ) of the last episode: by numerical derivatives, and by formulas in sin and cos"),
   grid=(("", "R ⁻ ¹ d R", "( a ₍ 1 ₎ , a ₍ 2 ₎ , a ₍ 3 ₎ )"), tab(R2)), xs=(1.25, 3.05, 5.20), w=(0.8, 2.0, 2.0))

 def _b3(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("M ₍ 1 ₎   =   I ₍ 1 ₎ + I ₍ 3 ₎", ACCENT_A), ("M ₍ 2 ₎   =   I ₍ 1 ₎ + I ₍ 2 ₎", ACCENT_B), ("M ₍ 1 ₎ = 1   ,   M ₍ 2 ₎ = 1 / 2", INK)))]
  return self._page(f, [("θ ′ , ψ ′ , φ ′", INK)],
   ("最後兩欄相同", "the last two columns agree"),
   ("三個角度一起變，轉速就是上一拍三個向量的組合。代入動能，因為 I₁ = I₂，φ 剛好消掉",
    "if all three angles change, the spin is a combination of the three vectors. Put it into the kinetic energy: since I₁ = I₂, the angle φ itself drops out",
    "右表左邊用 a 直接算，右邊用公式。書上 549 頁第一行的 ( cos θ ) ² 應該是 ( cos φ ) ²",
    "the table computes K from a directly and by the formula. In the first line on page 549, ( cos θ ) ² should be ( cos φ ) ²"),
   grid=(("θ , φ", "( θ ′ , ψ ′ , φ ′ )", "K ( a )", "( 12.5 )"), tab(R3)), xs=(1.20, 2.85, 4.45, 5.60), w=(0.9, 1.6, 1.0, 1.0))

 def _b4(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("L ( θ , ψ , φ ; θ ′ , ψ ′ , φ ′ )", INK), ("∂ L / ∂ ψ   =   0", ACCENT_A), ("∂ L / ∂ φ   =   0", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("p ₍ ψ ₎   =   C ₍ 1 ₎", ACCENT_A), ("p ₍ φ ₎   =   C ₍ 2 ₎", ACCENT_B)],
   ("兩個對稱，兩個常數", "two symmetries, two constants"),
   ("重心的高度跟 cos θ 成正比，所以位能是 k cos θ。L 裡面有 ψ ′ 和 φ ′，可是沒有 ψ 和 φ 本身",
    "the height of the centre of mass is proportional to cos θ, so the potential is k cos θ. L contains ψ ′ and φ ′, but not ψ and φ themselves",
    "意思是：繞鉛直線轉，或繞陀螺自己的軸轉，物理都不變。由對稱的命題，兩個動量是常數",
    "that is, nothing changes when everything turns about the vertical, or about the axis of the top. By the proposition on symmetries two momenta are constant"),
   rows=[("M ₍ 1 ₎ ( θ ′ ² + ψ ′ ² sin ² θ ) / 2", ACCENT_A), ("+   M ₍ 2 ₎ ( φ ′ + ψ ′ cos θ ) ² / 2", ACCENT_B), ("−   k cos θ", WARN)])

 def _globe(self, d, x=None, h=1.72):
  w = self._win([((-1, -1), (1, 1))], FIG[0] if x is None else x, FIG[1], h, h); f = self._ball(w, lats=(90,), lons=(), sw=0.8)
  for t in (TH0, TP[d]): f += self._split(w, [(math.sin(t) * math.cos(PI * k / 36), math.sin(t) * math.sin(PI * k / 36), math.cos(t)) for k in range(73)], DIM, 1.2)
  return f + self._split(w, [(s[5], s[8], s[11]) for s in RUN[d][::20]], {0.3: ACCENT_A, -0.5: ACCENT_B, 0.0: WARN}[d], 2.6)

 def _b5(self):
  return self._page(self._globe(0.3), [("b ₍ 3 ₎ ( t )", ACCENT_A), ("θ ₍ 1 ₎ , θ ₍ 2 ₎", DIM)],
   ("後三欄不變", "the last three columns stay"),
   ("左圖是對稱軸 b₃ 在球面上畫出的曲線。這條曲線沒有用到 Euler 角，是直接從剛體的方程式解出來的",
    "the picture shows the curve that the axis b₃ draws on the sphere. It does not use Euler angles: it is solved directly from the equations of the rigid body",
    "右表：傾斜 θ 一直在變，鉛直方向的角動量 C₁、自轉的角動量 C₂，還有能量 E，都不變",
    "in the table the tilt θ keeps changing, while the vertical angular momentum C₁, the angular momentum C₂ about the axis, and the energy E stay"),
   grid=(("t", "θ", "C ₍ 1 ₎", "C ₍ 2 ₎", "E"), tab(R5)), xs=(1.05, 2.15, 3.30, 4.45, 5.60), w=(0.4, 1.0, 1.0, 1.0, 1.0))

 def _b6(self):
  at = self._graph(0.5, 1.4, -0.9, 1.2); f = [self._axis(at, 0.5, 1.4)]
  for d, c in ((0.3, ACCENT_A), (-0.5, ACCENT_B), (0.0, WARN)): f.append(self._plot(at, lambda t: (c1(d) - 2.0 * math.cos(t)) / math.sin(t) ** 2, TH0 if d != 0.3 else 0.62, 1.38, c, 2.5))
  return self._page(f + [self._curve([at(TH0, -0.9), at(TH0, 1.2)], DIM, sw=1.3)], [("ψ ′ ( θ )", INK), ("θ = 0.7", DIM)],
   ("最後兩欄相同", "the last two columns agree"),
   ("從兩個常數，可以解出 φ ′ 和 ψ ′。所以軸繞鉛直線走的速度，叫作進動，只由當時的傾斜 θ 決定",
    "the two constants can be solved for φ ′ and ψ ′. So the speed of the axis round the vertical, called precession, depends on the tilt θ alone",
    "右表第三欄從 b₃ 的曲線量出 ψ ′，第四欄是公式 ( C₁ − C₂ cos θ ) / M₁ sin ² θ",
    "the third column of the table measures ψ ′ on the curve of b₃, the fourth is the formula ( C₁ − C₂ cos θ ) / M₁ sin ² θ"),
   grid=(("t", "θ", "ψ ′", "( 12.8 )"), tab(R6)), xs=(1.15, 2.55, 4.00, 5.45), w=(0.5, 1.2, 1.2, 1.2))

 def _b7(self):
  at = self._graph(0.3, 1.7, 0.4, 2.0); g = lambda t: Ve(t, 0.0); lo = next(0.3 + 0.001 * k for k in range(1000) if g(0.3 + 0.001 * k) < 2.0); hi = next(1.7 - 0.001 * k for k in range(1000) if g(1.7 - 0.001 * k) < 2.0); E = g(TH0)
  f = [self._axis(at, 0.3, 1.7, 0.4), self._plot(at, g, lo, hi, ACCENT_A, 2.8), self._curve([at(0.3, E), at(1.7, E)], ACCENT_B, sw=2), self._dot(at(TH0, E), WARN, 0.07), self._dot(at(TP[0.0], E), WARN, 0.07)]
  return self._page(f, [("V ( θ )", ACCENT_A), ("E", ACCENT_B), ("θ ₍ 1 ₎ , θ ₍ 2 ₎", WARN)],
   ("兩對都相同", "both pairs agree"),
   ("把 (12.8) 代進能量，只剩下 θ，就跟中心力一樣：θ 在兩個值之間來回，軸上下點頭，叫作章動",
    "put (12.8) into the energy and only θ is left, as for central forces. So θ moves back and forth between two values: the axis nods, which is called nutation",
    "右表三種出發的 ψ ′，θ₁、θ₂ 由 (12.9) 求根，旁邊是真正運動的最小和最大。書上能量的式子少了一個平方",
    "the table has three initial values of ψ ′: θ₁ and θ₂ are roots of (12.9), next to the extremes of the motion. The energy in the book lacks a square"),
   grid=(("ψ ′ ( 0 )", "θ ₍ 1 ₎", "min θ", "θ ₍ 2 ₎", "max θ"), tab(R7)), xs=(1.15, 2.25, 3.35, 4.45, 5.55), w=(0.8, 1.0, 1.0, 1.0, 1.0))

 def _b8(self):
  X = FIG[0]; f = []
  for d, x in ((0.3, X - 1.05), (-0.5, X), (0.0, X + 1.05)): f += self._globe(d, x, 0.98)
  return self._page(f, [("0.3", ACCENT_A), ("− 0.5", ACCENT_B), ("0", WARN)],
   ("波浪、繞圈、尖角", "waves, loops and cusps"),
   ("ψ ′ 一直是正的，軸畫出波浪；在上面是負的，就會倒退，繞出圈圈；上面剛好是零，就是尖角",
    "if ψ ′ is always positive the axis draws waves; if it is negative at the top, it goes backwards there and makes loops; if it is zero there, we get cusps",
    "尖角就是把軸扶著不動再放手的情形。書上 550 頁第二個條件少了 C₂，應該是 C₁ − C₂ cos θ₂ > 0",
    "cusps appear when the axis is held still and then released. The second condition on page 550 lacks C₂; it should be C₁ − C₂ cos θ₂ > 0"),
   grid=(("ψ ′ ( 0 )", "ψ ′   :   θ ₍ 1 ₎", "ψ ′   :   θ ₍ 2 ₎"), tab(R8)), xs=(1.45, 3.35, 5.25), w=1.4)

 def _b9(self):
  at = self._graph(0, 32, 0, 0.55); q = [(float(r[0]), float(r[2])) for r in R9]; f = [self._axis(at, 0, 32, 0), self._plot(at, lambda a: 2 * math.sin(TH0) / (M2 * a) ** 2, 2 * math.sqrt(2 * math.sin(TH0) / 0.55), 32, DIM, 1.8)] + [self._dot(at(*z), ACCENT_A, 0.07) for z in q]
  return self._page(f, [("Δ θ", ACCENT_A), ("~ 1 / C ₍ 2 ₎ ²", DIM)],
   ("最後兩欄越來越近", "the last two come together"),
   ("轉得很快的陀螺，點頭的幅度很小，看起來只是慢慢地繞圈。平均的進動速度，接近 k / C₂，轉得越快反而繞得越慢",
    "a fast top nods so little that it seems to turn slowly and evenly. The mean precession is close to k / C₂: the faster the spin, the slower the circling",
    "右表把軸扶在 θ = 0.7 再放手，自轉 a₃ 每次加倍。這個極限書上沒有，是我們加的",
    "the table releases the axis at θ = 0.7 and doubles the spin a₃ each time. This limit is not in the book; it is ours"),
   grid=(("a ₍ 3 ₎", "C ₍ 2 ₎", "Δ θ", "ψ ( t ) / t", "k / C ₍ 2 ₎"), tab(R9)), xs=(1.10, 2.05, 3.20, 4.40, 5.55), w=(0.5, 0.6, 1.0, 1.05, 1.0))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("θ , ψ , φ", INK), ("C ₍ 1 ₎ , C ₍ 2 ₎ , E", ACCENT_A), ("θ ( t )   →   ψ ( t ) , φ ( t )", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("3", INK), ("3", ACCENT_A)],
   ("下一集：小小的振動", "next: small oscillations"),
   ("整理一下：三個角度，三個守恆量，所以用積分就能解開。陀螺不倒，是因為 C₁ 和 C₂ 不讓 θ 走到底",
    "to sum up: three angles and three conserved quantities, so integrals solve the problem. The top does not fall because C₁ and C₂ keep θ away from the bottom",
    "大部分的系統沒有這麼多對稱。下一集只看平衡點附近的小振動，這時候每個系統都可以解",
    "most systems do not have so many symmetries. The next episode looks at small oscillations near an equilibrium, where every system can be solved"),
   rows=[("M ₍ 1 ₎ ψ ′ sin ² θ   =   C ₍ 1 ₎ − C ₍ 2 ₎ cos θ", ACCENT_A), ("θ ₍ 1 ₎   ≤   θ   ≤   θ ₍ 2 ₎", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE162ZH, AdvCalcE162EN = make(AdvCalcE162Base, "162", prefix="AdvCalcE")

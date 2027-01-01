"""advcalc E153 -- chapter 13, section 5 (book pp. 520 - 523).

Hamiltonian mechanics: the energy generates the motion, kinetic energy comes
from a Riemann metric, and symmetries give conserved momenta (Prop. 5.2).

Ours: every example and number (pendulum, areas in phase space, polar
coordinates, the three potentials of beat 8).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, flow, ham, shoelace, track
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

pen = lambda s: s[1] ** 2 / 2 - math.cos(s[0]); XP = ham(pen)
# beat 1: the oscillator H = p^2 / 2 m + k q^2 / 2 , m = 2 , k = 8 ; exact solution with frequency 2
H1 = lambda s: s[1] ** 2 / 4 + 4 * s[0] ** 2; R1 = []
for t in (0.0, 0.25, 0.5, 1.0):
 a = flow(ham(H1), (1.0, 0.0), t); assert abs(a[0] - math.cos(2 * t)) < 1e-6 and abs(a[1] + 4 * math.sin(2 * t)) < 1e-5; R1.append((f"{t:g}", N(a[0]), N(a[1]), N(math.cos(2 * t)), N(-4 * math.sin(2 * t))))
# beat 2: energy along the pendulum
R2 = []
for t in (0.0, 1.0, 2.0, 5.0): a = flow(XP, (2.0, 0.0), t, 1000); assert abs(pen(a) - pen((2.0, 0.0))) < 1e-7; R2.append((f"{t:g}", N(a[0], 3), N(a[1], 3), N(a[1] ** 2 / 2, 3), N(-math.cos(a[0]), 3), N(pen(a), 3)))
# beat 3: area of a region carried by the pendulum flow
def edge(n=24):
 c = [(0.9, 0.9), (1.5, 0.9), (1.5, 1.5), (0.9, 1.5)]; return [tuple(a[i] + (b[i] - a[i]) * k / n for i in (0, 1)) for a, b in zip(c, c[1:] + c[:1]) for k in range(n)]
ED = edge(60); PA = {t: [flow(XP, a, t, 60) if t else a for a in ED] for t in (0.0, 1.0, 2.0, 3.0)}; R3 = []
for t, pts in PA.items(): R3.append((f"{t:g}", N(shoelace(pts), 3), N(max(p[0] for p in pts) - min(p[0] for p in pts), 3), N(max(p[1] for p in pts) - min(p[1] for p in pts), 3))); assert abs(shoelace(pts) - 0.36) < 1e-3
# beat 5: kinetic energy in two charts, m = 2
R5 = []
for x, y, a, b in ((1.0, 2.0, 3.0, -1.0), (1.0, 0.0, 0.0, 2.0), (-1.0, 1.0, 1.0, 1.0)):
 r = math.hypot(x, y); pr, pt = (a * x + b * y) / r, x * b - y * a; u, v = (a * a + b * b) / 4, (pr ** 2 + pt ** 2 / r ** 2) / 4; assert abs(u - v) < 1e-12; R5.append((V((x, y)), V((a, b)), N(u), N(v)))
# beat 8: three potentials, p_x and the angular momentum along the motion
L = lambda s: s[0] * s[3] - s[1] * s[2]; s8 = (1.0, 0.0, 0.5, 1.0); R8 = []
for s, U in (("y", lambda x, y: y), ("( x ² + y ² ) / 2", lambda x, y: (x * x + y * y) / 2), ("x ² + y ² / 2", lambda x, y: x * x + y * y / 2)):
 H = lambda z: (z[2] ** 2 + z[3] ** 2) / 2 + U(z[0], z[1]); a = flow(ham(H), s8, 2.0); assert abs(H(a) - H(s8)) < 1e-6; R8.append((s, N(s8[2], 2) + " → " + N(a[2], 2), N(L(s8), 2) + " → " + N(L(a), 2), N(H(s8), 2) + " → " + N(H(a), 2)))
assert abs(float(R8[0][1].split("→ ")[1]) - 0.5) < 1e-9 and abs(float(R8[1][2].split("→ ")[1]) - 1) < 1e-9


class AdvCalcE153Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 153

 MODE_LABEL = {
  0: {"zh": "第二個假設", "en": "the second assumption"},
  1: {"zh": "(5.1)：Hamilton 方程式", "en": "(5.1): Hamilton's equations"},
  2: {"zh": "能量守恆", "en": "conservation of energy"},
  3: {"zh": "面積也守恆", "en": "area is conserved too"},
  4: {"zh": "命題 5.1：找守恆量", "en": "Proposition 5.1: conserved quantities"},
  5: {"zh": "(5.2)：動能來自度量", "en": "(5.2): kinetic energy from a metric"},
  6: {"zh": "(5.4)：質量就是度量", "en": "(5.4): mass is a metric"},
  7: {"zh": "(5.6)：回到 Newton", "en": "(5.6): back to Newton"},
  8: {"zh": "命題 5.2：對稱給出守恆", "en": "Proposition 5.2: symmetry conserves"},
  9: {"zh": "證明只要兩步", "en": "the proof in two steps"},
  10: {"zh": "給定 M、度量和位能", "en": "given M, a metric and a potential"},
 }

 def _phase(self, lev, hl=None):
  w = self._fig(-PI, -2.5, PI, 2.5); f = [self._seg(w, (-PI, 0), (PI, 0), DIM, 1.3)]
  for E in lev:
   c, s = (ACCENT_A, 2.8) if E == hl else (DIM, 1.5)
   if E < 1:
    a = math.acos(-E); u = [(a * math.sin(PI * k / 80 - PI / 2), 1) for k in range(81)]; up = [(q, math.sqrt(max(0, 2 * (E + math.cos(q))))) for q, _ in u]; f.append(self._path(w, up + [(q, -p) for q, p in up[::-1]], c, s))
   else:
    up = [(-PI + 2 * PI * k / 80, math.sqrt(max(0, 2 * (E + math.cos(-PI + 2 * PI * k / 80))))) for k in range(81)]; f += [self._path(w, up, c, s), self._path(w, [(q, -p) for q, p in up], c, s)]
  return w, f

 def _b0(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("H   :   T * ( M ) → ℝ", ACCENT_B), ("X ⌟ Ω   =   − d H", INK), ("φ ₍ t ₎", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("H", ACCENT_B), ("X ₍ − dH ₎", ACCENT_A)],
   ("一個函數決定全部的運動", "one function decides all motion"),
   ("第一個假設：系統的演變是餘切叢上的流。第二個假設：這個流是 Hamilton 的，也就是有一個函數 H，叫作能量，產生這個流",
    "first assumption: the system evolves by a flow on the cotangent bundle. Second assumption: this flow is Hamiltonian, that is, it is generated by a function H, called the energy",
    "負號只是習慣。所以要描述一個系統，只要說出組態空間 M 和能量 H",
    "the minus sign is a convention. So to describe a system it is enough to name the configuration space M and the energy H"),
   rows=[("π   :   T * ( M ) → M", DIM), ("X   =   X ₍ − dH ₎", ACCENT_A), ("C ( t )   =   π ( φ ₍ t ₎ ( l ) )", INK)])

 def _b1(self):
  w = self._fig(-4.6, -4.4, 4.6, 4.4); f = self._cross(w, -4.6, 4.6, -4.3, 4.3) + [self._path(w, [(math.cos(t), 4 * math.sin(t)) for t in [2 * PI * k / 80 for k in range(81)]], ACCENT_A, 3)] + self._vec(w, (0, 4), (1.6, 0), ACCENT_B, 2.8) + [self._dot(self._pt(w, 1, 0), WARN, 0.075)]
  return self._page(f, [("t = 0", WARN), ("( q , p )", ACCENT_A)],
   ("跟 cos 2 t 完全相同", "exactly cos 2 t"),
   ("寫成座標，就是 Hamilton 方程式：q 的變化率是 H 對 p 的導數，p 的變化率是 H 對 q 的導數加負號",
    "in coordinates these are Hamilton's equations: q changes at the rate of the derivative of H in p, and p at minus the derivative of H in q",
    "右表是振子，質量 2、彈力常數 8，從 q = 1 靜止放開。中間兩欄一步一步解方程式，右邊兩欄是公式",
    "the table: an oscillator with mass 2 and spring constant 8, released at q = 1. The middle columns solve the equations step by step, the right ones are formulas"),
   grid=(("t", "q", "p", "cos 2 t", "− 4 sin 2 t"), tab(R1)), xs=(1.10, 2.10, 3.20, 4.35, 5.55), w=(0.6, 1.0, 1.0, 1.0, 1.2))

 def _b2(self):
  w, f = self._phase((-0.5, math.cos(2.0) * -1, 1.0, 1.8), math.cos(2.0) * -1); f.append(self._dot(self._pt(w, 2, 0), WARN, 0.075))
  return self._page(f, [("H = p ² / 2 − cos q", ACCENT_A), ("t = 0", WARN)],
   ("兩份能量交換，總和不變", "two energies trade, the sum stays"),
   ("括號反對稱，所以 H 沿著自己的流不變：這就是能量守恆。運動只能留在一條等高線上",
    "the bracket is antisymmetric, so H is constant along its own flow: this is conservation of energy. The motion stays on one level line",
    "例子是單擺，角度 q 從 2 放開。右表的動能和位能一直在換，最後一欄不變",
    "the example is a pendulum released at the angle q = 2. Kinetic and potential energy keep changing in the table, while the last column does not"),
   grid=(("t", "q", "p", "p ² / 2", "− cos q", "H"), tab(R2)), xs=(1.00, 1.95, 3.00, 4.00, 5.00, 5.85), w=(0.4, 0.9, 0.9, 0.9, 0.9, 0.9))

 def _b3(self):
  w = self._fig(-2.6, -2.2, 3.6, 2.2); f = self._cross(w, -2.6, 3.6, -2.2, 2.2)
  for t, c in ((0.0, INK), (1.0, ACCENT_A), (2.0, ACCENT_B), (3.0, WARN)): f.append(self._poly(w, PA[t][::6], c, 2.6))
  return self._page(f, [("t = 0", INK), ("t = 1", ACCENT_A), ("t = 2", ACCENT_B), ("t = 3", WARN)],
   ("形狀變了，面積沒變", "the shape changes, not the area"),
   ("流保持 Ω，所以 ( q , p ) 平面上的一塊區域，隨著時間會被拉長、扭曲，面積卻永遠一樣。這是上一集 (4.7) 的結果",
    "the flow preserves Ω, so a region of the ( q , p ) plane is stretched and bent in time, yet its area stays the same. This is (4.7) of the last episode",
    "右表追蹤一個小正方形的邊，用單擺的流走到不同的時間：寬 Δ q 和高 Δ p 都在變。例子是我們加的",
    "the table follows the edge of a small square along the pendulum flow: its width Δ q and height Δ p change. The example is ours"),
   grid=(("t", "∫ d p d q", "Δ q", "Δ p"), tab(R3)), xs=(1.10, 2.45, 4.00, 5.50), w=(0.5, 1.2, 1.4, 1.4))

 def _b4(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("X ₍ dF ₎ H   =   0", ACCENT_B), ("{ F , H }   =   0", INK), ("X ₍ − dH ₎ F   =   0", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("H", ACCENT_B), ("F", ACCENT_A)],
   ("從 H 的對稱看出守恆量", "symmetries of H tell it"),
   ("命題 5.1：如果函數 F 產生的流不改變能量 H，那麼 F 在運動中不變。這只是上一集的命題 4.1，把 G 換成 H",
    "Proposition 5.1: if the flow generated by F does not change the energy H, then F is constant during the motion. This is Proposition 4.1 of the last episode with G = H",
    "好處是：檢查左邊不用解運動方程式，只要看 H 有沒有對稱。後面所有的動量守恆，都是這樣來的",
    "the gain: the condition is checked without solving the equations, just by looking at symmetries of H. All conservation of momentum will come this way"),
   rows=[("X ₍ dF ₎ H = 0      ⇒      F ( φ ₍ t ₎ ( l ) ) = c", ACCENT_A), ("F = H      :      { H , H } = 0", DIM)])

 def _b5(self):
  w = self._fig(-2.3, -1.5, 2.3, 1.5); f = self._cross(w, -2.3, 2.3, -1.5, 1.5) + [self._path(w, [(math.cos(t), math.sin(t)) for t in [2 * PI * k / 80 for k in range(81)]], ACCENT_B, 2.8), self._path(w, [(2 * math.cos(t), 1.2 * math.sin(t)) for t in [2 * PI * k / 80 for k in range(81)]], ACCENT_A, 2.8)]
  return self._page(f, [("‖ v ‖   =   1", ACCENT_B), ("K ( l )   =   1 / 2", ACCENT_A)],
   ("兩種座標，同一個動能", "two charts, one kinetic energy"),
   ("能量常常是 K + U。動能 K 來自 M 上的一個 Riemann 度量：度量把切向量和餘切向量對應起來，K 就是 l 的長度平方的一半",
    "often the energy is K + U. Kinetic energy K comes from a Riemann metric on M: the metric matches tangent and cotangent vectors, and K is half the squared length of l",
    "右表質量是 2，在平面上用直角座標和極座標各算一次 K，結果相同",
    "the table has mass 2 and computes K in the plane twice, in Cartesian and in polar coordinates, with the same result"),
   grid=(("( x , y )", "( p ₍ x ₎ , p ₍ y ₎ )", "K   :   x , y", "K   :   r , θ"), tab(R5)), xs=(1.40, 2.75, 4.20, 5.55), w=(1.1, 1.2, 1.3, 1.3))

 def _b6(self):
  w = self._fig(-0.3, -0.5, 3.4, 2.0); f = self._vec(w, (0, 0), (1.2, 0.6), ACCENT_B, 3) + self._vec(w, (0, -0.25), (2.4, 1.2), ACCENT_A, 3) + [self._dot(self._pt(w, 0, 0), WARN, 0.07), self._dot(self._pt(w, 0, -0.25), WARN, 0.07)]
  return self._page(f, [("q̇", ACCENT_B), ("p   =   2 q̇", ACCENT_A)],
   ("選度量就是選質量", "choosing a metric is choosing mass"),
   ("空間裡一個質量 m 的粒子，取 m 乘上普通的度量。那麼速度對應到的動量，就是熟悉的 p = m q̇",
    "for a particle of mass m in space take m times the usual metric. Then the momentum that corresponds to a velocity is the familiar p = m q̇",
    "動能寫成動量的函數，是 p ² / 2 m；寫成速度的函數，是 m q̇ ² / 2。所以一般的度量，可以看成推廣的質量",
    "as a function of momentum the kinetic energy is p ² / 2 m, as a function of velocity m q̇ ² / 2. So a general metric may be seen as a generalized mass"),
   rows=[("‖ q̇ ‖ ²   =   m ( q̇ ₍ x ₎ ² + q̇ ₍ y ₎ ² + q̇ ₍ z ₎ ² )", INK), ("p   =   m q̇", ACCENT_A), ("K   =   ‖ p ‖ ² / 2 m", ACCENT_B)])

 def _b7(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("H   =   K + U", INK), ("m q̇ = p   ,   ṗ = F", ACCENT_B), ("m q ″   =   F", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("F   =   − d U", ACCENT_B), ("U", INK)],
   ("力等於質量乘加速度", "force is mass times acceleration"),
   ("位能 U 只跟位置有關。它的微分加上負號，叫作力場 F。代進 Hamilton 方程式：第一條說 p = m q̇，第二條說 p 的變化率就是力",
    "the potential energy U depends on position only. Minus its differential is the force field F. In Hamilton's equations the first says p = m q̇, the second that p changes at the rate F",
    "合起來就是 Newton 的定律。所以前面那些抽象的假設，在最簡單的情形回到熟悉的力學",
    "together they are Newton's law. So in the simplest case the abstract assumptions lead back to familiar mechanics"),
   rows=[("d q ᶦ / d t   =   p ᶦ / m", INK), ("d p ᶦ / d t   =   − ∂ U / ∂ x ᶦ", ACCENT_B), ("m d ² q ᶦ / d t ²   =   F ᶦ", ACCENT_A)])

 def _b8(self):
  w = self._fig(-2.0, -1.5, 2.0, 1.5); f = [self._path(w, [(p[0], p[1]) for p in track(ham(lambda z: (z[2] ** 2 + z[3] ** 2 + z[0] ** 2 + z[1] ** 2) / 2), s8, 2 * PI, 80)], ACCENT_A, 2.8), self._path(w, [(p[0], p[1]) for p in track(ham(lambda z: (z[2] ** 2 + z[3] ** 2) / 2 + z[0] ** 2 + z[1] ** 2 / 2), s8, 9.0, 160)], ACCENT_B, 1.8), self._dot(self._pt(w, 1, 0), WARN, 0.07)]
  return self._page(f, [("U = ( x ² + y ² ) / 2", ACCENT_A), ("U = x ² + y ² / 2", ACCENT_B), ("t = 0", WARN)],
   ("每列走 2 秒，能量都守恆", "two seconds, energy always kept"),
   ("命題 5.2：如果 M 上的向量場 Y 保持度量，又不改變位能，那麼 Y 的動量函數在運動中不變",
    "Proposition 5.2: if a vector field Y on M preserves the metric and does not change the potential, then the momentum function of Y is constant during the motion",
    "右表三種位能：第一個不隨 x 變，p 的 x 分量守恆；第二個對旋轉對稱，角動量守恆；第三個兩樣都沒有",
    "three potentials: the first does not depend on x, and the x momentum is kept; the second is symmetric under rotation, and angular momentum is kept; the third keeps neither"),
   grid=(("U", "p ₍ x ₎", "x p ₍ y ₎ − y p ₍ x ₎", "H"), tab(R8)), xs=(1.35, 2.80, 4.25, 5.55), w=(1.15, 1.2, 1.25, 1.1))

 def _b9(self):
  X = FIG[0]; f = [self._sbox(X - 0.80, 0.56, "T * ( Y ) K = 0", ACCENT_B, 1.45), self._sbox(X + 0.80, 0.56, "T * ( Y ) U = 0", ACCENT_B, 1.45), self._sbox(X, -0.46, "T * ( Y ) H = 0", ACCENT_A, 1.7)] + self._arrow((X - 0.75, 0.30), (X - 0.25, -0.20), DIM) + self._arrow((X + 0.75, 0.30), (X + 0.25, -0.20), DIM)
  return self._page(f, [("Y   :   M", INK), ("f ₍ Y ₎", ACCENT_A)],
   ("然後用命題 5.1", "then use Proposition 5.1"),
   ("Y 的流是等距，搬到餘切叢以後保持長度，所以 K 不變。U 只看位置，Y 又不改變它，所以 U 也不變",
    "the flow of Y is an isometry, and its lift preserves lengths of cotangent vectors, so K does not change. U depends on position only, and Y does not change it",
    "因此搬上去的場讓 H 不變。由 (4.14)，這個場就是動量函數產生的，命題 5.1 就說它守恆",
    "so the lifted field leaves H unchanged. By (4.14) this field is generated by the momentum function, and Proposition 5.1 says it is conserved"),
   rows=[("K ( T * ( φ ₍ t ₎ ) l )   =   K ( l )", ACCENT_B), ("T * ( Y ) U   =   ⟨ Y , d U ⟩   =   0", INK), ("X ₍ df ₎ H   =   0", ACCENT_A)])

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("M   ,   ( , )   ,   U", DIM), ("H   =   K + U", ACCENT_B), ("X ₍ − dH ₎", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("H   =   c", ACCENT_B), ("Ω   =   c", INK), ("f ₍ Y ₎   =   c", ACCENT_A)],
   ("三樣東西不變", "three things are conserved"),
   ("整理一下：組態空間、度量和位能決定能量，能量產生運動。運動保持能量，也保持 Ω；每一個對稱，再多給一個守恆量",
    "to sum up: configuration space, metric and potential determine the energy, and the energy generates the motion. It preserves H and Ω, and each symmetry adds a conserved quantity",
    "下一集用在最有名的例子：受到中心吸引的粒子，也就是行星的運動",
    "the next episode applies this to the most famous example, a particle attracted by a centre: the motion of the planets"),
   rows=[("d q ᶦ / d t   =   ∂ H / ∂ p ᶦ", INK), ("d p ᶦ / d t   =   − ∂ H / ∂ q ᶦ", INK), ("Y K = Y U = 0      ⇒      f ₍ Y ₎ = c", ACCENT_A)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE153ZH, AdvCalcE153EN = make(AdvCalcE153Base, "153", prefix="AdvCalcE")

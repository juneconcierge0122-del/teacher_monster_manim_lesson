"""advcalc E156 -- chapter 13, section 7 (book pp. 528 - 530).

Several particles: conservation of total momentum and total angular momentum,
the centre of mass, and the two-body problem as a central force problem.

Misprint: on p. 530 the attracting potential is - alpha / |d|. Ours: all
numbers, the three particles of beats 1 - 5 and Kepler's third law with both
masses (beat 9).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, flow, ham, track
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# three particles in the plane, masses 1 , 2 , 3 , U = - sum mi mj / | ai - aj | ; state ( a1 a2 a3 ; p1 p2 p3 )
M3 = (1.0, 2.0, 3.0); dist = lambda s, i, j: math.hypot(s[2 * i] - s[2 * j], s[2 * i + 1] - s[2 * j + 1])
U3 = lambda s: -sum(M3[i] * M3[j] / dist(s, i, j) for i, j in ((0, 1), (0, 2), (1, 2)))
def acc(s):
 """Hamilton's equations, written out (the force on i comes from the other j)."""
 out = [s[6 + k] / M3[k // 2] for k in range(6)]
 for i in range(3):
  g = [0.0, 0.0]
  for j in range(3):
   if j != i: d = dist(s, i, j) ** 3; g = [g[c] - M3[i] * M3[j] * (s[2 * i + c] - s[2 * j + c]) / d for c in (0, 1)]
  out += g
 return tuple(out)
S3 = (2.0, 0.0, -1.0, 1.0, 0.0, -1.0, 0.3, 1.0, -1.0, -0.5, 1.5, 0.4)
H3 = lambda s: sum((s[6 + 2 * i] ** 2 + s[7 + 2 * i] ** 2) / 2 / M3[i] for i in range(3)) + U3(s); _h = ham(H3)(S3); assert max(abs(a - b) for a, b in zip(_h, acc(S3))) < 1e-5
ST = {t: flow(acc, S3, t, 4000) if t else S3 for t in (0.0, 0.5, 1.0, 2.0)}; assert all(abs(H3(s) - H3(S3)) < 1e-4 for s in ST.values())
# beat 1: U before and after a motion of the plane
def move(s, w, b): c, d = math.cos(w), math.sin(w); return tuple(x for i in range(3) for x in (c * s[2 * i] - d * s[2 * i + 1] + b[0], d * s[2 * i] + c * s[2 * i + 1] + b[1])) + tuple(x for i in range(3) for x in (c * s[6 + 2 * i] - d * s[7 + 2 * i], d * s[6 + 2 * i] + c * s[7 + 2 * i]))
R1 = []
for w, b, s in ((0.0, (0.0, 0.0), "0"), (PI / 3, (0.0, 0.0), "π / 3"), (0.0, (2.0, -1.0), "0"), (1.0, (5.0, 3.0), "1")): q = move(S3, w, b); K = H3(q) - U3(q); R1.append((s, V(b), N(K), N(U3(q)))); assert abs(U3(q) - U3(S3)) < 1e-9 and abs(H3(q) - H3(S3)) < 1e-9
tot = lambda s: (s[6] + s[8] + s[10], s[7] + s[9] + s[11]); ang = lambda s: [s[2 * i] * s[7 + 2 * i] - s[2 * i + 1] * s[6 + 2 * i] for i in range(3)]
R2 = [(f"{t:g}", *[N(s[6 + 2 * i]) for i in range(3)], N(tot(s)[0])) for t, s in ST.items()]; assert all(abs(tot(s)[0] - 0.8) < 1e-9 and abs(tot(s)[1] - 0.9) < 1e-9 for s in ST.values())
R4 = [(f"{t:g}", *[N(x, 3) for x in ang(s)], N(sum(ang(s)), 3)) for t, s in ST.items()]; assert all(abs(sum(ang(s)) - sum(ang(S3))) < 1e-6 for s in ST.values())
cm = lambda s: tuple(sum(M3[i] * s[2 * i + c] for i in range(3)) / 6 for c in (0, 1)); C0 = cm(S3); R5 = []
for t, s in ST.items(): a, b = cm(s), (C0[0] + t * 0.8 / 6, C0[1] + t * 0.9 / 6); assert max(abs(x - y) for x, y in zip(a, b)) < 1e-9; R5.append((f"{t:g}", V(s[:2], ".2f"), V(a, ".3f"), V(b, ".3f")))
# beats 6 - 8: two bodies, U = - 1 / | d | ( alpha = 1 )
def two(m1, m2):
 def G(s): d = (s[0] - s[2], s[1] - s[3]); r = math.hypot(*d) ** 3; return (s[4] / m1, s[5] / m1, s[6] / m2, s[7] / m2, -d[0] / r, -d[1] / r, d[0] / r, d[1] / r)
 return G
def start(m1, m2, v=1.2):
 """Centre of mass at rest at 0, d = ( 1 , 0 ), d' = ( 0 , v )."""
 m = m1 + m2; u = m1 * m2 / m; return (m2 / m, 0.0, -m1 / m, 0.0, 0.0, u * v, 0.0, -u * v)
R7 = []
for a, b, x, y in ((1.0, 3.0, (1.0, 0.0), (0.0, 2.0)), (1.0, 1.0, (1.0, 2.0), (-1.0, 0.5)), (2.0, 5.0, (3.0, -1.0), (1.0, 1.0))):
 k = (a * (x[0] ** 2 + x[1] ** 2) + b * (y[0] ** 2 + y[1] ** 2)) / 2; C = [(a * p + b * q) / (a + b) for p, q in zip(x, y)]; d = [p - q for p, q in zip(x, y)]; u, v = a * b / (a + b) * (d[0] ** 2 + d[1] ** 2) / 2, (a + b) * (C[0] ** 2 + C[1] ** 2) / 2; assert abs(u + v - k) < 1e-12; R7.append((f"{a:g} , {b:g}", V(x), V(y), N(k, 3), N(u, 3), N(v, 3)))
mu = 0.75; one = lambda s: (s[2] / mu, s[3] / mu, -s[0] / math.hypot(s[0], s[1]) ** 3, -s[1] / math.hypot(s[0], s[1]) ** 3); R8 = []
for t in (0.0, 1.0, 2.0, 4.0):
 a = flow(two(1.0, 3.0), start(1.0, 3.0), t, 2000); b = flow(one, (1.0, 0.0, 0.0, mu * 1.2), t, 2000); d = (a[0] - a[2], a[1] - a[3]); assert max(abs(x - y) for x, y in zip(d, b)) < 1e-6; R8.append((f"{t:g}", V(d, ".4f"), V(b[:2], ".4f")))
# beat 9: U = - m1 m2 / | d | ; period with m1 = 1 and growing m2 , a = 1 (circular orbit)
R9 = []
for m2 in (1.0, 10.0, 100.0, 1000.0):
 m = 1 + m2; w = math.sqrt(m); u = m2 / m
 def G(s, m2=m2): d = (s[0] - s[2], s[1] - s[3]); r = math.hypot(*d) ** 3 / m2; return (s[4], s[5], s[6] / m2, s[7] / m2, -d[0] / r, -d[1] / r, d[0] / r, d[1] / r)
 T = 2 * PI / w; a = flow(G, (m2 / m, 0.0, -1 / m, 0.0, 0.0, u * w, 0.0, -u * w), T, 2000); assert max(abs(a[0] - m2 / m), abs(a[1])) < 1e-6; R9.append((f"{m2:g}", N(1 / m), N(T), N(2 * PI / math.sqrt(m2))))


class AdvCalcE156Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 156

 MODE_LABEL = {
  0: {"zh": "很多個粒子", "en": "several particles"},
  1: {"zh": "整體移動，能量不變", "en": "moving everything together"},
  2: {"zh": "總動量守恆", "en": "total momentum"},
  3: {"zh": "作用力和反作用力", "en": "action and reaction"},
  4: {"zh": "總角動量守恆", "en": "total angular momentum"},
  5: {"zh": "質心走直線", "en": "the centre of mass"},
  6: {"zh": "兩個粒子：換座標", "en": "two particles: new coordinates"},
  7: {"zh": "動能分成兩份", "en": "kinetic energy splits"},
  8: {"zh": "變成一個粒子的問題", "en": "a one-particle problem"},
  9: {"zh": "一個很重的時候", "en": "when one mass is large"},
  10: {"zh": "兩體問題解完了", "en": "the two-body problem is solved"},
 }

 def _tri(self, w, s, r=0.05):
  return [self._dot(self._pt(w, s[2 * i], s[2 * i + 1]), c, r + 0.02 * i) for i, c in enumerate((ACCENT_B, ACCENT_A, WARN))]

 def _b0(self):
  w = self._win([[(2, 0), (-1, 1), (0, -1)]], FIG[0], FIG[1], 2.4, 1.4); f = [self._seg(w, a, b, DIM, 1.6) for a, b in (((2, 0), (-1, 1)), ((2, 0), (0, -1)), ((-1, 1), (0, -1)))] + self._tri(w, S3, 0.07)
  return self._page(f, [("m ₍ 1 ₎", ACCENT_B), ("m ₍ 2 ₎", ACCENT_A), ("m ₍ 3 ₎", WARN)],
   ("每個粒子三個座標", "three coordinates each"),
   ("n 個粒子的組態空間，是 n 份空間的乘積，再去掉兩個粒子碰在一起的地方。動能是每個粒子的動能相加",
    "the configuration space of n particles is a product of n copies of space, without the places where two of them meet. Kinetic energies add up",
    "位能只跟粒子之間的距離有關，例如互相吸引的星球。這一集從這個假設得到三個守恆量",
    "the potential energy depends on the mutual distances only, as for stars that attract each other. This assumption alone gives three conservation laws"),
   rows=[("M   ⊂   ℝ ³ × … × ℝ ³", INK), ("K   =   Σ m ᶦ ‖ ȧ ᶦ ‖ ² / 2", ACCENT_A), ("U   =   P ( ‖ a ᶦ − a ʲ ‖ )", ACCENT_B)])

 def _b1(self):
  a, b = S3, move(S3, 1.0, (4.2, 0.4)); w = self._win([[a[:2], a[2:4], a[4:6], b[:2], b[2:4], b[4:6]]], FIG[0], FIG[1], 3.1, 1.5); f = []
  for s in (a, b): p = [s[:2], s[2:4], s[4:6]]; f += [self._poly(w, p, DIM, 1.8)] + self._tri(w, s)
  return self._page(f, [("x   ↦   A x + b", INK)],
   ("最後兩欄不變", "the last two columns stay"),
   ("把所有的粒子一起平移，或一起旋轉，距離都不變，所以動能和位能都不變。這正是命題 5.2 要的對稱",
    "translate or rotate all particles together and no distance changes, so kinetic and potential energy stay. This is the symmetry Proposition 5.2 asks for",
    "右表是平面上三個粒子，質量 1、2、3，旋轉角度 ω 再平移 b。速度也跟著轉",
    "the table has three particles in the plane with masses 1, 2, 3, rotated by the angle ω and shifted by b. Velocities turn as well"),
   grid=(("ω", "b", "K", "U"), tab(R1)), xs=(1.20, 2.60, 4.05, 5.45), w=(0.7, 1.1, 1.2, 1.2))

 def _b2(self):
  w = self._win([[(2, 0), (-1, 1), (0, -1), (2.9, 1), (-1.5, 1.5), (0.5, -1.4)]], FIG[0], FIG[1], 2.9, 1.6); f = []
  for i, c in enumerate((ACCENT_B, ACCENT_A, WARN)): f += self._vec(w, S3[2 * i:2 * i + 2], tuple(0.6 * x for x in S3[6 + 2 * i:8 + 2 * i]), c, 2.8)
  return self._page(f + self._tri(w, S3), [("p ¹", ACCENT_B), ("p ²", ACCENT_A), ("p ³", WARN)],
   ("各自在變，總和不變", "each changes, the sum does not"),
   ("平移的動量函數，就是所有動量的總和，所以總動量守恆。x、y、z 三個方向各有一個",
    "the momentum function of a translation is the sum of all momenta. So the total momentum is conserved, in each of the three directions",
    "右表真的解出三個互相吸引的粒子的運動：這裡列出 x 分量，只有最後一欄不變",
    "the table solves the actual motion of three attracting particles: it lists the x components, and only the last column stays"),
   grid=(("t", "p ¹ ₍ x ₎", "p ² ₍ x ₎", "p ³ ₍ x ₎", "Σ"), tab(R2)), xs=(1.00, 2.15, 3.35, 4.55, 5.60), w=(0.4, 1.05, 1.05, 1.05, 0.95))

 def _b3(self):
  w = self._fig(-0.5, -0.9, 3.5, 0.9); f = [self._seg(w, (0, 0), (3, 0), DIM, 1.4)] + self._vec(w, (0, 0), (1.0, 0), ACCENT_A, 3.2) + self._vec(w, (3, 0), (-1.0, 0), ACCENT_B, 3.2) + [self._dot(self._pt(w, 0, 0), WARN, 0.1), self._dot(self._pt(w, 3, 0), INK, 0.07)]
  return self._page(f, [("d p ¹ / d t", ACCENT_A), ("d p ² / d t", ACCENT_B)],
   ("定律來自平移對稱", "the law comes from symmetry"),
   ("只有兩個粒子時，總動量不變就是說：一個得到多少，另一個就失去多少。這是 Newton 的作用與反作用定律",
    "for two particles, constant total momentum means that one gains what the other loses. This is Newton's law of action and reaction",
    "在這裡它不是另外的假設，而是空間平移以後，物理不變的結果",
    "here it is no extra assumption, but a consequence of the fact that physics does not change under translations of space"),
   rows=[("p ¹ + p ²   =   c", INK), ("d p ¹ / d t   =   − d p ² / d t", ACCENT_A), ("F ¹   =   − F ²", ACCENT_B)])

 def _b4(self):
  w = self._win([[c[2 * i:2 * i + 2] for c in track(acc, S3, 2.0, 400) for i in range(3)]], FIG[0], FIG[1], 3.0, 1.7); tr = track(acc, S3, 2.0, 400); f = [self._path(w, [c[2 * i:2 * i + 2] for c in tr][::5], k, 2.6) for i, k in enumerate((ACCENT_B, ACCENT_A, WARN))]
  return self._page(f + self._tri(w, S3), [("a ¹ ( t )", ACCENT_B), ("a ² ( t )", ACCENT_A), ("a ³ ( t )", WARN)],
   ("最後一欄不變", "the last column stays"),
   ("一起旋轉，也是對稱，它的動量函數是每個粒子的角動量相加。所以總角動量守恆，三個軸合起來寫成 Σ a ∧ p",
    "rotating everything is a symmetry too, and its momentum function is the sum of all angular momenta. So the total is conserved; for all axes, Σ a ∧ p",
    "左圖是真正的軌道，走 2 秒。右表是同一個運動，每個粒子的角動量，還有總和",
    "the picture shows the actual paths for 2 seconds. The table has the angular momentum of each particle in the same motion, and the sum"),
   grid=(("t", "a ¹ ∧ p ¹", "a ² ∧ p ²", "a ³ ∧ p ³", "Σ"), tab(R4)), xs=(1.00, 2.15, 3.35, 4.55, 5.60), w=(0.4, 1.05, 1.05, 1.05, 0.9))

 def _b5(self):
  tr = track(acc, S3, 2.0, 400); w = self._win([[c[2 * i:2 * i + 2] for c in tr for i in range(3)]], FIG[0], FIG[1], 3.0, 1.7); f = [self._path(w, [c[2 * i:2 * i + 2] for c in tr][::5], DIM, 1.5) for i in range(3)]
  return self._page(f + [self._path(w, [cm(c) for c in tr][::20], ACCENT_A, 3.4), self._dot(self._pt(w, *C0), WARN, 0.075)], [("a ᶦ ( t )", DIM), ("C ( t )", ACCENT_A)],
   ("軌道很亂，質心很直", "wild paths, a straight centre"),
   ("動量是質量乘速度，總動量不變，就是說質心 C 的速度不變：它沿著直線等速前進",
    "momentum is mass times velocity, so constant total momentum says that the centre of mass C has constant velocity: it moves evenly along a line",
    "右表第三欄用三個粒子真正的位置算質心，第四欄是直線的公式",
    "the third column computes the centre of mass from the actual positions, the fourth is the formula of the line"),
   grid=(("t", "a ¹", "C ( t )", "C ( 0 ) + t V"), tab(R5)), xs=(0.95, 2.05, 3.70, 5.40), w=(0.4, 1.2, 1.5, 1.5))

 def _b6(self):
  w = self._fig(-1.3, -0.9, 3.3, 1.3); a, b = (3.0, 1.0), (-1.0, -0.2); C = tuple((x + 3 * y) / 4 for x, y in zip(a, b))
  return self._page([self._seg(w, b, a, DIM, 2), self._dot(self._pt(w, *a), ACCENT_A, 0.075), self._dot(self._pt(w, *b), ACCENT_B, 0.12), self._dot(self._pt(w, *C), WARN, 0.07)], [("a ¹", ACCENT_A), ("a ²", ACCENT_B), ("C", WARN), ("d = a ¹ − a ²", DIM)],
   ("質心靠近比較重的", "C is nearer the heavier one"),
   ("只剩兩個粒子，就可以完全解開。不用兩個位置，改用質心 C 和相對位置 d 當座標",
    "with just two particles everything can be solved. Instead of the two positions, use the centre of mass C and the relative position d as coordinates",
    "反過來解出 a ¹ 和 a ²，就是右邊兩條式子。左圖的質量是 1 和 3，所以 C 在四分之一的地方",
    "solving for a ¹ and a ² gives the two formulas on the right. In the picture the masses are 1 and 3, so C divides the segment one to three"),
   rows=[("C   =   ( m ₍ 1 ₎ a ¹ + m ₍ 2 ₎ a ² ) / ( m ₍ 1 ₎ + m ₍ 2 ₎ )", WARN), ("a ¹   =   C + m ₍ 2 ₎ d / ( m ₍ 1 ₎ + m ₍ 2 ₎ )", ACCENT_A), ("a ²   =   C − m ₍ 1 ₎ d / ( m ₍ 1 ₎ + m ₍ 2 ₎ )", ACCENT_B)])

 def _b7(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("m ₍ 1 ₎ ‖ ȧ ¹ ‖ ² / 2 + m ₍ 2 ₎ ‖ ȧ ² ‖ ² / 2", INK), ("=", DIM), ("μ ‖ ḋ ‖ ² / 2 + M ‖ Ċ ‖ ² / 2", ACCENT_A)))]
  return self._page(f, [("μ = m ₍ 1 ₎ m ₍ 2 ₎ / ( m ₍ 1 ₎ + m ₍ 2 ₎ )", ACCENT_B), ("M = m ₍ 1 ₎ + m ₍ 2 ₎", INK)],
   ("後兩欄相加，等於 K", "the last two add up to K"),
   ("代進動能，交叉的項會消掉：一份只跟 d 有關，質量是 μ；一份只跟 C 有關，質量是兩個加起來",
    "put this into the kinetic energy and the mixed terms cancel: one part involves d only, with mass μ, the other C only, with the total mass",
    "右表是三組質量和速度，左邊直接算 K，右邊算兩份",
    "the table has three choices of masses and velocities: K computed directly, then the two parts"),
   grid=(("m ₍ 1 ₎ , m ₍ 2 ₎", "ȧ ¹", "ȧ ²", "K", "μ ‖ ḋ ‖ ² / 2", "M ‖ Ċ ‖ ² / 2"), tab(R7)), xs=(1.10, 2.00, 2.95, 3.85, 4.75, 5.70), w=(0.75, 0.85, 0.85, 0.75, 0.85, 0.85))

 def _b8(self):
  tr = track(two(1.0, 3.0), start(1.0, 3.0), 4.9, 490); w = self._win([[c[:2] for c in tr]], FIG[0], FIG[1], 2.9, 1.7); k = 120
  return self._page([self._path(w, [c[:2] for c in tr][::4], ACCENT_A, 2.6), self._path(w, [c[2:4] for c in tr][::4], ACCENT_B, 2.6), self._seg(w, tr[k][:2], tr[k][2:4], DIM, 1.6), self._dot(self._pt(w, *tr[k][:2]), ACCENT_A, 0.07), self._dot(self._pt(w, *tr[k][2:4]), ACCENT_B, 0.11), self._dot(self._pt(w, 0, 0), WARN, 0.055)], [("a ¹", ACCENT_A), ("a ²", ACCENT_B), ("C", WARN)],
   ("兩種算法相同", "two ways, one answer"),
   ("所以 d 的運動，就像一個質量 μ 的粒子在中心力場裡，可以用前兩集的結果。位能是 − α / ‖ d ‖，書上 530 頁少了負號",
    "so d moves like one particle of mass μ in a central field, and the last two episodes apply. For attraction P = − α / ‖ d ‖; page 530 drops the minus sign",
    "右表質量 1 和 3、α = 1：中欄解兩個粒子再相減，右欄只解一個質量 3 / 4 的粒子",
    "the table has masses 1 and 3 and α = 1: the middle column solves for both particles and subtracts, the right one solves for a single mass 3 / 4"),
   grid=(("t", "a ¹ − a ²", "d   :   μ = 3 / 4"), tab(R8)), xs=(1.20, 3.00, 5.10), w=(0.5, 1.9, 1.9))

 def _b9(self):
  X = FIG[0]; f = []
  for x, q, r1, r2 in ((X - 1.0, 0.5, 0.055, 0.055), (X, 0.25, 0.05, 0.08), (X + 1.0, 0.04, 0.045, 0.11)):
   w = self._win([((-1, -1), (1, 1))], x, FIG[1], 1.0, 1.0); f += [self._arc(w, 0, 2 * PI, ACCENT_A, 1.9, r=1 - q), self._arc(w, 0, 2 * PI, ACCENT_B, 1.9, r=q), self._dot(self._pt(w, 1 - q, 0), ACCENT_A, r1), self._dot(self._pt(w, -q, 0), ACCENT_B, r2)]
  return self._page(f, [("m ₍ 1 ₎", ACCENT_A), ("m ₍ 2 ₎", ACCENT_B)],
   ("越重，越接近固定的中心", "the heavier, the more fixed"),
   ("一個比另一個重很多，質心就幾乎在它那裡，它看起來不動。行星繞太陽就是這樣，所以上一集的假設很好用",
    "if one is much heavier, the centre of mass is almost there and it hardly moves. So it is with planets and the sun, and the last episode was a good approximation",
    "右表 m₁ = 1、U = − m₁ m₂ / ‖ d ‖，距離固定是 1：第二欄是重的離質心多遠，後兩欄比較週期。例子是我們的",
    "the table has m₁ = 1, U = − m₁ m₂ / ‖ d ‖ and distance 1: how far the heavy one is from C, then the true period and that for a fixed centre. The example is ours"),
   grid=(("m ₍ 2 ₎", "‖ a ² − C ‖", "T", "2 π / √ m ₍ 2 ₎"), tab(R9)), xs=(1.20, 2.60, 4.00, 5.40), w=(0.7, 1.2, 1.1, 1.3))

 def _b10(self):
  X = FIG[0]; f = [self._sbox(X, 0.56, "( a ¹ , a ² )", INK, 1.4), self._sbox(X - 0.80, -0.46, "C", WARN, 1.0), self._sbox(X + 0.80, -0.46, "d   ,   μ", ACCENT_A, 1.2)] + self._arrow((X - 0.25, 0.30), (X - 0.72, -0.20), DIM) + self._arrow((X + 0.25, 0.30), (X + 0.72, -0.20), DIM)
  return self._page(f, [("C ( t ) = C ( 0 ) + t V", WARN), ("p / r = 1 + e cos θ", ACCENT_A)],
   ("三個粒子就沒有這麼簡單", "three particles are much harder"),
   ("整理一下：平移對稱給出總動量，旋轉對稱給出總角動量，質心走直線。兩個粒子時，剩下的就是中心力的問題",
    "to sum up: translations give total momentum, rotations total angular momentum, and the centre of mass moves on a line. For two particles a central force problem remains",
    "到目前為止，我們都用位置和動量。下一集改用位置和速度，得到 Lagrange 方程式",
    "so far we used position and momentum. The next episode uses position and velocity instead, and arrives at Lagrange's equations"),
   rows=[("Σ p ᶦ   =   c", ACCENT_B), ("Σ a ᶦ ∧ p ᶦ   =   c", ACCENT_A), ("μ   =   m ₍ 1 ₎ m ₍ 2 ₎ / ( m ₍ 1 ₎ + m ₍ 2 ₎ )", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE156ZH, AdvCalcE156EN = make(AdvCalcE156Base, "156", prefix="AdvCalcE")

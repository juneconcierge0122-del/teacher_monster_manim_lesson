"""advcalc E161 -- chapter 13, section 12, first part (book pp. 544 - 547).

A rigid body with one point fixed: infinitesimal rotations, the bracket, the
metric given by the masses, the inertia tensor and Euler's equations (12.4).

Misprint: the potential terms in (12.4) are garbled; they should be
- < E23 , dU > and so on. Ours: all numbers, the six masses, and the unstable
middle axis (beat 9).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

from manim_lessons.lessons.advcalc.rigid import R_of, act, axis, cross, dot, mul, rot, run, skew, tr
from manim_lessons.lessons.advcalc.space import iso
ID = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)); EZ = (0.0, 0.0, 1.0)
# beat 1: one motion, two descriptions ; R1 = rotation by w about z , B = rotation about the x axis of space
R1 = []
for s, w in (("0", 0.0), ("π / 6", PI / 6), ("π / 2", PI / 2), ("π", PI)):
 R = rot(EZ, w); M = mul(tr(R), mul(skew((1.0, 0.0, 0.0)), R)); a = axis(M); b = act(tr(R), (1.0, 0.0, 0.0)); assert max(abs(x - y) for x, y in zip(a, b)) < 1e-12; R1.append((s, "( 1 , 0 , 0 )", V(a, ".3g")))
# beat 2: velocity of p under exp( tA ) against a x p
R2 = []
for a, p in (((0.0, 0.0, 1.0), (1.0, 0.0, 0.0)), ((0.0, 0.0, 1.0), (0.0, 0.0, 2.0)), ((1.0, 2.0, 0.0), (0.0, 1.0, 1.0)), ((1.0, 1.0, 1.0), (1.0, -1.0, 0.0))):
 h = 1e-4; d = tuple((x - y) / 2 / h for x, y in zip(act(rot(a, h), p), act(rot(a, -h), p))); c = cross(a, p); assert max(abs(x - y) for x, y in zip(d, c)) < 1e-6; R2.append((V(a), V(p), V(d), V(c)))
# beat 3: the bracket of two fields, from small motions ; A( A , B ) = B A - A B
R3 = []
for a, b in (((1.0, 0.0, 0.0), (0.0, 1.0, 0.0)), ((0.0, 1.0, 0.0), (0.0, 0.0, 1.0)), ((1.0, 2.0, 0.0), (0.0, 1.0, 1.0))):
 h = 1e-3; G = lambda u, v: mul(mul(rot(a, u), rot(b, v)), mul(rot(a, -u), rot(b, -v))); d = tuple((x + y) / 2 / h ** 2 for x, y in zip(axis(G(h, h)), axis(G(-h, -h)))); A, B = skew(a), skew(b); c = axis(tuple(tuple(x - y for x, y in zip(r, q)) for r, q in zip(mul(B, A), mul(A, B)))); assert max(abs(x + y) for x, y in zip(d, c)) < 1e-4; R3.append((V(a), V(b), V([round(x, 5) for x in d]), V(c)))
# beats 4, 5: six masses on the axes ; I = diag( 1 , 2 , 3 )
MS = [(m / 2, tuple(s * x for x in e)) for m, e in ((1.0, ID[0]), (2.0, ID[1]), (3.0, ID[2])) for s in (1, -1)]; J = (5.0, 4.0, 3.0); R4 = []
Rx = rot((1.0, 2.0, -1.0), 0.7)
for a in ((1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (1.0, 1.0, 0.0), (1.0, -2.0, 0.5)):
 h = 1e-4; k = sum(m * sum(((x - y) / 2 / h) ** 2 for x, y in zip(act(mul(Rx, rot(a, h)), p), act(mul(Rx, rot(a, -h)), p))) for m, p in MS) / 2; q = sum(m * dot(cross(a, p), cross(a, p)) for m, p in MS) / 2; z = sum(j * x * x for j, x in zip(J, a)) / 2; assert abs(k - q) < 1e-6 and abs(q - z) < 1e-12; R4.append((V(a), N(k), N(q), N(z)))
# beat 7: free motion ; energy, and the angular momentum seen in space
S7 = (1.0, 0.6, -0.8) + ID[0] + ID[1] + ID[2]; T7 = run(J, S7, 4.0, 4000); mom = lambda s, J=J: tuple(j * x for j, x in zip(J, s[:3])); R7 = []
for t in (0, 1, 2, 4): s = T7[1000 * t]; L = act(R_of(s), mom(s)); assert max(abs(x - y) for x, y in zip(L, mom(S7))) < 1e-8; R7.append((f"{t}", V(s[:3], ".2f"), N(dot(mom(s), s[:3]) / 2, 3), V(L, ".2f")))
# beat 8: I1 = I2 = 1 , I3 = 2 : J = ( 3 , 3 , 2 ) , K = 1 / 3 , s = 3
J8 = (3.0, 3.0, 2.0); S8 = (1.0, 0.0, 3.0) + ID[0] + ID[1] + ID[2]; T8 = run(J8, S8, 6.5, 6500); R8 = []
for t in (0.0, 1.0, 2.0, 4.0): a = T8[int(1000 * t)][:3]; b = (math.cos(t), -math.sin(t), 3.0); assert max(abs(x - y) for x, y in zip(a, b)) < 1e-8; R8.append((f"{t:g}", V(a, ".3f"), V(b, ".3f")))
# beat 9: spin about each axis with a push of 0.01
R9 = []; T9 = {}
for i in range(3):
 a = [0.01] * 3; a[i] = 1.0; T9[i] = [s[:3] for s in run(J, tuple(a) + ID[0] + ID[1] + ID[2], 60.0, 6000)]; v = [s[i] for s in T9[i]]; R9.append((f"{i + 1}", f"{J[i]:g}", N(min(v)), N(max(v))))
assert float(R9[0][2]) > 0.99 and float(R9[2][2]) > 0.99 and R9[1][2][0] == "−"
BOX = [(x, y, z) for x in (-0.9, 0.9) for y in (-0.55, 0.55) for z in (-0.3, 0.3)]; EDG = [(p, q) for i, p in enumerate(BOX) for q in BOX[i + 1:] if sum(a != b for a, b in zip(p, q)) == 1]


class AdvCalcE161Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 161

 MODE_LABEL = {
  0: {"zh": "固定一點的剛體", "en": "a body with one point fixed"},
  1: {"zh": "站在外面看，站在上面看", "en": "seen from outside, from the body"},
  2: {"zh": "反對稱矩陣就是轉軸", "en": "an antisymmetric matrix is an axis"},
  3: {"zh": "(12.1)：旋轉不能交換", "en": "(12.1): rotations do not commute"},
  4: {"zh": "(12.2)：質量決定度量", "en": "(12.2): the masses give the metric"},
  5: {"zh": "慣性張量", "en": "the inertia tensor"},
  6: {"zh": "(12.4)：三條方程式", "en": "(12.4): three equations"},
  7: {"zh": "不受力時，什麼不變", "en": "what a free body keeps"},
  8: {"zh": "對稱的剛體：規則進動", "en": "symmetric bodies: regular precession"},
  9: {"zh": "中間的軸不穩定", "en": "the middle axis is unstable"},
  10: {"zh": "下一集：陀螺", "en": "next: the spinning top"},
 }

 def _box(self, w, R, col, sw=2.0):
  return [self._space(w, [act(R, p), act(R, q)], col, sw) for p, q in EDG]

 def _b0(self):
  w = self._win([((-1.1, -1.0), (1.1, 1.0))], FIG[0], FIG[1], 2.2, 1.7); f = self._box(w, ID, DIM, 1.3) + self._box(w, rot((0.3, 0.2, 1.0), 0.8), ACCENT_A, 2.4)
  return self._page(f + [self._dot(self._pt(w, 0, 0), WARN, 0.085)], [("x ₍ 0 ₎", DIM), ("x = R x ₍ 0 ₎", ACCENT_A), ("0", WARN)],
   ("空間裡是三維", "dimension three in space"),
   ("剛體有一點固定不動。選一個開始的位置 x₀，其他每個位置，都是把它旋轉得到的，所以位置就是一個旋轉 R",
    "one point of the body is fixed. Choose an initial position x₀; every other position comes from it by a rotation, so a position is a rotation R",
    "書上先對 n 維空間做，到最後才取 n = 3。這一集的圖和數字，都在三維空間",
    "the book works in n dimensions first and takes n = 3 only at the end. Pictures and numbers in this episode are in space"),
   rows=[("M   =   { R }", ACCENT_A), ("dim M   =   n ( n − 1 ) / 2", INK), ("n = 3      ⇒      3", ACCENT_B)])

 def _b1(self):
  w = self._win([((-1.3, -1.1), (1.3, 1.1))], FIG[0], FIG[1], 2.4, 1.75); R = rot(EZ, PI / 6); f = self._box(w, R, DIM, 1.6) + self._vec3(w, (0, 0, 0), (1.5, 0, 0), WARN, 3)
  for e, c in zip(tr(R), (ACCENT_A, ACCENT_B)): f += self._vec3(w, (0, 0, 0), tuple(1.25 * x for x in e), c, 2.4)
  return self._page(f, [("b ₍ 1 ₎", ACCENT_A), ("b ₍ 2 ₎", ACCENT_B), ("B", WARN)],
   ("右欄跟著剛體轉", "the right column turns along"),
   ("同一個瞬間的轉動，可以從外面看，也可以用畫在剛體上的軸看。這一節用的是後者：R ⁻¹ B R",
    "the same infinitesimal rotation can be seen from outside, or relative to axes drawn on the body. This section uses the latter, R ⁻¹ B R",
    "右表：剛體已經繞 z 軸轉了 ω，現在繞空間的 x 軸轉。中欄是空間裡的轉軸，右欄是剛體上看到的",
    "the table: the body has turned by ω about the z axis and now turns about the x axis of space. The axis in space, and as the body sees it"),
   grid=(("ω", "B", "R ⁻ ¹ B R"), tab(R1)), xs=(1.20, 3.00, 5.10), w=(0.7, 1.5, 2.0))

 def _b2(self):
  w = self._win([((-1.2, -0.7), (1.2, 1.1))], FIG[0], FIG[1], 2.2, 1.7); a = (0.0, 0.0, 1.15); f = self._vec3(w, (0, 0, 0), a, WARN, 3) + [self._space(w, [(math.cos(PI * k / 30), math.sin(PI * k / 30), 0.3) for k in range(61)], DIM, 1.5)]
  for k in range(6): u = PI * k / 3 + 0.3; p = (math.cos(u), math.sin(u), 0.3); f += self._vec3(w, p, tuple(0.55 * x for x in cross((0, 0, 1), p)), ACCENT_A, 2.4, 0.08)
  return self._page(f, [("a", WARN), ("A p = a × p", ACCENT_A)],
   ("最後兩欄相同", "the last two columns agree"),
   ("速度是反對稱矩陣 A。在三維空間，它只有三個數，可以寫成一個向量 a：方向是轉軸，長度是轉速",
    "a velocity is an antisymmetric matrix A. In space it has three numbers and can be written as a vector a: its direction is the axis, its length the speed",
    "質點 p 的速度就是 a × p。右表第三欄真的轉一小段，再除以時間",
    "the particle p then has velocity a × p. The third column of the table really turns by a small amount and divides by the time"),
   grid=(("a", "p", "d ( e ᵗ ᴬ p ) / d t", "a × p"), tab(R2)), xs=(1.20, 2.60, 4.05, 5.50), w=(1.2, 1.25, 1.35, 1.35))

 def _b3(self):
  w = self._win([((-0.78, -0.92), (0.22, 0.40))], FIG[0], FIG[1], 2.3, 1.7); p = (0.9, 0.5, 0.4); X, Y = (1.0, 0, 0), (0, 1.0, 0); f = [self._dot(self._pt(w, 0, 0), DIM, 0.05)]
  for u, v, c, d in ((X, Y, ACCENT_A, ACCENT_A), (Y, X, ACCENT_B, ACCENT_B)):
   h = [act(rot(u, 0.9 * k / 12), p) for k in range(13)]; g = [act(rot(v, 0.9 * k / 12), h[-1]) for k in range(13)]; f += [self._space(w, h + g, c, 2.6), self._dot(self._pt(w, *iso(g[-1])), d, 0.07)]
  return self._page(f + [self._dot(self._pt(w, *iso(p)), WARN, 0.075)], [("1 , 2", ACCENT_A), ("2 , 1", ACCENT_B), ("p", WARN)],
   ("最後兩欄差一個負號", "the last two differ by sign"),
   ("左圖先繞 x 軸再繞 y 軸，跟反過來做，終點不同。這個差別，就是上一集需要的雙線性形式 𝒜",
    "on the left: first about x and then about y, or the other way round, and the end points differ. This difference is the bilinear form 𝒜 of the last episode",
    "右表第三欄做四次小旋轉來回，量出 Lie 括號；第四欄是 𝒜 ( A , B ) = B A − A B，都寫成轉軸",
    "the third column measures the Lie bracket by four small rotations there and back, the fourth is 𝒜 ( A , B ) = B A − A B, all written as axes"),
   grid=(("a", "b", "[ A ^ , B ^ ]", "𝒜 ( A , B )"), tab(R3)), xs=(1.20, 2.60, 4.05, 5.50), w=(1.2, 1.25, 1.35, 1.35))

 def _six(self):
  w = self._win([((-1.1, -1.1), (1.1, 1.1))], FIG[0], FIG[1], 1.9, 1.75); f = [self._space(w, [tuple(-x for x in e), e], DIM, 1.6) for e in ID]
  for m, p in MS: f.append(self._dot(self._pt(w, *iso(p)), {0.5: ACCENT_A, 1.0: ACCENT_B, 1.5: WARN}[m], 0.045 + 0.04 * m))
  return f

 def _b4(self):
  return self._page(self._six(), [("1 / 2", ACCENT_A), ("1", ACCENT_B), ("3 / 2", WARN)],
   ("三欄都相同", "all three columns agree"),
   ("動能是每個質點的動能相加。速度是 R A p，旋轉不改變長度，所以動能只跟 A 有關，跟位置 R 無關",
    "the kinetic energy is the sum over all particles. The velocity is R A p and rotations keep lengths, so it depends on A only, not on the position R",
    "這就是上一集的第三個假設。右表是六個質點：在某個位置真的轉動算速度，再用公式，最後用慣性張量",
    "this is the third assumption of the last episode. The table has six masses: velocities from a real rotation, then the formula, then the inertia tensor"),
   grid=(("a", "K : R A p", "K : A p", "K : I"), tab(R4)), xs=(1.30, 2.75, 4.15, 5.50), w=(1.5, 1.15, 1.4, 1.2))

 def _b5(self):
  return self._page(self._six(), [("I ₍ 1 ₎ = 1", ACCENT_A), ("I ₍ 2 ₎ = 2", ACCENT_B), ("I ₍ 3 ₎ = 3", WARN)],
   ("繞 1 轉，2 和 3 在動", "about 1, masses 2 and 3 move"),
   ("全部的質量資料，濃縮成一個對稱的張量 I。選好剛體上的軸，可以讓它變成對角的，只剩三個數",
    "all the data about the masses condense into one symmetric tensor I. With suitable axes on the body it becomes diagonal, and three numbers remain",
    "繞第一個軸轉，只有離開這個軸的質量有貢獻，所以係數是 I₂ + I₃。物理書上的轉動慣量，指的是這些和",
    "turning about the first axis, only masses off this axis count, so the coefficient is I₂ + I₃. These sums are what physics books call moments of inertia"),
   rows=[("I   =   Σ m p ⊗ p", INK), ("I ( E ₍ ij ₎ , E ₍ ij ₎ )   =   I ₍ i ₎ + I ₍ j ₎", ACCENT_A), ("5   ,   4   ,   3", ACCENT_B)])

 def _b6(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("d v / d t   =   F ( v )", INK), ("A   =   a ₍ 1 ₎ , a ₍ 2 ₎ , a ₍ 3 ₎", ACCENT_B), ("( 12.4 )", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("U = 0", INK)],
   ("位置 R 完全不見了", "the position R is gone"),
   ("代進上一集的 Euler 方程式，比較三個分量，得到轉速的三條方程式，裡面只有 a，沒有位置",
    "put this into Euler's equations of the last episode and compare the three components: three equations for the spin a alone, without the position",
    "有位能時還要加一項。書上 (12.4) 的這一項印亂了，第一條應該是 − ⟨ E₂₃ , d U ⟩，其他兩條類推",
    "with a potential there is one more term. In (12.4) of the book it is garbled: in the first line it should be − ⟨ E₂₃ , d U ⟩, and similarly in the others"),
   rows=[("( I ₍ 2 ₎ + I ₍ 3 ₎ ) d a ₍ 1 ₎ / d t   =   ( I ₍ 3 ₎ − I ₍ 2 ₎ ) a ₍ 2 ₎ a ₍ 3 ₎", ACCENT_A), ("( I ₍ 1 ₎ + I ₍ 3 ₎ ) d a ₍ 2 ₎ / d t   =   ( I ₍ 1 ₎ − I ₍ 3 ₎ ) a ₍ 1 ₎ a ₍ 3 ₎", ACCENT_B), ("( I ₍ 1 ₎ + I ₍ 2 ₎ ) d a ₍ 3 ₎ / d t   =   ( I ₍ 2 ₎ − I ₍ 1 ₎ ) a ₍ 1 ₎ a ₍ 2 ₎", WARN)])

 def _b7(self):
  at = self._graph(0, 4, -1.8, 1.8); f = [self._axis(at, 0, 4)]
  for i, c in enumerate((ACCENT_A, ACCENT_B, WARN)): f.append(self._curve([at(k / 1000, T7[k][i]) for k in range(0, 4001, 50)], c, sw=2.6))
  return self._page(f, [("a ₍ 1 ₎", ACCENT_A), ("a ₍ 2 ₎", ACCENT_B), ("a ₍ 3 ₎", WARN)],
   ("轉速在變，後兩欄不變", "the spin changes, the rest stays"),
   ("沒有外力，剛體的轉速還是會一直變。不變的是動能，還有從空間看到的角動量，這是旋轉對稱給的",
    "without any force the spin of a body still keeps changing. What stays is the kinetic energy, and the angular momentum seen in space, by rotational symmetry",
    "右表 I = ( 1 , 2 , 3 )，先解 a，再解位置 R，最後把角動量轉回空間。這個檢查是我們加的",
    "the table has I = ( 1 , 2 , 3 ): solve for a, then for the position R, and turn the angular momentum back into space. This check is ours"),
   grid=(("t", "a", "K", "R L"), tab(R7)), xs=(1.00, 2.45, 3.85, 5.30), w=(0.4, 1.75, 0.8, 1.75))

 def _b8(self):
  w = self._win([((-1.3, -0.5), (1.3, 1.4))], FIG[0], FIG[1], 2.2, 1.75); q = lambda u: (0.75 * math.cos(u), -0.75 * math.sin(u), 1.1); f = [self._space(w, [q(PI * k / 30) for k in range(61)], DIM, 1.8)] + self._vec3(w, (0, 0, 0), (0, 0, 1.4), ACCENT_B, 2.6) + self._vec3(w, (0, 0, 0), q(0.9), ACCENT_A, 3.2)
  f += [self._space(w, [(0.55 * math.cos(PI * k / 30), 0.55 * math.sin(PI * k / 30), z) for k in range(61)], DIM, 1.2) for z in (-0.25, 0.25)]
  return self._page(f, [("a", ACCENT_A), ("b ₍ 3 ₎", ACCENT_B)],
   ("轉軸在剛體上畫圓", "the axis draws a circle"),
   ("三個 I 都相等，a 就不變，剛體繞固定的軸等速旋轉。只有兩個相等時，a₃ 不變，另外兩個分量轉圈",
    "if all three I are equal, a is constant and the body spins evenly about a fixed axis. If only two are equal, a₃ is constant and the other two go round",
    "右表 I = ( 1 , 1 , 2 )，K = ( I₃ − I₂ ) / ( I₃ + I₂ ) = 1 / 3、s = a₃ = 3。中欄解方程式，右欄是 cos 和 sin",
    "the table has I = ( 1 , 1 , 2 ), so K = ( I₃ − I₂ ) / ( I₃ + I₂ ) = 1 / 3, and s = a₃ = 3. The middle column is solved, the right one is cos and sin"),
   grid=(("t", "a ( t )", "( cos K s t , − sin K s t , s )"), tab(R8)), xs=(1.00, 2.95, 5.20), w=(0.4, 2.1, 2.1))

 def _b9(self):
  at = self._graph(0, 60, -1.2, 1.2); f = [self._axis(at, 0, 60)]
  for i, c, s in ((0, ACCENT_A, 2.4), (2, ACCENT_B, 1.6), (1, WARN, 2.8)): f.append(self._curve([at(k / 100, T9[i][k][i] + (0.07 if i == 2 else 0)) for k in range(0, 6001, 30)], c, sw=s))
  return self._page(f, [("1", ACCENT_A), ("2", WARN), ("3", ACCENT_B)],
   ("只有中間那個會翻轉", "only the middle one flips"),
   ("三個 I 都不同時，解可以寫成積分，不過很複雜。有趣的是：繞最大或最小的軸轉很穩，繞中間的軸就會翻身",
    "if all I differ, the solution is given by complicated integrals. One thing is striking: about the largest or smallest axis the spin is stable, about the middle one it flips",
    "右表從每個軸以速度 1 出發，另外兩個分量推 0.01，看 60 秒。把手機往上拋就會看到。這一拍是我們加的",
    "the table starts with speed 1 about each axis and a push of 0.01 in the others, for 60 seconds. Toss a phone in the air and see. This beat is ours"),
   grid=(("", "I ₍ j ₎ + I ₍ k ₎", "min a ₍ i ₎", "max a ₍ i ₎"), tab(R9)), xs=(1.20, 2.60, 4.05, 5.45), w=(0.5, 1.2, 1.2, 1.2))

 def _b10(self):
  X = FIG[0]; f = [self._sbox(X, 0.56, "x = R x ₍ 0 ₎   ,   A", INK, 1.9), self._sbox(X - 0.85, -0.46, "( 12.4 )", ACCENT_A, 1.2), self._sbox(X + 0.85, -0.46, "d R / d t = R A", ACCENT_B, 1.4)] + self._arrow((X - 0.25, 0.30), (X - 0.72, -0.20), DIM) + self._arrow((X - 0.20, -0.46), (X + 0.10, -0.46), DIM)
  return self._page(f, [("1", ACCENT_A), ("2", ACCENT_B)],
   ("有重力就難得多", "gravity makes it harder"),
   ("整理一下：位置是旋轉，速度是反對稱矩陣，質量給出 I。沒有位能時，先解轉速，再解位置",
    "to sum up: a position is a rotation, a velocity an antisymmetric matrix, and the masses give I. Without a potential solve for the spin first, then for the position",
    "如果有重力，方程式裡就會出現位置。下一集用三個 Euler 角當座標，解出對稱的陀螺",
    "with gravity the position enters the equations. The next episode uses the three Euler angles as coordinates and solves the symmetric top"),
   rows=[("I ₍ 1 ₎ = I ₍ 2 ₎ = I ₍ 3 ₎      ⇒      a = c", ACCENT_A), ("I ₍ 1 ₎ = I ₍ 2 ₎      ⇒      a ₍ 3 ₎ = c", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE161ZH, AdvCalcE161EN = make(AdvCalcE161Base, "161", prefix="AdvCalcE")

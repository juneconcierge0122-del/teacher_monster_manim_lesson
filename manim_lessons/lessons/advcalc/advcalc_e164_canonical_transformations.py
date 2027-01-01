"""advcalc E164 -- chapter 13, section 15, first part (book pp. 558 - 562).

Hamiltonian manifolds, time-dependent fields on N x R, canonical transformations
and how the Hamiltonian changes, the flow as a canonical transformation.

Misprints: (15.4) the map should be the inverse of phi; (15.5) the two maps are
in the wrong order. Ours: all numbers and examples, and beat 9.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, flow, step
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

def det(M):
 if len(M) == 1: return M[0][0]
 return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))
# beat 1: antisymmetric matrices
R1 = []
for n, e in ((1, (0,)), (2, (3,)), (3, (1, 2, 3)), (4, (1, 2, 3, 4, 5, 6)), (5, (1, 2, 0, 1, 3, 1, 2, 1, 1, 2))):
 it = iter(e); M = [[0] * n for _ in range(n)]
 for i in range(n):
  for j in range(i + 1, n): M[i][j] = next(it); M[j][i] = -M[i][j]
 d = det(M); assert (d == 0) == (n % 2 == 1); R1.append((f"{n}", f"{d}"))
# beat 2: p = sqrt( 2 I ) cos f , q = sqrt( 2 I ) sin f
def jac(F, a, b, h=1e-5):
 x = [(u - v) / 2 / h for u, v in zip(F(a + h, b), F(a - h, b))]; y = [(u - v) / 2 / h for u, v in zip(F(a, b + h), F(a, b - h))]; return x[0] * y[1] - x[1] * y[0]
IA = lambda I, f: (math.sqrt(2 * I) * math.cos(f), math.sqrt(2 * I) * math.sin(f)); PO = lambda r, f: (r * math.cos(f), r * math.sin(f)); R2 = []
for a, f in ((0.5, 0.0), (1.0, 1.0), (2.0, 2.0), (3.0, 4.0)): u, v = jac(PO, a, f), jac(IA, a, f); assert abs(v - 1) < 1e-6; R2.append((f"{a:g} , {f:g}", N(u), N(v)))
# beat 3: the oscillator in these coordinates
OSC = lambda s: (s[1], -s[0]); R3 = []
for t in (0, 1, 2, 3): s = flow(OSC, (0.6, 1.2), float(t), 1000) if t else (0.6, 1.2); R3.append((f"{t}", V(s, ".4f"), N((s[0] ** 2 + s[1] ** 2) / 2), N(math.atan2(s[0], s[1]) % (2 * PI))))
assert abs(float(R3[2][3]) - float(R3[1][3]) - 1) < 2e-4
# beat 4: H = ( p^2 + q^2 ) / 2 - q sin t ; the state carries t
HF = lambda q, p, t: (p * p + q * q) / 2 - q * math.sin(t); FF = lambda s: (s[1], -s[0] + math.sin(s[2]), 1.0); R4 = []
for t in (1.0, 2.0, 4.0, 8.0): s = flow(FF, (1.0, 0.0, 0.0), t, 4000); a, b = step(FF, s, 1e-4), step(FF, s, -1e-4); d = (HF(*a) - HF(*b)) / 2e-4; e = -s[0] * math.cos(t); assert abs(d - e) < 1e-6; R4.append((f"{t:g}", N(HF(*s)), N(d), N(e)))
# beats 5, 6: W from the map ; phi*( dp ^ dq ) = dp ^ dq - dW ^ dt
def dW(F, q, p, t, h=1e-4):
 D = [[(u - v) / 2 / h for u, v in zip(F(*a), F(*b))] for a, b in (((q + h, p, t), (q - h, p, t)), ((q, p + h, t), (q, p - h, t)), ((q, p, t + h), (q, p, t - h)))]; (Qq, Pq), (Qp, Pp), (Qt, Pt) = D; assert abs(Pp * Qq - Pq * Qp - 1) < 1e-6; return (-(Pq * Qt - Pt * Qq), -(Pp * Qt - Pt * Qp))
FIX = lambda q, p, t: (2 * q, p / 2); BO = lambda q, p, t: (q + t, p + 1); FA = lambda q, p, t: (q + t * p - t * t / 2, p - t); RO = lambda q, p, t: (q * math.cos(t) + p * math.sin(t), -q * math.sin(t) + p * math.cos(t)); Q0 = (0.5, 0.8, 1.0); R5 = []
for s, F, w, g in (("2 q , p / 2", FIX, "0", (0, 0)), ("q + t , p + 1", BO, "− p", (0, -1)), ("q + t p − t ² / 2 , p − t", FA, "− p ² / 2 − q", (-1, -0.8)), ("R ₍ t ₎ ( q , p )", RO, "− ( p ² + q ² ) / 2", (-0.5, -0.8))): d = dW(F, *Q0); assert max(abs(x - y) for x, y in zip(d, g)) < 1e-6; R5.append((s, w, V([round(x, 6) + 0.0 for x in d])))
grad = lambda W, q, p, t, h=1e-5: ((W(q + h, p, t) - W(q - h, p, t)) / 2 / h, (W(q, p + h, t) - W(q, p - h, t)) / 2 / h)
WB, WR = (lambda q, p, t: -p), (lambda q, p, t: -(p * p + q * q) / 2); R6 = []
for x in ((0.5, 0.8, 1.0), (1.0, 0.0, 2.0), (-1.0, 0.5, 0.5)):
 d = dW(lambda q, p, t: RO(*BO(q, p, t), t), *x); g = grad(lambda q, p, t: WR(*BO(q, p, t), t) + WB(q, p, t), *x); b = grad(lambda q, p, t: WB(*RO(q, p, t), t) + WR(q, p, t), *x); assert max(abs(u - v) for u, v in zip(d, g)) < 1e-6 and max(abs(u - v) for u, v in zip(d, b)) > 0.1; R6.append((V(x), *[V(u, ".2f") for u in (d, g, b)]))
# beat 7: the pendulum seen through R_t ; new H = - cos Q - Q^2 / 2 with Q = q cos t + p sin t
PE = lambda s: (s[1], -math.sin(s[0])); back = lambda s, t: RO(s[0], s[1], -t); R7 = []
for t in (1.0, 2.0, 3.0, 4.0):
 s = flow(PE, (1.0, 0.5), t, 2000); z = back(s, t); h = 1e-4; a, b = back(step(PE, s, h), t + h), back(step(PE, s, -h), t - h); d = tuple((u - v) / 2 / h for u, v in zip(a, b)); G = lambda q, p, t: -math.cos(q * math.cos(t) + p * math.sin(t)) - (q * math.cos(t) + p * math.sin(t)) ** 2 / 2; g = grad(G, *z, t); assert abs(d[0] - g[1]) < 1e-6 and abs(d[1] + g[0]) < 1e-6; R7.append((f"{t:g}", V(z, ".3f"), V(d, ".3f"), V((g[1], -g[0]), ".3f")))
# beat 8: areas under the flow of the pendulum
CIR = [(1.0 + 0.45 * math.cos(PI * k / 60), 0.45 * math.sin(PI * k / 60)) for k in range(120)]; area = lambda P: abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(P, P[1:] + P[:1]))) / 2
MOV = {t: [flow(PE, x, float(t), 50 * t) if t else x for x in CIR] for t in (0, 2, 4, 8)}; R8 = []
for t in (0, 2, 4, 8): J = jac(lambda q, p: flow(PE, (q, p), float(t), 400) if t else (q, p), 1.0, 0.3, 1e-4); assert abs(J - 1) < 1e-6 and abs(area(MOV[t]) - area(CIR)) < 2e-3; R8.append((f"{t}", N(J), N(area(MOV[t]), 3)))
# beat 9: H0 oscillator , H1 = e q^4 / 4 with e = 0.02 ; the slow point and its angle
EP = 0.02; PB = lambda s: (s[1], -s[0] - EP * s[0] ** 3); R9 = []; SL = []
s = (0.0, 1.0)
for k in range(1, 1281): s = flow(PB, s, PI / 40, 10); SL.append(back(s, k * PI / 40))
for k in (2, 4, 8, 16): z = SL[80 * k - 1]; a = math.atan2(z[0], z[1]); b = 3 * EP / 8 * 2 * PI * k; assert abs(a - b) < 0.04; R9.append((f"{k}", V(z, ".3f"), N(a), N(b)))


class AdvCalcE164Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 164

 MODE_LABEL = {
  0: {"zh": "只留下 Ω", "en": "keep only Ω"},
  1: {"zh": "維度一定是偶數", "en": "the dimension is even"},
  2: {"zh": "混合位置和動量", "en": "mixing position and momentum"},
  3: {"zh": "運動變成等速", "en": "the motion becomes uniform"},
  4: {"zh": "(15.2)：跟時間有關的 H", "en": "(15.2): when H depends on time"},
  5: {"zh": "正則變換", "en": "canonical transformations"},
  6: {"zh": "(15.5)：兩個變換接起來", "en": "(15.5): one after another"},
  7: {"zh": "(15.6)：新的 Hamilton 函數", "en": "(15.6): the new Hamiltonian"},
  8: {"zh": "(15.7)：運動自己也是", "en": "(15.7): the flow itself is one"},
  9: {"zh": "行星的算法", "en": "how planets are computed"},
  10: {"zh": "下一集：全書的最後", "en": "next: the end of the book"},
 }

 def _steps(self, L, w=2.5):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, w) for k, (s, c) in enumerate(L)]
  for k in range(len(L) - 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return f

 def _line(self, pts, col, sw):
  return self._curve([(p[0], p[1], 0.0) for p in pts], col, sw=sw)

 def _b0(self):
  return self._page(self._steps((("T * ( M )", DIM), ("( N , Ω )", ACCENT_A), ("X ⌟ Ω   =   − d H", ACCENT_B))), [("Ω", ACCENT_A), ("H", ACCENT_B)],
   ("方程式裡只有 Ω 和 H", "the equation needs Ω and H"),
   ("回頭看 Hamilton 方程式，裡面只用到 Ω 和 H，沒有用到位置和動量的分別。所以可以忘掉餘切叢，只留下 Ω",
    "look again at Hamilton's equation: it uses Ω and H only, not the difference between position and momentum. So forget the cotangent bundle and keep Ω",
    "好處是座標可以選得更自由，位置和動量可以混在一起。只要 Ω 是閉的，而且不退化",
    "the gain is freedom in choosing coordinates: positions and momenta may be mixed. All we ask is that Ω is closed and nondegenerate"),
   rows=[("d Ω   =   0", ACCENT_A), ("X ⌟ Ω = 0      ⇒      X = 0", ACCENT_B)])

 def _b1(self):
  u = 0.15; f = []; left = FIG[0] - 1.56
  for n in range(1, 6):
   x, y = left + n * u / 2, FIG[1]; left += n * u + 0.22; c = ACCENT_A if n % 2 == 0 else DIM
   f += [self._dot((x + (i - (n - 1) / 2) * u, y - (j - (n - 1) / 2) * u, 0.0), c, 0.022 if i == j else 0.05) for i in range(n) for j in range(n)]
  return self._page(f, [("2 , 4", ACCENT_A), ("1 , 3 , 5", DIM)],
   ("奇數維都是零", "zero in odd dimensions"),
   ("在每一點，Ω 是一個反對稱的矩陣。轉置會讓它變號，所以在奇數維，行列式一定等於自己的負數，也就是零",
    "at each point Ω is an antisymmetric matrix. Transposing changes its sign, so in odd dimensions the determinant equals minus itself, that is, zero",
    "所以 N 的維度一定是偶數。書上還提到：在附近一定有座標，讓 Ω 變成標準的樣子，不過沒有證明",
    "so N has even dimension. The book adds, without proof, that near every point there are coordinates in which Ω has the standard form"),
   grid=(("dim", "det"), tab(R1)), xs=(2.20, 4.60), w=1.2, rows=None)

 def _b2(self):
  w = self._win([((-1.75, -1.75), (1.75, 1.75))], FIG[0], FIG[1], 1.8, 1.78); f = []
  for k in range(1, 4): r = math.sqrt(2 * 0.5 * k); f.append(self._path(w, [(r * math.cos(PI * j / 40), r * math.sin(PI * j / 40)) for j in range(81)], DIM, 1.4))
  for j in range(12): a = PI * j / 6; f.append(self._seg(w, (0, 0), (1.73 * math.cos(a), 1.73 * math.sin(a)), DIM, 1))
  for a, b, c in ((0, 1, ACCENT_A), (1, 1.42, ACCENT_B), (1.42, 1.73, WARN)): f.append(self._path(w, [(a * math.cos(PI * j / 60), a * math.sin(PI * j / 60)) for j in range(11)] + [(b * math.cos(PI * j / 60), b * math.sin(PI * j / 60)) for j in range(10, -1, -1)] + [(a, 0)], c, 2.8))
  return self._page(f, [("I", ACCENT_A), ("φ", DIM)],
   ("每一格的面積都相同", "every cell has the same area"),
   ("例子：在 ( p , q ) 平面上用極座標，可是不用半徑，改用 I = r ² / 2。這樣 Ω 還是標準的樣子",
    "an example: polar coordinates in the plane of ( p , q ), but with I = r ² / 2 instead of the radius. Then Ω keeps its standard form",
    "左圖的圓，I 的間隔相等，每一格的面積就都一樣。右表：用 r 時 Jacobi 行列式會變，用 I 時永遠是 1",
    "in the picture the circles are equally spaced in I, and all cells have equal area. In the table the Jacobian varies for r, but for I it is always 1"),
   grid=(("r , φ   ;   I , φ", "r , φ", "I , φ"), tab(R2)), xs=(1.60, 3.60, 5.25), w=(1.6, 1.2, 1.2))

 def _b3(self):
  X = FIG[0]; w = self._win([((-1.1, -1.1), (1.1, 1.1))], X - 0.85, FIG[1], 1.5, 1.5); f = [self._path(w, [(r * math.cos(PI * k / 40), r * math.sin(PI * k / 40)) for k in range(81)], ACCENT_A, 2.2) for r in (0.5, 0.8, 1.05)]
  return self._page(f + self._arrow((X - 0.02, FIG[1]), (X + 0.24, FIG[1]), DIM) + [self._line([(X + 0.38, FIG[1] + y), (X + 1.50, FIG[1] + y)], ACCENT_B, 2.2) for y in (-0.45, 0.0, 0.45)], [("q , p", ACCENT_A), ("φ , I", ACCENT_B)],
   ("I 不變，φ 每秒加 1", "I stays, φ grows by 1"),
   ("在新座標裡，振盪器的 H 就是 I，跟 φ 沒有關係。所以 I 不變，φ 等速前進，圓變成了直線",
    "in the new coordinates the oscillator has H = I, without φ. So I is constant and φ moves at constant speed: the circles have become straight lines",
    "右表從 ( 0.6 , 1.2 ) 出發，真的解出來。這就是換座標的目的：讓運動變得很簡單",
    "the table solves the motion from ( 0.6 , 1.2 ). This is the purpose of changing coordinates: to make the motion very simple"),
   grid=(("t", "( q , p )", "I", "φ"), tab(R3)), xs=(1.00, 2.65, 4.35, 5.55), w=(0.4, 1.9, 1.0, 1.0))

 def _b4(self):
  w = self._win([((-1.3, -0.2), (1.3, 1.9))], FIG[0], FIG[1], 2.6, 1.75); f = []
  for z, c in ((0.0, DIM), (1.3, DIM)): f.append(self._space(w, [(-0.9, -0.7, z), (0.9, -0.7, z), (0.9, 0.7, z), (-0.9, 0.7, z), (-0.9, -0.7, z)], c, 1.6))
  return self._page(f + [self._space(w, [(r * math.cos(1.3 * k / 20 * 2 + a), r * math.sin(1.3 * k / 20 * 2 + a), 1.3 * k / 20) for k in range(21)], c, 2.6) for r, a, c in ((0.55, 0.3, ACCENT_A), (0.55, 3.4, ACCENT_B))] + self._vec3(w, (0, 0, 0), (0, 0, 1.7), WARN, 2.4), [("N", DIM), ("t", WARN)],
   ("最後兩欄相同", "the last two columns agree"),
   ("如果 H 也跟時間有關，就把時間加進來，在 N × ℝ 上看。每條軌道往上走，時間的速度永遠是 1",
    "if H depends on time as well, include time and work on N × ℝ. Every path climbs, and the speed in the direction of time is always 1",
    "這時候能量就不守恆了，它的變化率剛好是 ∂ H / ∂ t。右表是被推著走的振盪器，推力是 sin t",
    "energy is then no longer conserved: its rate of change is ∂ H / ∂ t. The table takes an oscillator pushed by the force sin t"),
   grid=(("t", "H", "d H / d t", "∂ H / ∂ t"), tab(R4)), xs=(1.10, 2.60, 4.05, 5.45), w=(0.5, 1.1, 1.1, 1.1))

 def _b5(self):
  w = self._win([((-1.3, -0.2), (1.5, 1.7))], FIG[0], FIG[1], 2.7, 1.75); f = []
  for z, a, c in ((0.0, 0.0, ACCENT_A), (1.2, 0.0, DIM), (1.2, 0.7, ACCENT_B)): f.append(self._space(w, [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z) for x, y in ((-0.7, -0.5), (0.7, -0.5), (0.7, 0.5), (-0.7, 0.5), (-0.7, -0.5))], c, 2.2))
  return self._page(f + self._vec3(w, (0, 0, 0), (0, 0, 1.6), WARN, 2), [("t = 0", ACCENT_A), ("t", ACCENT_B)],
   ("第三欄是量出來的", "the third column is measured"),
   ("正則變換：每個時刻可以用不同的方法換座標，時間不變，而 Ω 只多出一項 − d W ∧ d t",
    "a canonical transformation may change coordinates differently at each time. Time itself is kept, and Ω gains only a term − d W ∧ d t",
    "右表四個例子：不隨時間變的，W = 0；其他的 W 補上變換自己的移動。第三欄在 ( 0.5 , 0.8 )、t = 1 用數值微分",
    "four examples: if nothing depends on time, W = 0; otherwise W makes up for the movement of the map. Numerical derivatives at ( 0.5 , 0.8 ), t = 1"),
   grid=(("φ ( q , p , t )", "W", "d W"), tab(R5)), xs=(1.75, 3.65, 5.35), w=(2.1, 1.4, 1.6))

 def _b6(self):
  X = FIG[0]; f = [self._sbox(X - 1.15, 0.45, "N × ℝ", DIM, 0.75), self._sbox(X, 0.45, "N × ℝ", DIM, 0.75), self._sbox(X + 1.15, 0.45, "N × ℝ", DIM, 0.75)] + self._arrow((X - 0.74, 0.45), (X - 0.42, 0.45), ACCENT_A) + self._arrow((X + 0.42, 0.45), (X + 0.74, 0.45), ACCENT_B)
  return self._page(f + [self._line([(X - 1.15, 0.18), (X - 1.15, -0.30), (X + 1.15, -0.30)], WARN, 2.2)] + self._arrow((X + 1.15, -0.30), (X + 1.15, 0.16), WARN), [("φ", ACCENT_A), ("ψ", ACCENT_B), ("ψ ∘ φ", WARN)],
   ("中間兩欄相同，右欄不同", "the last column is different"),
   ("先做 φ，再做 ψ，還是正則變換。ψ 的 W 是在中間那個空間算的，要用 φ 拉回來，才能加起來",
    "first φ, then ψ, is again canonical. The function W of ψ lives on the space in the middle and must be pulled back by φ before adding",
    "書上 (15.5) 把兩個寫反了，右表最後一欄就不對；(15.4) 的拉回，也應該用 φ 的反函數",
    "the book has the two maps interchanged in (15.5), and the last column shows that this fails; in (15.4) too, the pullback should use the inverse of φ"),
   grid=(("q , p , t", "d W", "φ * W ₍ ψ ₎ + W ₍ φ ₎", "ψ * W ₍ φ ₎ + W ₍ ψ ₎"), tab(R6)), xs=(1.10, 2.55, 4.00, 5.45), w=(1.25, 1.25, 1.3, 1.3))

 def _b7(self):
  w = self._win([((-1.15, -1.15), (1.15, 1.15))], FIG[0], FIG[1], 2.2, 1.75); s = (1.0, 0.5); A, B = [s], [s]
  for k in range(1, 61): s = flow(PE, s, 0.1, 10); A.append(s); B.append(back(s, 0.1 * k))
  m = 1.15 / 1.25; f = [self._path(w, [(m * x, m * y) for x, y in A], ACCENT_A, 2), self._path(w, [(m * x, m * y) for x, y in B], ACCENT_B, 3.2), self._dot(self._pt(w, m, m * 0.5), WARN, 0.07)]
  return self._page(f, [("x ( t )", ACCENT_A), ("φ ⁻ ¹ ( x ( t ) )", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("換了座標，方程式的樣子不變，只是 H 要換成新的：把舊的 H 拉回來，再加上 W",
    "after the change of coordinates the equations keep their form, but H is replaced: pull back the old H and add W",
    "左圖是單擺，新座標跟著一個振盪器轉，軌道就變得很短。右表量它的速度，再用新的 H 算一次",
    "in the picture a pendulum: the new coordinates turn along with an oscillator, and the path becomes short. The table measures its velocity and computes it from the new H"),
   grid=(("t", "( q , p )", "d / d t", "W + φ * H"), tab(R7)), xs=(0.95, 2.20, 3.80, 5.45), w=(0.3, 1.3, 1.55, 1.55))

 def _b8(self):
  w = self._win([((-1.7, -1.5), (1.7, 1.5))], FIG[0], FIG[1], 2.6, 1.78); f = [self._seg(w, (-1.7, 0), (1.7, 0), DIM, 1.2), self._seg(w, (0, -1.5), (0, 1.5), DIM, 1.2)]
  for t, c in ((0, ACCENT_A), (2, ACCENT_B), (4, WARN)): f.append(self._path(w, MOV[t] + MOV[t][:1], c, 2.6))
  return self._page(f, [("t = 0", ACCENT_A), ("t = 2", ACCENT_B), ("t = 4", WARN)],
   ("形狀在變，面積不變", "the shape changes, not the area"),
   ("運動本身，也是一個正則變換：把每個點送到 t 秒以後的位置。它保持 Ω，所以面積不會改變",
    "the motion itself is a canonical transformation: send each point to where it is after time t. It preserves Ω, and so areas do not change",
    "用它當座標，新的 H 就是零，每個點都停在原地。所以解運動方程式，就等於找這樣的一個變換",
    "in these coordinates the new H is zero and every point stands still. So solving the equations of motion means finding such a transformation"),
   grid=(("t", "det", "∫ ₍ S ₎ Ω"), tab(R8)), xs=(1.50, 3.35, 5.20), w=1.2)

 def _b9(self):
  w = self._win([((-1.1, -0.35), (1.1, 1.1))], FIG[0], FIG[1], 2.6, 1.75); f = [self._path(w, [(math.cos(PI * k / 40), math.sin(PI * k / 40)) for k in range(-4, 45)], DIM, 1.3), self._path(w, [(0.0, 1.0)] + SL[79::80], ACCENT_A, 2.8), self._dot(self._pt(w, 0, 1), WARN, 0.07), self._dot(self._pt(w, 0, 0), DIM, 0.04)]
  return self._page(f, [("t = 0", WARN), ("φ * X", ACCENT_A)],
   ("最後兩欄很接近", "the last two are close"),
   ("如果 H = H₀ + H₁，而且 H₀ 會解，就用 H₀ 的運動當座標。剩下的只有 H₁，如果它很小，點就動得很慢",
    "if H = H₀ + H₁ and H₀ can be solved, use the motion of H₀ as coordinates. Only H₁ remains, and if it is small the point moves slowly",
    "Lagrange 就這樣算行星：橢圓會慢慢改變。右表是我們的例子 H₁ = q ⁴ / 200，k 是圈數，最後一欄是平均後的公式",
    "Lagrange treated the planets in this way: their ellipses change slowly. The table is our example H₁ = q ⁴ / 200 after k turns; the last column is an averaged formula"),
   grid=(("k", "( q , p )", "∠", "3 k π / 200"), tab(R9)), xs=(1.00, 2.50, 4.15, 5.45), w=(0.4, 1.6, 1.0, 1.1))

 def _b10(self):
  return self._page(self._steps((("X ⌟ Ω = − d H", INK), ("φ * ω = ω − d W ∧ d t", ACCENT_A), ("W + φ * H   =   0", ACCENT_B))), [("?", WARN)],
   ("要找的是 φ", "φ is what we look for"),
   ("整理一下：正則變換保持 Hamilton 方程式的樣子。找到一個讓新的 H 等於零的變換，運動就解開了",
    "to sum up: canonical transformations keep the form of Hamilton's equations. Find one that makes the new H zero, and the motion is solved",
    "可是要怎麼找呢？下一集用一個函數造出這種變換，問題就變成一個偏微分方程，也是全書的最後一個主題",
    "but how can we find it? The next episode builds such maps from one function, and we get a partial differential equation, the last topic of the book"),
   rows=[("H ₍ φ * X ₎   =   W ₍ φ ₎ + φ * H", ACCENT_A), ("W ₍ φ ₎   =   − φ * H", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE164ZH, AdvCalcE164EN = make(AdvCalcE164Base, "164", prefix="AdvCalcE")

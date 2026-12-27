"""advcalc E110 -- chapter 9, section 5, first half (book pp. 376 middle - 380 middle).

Diffeomorphisms, one-parameter groups with the book's examples 1 to 4, the
infinitesimal generator, vector fields in charts, the transition law (5.2),
and the algebra of vector fields. Which fields generate a group is E111.

Figures 9.11 and 9.12 of the book draw the rotation and the shear of the
transposed matrices: with (x, y) as a column, A = (0,1;-1,0) turns clockwise
and A = (0,1;0,0) shears horizontally. Beats 3 and 4 follow the matrices and
say so. Ours: x + t^2 in beat 1, the closest returns in beat 6, the fields on
the circle in beats 8 and 9, the sum in beat 10.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, frac, mat, ms, mul, tab, vec
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
LX, RX, HW = FIG[0] - 0.84, FIG[0] + 0.84, 1.45

# ── beat 1: x + t is a group, x + t^2 is not ────────────────────────
GRP = [(s, t, s + t, s + t, s * s + t * t, (s + t) ** 2) for s, t in ((1, 1), (1, 2), (2, 2), (3, -3))]
assert all(r[4] != r[5] for r in GRP)

# ── beats 3, 4: the exponential series ──────────────────────────────
A, B = ((0, 1), (-1, 0)), ((0, 1), (0, 0))
ID = ((1, 0), (0, 1)); assert mul(A, A) == ((-1, 0), (0, -1)) and mul(B, B) == ((0, 0), (0, 0))
SER, pw, tot = [], ID, [[0, 0], [0, 0]]
for j in range(11):
 for a in (0, 1):
  for b in (0, 1): tot[a][b] += Q(pw[a][b], math.factorial(j))
 pw = mul(pw, A)
 SER.append((j, (tot[0][0], tot[1][0])))
assert abs(float(SER[10][1][0]) - math.cos(1)) < 1e-7 and abs(float(SER[10][1][1]) + math.sin(1)) < 1e-7
SHR = [(t, mat(((1, t), (0, 1)), (0, 1)), mat(((1, t), (0, 1)), (0, 2)), mat(((1, t), (0, 1)), (0, -1))) for t in (0, 1, 2, 3)]
assert mul(((1, 1), (0, 1)), ((1, 2), (0, 1))) == ((1, 3), (0, 1))

# ── beat 5: a rotation in the two angle charts, in units of pi ──────
def ang(a, lo):
 a = (a - lo) % 2; return None if a == 0 else a + lo


CIR = [(t, ang(Q(3, 2) + t, 0), ang(Q(3, 2) + t, Q(1, 2))) for t in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4))]
assert CIR[2][1] is None and CIR[2][2] == 2 and CIR[3][1:] == (Q(1, 4), Q(9, 4))
PIS = lambda a: "—" if a is None else "0" if a == 0 else ("" if a.numerator == 1 else f"{a.numerator} ") + "π" + (f" / {a.denominator}" if a.denominator > 1 else "")

# ── beat 6: after k turns of the first angle, the gap of the second ─
gap = lambda v: abs(v - round(v))
RET = [(k, gap(k * 1.5), gap(k * math.sqrt(2))) for k in (1, 2, 5, 12, 29)]
assert min(gap(k * math.sqrt(2)) for k in range(1, 5000)) > 0 and all(RET[i][2] > RET[i + 1][2] for i in range(4))

# ── beats 8, 9: d/d theta in t = tan(theta/2) and s = 1/t ───────────
FLD = []
for t in (Q(1, 2), Q(1), Q(2), Q(3)):
 xt, j, s = (1 + t * t) / 2, -1 / t ** 2, 1 / t; assert j * xt == -(1 + s * s) / 2
 FLD.append((t, xt, j, j * xt, s))
 assert abs((math.tan(math.atan(t) + 5e-6) - math.tan(math.atan(t) - 5e-6)) / 1e-5 - 2 * float(xt)) < 1e-6
GLU = [("1", "− s ²", 0), ("t", "− s", 1), ("t ²", "− 1", 2), ("t ³", "− 1 / s", 3)]
for _, _, k in GLU:
 for s in (Q(1, 3), Q(-2)): assert -s * s * (1 / s) ** k == -s ** (2 - k)

# ── beat 10: translation plus rotation is rotation about another point ─
X, Y = (lambda p: (Q(1), Q(0))), (lambda p: (p[1], -p[0]))
SUM = [(p, X(p), Y(p), (1 + p[1], -p[0]), (p[0], Q(0))) for p in ((Q(0), Q(0)), (Q(1), Q(0)), (Q(0), Q(-1)), (Q(2), Q(1)))]
assert SUM[2][3] == (0, 0) and all((c, d) == (Y((p[0], p[1] + 1))) for p, _, _, (c, d), _ in SUM)


class AdvCalcE110Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 110

 MODE_LABEL = {
  0: {"zh": "可以光滑倒著走的映射", "en": "maps that can be smoothly undone"},
  1: {"zh": "單參數群：讓時間相加", "en": "one-parameter groups: times add"},
  2: {"zh": "例 1：平移", "en": "Example 1: translation"},
  3: {"zh": "例 2：矩陣的指數", "en": "Example 2: the exponential of a matrix"},
  4: {"zh": "例 2 續：剪切", "en": "Example 2 again: a shear"},
  5: {"zh": "例 3：圓的旋轉", "en": "Example 3: turning a circle"},
  6: {"zh": "例 4：在環面上繞", "en": "Example 4: winding round a torus"},
  7: {"zh": "無窮小生成元", "en": "the infinitesimal generator"},
  8: {"zh": "(5.2)：向量場怎麼換卡", "en": "(5.2): a vector field in two charts"},
  9: {"zh": "一張卡寫得好，不代表整個都好", "en": "smooth in one chart is not enough"},
  10: {"zh": "向量場可以相加、乘函數", "en": "adding fields, multiplying by functions"},
 }

 def _b0(self):
  at = self._graph(-1.2, 1.2, -1.75, 1.75); f = [self._axis(at, -1.2, 1.2), self._curve([at(0, -1.7), at(0, 1.7)], DIM, sw=1.6)]
  f += [self._plot(at, lambda x: x ** 3, -1.2, 1.2, WARN), self._plot(at, lambda x: (x + x ** 3) / 1.75, -1.2, 1.2, ACCENT_A), self._dot(at(0, 0), WARN), self._top("g", INK, w=0.4)]
  return self._page(f, [("g   =   x + x ³", ACCENT_A), ("g   =   x ³", WARN), ("g ⁻ ¹   =   ∛ x", WARN)],
   ("最後一欄：是不是微分同胚", "last column: diffeomorphism or not"),
   ("映射如果可微、一對一、映滿，而且反函數也可微，就叫作微分同胚：兩個流形可以當成一樣",
    "a differentiable map, one to one and onto, with a differentiable inverse, is a diffeomorphism: the two manifolds match",
    "最後一個條件不會自動成立。立方很光滑，也倒得回去，可是立方根在零不可微。例子是我們補的",
    "the last condition is not automatic: the cube is smooth and can be undone, but the cube root fails at zero (our examples)"),
   grid=(("g", "g ( ℝ )   =   ℝ", "g ′   ≠   0", ""), [(("2 x", "✓", "✓", "✓"), ACCENT_B), (("x + x ³", "✓", "✓", "✓"), ACCENT_A), (("x ³", "✓", "✗", "✗"), WARN), (("exp  x", "✗", "✓", "✗"), WARN)]), xs=(1.50, 3.05, 4.55, 5.70))

 def _b1(self):
  w = self._fig(-1.2, -1.2, 1.2, 1.2, h=1.72); a, b, c = 0.3, 1.2, 2.5
  f = [self._arc(w, 0, 2 * PI, DIM, 2.0), self._arc(w, a, b, ACCENT_A, 5.0), self._arc(w, b, c, ACCENT_B, 5.0), self._arc(w, a, c, WARN, 2.4, r=0.72)]
  for t, k in ((a, ACCENT_A), (b, ACCENT_B), (c, WARN)): f.append(self._dot(self._pt(w, math.cos(t), math.sin(t)), k, 0.065))
  f.append(self._sym(self._pt(w, 0, 0.28)[1], "s + t", WARN, 15, x=FIG[0], w=0.7))
  return self._page(f, [("φ ₍ t ₎ ( x )   =   x + t", ACCENT_A), ("φ ₍ t ₎ ⁻ ¹   =   φ ₍ −t ₎", ACCENT_A), ("ψ ₍ t ₎ ( x )   =   x + t ²", WARN)],
   ("左邊兩欄相同，右邊兩欄不同", "left pair equal, right pair not"),
   ("讓每一點隨時間移動：時間零不動，先走 s 再走 t，等於一次走 s + t，這叫單參數群",
    "let every point move with time: at time zero nothing moves, and s followed by t equals s + t: a one-parameter group",
    "所以倒著走就是時間取負，每個時刻都是微分同胚。右邊的 x + t² 也在動，但時間不能相加",
    "so going back is negative time, and every instant is a diffeomorphism. The motion x + t² also moves, but times do not add"),
   grid=(("s , t", "φ ₍ t ₎ φ ₍ s ₎", "φ ₍ s+t ₎", "ψ ₍ t ₎ ψ ₍ s ₎", "ψ ₍ s+t ₎"), tab([(f"{r[0]} , {r[1]}".replace("-", "−"), *["x" if v == 0 else f"x + {v}" for v in r[2:]]) for r in GRP])), xs=(1.15, 2.15, 3.30, 4.50, 5.70), w=1.08)

 def _b2(self):
  w = self._fig(-3, -1.5, 3, 1.7, h=1.72); f = []
  for k, (x, y) in enumerate(((-2.4, 0.4), (-1.6, -0.1), (-2.2, -0.9), (-0.4, -0.9), (0.2, 0.2), (-0.6, 0.9))):
   f += [self._seg(w, (x - 0.6, y - 0.2), (x + 2.4, y + 0.8), DIM, 1.6)] + self._vec(w, (x, y), (1.5, 0.5), ACCENT_A if k % 2 else ACCENT_B, 2.6, 0.10)
  f.append(self._top("w   =   ( 3 , 1 )", ACCENT_A, w=1.3))
  a, b = (Q(0), Q(0)), (Q(-1), Q(2)); mv = lambda p, t: (p[0] + 3 * t, p[1] + t)
  assert mv(mv(a, Q(1, 2)), Q(3, 2)) == mv(a, 2)
  return self._page(f, [("φ ( v , t )   =   v  +  t w", ACCENT_A), ("w   ∈   V", INK)],
   ("每一點同樣的方向、同樣的快慢", "every point, same way, same speed"),
   ("最簡單的例子：向量空間裡，每一點都沿著同一個向量 w 等速前進，軌跡是平行的直線",
    "the simplest example: in a vector space every point moves at constant speed along one vector w, on parallel lines",
    "三個條件一眼就看得出來，因為時間相加，走過的位移也相加。決定整個運動的，只有 w",
    "the conditions are plain to see: when times add, displacements add. The vector w alone determines the whole motion"),
   grid=(("t", "( 0 , 0 )", "( − 1 , 2 )"), tab([(frac(t), vec(mv(a, t)), vec(mv(b, t))) for t in (Q(0), Q(1, 2), Q(1), Q(2))])))

 def _b3(self):
  w = self._fig(-1.75, -1.75, 1.75, 1.75, h=1.72); f = []
  for r, c in ((0.5, ACCENT_B), (0.9, ACCENT_A), (1.3, ACCENT_B)):
   f.append(self._arc(w, 0, 2 * PI, DIM, 1.6, r=r))
   for k in range(6):
    t = PI * k / 3 + r; p = (r * math.cos(t), r * math.sin(t)); v = mat(A, p); f += self._vec(w, p, (0.62 * v[0], 0.62 * v[1]), c, 2.2, 0.08)
  return self._page(f, [("A   =   ( 0 , 1 ;  − 1 , 0 )", INK), ("A ²   =   − 1", INK), ("φ ( v , t )   =   exp ( t A )  v", ACCENT_A)],
   ("一項一項加，走向 ( cos 1 , − sin 1 )", "terms add up to ( cos 1 , − sin 1 )"),
   ("把矩陣代進指數級數，得到的映射也讓時間相加。這個矩陣的平方是 − 1，級數就變成餘弦與正弦",
    "put a matrix into the exponential series and times add again; here the square is − 1, and out come cosine and sine",
    "照這個矩陣，點是順時針轉。書上圖 9.11 畫成逆時針，那是轉置矩陣的圖；結論不受影響",
    "by this matrix points turn clockwise; figure 9.11 turns the other way, which fits the transposed matrix. Nothing else changes"),
   grid=(("n", "Σ ₍ j≤n ₎  A ʲ ( 1 , 0 ) / j !"), tab([(str(j), "( " + " , ".join(ms(c, ".5f") for c in SER[j][1]) + " )") for j in (1, 2, 4, 6, 10)], True)), w=2.6)

 def _b4(self):
  w = self._fig(-2.4, -1.25, 2.4, 1.25, h=1.72); f = [self._seg(w, (-2.4, 0), (2.4, 0), INK, 1.8)]
  for y in (-1.0, -0.7, -0.4, 0.4, 0.7, 1.0):
   f.append(self._seg(w, (-2.4, y), (2.4, y), DIM, 1.4)); c = ACCENT_A if y > 0 else ACCENT_B
   for x in (-1.3, 0.9): f += self._vec(w, (x - 0.6 * y, y), (1.2 * y, 0), c, 2.6, 0.09)
  return self._page(f, [("A   =   ( 0 , 1 ;  0 , 0 )", INK), ("A ²   =   0", INK), ("exp ( t A )   =   1  +  t A", ACCENT_A)],
   ("越高走越快，下半邊往回走", "higher is faster, below goes back"),
   ("這個矩陣的平方是零，級數只剩兩項：每一點水平移動，速度等於它的高度，橫軸上的點不動",
    "this matrix has square zero and the series stops after two terms: points move sideways at a speed equal to their height",
    "書上圖 9.12 畫的是上下移動，同樣是轉置矩陣的圖。這裡照印出來的矩陣算",
    "figure 9.12 shows the motion up and down, again that of the transposed matrix; here we follow the matrix as printed"),
   grid=(("t", "( 0 , 1 )", "( 0 , 2 )", "( 0 , − 1 )"), tab([(str(t), vec(a), vec(b), vec(c)) for t, a, b, c in SHR])))

 def _b5(self):
  p, r = (self._fig(-1.2, -1.2, 1.2, 1.2, cx=x, w=HW, h=1.45) for x in (LX, RX)); f = []
  for w, hole, c in ((p, 0, ACCENT_A), (r, PI / 2, ACCENT_B)):
   f += [self._arc(w, hole + 0.08, hole + 2 * PI - 0.08, c, 2.6), self._ring(*self._pt(w, math.cos(hole), math.sin(hole))[:2], 0.06, WARN, 2.4, 20)]
   for k in range(4):
    t = 1.5 * PI + k * PI / 4
    if k != 2 or hole: f.append(self._dot(self._pt(w, math.cos(t), math.sin(t)), INK, 0.055))
  f += [self._top("θ ₁", ACCENT_A, x=LX, w=0.6), self._top("θ ₂", ACCENT_B, x=RX, w=0.6)]
  return self._page(f, [("φ   :   θ   ↦   θ + t a", INK), ("a   =   1", INK), ("θ ₁   ∈   ( 0 , 2 π )", ACCENT_A), ("θ ₂   ∈   ( π / 2 , 5 π / 2 )", ACCENT_B)],
   ("一張卡斷掉，另一張正好接上", "where one breaks, the other goes on"),
   ("圓上的每一點，以同樣的角速度 a 轉。寫成角度就是加上 ta，越過缺口的時候要扣掉一圈",
    "every point of a circle turns at the same rate a: in angles, add ta, and take off a full turn on passing the gap",
    "書上也承認這樣還差一點點：從右邊那點轉四分之一圈，起點和終點各缺一張卡，再補一張就好",
    "the book admits a small gap: a quarter turn from the right starts off one chart and ends off the other; a third chart helps"),
   grid=(("t", "θ ₁", "θ ₂"), [((PIS(t), PIS(a), PIS(b)), WARN if a is None else ACCENT_B) for t, a, b in CIR]))

 def _b6(self):
  f = []
  for cx, m, n, c in ((LX, 1.5, 2, ACCENT_A), (RX, math.sqrt(2), 9, WARN)):
   w = self._fig(0, 0, 1, 1, cx=cx, w=HW, h=1.40); f.append(self._poly(w, [(0, 0), (1, 0), (1, 1), (0, 1)], DIM, 1.8))
   for k in range(n):
    x, y = 0.0, (k * m) % 1
    while x < 1 - 1e-9:
     nx = min(1.0, x + (1 - y) / m); f.append(self._seg(w, (x, y), (nx, y + m * (nx - x)), c, 1.8)); x, y = nx, 0.0
  f += [self._top("b / a   =   3 / 2", ACCENT_A, x=LX, w=1.2), self._top("b / a   =   √ 2", WARN, x=RX, w=1.2)]
  return self._page(f, [("θ ₁   ↦   θ ₁ + t a", INK), ("θ ₂   ↦   θ ₂ + t b", INK)],
   ("左邊兩圈就回來，右邊永遠不會", "one returns after two turns, one never"),
   ("環面有兩個角度，各轉各的。攤成方塊來看，軌跡是一條斜線，碰到邊就從對面繼續",
    "a torus has two angles, each turning at its own rate; on a flat square the path is a slanted line, re-entering opposite",
    "表中是第一個角轉了 k 圈後，第二個角還差幾圈。比值是分數就會接上；是無理數，越來越近但不重合",
    "the table: after k turns of the first angle, how far the second is off. Rational ratios close up, irrational ones never do"),
   grid=(("k", "3 / 2", "√ 2"), tab([(str(k), ms(a, ".5f"), ms(b, ".5f")) for k, a, b in RET], True)))

 def _b7(self):
  w = self._fig(-1.75, -1.15, 1.75, 1.15, h=1.72); f = []
  c = lambda k, t: (t, 0.42 * k + 0.32 * math.sin(1.4 * t + 0.3 * k)); d = lambda k, t: (1, 0.448 * math.cos(1.4 * t + 0.3 * k))
  for k in (-2, -1, 0, 1, 2):
   f.append(self._path(w, [c(k, -1.6 + 3.2 * j / 40) for j in range(41)], DIM if k else ACCENT_A, 2.0))
   for t in (-1.2, -0.2, 0.8):
    v = d(k, t); f += self._vec(w, c(k, t), (0.55 * v[0], 0.55 * v[1]), WARN if (k, t) == (0, -0.2) else ACCENT_B, 2.4, 0.08)
  f += [self._dot(self._pt(w, *c(0, -0.2)), WARN), self._top("X", ACCENT_B, w=0.4)]
  return self._page(f, [("t   ↦   φ ( x , t )", ACCENT_A), ("X ( x )   ∈   T ₍ x ₎ ( M )", WARN)],
   ("很小的資料，決定整個運動", "small data, the whole motion"),
   ("固定一點，讓時間走，就得到一條曲線，它在時間零的切向量記作 X。每一點配一個，就是向量場",
    "fix a point and let time run: a curve, whose tangent vector at time zero is X. One at every point makes a vector field",
    "從單參數群得到的這個向量場，叫作無窮小生成元。四個例子的生成元，就是一開始給的資料",
    "the field obtained from a one-parameter group is its infinitesimal generator; in the examples it is what we started with"),
   grid=(("φ ₍ t ₎", "X"), tab([("v  +  t w", "w"), ("exp ( t A )  v", "A v"), ("θ  +  t a", "a"), ("( θ ₁ + t a , θ ₂ + t b )", "( a , b )")])), w=2.4)

 def _b8(self):
  p, r = (self._graph(-3, 3, -5.4, 5.4, cx=x, w=HW, h=1.45) for x in (LX, RX))
  f = [self._axis(p, -3, 3), self._axis(r, -3, 3), self._plot(p, lambda t: (1 + t * t) / 2, -3, 3, ACCENT_A), self._plot(r, lambda s: -(1 + s * s) / 2, -3, 3, ACCENT_B), self._top("X ₍ t ₎", ACCENT_A, x=LX, w=0.6), self._top("X ₍ s ₎", ACCENT_B, x=RX, w=0.6)]
  return self._page(f, [("t   =   tan ( θ / 2 )", ACCENT_A), ("s   =   1 / t", ACCENT_B), ("J   =   − 1 / t ²", WARN)],
   ("最右欄就是 − ( 1 + s ² ) / 2", "the last column is − ( 1 + s ² ) / 2"),
   ("在一張卡上，向量場變成一個取值在 V 的函數。換卡的時候，座標要換，還要乘上導數，這是 (5.2)",
    "in a chart a vector field becomes a function with values in V; in another, change the coordinate and multiply by J: (5.2)",
    "圓上等速旋轉的場，在兩張卡上各有一條公式，對得起來。例子是我們算的",
    "the field of steady rotation on the circle has one formula in each chart, and they match (our computation)"),
   grid=(("t", "X ₍ t ₎", "J", "s", "J  X ₍ t ₎"), tab([(frac(t), frac(a), frac(j), frac(s), frac(b)) for t, a, j, b, s in FLD])), xs=(1.20, 2.25, 3.40, 4.55, 5.65), w=1.05)

 def _b9(self):
  at = self._graph(-1.6, 1.6, -3.2, 3.2); f = [self._axis(at, -1.6, 1.6), self._curve([at(0, -3.1), at(0, 3.1)], DIM, sw=1.6)]
  f += [self._plot(at, lambda s: -s * s, -1.6, 1.6, ACCENT_A), self._plot(at, lambda s: -s, -1.6, 1.6, ACCENT_B), self._plot(at, lambda s: -1.0, -1.6, 1.6, ACCENT_C), self._plot(at, lambda s: -1 / s, 0.33, 1.6, WARN), self._plot(at, lambda s: -1 / s, -1.6, -0.33, WARN), self._top("X ₍ s ₎", INK, w=0.6)]
  return self._page(f, [("X ₍ s ₎   =   − s ²  X ₍ t ₎", INK), ("s   =   0    ⟷    t   =   ∞", WARN)],
   ("第四個在 s = 0 爆掉", "the fourth blows up at s = 0"),
   ("反過來，每張卡各寫一個函數，只要滿足 (5.2)，就黏成一個向量場；每一片都光滑，場就光滑",
    "conversely, functions in the charts that satisfy (5.2) glue to one vector field, smooth when all the pieces are",
    "這四個在第一張卡上都很光滑，換過去才看得出，最後一個在圓上缺的那一點沒有定義。例子是我們補的",
    "all four are smooth in the first chart; only the second shows that the last one fails at the missing point (our examples)"),
   grid=(("X ₍ t ₎", "X ₍ s ₎", "s   =   0"), [((a, b, "✗" if k == 3 else "✓"), c) for (a, b, k), c in zip(GLU, (ACCENT_A, ACCENT_B, ACCENT_C, WARN))]))

 def _b10(self):
  w = self._fig(-2.0, -2.3, 2.0, 0.9, h=1.72); f = []
  for r in (0.4, 0.8, 1.2): f.append(self._arc(w, 0, 2 * PI, DIM, 1.4, r=r, c=(0, -1)))
  for r in (0.4, 0.8, 1.2):
   for k in range(6):
    t = PI * k / 3 + r; p = (r * math.cos(t), -1 + r * math.sin(t)); f += self._vec(w, p, (0.5 * (1 + p[1]), -0.5 * p[0]), ACCENT_A, 2.2, 0.08)
  f += [self._dot(self._pt(w, 0, -1), WARN), self._dot(self._pt(w, 0, 0), ACCENT_B), self._top("X + Y", ACCENT_A, w=0.8)]
  return self._page(f, [("X   =   ( 1 , 0 )", INK), ("Y   =   ( y , − x )", ACCENT_B), ("f   =   x", INK)],
   ("平移加旋轉，換了一個旋轉中心", "translate plus rotate: a new centre"),
   ("向量場可以逐點相加，也可以乘上函數，光滑的還是光滑。相加之後的場，在紅點剛好是零",
    "vector fields add point by point and can be multiplied by functions, and stay smooth; this sum vanishes at the red point",
    "每個單參數群給一個光滑的向量場。反過來，每個光滑的向量場都來自單參數群嗎？下一集回答",
    "every one-parameter group gives a smooth field. Does every smooth field come from one? The next episode answers"),
   grid=(("( x , y )", "X", "Y", "X + Y", "f  X"), [((vec(p), vec(a), vec(b), vec(c), vec(d)), WARN if c == (0, 0) else ACCENT_B) for p, a, b, c, d in SUM]), xs=(1.25, 2.35, 3.45, 4.60, 5.70), w=1.0)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE110ZH, AdvCalcE110EN = make(AdvCalcE110Base, "110", prefix="AdvCalcE")

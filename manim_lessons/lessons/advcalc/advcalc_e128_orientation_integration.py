"""advcalc E128 -- chapter 11, section 2 (book pp. 433 middle - 438 middle).

Oriented atlases and orientations, Proposition 2.1, Theorem 2.1, integrating a
form over a curve or surface, (2.8) - (2.10), and the volume form, (2.11).

Ours: all charts, paths, surfaces and numbers, and the two-chart argument for
the Moebius strip, which the book only mentions. Slips named on screen: page 434
writes J > 0 for det J > 0, and page 438 has T_x(S^2) where the dual space is meant.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX
from manim_lessons.lessons.advcalc.forms import gens, integ, line
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab
from manim_lessons.lessons.advcalc.space import SADDLE, SpaceArt, iso, sph
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
(x, y), (dx, dy) = gens(2)
(X, Y, Z), (DX, DY, DZ) = gens(3)
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
dot = lambda a, b: sum(p * q for p, q in zip(a, b))

# ── beats 0, 3, 4: dx ^ dy in the chart ( v1 , v2 ); ( x , y ) as functions of v ──
CH = [("( x , y )", [x, y]), ("( y , x )", [y, x]), ("( 2 x , y )", [Q(1, 2) * x, y]), ("( − x , y )", [-x, y]), ("( − y , x )", [y, -x])]
DET = {s: (dx * dy).pull(f).at((0, 0), (0, 1)) for s, f in CH}; assert list(DET.values()) == [1, -1, Q(1, 2), -1, 1]

# ── beat 2: going once round the Moebius strip reverses the short way ──
MO = lambda s, t: ((1 + t * math.cos(s / 2)) * math.cos(s), (1 + t * math.cos(s / 2)) * math.sin(s), t * math.sin(s / 2))
assert all(math.dist(MO(s + 2 * PI, t), MO(s, -t)) < 1e-12 for s in (0.3, 2.0) for t in (-0.3, 0.2))

# ── beat 5: ( x^2 + y^2 ) dx ^ dy on the unit disc ──────────────────
D5 = integ(lambda r: r ** 3, 0, 1) * 2 * PI; assert abs(D5 - PI / 2) < 1e-9

# ── beats 6, 7: three ways from ( 1 , 0 ) to ( 0 , 1 ) ──────────────
W6 = x * dy - y * dx; F7 = x * y + y
PTH = [[(lambda t: (math.cos(t), math.sin(t)), lambda t: (-math.sin(t), math.cos(t)), 0, PI / 2)], [(lambda t: (1 - t, t), lambda t: (-1, 1), 0, 1)], [(lambda t: (1, t), lambda t: (0, 1), 0, 1), (lambda t: (1 - t, 1), lambda t: (-1, 0), 0, 1)]]
I6 = [sum(line(W6, *p) for p in P) for P in PTH]; I7 = [sum(line(F7.d(), *p) for p in P) for P in PTH]
assert all(abs(a - b) < 1e-9 for a, b in zip(I6, (PI / 2, 1, 2))) and all(abs(a - 1) < 1e-9 for a in I7)

# ── beat 8: over the surface ( u , v , u v ), 0 <= u , v <= 1 ───────
S8 = [x, y, x * y]; T8 = [Z * DX * DY, X * DX * DZ, Y * DY * DZ]; P8 = [w.pull(S8) for w in T8]
def box(w): return sum(c / ((m[0] + 1) * (m[1] + 1)) for m, c in w.t.get((0, 1), {}).items())
B8 = [box(w) for w in P8]; assert B8 == [Q(1, 4), Q(1, 3), Q(-1, 3)] and sum(B8) == Q(1, 4)

# ── beat 9: the unit sphere ─────────────────────────────────────────
def sphere(t, f=0.4):
 a, b = (math.cos(f) * math.cos(t), math.sin(f) * math.cos(t), -math.sin(t)), (-math.sin(f) * math.sin(t), math.cos(f) * math.sin(t), 0)
 return math.hypot(*a), math.hypot(*b), dot(cross(a, b), sph(t, f))
R9 = [(s, *sphere(t)) for s, t in (("π / 6", PI / 6), ("π / 3", PI / 3), ("π / 2", PI / 2), ("5 π / 6", 5 * PI / 6))]; assert all(abs(a * b - c) < 1e-12 for _, a, b, c in R9)
assert abs(integ(math.sin, 0, PI) * 2 * PI - 4 * PI) < 1e-8


class AdvCalcE128Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 128

 MODE_LABEL = {
  0: {"zh": "只差一個絕對值", "en": "only an absolute value apart"},
  1: {"zh": "定向的圖冊", "en": "an oriented atlas"},
  2: {"zh": "有些流形選不出方向", "en": "some manifolds have no orientation"},
  3: {"zh": "正的卡，負的卡", "en": "positive and negative charts"},
  4: {"zh": "命題 2.1：形式就是密度", "en": "Proposition 2.1: forms are densities"},
  5: {"zh": "定理 2.1：現在能積分了", "en": "Theorem 2.1: now we can integrate"},
  6: {"zh": "(2.9)：沿著曲線", "en": "(2.9): along a curve"},
  7: {"zh": "(2.10)：只看兩個端點", "en": "(2.10): only the end points"},
  8: {"zh": "(2.8)：在曲面上", "en": "(2.8): over a surface"},
  9: {"zh": "(2.11)：體積形式", "en": "(2.11): the volume form"},
  10: {"zh": "換方向，就變號", "en": "reverse, and the sign flips"},
 }

 def _turn(self, w, s, c, col=DIM, r=0.55, o=(0, 0)):
  """A circular arrow, anticlockwise for s = 1."""
  e = s * 4.2; p = (o[0] + r * math.cos(e), o[1] + r * math.sin(e))
  return [self._arc(w, -s * 0.6, e, c, 3, r=r, c=o)] + self._vec(w, p, (-s * math.sin(e) * 0.12, s * math.cos(e) * 0.12), c, 3, 0.10)

 def _axes2(self, w, a, b, la, lb, c):
  f = self._vec(w, (0, 0), a, ACCENT_A, 3) + self._vec(w, (0, 0), b, ACCENT_B, 3); s = a[0] * b[1] - a[1] * b[0]
  return f + self._turn(w, 1 if s > 0 else -1, c, r=0.3, o=((a[0] + b[0]) * 0.62, (a[1] + b[1]) * 0.62))

 def _b0(self):
  a, b = self._two(((-0.2, -0.2), (1.3, 1.3)), ((-0.2, -0.2), (1.3, 1.3)), 1.35)
  f = self._axes2(a, (1, 0), (0, 1), "", "", INK) + self._axes2(b, (0, 1), (1, 0), "", "", WARN) + self._tags("( x , y )", INK, "( y , x )", WARN)
  return self._page(f, [("v ¹", ACCENT_A), ("v ²", ACCENT_B), ("ω   =   d x ∧ d y", INK)],
   ("兩欄只差在負號", "the columns differ only in sign"),
   ("最高次的形式，在一張卡上只有一個係數。換卡的時候乘上 Jacobi 行列式；密度也是，只是多了絕對值",
    "a form of top degree has a single coefficient in a chart. Changing charts multiplies it by the Jacobian determinant; a density takes its size",
    "所以只要所有換卡的行列式都是正的，兩者就完全一樣，密度的積分就能直接拿來用。關鍵是選卡",
    "so if every change of chart has positive determinant the two agree, and the integral of densities can be used. It all depends on the charts"),
   grid=(("( v ¹ , v ² )", "ω ₍ α ₎", "ρ ₍ α ₎"), [((s, frac(DET[s]), frac(abs(DET[s]))), ACCENT_B if DET[s] > 0 else WARN) for s, _ in CH[:4]]))

 def _b1(self):
  w = self._fig(-1.5, -1.3, 1.5, 1.3); f = []
  for k, c in enumerate((ACCENT_A, ACCENT_B, WARN, INK)):
   t = PI / 2 * k; f += [self._arc(w, t - 0.68, t + 0.68, c, 3.4)] + self._vec(w, (math.cos(t) * 1.0, math.sin(t) * 1.0), (-0.16 * math.sin(t), 0.16 * math.cos(t)), c, 3.4, 0.13)
  return self._page(f, [("y", ACCENT_A), ("− x", ACCENT_B), ("− y", WARN), ("x", INK)],
   ("四張卡都往同一個方向增加", "all four increase the same way round"),
   ("一本圖冊，如果任何兩張卡換來換去，行列式都是正的，就叫作定向的圖冊。有這種圖冊的流形，叫作可定向",
    "an atlas is oriented if the determinant is positive for every change between its charts. A manifold with such an atlas is orientable",
    "圓周用四張卡蓋住。上半圓如果用 x，就會跟別人反方向，所以改用 − x。右表的導數在各自那一段都是正的",
    "four charts cover the circle. On the top, x would run the other way, so we use − x. Each derivative in the table is positive on its arc"),
   grid=(("v", "θ", "d v / d θ"), [(("y", "0", "cos θ"), ACCENT_A), (("− x", "π / 2", "sin θ"), ACCENT_B), (("− y", "π", "− cos θ"), WARN), (("x", "3 π / 2", "− sin θ"), INK)]))

 def _b2(self):
  V = (math.radians(-60), math.radians(42)); S = lambda s, t: MO(s, t); N = 72
  w = self._win([[iso(S(2 * PI * k / N, t), V) for k in range(N) for t in (-0.4, 0.4)]], FIG[0], FIG[1], 3.1, 1.72)
  f = [self._space(w, [S(4 * PI * k / 144, 0.4) for k in range(145)], ACCENT_B, 2.4, V)] + [self._space(w, [S(2 * PI * k / 30, -0.4), S(2 * PI * k / 30, 0.4)], DIM, 1.1, V) for k in range(30)]
  for s, c in ((PI * 1.35, ACCENT_A), (PI * 1.65, WARN)):
   p, q = S(s, 0), S(s, 0.36); f += self._vec3(w, p, [b - a for a, b in zip(p, q)], c, 3.2, view=V)
  return self._page(f, [("U ∩ W   =   A ∪ B", INK), ("s → s + 2 π", DIM), ("t → − t", WARN)],
   ("不管怎麼翻，總有一邊是負的", "flip as you like, one is negative"),
   ("不是每個流形都做得到。Möbius 帶繞一圈回來，寬的方向就反了。用兩張長條的卡蓋住它，交集有兩塊",
    "not every manifold allows it. Once round the Möbius strip, the short direction is reversed. Cover it by two long charts that meet in two pieces",
    "一塊行列式是正的，另一塊就是負的。把一張卡翻面，兩塊同時變號，還是一正一負，所以這兩張卡永遠配不好",
    "on one piece the determinant is positive, on the other negative. Flipping a chart changes both, so this pair can never be made to agree"),
   grid=(("α", "β", "A", "B"), [((p, q, "+" if s > 0 else "−", "−" if s > 0 else "+"), ACCENT_B if s > 0 else ACCENT_A) for p, q, s in (("t", "t", 1), ("− t", "t", -1), ("t", "− t", -1), ("− t", "− t", 1))]))

 def _b3(self):
  a, b = self._two(((-1.25, -1.25), (1.25, 1.25)), ((-1.25, -1.25), (1.25, 1.25)), 1.35); f = []
  for w, s, c in ((a, 1, ACCENT_B), (b, -1, WARN)): f += [self._arc(w, 0, 2 * PI, DIM, 1.8, r=1.15)] + self._turn(w, s, c)
  f += self._tags("+", ACCENT_B, "−", WARN)
  return self._page(f, [("det   >   0", ACCENT_B), ("det   <   0", WARN)],
   ("以 ( x , y ) 為正，逐一比較", "with ( x , y ) taken as positive"),
   ("兩本定向的圖冊合起來還是定向的，就說方向相同。選定一個方向，流形就叫作定向流形：曲線有前後，曲面有順逆時針",
    "two oriented atlases agree if their union is oriented. Choosing one class orients the manifold: curves get a sense, surfaces a rotation",
    "選好之後，連通的卡不是正的就是負的。負的只要把第一個座標變號，就變成正的。書上 434 頁的條件少寫了 det",
    "then a connected chart is either positive or negative. Change the sign of its first coordinate to repair it. Page 434 omits det in the condition"),
   grid=(("( v ¹ , v ² )", "det", ""), [((s, frac(DET[s]), "+" if DET[s] > 0 else "−"), ACCENT_B if DET[s] > 0 else WARN) for s, _ in CH]))

 def _b4(self):
  f = [self._sbox(LX - 0.15, 0.02, "ω", ACCENT_B, 1.1, 0.46), self._sbox(RX + 0.15, 0.02, "ρ ₍ ω ₎", ACCENT_A, 1.1, 0.46)] + self._arrow((LX + 0.45, 0.12), (RX - 0.45, 0.12), INK) + self._arrow((RX - 0.45, -0.10), (LX + 0.45, -0.10), INK) + [self._top("M  :  +", INK)]
  rows = []
  for s, _ in CH:
   d = 3 * DET[s]; rows.append(((s, frac(d), "+" if d > 0 else "−", frac(abs(d))), ACCENT_B if d > 0 else WARN))
  return self._page(f, [("ω   =   3 d x ∧ d y", ACCENT_B), ("ρ   =   3 | d x d y |", ACCENT_A)],
   ("負的卡，要先變號", "a negative chart needs a sign first"),
   ("選好方向以後，最高次的形式和密度就是同一種東西：在正的卡上，把形式的係數當作密度的係數",
    "once oriented, forms of top degree and densities are the same thing: in a positive chart, read the coefficient of the form as the density",
    "為什麼不會矛盾？正的卡之間行列式都是正的，兩條換卡規則完全一樣。相加、乘上函數，也都對得起來",
    "why is this consistent? Between positive charts determinants are positive, and the two rules coincide. Sums and multiples match as well"),
   grid=(("( v ¹ , v ² )", "ω ₍ α ₎", "", "ρ ₍ α ₎"), rows))

 def _b5(self):
  w = self._fig(-1.3, -1.12, 1.3, 1.12); f = [self._arc(w, 0, 2 * PI, INK, 2.8)] + [self._arc(w, 0, 2 * PI, DIM, 1.3, r=r) for r in (0.33, 0.67)] + [self._seg(w, (0.0, 0), (math.cos(PI / 4 * k), math.sin(PI / 4 * k)), DIM, 1.3) for k in range(8)] + self._turn(w, 1, ACCENT_A, r=0.5)
  return self._page(f, [("D  :   r   ≤   1", INK), ("ω   =   ( x ² + y ² ) d x ∧ d y", ACCENT_B), ("d x ∧ d y   =   r d r ∧ d θ", DIM)],
   ("三張卡，答案都是 π / 2", "three charts, and always π / 2"),
   ("定理 2.1：在定向流形上，形式的積分存在而且唯一。做法很簡單：切成小塊，每塊用一張正的卡，把係數拿來積分",
    "Theorem 2.1: on an oriented manifold the integral of forms exists and is unique. Cut, use a positive chart on each piece, integrate the coefficient",
    "卡片正負要先檢查。用 ( θ , r ) 的順序，這張卡是負的，係數也是負的，積分前面再補一個負號",
    "check the sign of the chart first. In the order ( θ , r ) the chart is negative and so is the coefficient: put a minus before the integral"),
   grid=(("α", "ω ₍ α ₎", "∫  ω ₍ α ₎", "∫  ω"), [(("( x , y )", "x ² + y ²", "π / 2", "π / 2"), ACCENT_B), (("( r , θ )", "r ³", "π / 2", "π / 2"), ACCENT_B), (("( θ , r )", "− r ³", "− π / 2", "π / 2"), WARN)]))

 def _paths(self):
  w = self._fig(-0.5, -0.15, 1.6, 1.2); f = [self._arc(w, 0, PI / 2, ACCENT_B, 3), self._seg(w, (1, 0), (0, 1), ACCENT_A, 3), self._path(w, [(1, 0), (1, 1), (0, 1)], WARN, 3)]
  m = math.sqrt(0.5); f += self._vec(w, (m, m), (-0.05, 0.05), ACCENT_B, 3) + self._vec(w, (0.5, 0.5), (-0.05, 0.05), ACCENT_A, 3) + self._vec(w, (0.55, 1), (-0.07, 0), WARN, 3)
  return f + [self._dot(self._pt(w, *p), INK, 0.06) for p in ((1, 0), (0, 1))]

 def _b6(self):
  return self._page(self._paths(), [("r   =   1", ACCENT_B), ("x + y   =   1", ACCENT_A), ("( 1,0 ) → ( 1,1 ) → ( 0,1 )", WARN)],
   ("同樣的起點終點，答案不同", "same end points, different answers"),
   ("k 次形式可以在 k 維的曲面上積分：拉回到參數那邊，再積分。k = 1 就是沿著曲線，把速度交給形式",
    "a form of degree k integrates over a surface of dimension k: pull it back to the parameters. For k = 1 feed it the velocity of the curve",
    "曲線可以有轉角，因為只有有限個點不可微，容量是零。右表三條路都從 ( 1 , 0 ) 走到 ( 0 , 1 )",
    "the curve may have corners: finitely many bad points have content zero. All three paths in the table run from ( 1 , 0 ) to ( 0 , 1 )"),
   grid=(("", "∫  − y d x + x d y", ""), [(("1", "π / 2", ms(I6[0])), ACCENT_B), (("2", "1", ms(I6[1])), ACCENT_A), (("3", "2", ms(I6[2])), WARN)]), w=2.0)

 def _b7(self):
  return self._page(self._paths(), [("f   =   x y + y", INK), ("d f   =   y d x  +  ( x + 1 ) d y", INK), ("f ( 0,1 ) − f ( 1,0 )   =   1", ACCENT_A)],
   ("d f 不在乎你走哪條路", "d f does not care which way you go"),
   ("如果形式剛好是某個函數的 d，沿著曲線積分就是微積分基本定理：終點的值減掉起點的值，跟中間怎麼走無關",
    "if the form is the d of a function, its integral is the fundamental theorem of calculus: end value minus start value, whatever the path",
    "一般的形式沒有這麼好，上一拍三條路就有三個答案。什麼時候跟路徑無關，第 5 節會回答",
    "a general form is not so lucky: three paths gave three answers a moment ago. When the path does not matter is settled in section 5"),
   grid=(("", "∫  d f", "∫  − y d x + x d y"), [((str(k + 1), ms(I7[k]), ms(I6[k])), c) for k, c in enumerate((ACCENT_B, ACCENT_A, WARN))]), w=1.8)

 def _b8(self):
  S = lambda a, b: (a, b, a * b); K = [0, 0.25, 0.5, 0.75, 1]; V = (math.radians(-62), math.radians(26)); w = self._win([[iso(S(a, b), V) for a in (0, 1) for b in (0, 1)] + [iso((1, 1, 0), V)]], FIG[0], FIG[1], 3.0, 1.70)
  f = [self._space(w, [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 0)], DIM, 1.4, V), self._space(w, [(1, 1, 0), (1, 1, 1)], DIM, 1.2, V)] + self._mesh(w, S, K, K, ACCENT_B, 1.7, view=V)
  return self._page(f, [("φ   =   ( u , v , u v )", ACCENT_B), ("0   ≤   u , v   ≤   1", DIM), ("d z   =   v d u + u d v", INK)],
   ("三項加起來是 1 / 4", "the three terms add up to 1 / 4"),
   ("曲面也一樣。空間裡的二次形式有三項，用參數式拉回來，每一項都變成 d u ∧ d v 的倍數，再做普通的二重積分",
    "surfaces work the same way. A 2-form in space has three terms; pulled back, each is a multiple of d u ∧ d v, and a double integral remains",
    "平面 ( u , v ) 取一般的方向。右表三項分開算。交換 u 和 v，曲面的方向就反過來，答案變號",
    "the plane ( u , v ) has its usual orientation. The terms are computed separately. Exchanging u and v reverses the surface, and the sign"),
   grid=(("ω", "φ * ω", "∫"), tab([(a.show(), b.show("uv"), frac(c)) for a, b, c in zip(T8, P8, B8)] + [("Σ", "", frac(sum(B8)))], last=True)), w=1.6)

 def _b9(self):
  w = self._win([((-1.05, -1.05), (1.45, 1.05))], FIG[0], FIG[1], 3.1, 1.72); t, p = 1.1, 0.75; q = sph(t, p)
  a = (math.cos(p) * math.cos(t), math.sin(p) * math.cos(t), -math.sin(t)); b = (-math.sin(p), math.cos(p), 0)
  f = self._ball(w) + self._vec3(w, q, [0.6 * c for c in a], ACCENT_A, 3.2) + self._vec3(w, q, [0.6 * c for c in b], ACCENT_B, 3.2) + [self._dot(self._pt(w, *iso(q)), INK, 0.05)]
  return self._page(f, [("∂ / ∂ θ", ACCENT_A), ("∂ / ∂ φ", ACCENT_B), ("Ω   =   sin θ d θ ∧ d φ", INK)],
   ("整個球面積起來是 4 π", "over the whole sphere: 4 π"),
   ("定向流形有了 Riemann 度量，體積密度就對應一個形式 Ω。取一組單位正交的線性形式，方向正確，乘起來就是 Ω",
    "with a metric on an oriented manifold, the volume density becomes a form Ω. Take orthonormal linear forms, rightly oriented, and multiply",
    "球面上，d θ 和 sin θ d φ 就是這樣的一組（兩極除外）。它們是對偶空間的基底，書上 438 頁漏了那個星號",
    "on the sphere d θ and sin θ d φ are such a pair, away from the poles. They are a basis of the dual space; page 438 drops the star"),
   grid=(("θ", "‖ ∂ / ∂ θ ‖", "‖ ∂ / ∂ φ ‖", "Ω"), tab([(s, ms(a), ms(b), ms(c)) for s, a, b, c in R9])))

 def _b10(self):
  a, b = self._two(((-1.25, -1.25), (1.25, 1.25)), ((-1.25, -1.25), (1.25, 1.25)), 1.35); f = []
  for w, s, c in ((a, 1, ACCENT_B), (b, -1, WARN)): f += [self._arc(w, 0, 2 * PI, DIM, 1.8, r=1.15)] + self._turn(w, s, c)
  f += self._tags("M", ACCENT_B, "− M", WARN)
  return self._page(f, [("∫ ₍ M ₎  ω", ACCENT_B), ("∫ ₍ −M ₎  ω   =   − ∫ ₍ M ₎  ω", WARN)],
   ("k 次配 k 維", "degree k goes with dimension k"),
   ("整理一下：先選方向，最高次的形式就能積分。次數低的形式，先拉回到曲線或曲面上，再積分。方向反過來，答案就變號",
    "to sum up: choose an orientation, and forms of top degree integrate. Lower degrees are pulled back to curves or surfaces. Reversal flips the sign",
    "沿著曲線積 d f，只剩下兩個端點。高維也有這種事嗎？那要先把 d 推廣到所有次數，這是下一集",
    "along a curve, d f leaves only the two end points. Is there something like it in higher dimensions? First we extend d to all degrees: next time"),
   rows=[("k   =   0      :      f ( x )", DIM), ("k   =   1      :      ∫ ₍ C ₎  ω", ACCENT_B), ("k   =   2      :      ∫ ₍ S ₎  ω", ACCENT_B), ("k   =   n      :      ∫ ₍ M ₎  ω", ACCENT_A)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE128ZH, AdvCalcE128EN = make(AdvCalcE128Base, "128", prefix="AdvCalcE")

"""advcalc E108 -- chapter 9, section 4, first half (book pp. 373 - 374 middle).

Curves through a point, the operator D_phi, tangent curves, tangent vectors as
classes, their coordinates in a chart, the transition law (4.3), the tangent
space T_x(M).

The running example is ours: the unit sphere at p = (2/3, 2/3, 1/3) with the
two stereographic charts of E105, everything rational. On p. 374 the book
drops a pair of parentheses, (beta o alpha^-1) o (alpha o phi)'(0) for
((beta o alpha^-1) o (alpha o phi))'(0); script notes only.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, frac, mat, ms, tab, vec
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
LX, RX, HW = FIG[0] - 0.84, FIG[0] + 0.84, 1.45

P = (Q(2, 3), Q(2, 3), Q(1, 3))
E = (Q(1, 3), Q(-2, 3), Q(2, 3))
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
assert dot(P, P) == dot(E, E) == 1 and dot(P, E) == 0
CUR = lambda t, k=1: tuple(float(p) * math.cos(k * t) + float(e) * math.sin(k * t) for p, e in zip(P, E))
LIN = lambda t: (lambda v: tuple(c / math.sqrt(dot(v, v)) for c in v))(tuple(float(p) + t * float(e) for p, e in zip(P, E)))
DIF = [(h, *[(a - float(b)) / h for a, b in zip(CUR(h), P)]) for h in (0.1, 0.01, 0.001)]
for c in (CUR, LIN):
 assert all(abs((a - b) / 2e-5 - float(e)) < 1e-8 for a, b, e in zip(c(1e-5), c(-1e-5), E))

# ── the operator on five functions, by the rules (4.1), (4.2) ───────
FUN = [("x", P[0], E[0]), ("y", P[1], E[1]), ("z", P[2], E[2]), ("x z", P[0] * P[2], P[0] * E[2] + P[2] * E[0]), ("x ² + y ² + z ²", dot(P, P), 2 * dot(P, E))]
num = lambda f: (f(CUR(1e-5)) - f(CUR(-1e-5))) / 2e-5
assert abs(num(lambda p: p[0] * p[2]) - 5 / 9) < 1e-8 and FUN[3][2] == Q(5, 9) and FUN[4][2] == 0

# ── the two charts ──────────────────────────────────────────────────
C1 = lambda p: (p[0] / (1 + p[2]), p[1] / (1 + p[2]))
C2 = lambda p: (p[0] / (1 - p[2]), p[1] / (1 - p[2]))
D1 = lambda p, v: tuple(v[k] / (1 + p[2]) - p[k] * v[2] / (1 + p[2]) ** 2 for k in (0, 1))
D2 = lambda p, v: tuple(v[k] / (1 - p[2]) + p[k] * v[2] / (1 - p[2]) ** 2 for k in (0, 1))
Y, XA, XB = C1(P), D1(P, E), D2(P, E)
assert Y == (Q(1, 2), Q(1, 2)) and C2(P) == (1, 1) and XA == (0, Q(-3, 4)) and XB == (Q(3, 2), 0)


def lift(y):
 """The inverse of the first chart and its derivative, a 3 x 2 matrix."""
 s = 1 + y[0] ** 2 + y[1] ** 2
 pt = (2 * y[0] / s, 2 * y[1] / s, 2 / s - 1)
 m = tuple(tuple((2 / s if i == j else 0) - 4 * y[i] * y[j] / s ** 2 for j in (0, 1)) for i in (0, 1))
 return pt, m + (tuple(-4 * y[j] / s ** 2 for j in (0, 1)),)


def J(y):
 n = y[0] ** 2 + y[1] ** 2
 return tuple(tuple(((n if i == j else 0) - 2 * y[i] * y[j]) / n ** 2 for j in (0, 1)) for i in (0, 1))


PT, G = lift(Y); assert PT == P and mat(G, XA) == E
JP = J(Y); assert JP == ((0, -2), (-2, 0)) and mat(JP, XA) == XB
GRD = [(s, G[k], dot(G[k], XA), E[k]) for k, s in enumerate("xyz")]; assert all(a == b for _, _, a, b in GRD)
VS = [(Q(1), Q(0)), (Q(0), Q(1)), (Q(1), Q(-1)), XA]
INV = [(v, mat(G, v)) for v in VS]; assert all(dot(w, P) == 0 and D1(P, w) == v for v, w in INV)
TRN = [(v, mat(JP, v), D2(P, mat(G, v))) for v in VS]; assert all(a == b for _, a, b in TRN)
SCL = []
for y in ((Q(1, 2), Q(1, 2)), (Q(1, 2), Q(0)), (Q(1), Q(0)), (Q(1), Q(1))):
 n = y[0] ** 2 + y[1] ** 2; w = mat(J(y), (Q(1), Q(0))); assert dot(w, w) == 1 / n ** 2
 SCL.append((y, n, 1 / n))
ETA = (Q(1, 2), Q(0)); add = lambda a, b: tuple(x + y for x, y in zip(a, b))
LINR = [("ξ", XA), ("η", ETA), ("ξ + η", add(XA, ETA)), ("2 ξ − η", tuple(2 * a - b for a, b in zip(XA, ETA)))]
LINR = [(s, v, mat(JP, v)) for s, v in LINR]
assert LINR[2][2] == add(LINR[0][2], LINR[1][2]) and LINR[3][2] == tuple(2 * a - b for a, b in zip(LINR[0][2], LINR[1][2]))
FLIP = lambda y: tuple(c / (y[0] ** 2 + y[1] ** 2) for c in y)
YQ = (Q(1), Q(0)); SA = add(Y, YQ); SB = add(FLIP(Y), FLIP(YQ)); assert FLIP(SA) != SB


class AdvCalcE108Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 108

 MODE_LABEL = {
  0: {"zh": "從通過一點的曲線開始", "en": "start from curves through a point"},
  1: {"zh": "沿著曲線微分函數", "en": "differentiate functions along a curve"},
  2: {"zh": "線性與乘法規則", "en": "linearity and the product rule"},
  3: {"zh": "什麼叫兩條曲線相切", "en": "when two curves are tangent"},
  4: {"zh": "切向量：一整類曲線", "en": "a tangent vector is a class of curves"},
  5: {"zh": "在座標卡上，它是一個向量", "en": "in a chart it is a vector"},
  6: {"zh": "每個向量都做得到", "en": "every vector occurs"},
  7: {"zh": "(4.3)：換卡要乘上導數", "en": "(4.3): changing charts"},
  8: {"zh": "數字會變，長度也會變", "en": "the numbers change, and the lengths"},
  9: {"zh": "切向量可以相加", "en": "tangent vectors can be added"},
  10: {"zh": "切空間", "en": "the tangent space"},
 }

 # the sphere seen from a corner: x right-down, y right-up, z up
 def _see(self, w, p):
  x, y, z = map(float, p); return self._pt(w, (y - x) * 0.80, z * 0.86 - (x + y) * 0.36)

 def _globe(self):
  w = self._fig(-1.12, -1.12, 1.12, 1.12, h=1.72); f = [self._arc(w, 0, 2 * PI, DIM, 2.2)]
  f.append(self._curve([self._see(w, (math.cos(t), math.sin(t), 0)) for t in [-PI / 4 + PI * k / 40 for k in range(41)]], DIM, sw=1.4))
  return w, f

 def _pic(self, w, c, a, b, col, sw=2.8, n=40):
  return self._curve([self._see(w, c(a + (b - a) * k / n)) for k in range(n + 1)], col, sw=sw)

 def _b0(self):
  w, f = self._globe(); f += [self._pic(w, CUR, -0.75, 0.75, ACCENT_A), self._dot(self._see(w, P), WARN, 0.065), self._top("M   =   S ²", DIM, w=1.2)]
  f += [self._sym(self._see(w, P)[1] + 0.16, "p", WARN, 16, x=self._see(w, P)[0] + 0.22, w=0.3)]
  return self._page(f, [("φ   :   I   →   M", ACCENT_A), ("φ ( 0 )   =   p", WARN)],
   ("流形上還沒有箭頭，只有曲線", "no arrows yet on M, only curves"),
   ("這一節要在流形的每一點，放一個最貼近它的向量空間。流形只是集合，所以從曲線下手",
    "this section attaches to each point of a manifold the vector space nearest to it; M is only a set, so we use curves",
    "全集用同一個例子：單位球面上的一點 p，與通過它的一條大圓。數字是我們挑的，全是分數",
    "one example runs through the episode: a point p of the unit sphere and a great circle through it (our numbers)"),
   rows=[("p   =   " + vec(P), WARN), ("e   =   " + vec(E), ACCENT_B), ("φ ( t )   =   p  cos t   +   e  sin t", ACCENT_A), ("| φ ( t ) |   =   1", INK)])

 def _b1(self):
  at = self._graph(-0.8, 0.8, -0.5, 1.15)
  f = [self._axis(at, -0.8, 0.8), self._curve([at(0, -0.45), at(0, 1.1)], DIM, sw=1.4)]
  for k, c in enumerate((ACCENT_A, ACCENT_C, ACCENT_B)):
   f += [self._plot(at, lambda t, k=k: CUR(t)[k], -0.8, 0.8, c, 2.4), self._dot(at(0, float(P[k])), c, 0.045)]
  f.append(self._top("f ( φ ( t ) )", INK, w=1.2))
  return self._page(f, [("f   =   x", ACCENT_A), ("f   =   y", ACCENT_C), ("f   =   z", ACCENT_B)],
   ("差商走向三分之一與三分之二", "tending to thirds"),
   ("把函數沿著曲線拉回來，就變成時間的函數；在時間零微分，得到一個數，叫作 D",
    "pull a function back along the curve and it becomes a function of time; its derivative at time zero is the number D",
    "每個函數配一個數，所以曲線給出一個作用在函數上的運算。表中是越來越短的時間裡的平均變化",
    "one number per function, so a curve gives an operator on functions; the table shows average change over shorter times"),
   grid=(("t", "x", "y", "z"), tab([(ms(h, ".3f"), ms(a, ".5f"), ms(b, ".5f"), ms(c, ".5f")) for h, a, b, c in DIF]) + [(("0", *map(frac, E)), ACCENT_A)]))

 def _b2(self):
  x, y = FIG[0] - 0.95, -0.78; a, b, da, db = 1.25, 0.95, 0.42, 0.40
  f = [self._curve([[x, y, 0], [x + a, y, 0], [x + a, y + b, 0], [x, y + b, 0], [x, y, 0]], INK, sw=2.4)]
  f += [self._curve([[x + a, y, 0], [x + a + da, y, 0], [x + a + da, y + b, 0], [x + a, y + b, 0]], ACCENT_A, sw=2.4), self._curve([[x, y + b, 0], [x, y + b + db, 0], [x + a, y + b + db, 0], [x + a, y + b, 0]], ACCENT_B, sw=2.4)]
  f += [self._sym(y + b / 2, "f g", INK, 17, x=x + a / 2, w=0.6), self._sym(y + b / 2, "g  D f", ACCENT_A, 14, x=x + a + da + 0.36, w=0.6), self._sym(y + b + db / 2, "f  D g", ACCENT_B, 14, x=x + a / 2, w=0.7), self._top("D ( f g )", INK, w=1.0)]
  return self._page(f, [("x z   :   2/3 · 2/3  +  1/3 · 1/3", ACCENT_A), ("=   5 / 9", ACCENT_A)],
   ("在球面上恆為一的函數，結果是零", "a function constant on M gives zero"),
   ("這個運算是線性的，而且滿足乘法規則：乘積的變化，等於各動一個的兩份加起來",
    "the operator is linear and obeys the product rule: a product changes by the sum of moving one factor at a time",
    "平方和在球面上永遠是一，所以算出來是零。只要知道 x、y、z 的三個數，其他函數都推得出來",
    "the sum of squares is one on the sphere, so its value is zero; the numbers for x, y and z determine the rest"),
   grid=(("f", "f ( p )", "D f"), [((s, frac(a), frac(b)), WARN if s == "x z" else ACCENT_B) for s, a, b in FUN]))

 def _b3(self):
  w, f = self._globe(); f += [self._pic(w, CUR, -0.75, 0.75, ACCENT_A, 5.0), self._pic(w, lambda t: self._bend(t), -0.62, 0.62, ACCENT_B, 2.6), self._dot(self._see(w, P), WARN, 0.065), self._top("φ   ,   χ", INK, w=1.0)]
  d = [(a - b) / 2e-4 for a, b in zip(self._bend(1e-4), self._bend(-1e-4))]
  assert all(abs(a - float(e)) < 1e-6 for a, e in zip(d, E))
  return self._page(f, [("φ   ∼   χ", ACCENT_A), ("ω ( t )   =   φ ( 2 t )", WARN), ("ω   ≁   φ", WARN)],
   ("路線相同，快慢不同也不算", "same path at another speed: not tangent"),
   ("兩條曲線對每一個函數都給出相同的數，就說它們在這一點相切，書上用波浪號表示",
    "two curves are tangent at the point if they give the same number for every function; the book writes a tilde",
    "藍線彎向別處，但在 p 的三個數相同，所以相切。大圓跑快一倍，數字全部加倍，就不相切",
    "the blue curve bends away, yet its numbers at p agree: tangent. The great circle at double speed doubles them: not"),
   grid=(("", "D x", "D y", "D z"), [(("φ", *map(frac, E)), ACCENT_A), (("χ", *map(frac, E)), ACCENT_B), (("ω", *[frac(2 * e) for e in E]), WARN)]))

 def _bend(self, t):
  n = [float(P[1] * E[2] - P[2] * E[1]), float(P[2] * E[0] - P[0] * E[2]), float(P[0] * E[1] - P[1] * E[0])]
  v = [a + 0.9 * t * t * b for a, b in zip(CUR(t), n)]; r = math.sqrt(dot(v, v)); return tuple(c / r for c in v)

 def _b4(self):
  w = self._fig(-1.6, -0.9, 1.6, 0.9, h=1.72); f = []
  for k, c in ((-0.55, ACCENT_B), (-0.25, ACCENT_B), (0.0, ACCENT_A), (0.25, ACCENT_B), (0.55, ACCENT_B)):
   f.append(self._path(w, [(t, 0.35 * t + k * t * t) for t in [-1.1 + 2.2 * j / 40 for j in range(41)]], c, 2.2))
  f += self._vec(w, (0, 0), (0.95, 0.3325), WARN, 3.6, 0.14) + [self._dot(self._pt(w, 0, 0), WARN, 0.07), self._top("ξ", WARN, w=0.5)]
  return self._page(f, [("ξ   =   [ φ ]", WARN), ("ξ ( f )   =   D f", ACCENT_A)],
   ("用什麼曲線代表它都一樣", "any curve in the class will do"),
   ("把互相相切的曲線收成一類，這一類就叫作一個切向量。它不是箭頭，是一群曲線的共同方向與快慢",
    "collect all curves tangent to each other into one class: that class is a tangent vector, their shared direction and speed",
    "切向量也作用在函數上，一樣是線性的，一樣滿足乘法規則：這是 (4.1) 與 (4.2)",
    "a tangent vector acts on functions too, linearly and with the product rule: these are (4.1) and (4.2)"),
   rows=[("ξ ( a f + b g )   =   a  ξ ( f )   +   b  ξ ( g )", ACCENT_A), ("ξ ( f g )   =   f ( p )  ξ ( g )   +   g ( p )  ξ ( f )", ACCENT_B), ("ξ ( 1 )   =   0", INK)])

 def _b5(self):
  w = self._fig(-0.25, -0.35, 1.45, 0.95, h=1.72); f = [self._seg(w, (-0.25, 0), (1.45, 0), DIM, 1.6), self._seg(w, (0, -0.35), (0, 0.95), DIM, 1.6)]
  f += [self._path(w, [C1(CUR(-0.55 + 1.35 * k / 50)) for k in range(51)], ACCENT_A)] + self._vec(w, Y, XA, WARN, 3.0) + [self._dot(self._pt(w, *Y), WARN), self._top("α ∘ φ", ACCENT_A, w=0.9)]
  return self._page(f, [("α   =   ( x , y ) / ( 1 + z )", INK), ("α ( p )   =   " + vec(Y), INK), ("ξ ₍ α ₎   =   " + vec(XA), WARN)],
   ("用卡算的，跟沿曲線算的相同", "the chart gives the same numbers"),
   ("透過座標卡，曲線變成平面上的曲線，在時間零有真正的速度。兩條曲線相切，恰好就是速度相同",
    "through a chart the curve is a plane curve with a real velocity at time zero; curves are tangent exactly when these agree",
    "函數也搬到卡上，用普通的偏導數乘上這個速度，得到的正是前面的三個數",
    "move the function to the chart as well: its partial derivatives applied to this velocity give the earlier numbers"),
   grid=(("f", "( ∂ ₁ F , ∂ ₂ F )", "d F ( ξ ₍ α ₎ )", "D f"), tab([(s, vec(g), frac(a), frac(b)) for s, g, a, b in GRD])))

 def _b6(self):
  w = self._fig(-0.6, -0.55, 1.75, 1.6, h=1.72); f = [self._seg(w, (-0.6, 0), (1.75, 0), DIM, 1.6), self._seg(w, (0, -0.55), (0, 1.6), DIM, 1.6)]
  for v, c in zip(VS, (ACCENT_A, ACCENT_B, ACCENT_C, WARN)): f += self._vec(w, Y, v, c, 2.6)
  f += [self._dot(self._pt(w, *Y), INK), self._top("α ( p )  +  t v", ACCENT_A, w=1.4)]
  return self._page(f, [("α ∘ φ   =   α ( p ) + t v", ACCENT_A), ("( α ∘ φ ) ′ ( 0 )   =   v", WARN)],
   ("每一個都垂直於 p", "each is perpendicular to p"),
   ("反過來，卡上任何一個向量 v，都是某個切向量：在卡上沿著 v 走直線，再搬回流形",
    "conversely any vector v in the chart comes from a tangent vector: walk straight along v in the chart and carry it back",
    "右欄是搬回球面之後，x、y、z 的變化速度。所以選了一張卡，就能把所有切向量跟 V 一一對應",
    "on the right, how fast x, y and z change back on the sphere. So a chart matches all tangent vectors with V"),
   grid=(("v", "( D x , D y , D z )"), tab([(vec(v), vec(u)) for v, u in INV])), w=2.4)

 def _b7(self):
  p, r = self._fig(-0.35, -0.5, 1.7, 1.55, cx=LX, w=HW, h=1.45), self._fig(-1.3, -1.3, 2.8, 2.8, cx=RX, w=HW, h=1.45); f = []
  for w, o, m in ((p, Y, None), (r, C2(P), JP)):
   lo, hi = (-0.35, 1.7) if m is None else (-1.3, 2.8)
   f += [self._seg(w, (lo, 0), (hi, 0), DIM, 1.4), self._seg(w, (0, lo if m else -0.5), (0, hi if m else 1.55), DIM, 1.4)]
   for v, c in ((VS[0], ACCENT_A), (VS[1], ACCENT_B), (XA, WARN)): f += self._vec(w, o, v if m is None else mat(m, v), c, 2.6, 0.09)
   f.append(self._dot(self._pt(w, *o), INK, 0.045))
  f += [self._top("α", ACCENT_A, x=LX, w=0.5), self._top("β", ACCENT_B, x=RX, w=0.5)]
  return self._page(f, [("β   =   ( x , y ) / ( 1 − z )", INK), ("J   =   ( 0 , − 2 ;  − 2 , 0 )", WARN)],
   ("乘矩陣，等於直接用另一張卡算", "the matrix agrees with the direct count"),
   ("換另一張卡，同一個切向量會變成另一組數字，換法是乘上轉換函數的導數矩陣，這是 (4.3)",
    "in another chart the same tangent vector has other numbers, obtained by the derivative of the transition function: (4.3)",
    "函數換卡只換座標；切向量換卡，還要多乘一個矩陣。這就是前一集預告過的差別",
    "a function only changes its coordinate; a tangent vector is multiplied by a matrix too, the difference announced before"),
   grid=(("ξ ₍ α ₎", "J  ξ ₍ α ₎", "ξ ₍ β ₎"), tab([(vec(v), vec(a), vec(b)) for v, a, b in TRN])))

 def _b8(self):
  at = self._graph(0.3, 2.2, -0.3, 4.6)
  f = [self._axis(at, 0.3, 2.2), self._plot(at, lambda n: 1 / n, 0.3, 2.2, ACCENT_A)]
  f += [self._dot(at(float(n), float(s)), WARN if k == 0 else ACCENT_B) for k, (_, n, s) in enumerate(SCL) if float(n) >= 0.3]
  f.append(self._top("1 / ‖ y ‖ ²", ACCENT_A, w=1.1))
  return self._page(f, [("‖ ξ ₍ α ₎ ‖   =   3 / 4", ACCENT_A), ("‖ ξ ₍ β ₎ ‖   =   3 / 2", ACCENT_B)],
   ("倍率跟著點走，只有赤道是一", "the factor varies, one on the equator"),
   ("在第一張卡上量，長度是四分之三；在第二張卡上量，是二分之三。同一個切向量，兩個長度",
    "measured in the first chart its length is three quarters, in the second three halves: one tangent vector, two lengths",
    "所以流形上的切向量還沒有長度可言。要談長度，得另外給一個度量，那是這一章最後一節的事",
    "so a tangent vector on a manifold has no length as yet; that needs a metric, the subject of the chapter's last section"),
   grid=(("y   =   α", "‖ y ‖ ²", "‖ ξ ₍ β ₎ ‖ / ‖ ξ ₍ α ₎ ‖"), tab([(vec(y), frac(n), frac(s)) for y, n, s in SCL])), w=1.7)

 def _b9(self):
  w = self._fig(-0.35, -0.95, 1.15, 0.35, h=1.72); a, b = XA, ETA; c = add(a, b); f = []
  f += self._vec(w, (0, 0), a, ACCENT_A, 3.0) + self._vec(w, (0, 0), b, ACCENT_B, 3.0) + self._vec(w, (0, 0), c, WARN, 3.0) + [self._seg(w, a, c, DIM, 1.6), self._seg(w, b, c, DIM, 1.6), self._dot(self._pt(w, 0, 0), INK), self._top("ζ   =   ξ + η", WARN, w=1.4)]
  return self._page(f, [("ξ", ACCENT_A), ("η", ACCENT_B), ("ζ ₍ α ₎   =   ξ ₍ α ₎ + η ₍ α ₎", WARN)],
   ("兩張卡加出同一個切向量", "both charts give the same sum"),
   ("曲線不能相加，切向量可以：在卡上把數字相加，再看它是哪一個切向量",
    "curves cannot be added but tangent vectors can: add their numbers in a chart and see which tangent vector results",
    "換一張卡來加，答案相同，因為換卡是乘矩陣，而乘矩陣保持加法。所以這個加法跟卡無關",
    "another chart gives the same answer, since changing charts is a matrix, and matrices respect sums"),
   grid=(("", "α", "β"), [((s, vec(a), vec(b)), WARN if "+" in s else ACCENT_B) for s, a, b in LINR]))

 def _b10(self):
  w, f = self._globe()
  c = [self._see(w, tuple(float(p) + 0.62 * (a * float(e) + b * n) for p, e, n in zip(P, E, self._nrm()))) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1), (1, 1))]
  f += [self._curve(c, ACCENT_A, sw=2.6)] + self._arrow(self._see(w, P), self._see(w, tuple(float(p) + 0.6 * float(e) for p, e in zip(P, E))), WARN, 2.8) + [self._dot(self._see(w, P), INK), self._top("T ₍ p ₎ ( M )", ACCENT_A, w=1.1)]
  return self._page(f, [("T ₍ p ₎ ( M )   ≅   V", ACCENT_A), ("α ( p ) + α ( q )", WARN), ("ξ ₍ α ₎ + η ₍ α ₎", ACCENT_B)],
   ("點加出來兩個答案，向量只有一個", "points disagree, vectors agree"),
   ("一點上所有的切向量，合成一個向量空間，叫作切空間。每一點有自己的一個，不能互相混用",
    "all tangent vectors at a point form a vector space, the tangent space; each point has its own, not to be mixed",
    "點就不能這樣相加：在兩張卡上加，會得到球面上不同的點。下一集看映射怎麼搬動切向量",
    "points cannot be added like this: two charts give different points. Next, how a map carries tangent vectors"),
   grid=(("", "α", "β", "α   →   β"), [(("p + q", vec(SA), vec(SB), vec(FLIP(SA))), WARN), (("ξ + η", vec(LINR[2][1]), vec(LINR[2][2]), vec(mat(JP, LINR[2][1]))), ACCENT_B)]), xs=(1.15, 2.50, 4.10, 5.58))

 def _nrm(self):
  return [float(P[1] * E[2] - P[2] * E[1]), float(P[2] * E[0] - P[0] * E[2]), float(P[0] * E[1] - P[1] * E[0])]

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE108ZH, AdvCalcE108EN = make(AdvCalcE108Base, "108", prefix="AdvCalcE")

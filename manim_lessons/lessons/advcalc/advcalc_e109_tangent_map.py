"""advcalc E109 -- chapter 9, section 4, second half (book pp. 374 lower - 376 middle).

The tangent map psi_*, its matrix in charts, linearity, the chain rule (4.4),
tangent spaces of open subsets of V, the tangent plane of an embedded surface,
functions as maps (4.5), and the duality with the pullback (4.6).

The running example is ours: psi(u, v) = (u^2 - v^2, 2uv) at p = (1, 1/2). On
p. 375 the book passes the tangent plane "through x" where psi(x) is meant, and
p. 376 prints T_{*x}(M) for T_x(M); script notes only.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, det2, frac, mat, ms, mul, tab, vec
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
LX, RX, HW = FIG[0] - 0.84, FIG[0] + 0.84, 1.45

SQ = lambda p: (p[0] ** 2 - p[1] ** 2, 2 * p[0] * p[1])
JS = lambda p: ((2 * p[0], -2 * p[1]), (2 * p[1], 2 * p[0]))
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
sc = lambda k, a: tuple(k * x for x in a)
P, E1, E2 = (Q(1), Q(1, 2)), (Q(1), Q(0)), (Q(0), Q(1))
R, JP = SQ(P), JS(P)
assert R == (Q(3, 4), 1) and JP == ((2, -1), (1, 2)) and det2(JP) == 5

# ── beats 0, 1: difference quotients along a line and along a parabola ─
LINE = lambda t: add(P, (t, 0))
PARA = lambda t: add(P, (t, t * t))
QUO = [(h, sc(1 / h, sub(SQ(LINE(h)), R)), sc(1 / h, sub(SQ(PARA(h)), R))) for h in (Q(1, 10), Q(1, 100), Q(1, 1000))]
assert mat(JP, E1) == (2, 1)

VS = [E1, E2, (Q(1), Q(1)), (Q(2), Q(-1))]
MATT = [(v, mat(JP, v), sc(Q(10 ** 6), sub(SQ(add(P, sc(Q(1, 10 ** 6), v))), R))) for v in VS]
assert all(max(abs(a - b) for a, b in zip(x, y)) < Q(1, 10 ** 4) for _, x, y in MATT)

# ── beat 3: how far the map is from its linear part on a small square ─
ERR = []
for e in (Q(1, 2), Q(1, 4), Q(1, 8)):
 v = sc(e, (Q(1), Q(1))); d = sub(sub(SQ(add(P, v)), R), mat(JP, v)); assert d == (0, 2 * e * e)
 ERR.append((e, sub(SQ(add(P, v)), R), mat(JP, v), d[1] / e))

# ── beat 4: the chain rule, and the matrix taken at the wrong point ──
JR = JS(R); JJ = mul(JR, JP); c3 = complex(1, .5) ** 3 * 4
assert abs(float(JJ[0][0]) - c3.real) < 1e-12 and abs(float(JJ[1][0]) - c3.imag) < 1e-12
CHA = [(v, mat(JP, v), mat(JR, mat(JP, v)), mat(JP, mat(JP, v))) for v in VS[:3]]
assert all(a[2] == mat(JJ, a[0]) != a[3] for a in CHA)

# ── beat 6: the sphere at (2/3, 2/3, 1/3) ───────────────────────────
def lift(y):
 s = 1 + y[0] ** 2 + y[1] ** 2
 m = tuple(tuple((2 / s if i == j else 0) - 4 * y[i] * y[j] / s ** 2 for j in (0, 1)) for i in (0, 1))
 return (2 * y[0] / s, 2 * y[1] / s, 2 / s - 1), m + (tuple(-4 * y[j] / s ** 2 for j in (0, 1)),)


N, G = lift((Q(1, 2), Q(1, 2)))
TAN = [(v, mat(G, v), dot(mat(G, v), N)) for v in (E1, E2, (Q(1), Q(1)), (Q(1), Q(-1)))]; assert all(r[2] == 0 for r in TAN)

# ── beat 7: one tangent vector, d theta = 1, in two pictures ────────
PIC = [((c, s), (-s, c), (-2 * s, c)) for c, s in ((Q(1), Q(0)), (Q(4, 5), Q(3, 5)), (Q(3, 5), Q(4, 5)), (Q(0), Q(1)))]

# ── beats 8, 9 ──────────────────────────────────────────────────────
XI = (Q(2), Q(1))
FN = [("u", (Q(1), Q(0)), lambda p: p[0]), ("v", (Q(0), Q(1)), lambda p: p[1]), ("u v", (P[1], P[0]), lambda p: p[0] * p[1]), ("u ² + v ²", (2 * P[0], 2 * P[1]), lambda p: dot(p, p))]
FUN = []
for s, g, f in FN:
 h = Q(1, 10 ** 4); d = (f(add(P, sc(h, XI))) - f(sub(P, sc(h, XI)))) / (2 * h); assert d == dot(g, XI)
 FUN.append((s, g, dot(g, XI), d))
W = mat(JP, E1)
FM = [("X", "u ² − v ²", lambda p: p[0]), ("Y", "2 u v", lambda p: p[1]), ("X Y", "2 u v ( u ² − v ² )", lambda p: p[0] * p[1]), ("X ² + Y ²", "( u ² + v ² ) ²", lambda p: dot(p, p))]
DUA = []
for s, pb, f in FM:
 h = Q(1, 10 ** 6)
 a = (f(SQ(add(P, sc(h, E1)))) - f(SQ(sub(P, sc(h, E1))))) / (2 * h); b = (f(add(R, sc(h, W))) - f(sub(R, sc(h, W)))) / (2 * h)
 a, b = a.limit_denominator(100), b.limit_denominator(100); assert a == b
 DUA.append((s, pb, a, b))
assert [r[2] for r in DUA] == [2, 1, Q(11, 4), 5]

# ── beat 10: the same map in polar charts, (r, th) -> (r^2, 2 th) ───
POL = []
for p, r in (((Q(1), Q(0)), Q(1)), ((Q(3), Q(4)), Q(5)), ((Q(6, 5), Q(8, 5)), Q(2)), ((Q(0), Q(1, 2)), Q(1, 2))):
 assert dot(p, p) == r * r and det2(JS(p)) == 4 * r * r
 POL.append((p, det2(JS(p)), (2 * r, 2), 4 * r))


class AdvCalcE109Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 109

 MODE_LABEL = {
  0: {"zh": "映射把曲線送過去", "en": "a map carries curves along"},
  1: {"zh": "相切的，送過去還是相切", "en": "tangent curves stay tangent"},
  2: {"zh": "用座標算：乘一個矩陣", "en": "in coordinates: a matrix"},
  3: {"zh": "切映射是線性的", "en": "the tangent map is linear"},
  4: {"zh": "(4.4)：連鎖律", "en": "(4.4): the chain rule"},
  5: {"zh": "平坦的空間：箭頭畫在點上", "en": "flat space: arrows drawn at points"},
  6: {"zh": "曲面的切平面", "en": "the tangent plane of a surface"},
  7: {"zh": "箭頭只是圖，不是切向量本身", "en": "the arrow is only a picture"},
  8: {"zh": "(4.5)：函數也是映射", "en": "(4.5): a function is a map too"},
  9: {"zh": "(4.6)：往前推與往回拉", "en": "(4.6): push forward, pull back"},
  10: {"zh": "它就是微分，只看你用什麼卡", "en": "it is the differential, seen in charts"},
 }

 def _two(self, r=((0.2, -0.3), (2.0, 1.5)), s=((-1.2, -0.4), (3.0, 3.0))):
  return self._fig(*r[0], *r[1], cx=LX, w=HW, h=1.45), self._fig(*s[0], *s[1], cx=RX, w=HW, h=1.45)

 def _over(self, s="ψ", col=INK):
  return self._arrow((LX + 0.55, 0.88), (RX - 0.55, 0.88), col, 2.0) + [self._sym(TOP_Y, s, col, 16, x=FIG[0], w=0.5)]

 def _b0(self):
  w, z = self._two(); g = [k / 30 for k in range(-20, 21)]
  f = [self._path(w, [LINE(t) for t in g], ACCENT_A), self._path(z, [SQ(LINE(t)) for t in g], ACCENT_B), self._dot(self._pt(w, *P), WARN), self._dot(self._pt(z, *R), WARN)] + self._over()
  f += [self._sym(-0.78, "φ", ACCENT_A, 16, x=LX, w=0.4), self._sym(-0.78, "ψ ∘ φ", ACCENT_B, 16, x=RX, w=0.9)]
  return self._page(f, [("ψ   =   ( u ² − v ² , 2 u v )", INK), ("p   =   " + vec(P), WARN), ("ψ ( p )   =   " + vec(R), WARN)],
   ("像的速度走向 ( 2 , 1 )", "the image velocity tends to (2, 1)"),
   ("切向量是一類曲線。映射把曲線送到另一個流形上，切向量就跟著送過去，記作 ψ 加一顆星",
    "a tangent vector is a class of curves; a map carries curves to the other manifold, and the vector goes along, marked by a star",
    "例子是平面到平面：曲線水平地通過 p，送過去之後，在 ψ(p) 有自己的速度。例子是我們取的",
    "the example maps a plane to a plane: a level line through p gets a new velocity at ψ(p) (our example)"),
   grid=(("h", "( ψ ( φ ( h ) ) − ψ ( p ) ) / h"), tab([(frac(h), "( " + " , ".join(ms(c, ".4f") for c in a) + " )") for h, a, _ in QUO]) + [(("0", vec(W)), ACCENT_A)]), w=2.6)

 def _b1(self):
  w, z = self._two(); g = [k / 30 for k in range(-20, 21)]
  f = [self._path(w, [LINE(t) for t in g], ACCENT_A), self._path(w, [PARA(t) for t in g], ACCENT_C), self._path(z, [SQ(LINE(t)) for t in g], ACCENT_A), self._path(z, [SQ(PARA(t)) for t in g], ACCENT_C), self._dot(self._pt(w, *P), WARN), self._dot(self._pt(z, *R), WARN)] + self._over()
  return self._page(f, [("φ   ∼   χ", INK), ("ψ ∘ φ   ∼   ψ ∘ χ", WARN)],
   ("兩欄走向同一個向量", "both columns tend to one vector"),
   ("換另一條相切的曲線來代表，答案會不會變？不會：兩條相切的曲線，送過去還是相切",
    "would another tangent curve give another answer? No: two curves that are tangent stay tangent after the map",
    "直線與拋物線在 p 相切。送過去的兩條不同，速度卻走向同一個，所以切映射的定義沒有歧義",
    "a line and a parabola touch at p; their images differ, but the velocities tend to the same one, so all is well defined"),
   grid=(("h", "φ", "χ"), tab([(frac(h), *["( " + " , ".join(ms(c, ".3f") for c in a) + " )" for a in (x, y)]) for h, x, y in QUO]) + [(("0", vec(W), vec(W)), ACCENT_A)]), xs=(1.25, 2.95, 4.95), w=1.8)

 def _b2(self):
  w, z = self._two(((-0.2, -0.75), (3.2, 1.8)), ((-0.6, -0.3), (6.0, 4.3))); f = self._over("ψ ₍ * ₎")
  for v, c in zip(VS, (ACCENT_A, ACCENT_B, ACCENT_C, WARN)): f += self._vec(w, P, v, c, 2.6, 0.09) + self._vec(z, R, mat(JP, v), c, 2.6, 0.09)
  f += [self._dot(self._pt(w, *P), INK, 0.045), self._dot(self._pt(z, *R), INK, 0.045)]
  return self._page(f, [("J   =   ( 2 u , − 2 v ;  2 v , 2 u )", INK), ("J ( p )   =   ( 2 , − 1 ;  1 , 2 )", WARN)],
   ("右欄直接量位移，跟矩陣相同", "measured directly, it matches"),
   ("兩邊各取一張卡，切映射就變成一個矩陣：映射在卡上的導數，乘上切向量的數字",
    "take a chart on each side and the tangent map is a matrix: the derivative of the map in charts, times the numbers of the vector",
    "這跟換卡的公式 (4.3) 是同一件事，換卡只是把同一點，用另一張卡再看一次",
    "it is the same computation as (4.3): changing charts is the case where the map does nothing and only the chart differs"),
   grid=(("ξ ₍ α ₎", "J  ξ ₍ α ₎", "Δ ψ / h"), tab([(vec(v), vec(a), "( " + " , ".join(ms(c, ".4f") for c in b) + " )") for v, a, b in MATT])), w=1.8)

 def _b3(self):
  w, z = self._two(((0.8, 0.3), (1.8, 1.3)), ((0.0, 0.7), (3.0, 3.7))); e = 0.5; f = self._over("ψ ₍ * ₎")
  sq = [(0, 0), (e, 0), (e, e), (0, e)]; p, r = (1.0, 0.5), (0.75, 1.0); g = [k / 24 for k in range(25)]
  f.append(self._poly(w, [add(p, v) for v in sq], ACCENT_A)); f.append(self._poly(z, [add(r, (2 * a - b, a + 2 * b)) for a, b in sq], ACCENT_B))
  for a, b in zip(sq, sq[1:] + sq[:1]): f.append(self._path(z, [SQ(add(p, (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))) for t in g], ACCENT_A, 2.2))
  f += [self._dot(self._pt(w, *p), WARN), self._dot(self._pt(z, *r), WARN)]
  return self._page(f, [("ψ ( p + ε v )  −  ψ ( p )", ACCENT_A), ("ε  J v", ACCENT_B), ("v   =   ( 1 , 1 )", INK)],
   ("誤差比 ε 小得更快", "the error shrinks faster than ε"),
   ("在卡上它是矩陣，所以切映射是線性的：先加再送，等於先送再加。映射本身可以很彎",
    "in charts it is a matrix, so the tangent map is linear: add then send, or send then add. The map itself may well bend",
    "橘線是小方塊真正的像，藍線是線性的近似。方塊越小，兩者越像，最右欄是誤差除以 ε",
    "orange is the true image of a small square, blue the linear one; smaller squares agree better. The last column is error over ε"),
   grid=(("ε", "Δ ψ", "ε  J v", "| Δ | / ε"), tab([(frac(a), vec(b), vec(c), frac(d)) for a, b, c, d in ERR])), xs=(1.30, 2.75, 4.35, 5.65), w=1.55)

 def _b4(self):
  x = FIG[0]; f = []
  for dx, s, c in ((-1.20, "T ₍ p ₎", ACCENT_A), (0, "T ₍ φ(p) ₎", ACCENT_B), (1.20, "T ₍ ψφ(p) ₎", ACCENT_C)): f.append(self._sbox(x + dx, 0.0, s, c, w=0.72, h=0.46))
  f += self._arrow((x - 0.80, 0), (x - 0.40, 0), INK) + self._arrow((x + 0.40, 0), (x + 0.80, 0), INK) + [self._sym(0.36, "φ ₍ * ₎", INK, 15, x=x - 0.60, w=0.5), self._sym(0.36, "ψ ₍ * ₎", INK, 15, x=x + 0.60, w=0.5)]
  arc = [[x - 1.2 + 2.4 * k / 30, -0.30 - 0.36 * math.sin(PI * k / 30), 0] for k in range(31)]
  f += [self._curve(arc, WARN, sw=2.2), self._curve([[x + 1.05, -0.36, 0], arc[-1], [x + 1.19, -0.46, 0]], WARN, sw=2.2), self._top("( ψ ∘ φ ) ₍ * ₎", WARN, w=1.2)]
  return self._page(f, [("φ = ψ   :   w   ↦   w ²", INK), ("( ψ ∘ φ ) ( w )   =   w ⁴", WARN), ("4 w ³   =   1  +  ( 11 / 2 ) i", INK)],
   ("最右欄用錯了點，答案就錯", "the last column uses the wrong point"),
   ("兩個映射接起來，切映射也跟著接起來，順序不變。普通的連鎖律，就是它在座標上的樣子",
    "for a composite the tangent maps compose in the same order; the ordinary chain rule is this statement in coordinates",
    "要小心的是在哪一點：第二個矩陣要在 φ(p) 取，不是在 p。把平面看成複數，平方兩次就能驗算",
    "mind the point: the second matrix belongs at φ(p), not at p. With complex numbers, squaring twice checks the result"),
   grid=(("ξ", "φ ₍ * ₎ ξ", "ψ ₍ * ₎ φ ₍ * ₎ ξ", "✗"), tab([(vec(v), vec(a), vec(b), vec(c)) for v, a, b, c in CHA])))

 def _b5(self):
  x, y = FIG[0], FIG[1]; f = [self._curve([[x + 1.35 * math.cos(t) + 0.12 * math.cos(2 * t), y + 0.74 * math.sin(t) + 0.08 * math.sin(3 * t), 0] for t in [2 * PI * k / 90 for k in range(91)]], DIM, sw=2.2, maxn=200)]
  for dx, dy, c in ((-0.80, -0.10, ACCENT_A), (0.0, -0.32, ACCENT_B), (0.45, 0.18, ACCENT_C)): f += self._arrow((x + dx, y + dy), (x + dx + 0.50, y + dy + 0.30), c, 2.8) + [self._dot([x + dx, y + dy, 0], c)]
  f.append(self._top("M   ⊂   V", DIM, w=1.0))
  return self._page(f, [("α   =   id", INK), ("T ₍ x ₎ ( M )   ≅   V", ACCENT_A)],
   ("數字一樣，還是不同點的向量", "equal numbers, yet different points"),
   ("如果 M 就是向量空間裡的一塊開集，它有一張特別的卡：什麼都不做，座標就是點自己",
    "if M is itself an open piece of a vector space it has a special chart that does nothing: the point is its own coordinate",
    "這時每一點的切空間，都可以看成整個 V，原點搬到那一點上，切向量就是從那點出發的箭頭",
    "then each tangent space is a copy of V with its origin moved to the point, and tangent vectors are arrows starting there"),
   rows=[("α ( x )   =   x", INK), ("ξ   =   [ x + t v ]    ⟷    v", ACCENT_A), ("T ₍ x ₎ ( M )   ∩   T ₍ y ₎ ( M )   =   ∅      ( x ≠ y )", WARN)])

 def _see(self, w, p):
  x, y, z = map(float, p); return self._pt(w, (y - x) * 0.80, z * 0.86 - (x + y) * 0.36)

 def _b6(self):
  w = self._fig(-1.12, -1.12, 1.12, 1.12, h=1.72); f = [self._arc(w, 0, 2 * PI, DIM, 2.2), self._curve([self._see(w, (math.cos(t), math.sin(t), 0)) for t in [-PI / 4 + PI * k / 40 for k in range(41)]], DIM, sw=1.4)]
  a, b = [[float(c) for c in mat(G, v)] for v in (E1, E2)]; n = [float(c) for c in N]; at = lambda s, t: self._see(w, [n[k] + s * a[k] + t * b[k] for k in range(3)])
  f += [self._curve([at(-.5, -.5), at(.5, -.5), at(.5, .5), at(-.5, .5), at(-.5, -.5)], ACCENT_B, sw=2.4)] + self._arrow(at(0, 0), at(.62, 0), ACCENT_A, 2.6) + self._arrow(at(0, 0), at(0, .62), WARN, 2.6) + [self._dot(at(0, 0), INK), self._top("ψ ( M )   =   S ²", DIM, w=1.4)]
  return self._page(f, [("y   =   ( 1 / 2 , 1 / 2 )", INK), ("n   =   " + vec(N), INK)],
   ("都垂直於半徑，所以在切平面上", "all perpendicular to the radius"),
   ("把流形放進一個向量空間，切空間的像就是裡面的一個平面；移到那一點，就是直覺上的切平面",
    "map a manifold into a vector space and the image of a tangent space is a plane; moved to the point, it is the tangent plane",
    "這裡把平面用投影的反函數放成球面。表中兩個方向的像都垂直於半徑，正是球面切平面的條件",
    "here inverse projection puts the plane on the sphere; both directions become perpendicular to the radius, as they must"),
   grid=(("v", "ψ ₍ * ₎ v", "ψ ₍ * ₎ v · n"), tab([(vec(v), vec(a), "0") for v, a, _ in TAN])), w=2.0)

 def _b7(self):
  p, r = self._fig(-1.7, -1.35, 1.7, 1.75, cx=LX, w=HW, h=1.45), self._fig(-2.2, -1.9, 2.2, 2.1, cx=RX, w=HW, h=1.45)
  f = [self._arc(p, 0, 2 * PI, DIM, 2.2), self._path(r, [(2 * math.cos(2 * PI * k / 80), math.sin(2 * PI * k / 80)) for k in range(81)], DIM, 2.2)]
  for (c, s), a, b in PIC[::2] + PIC[3:]:
   f += self._vec(p, (c, s), sc(Q(9, 10), a), ACCENT_A, 2.6, 0.09) + self._vec(r, (2 * c, s), sc(Q(9, 10), b), ACCENT_B, 2.6, 0.09)
  return self._page(f, [("d θ / d t   =   1", INK), ("ψ   =   ( cos θ , sin θ )", ACCENT_A), ("χ   =   ( 2 cos θ , sin θ )", ACCENT_B)],
   ("同一個切向量，兩種箭頭", "one tangent vector, two arrows"),
   ("把切向量想成箭頭很方便，但箭頭要靠放進去的方式。同一個圓，放成正圓或橢圓，箭頭就不同",
    "arrows are a convenient picture, but they depend on how M is placed: a circle or an ellipse gives different arrows",
    "切向量本身不管這些：它只說角度每單位時間增加一。橢圓的例子是我們補的",
    "the tangent vector does not care: it only says that the angle grows at rate one (the ellipse is our example)"),
   grid=(("( cos θ , sin θ )", "ψ ₍ * ₎ ξ", "χ ₍ * ₎ ξ"), tab([(vec(a), vec(b), vec(c)) for a, b, c in PIC])), w=1.7)

 def _b8(self):
  w = self._fig(-0.1, -0.3, 3.3, 1.9, h=1.72); f = []
  for r2, c in ((0.5, DIM), (1.25, ACCENT_B), (2.5, DIM), (4.5, DIM), (7.0, DIM)):
   r = math.sqrt(r2); a, b = -min(0.25, math.asin(min(1, 0.28 / r))), (PI / 2 if r < 1.8 else math.asin(1.8 / r)); f.append(self._arc(w, a, b, c, 2.0, r=r))
  f += self._vec(w, P, XI, WARN, 3.0) + [self._dot(self._pt(w, *P), INK), self._top("u ² + v ²   =   c", ACCENT_B, w=1.5)]
  return self._page(f, [("ξ ₍ α ₎   =   " + vec(XI), WARN), ("f ₍ * ₎   :   T ₍ p ₎ ( M )   →   ℝ", ACCENT_A)],
   ("切映射給的，就是 ξ 作用的結果", "the tangent map gives ξ applied to f"),
   ("實數值的函數，也是流形到實數線的映射，所以它也有切映射，把切向量送到一個數",
    "a real function is a map into the real line, so it too has a tangent map, sending each tangent vector to a number",
    "這個數就是切向量作用在函數上的結果。左邊是偏導數相乘相加，右邊沿著 ξ 量變化，兩欄相同",
    "that number is the tangent vector applied to the function: partial derivatives on one side, change along ξ on the other"),
   grid=(("f", "( ∂ ₁ f , ∂ ₂ f )", "f ₍ * ₎ ( ξ )", "ξ ( f )"), tab([(s, vec(g), frac(a), frac(b)) for s, g, a, b in FUN])))

 def _b9(self):
  x = FIG[0]; f = [self._box(x - 1.05, 0.45, "ξ", ACCENT_A, w=0.86, h=0.42), self._sbox(x + 1.05, 0.45, "ψ ₍ * ₎ ξ", ACCENT_A, w=0.86, h=0.42), self._box(x - 1.05, -0.50, "ψ * f", ACCENT_B, w=0.86, h=0.42), self._box(x + 1.05, -0.50, "f", ACCENT_B, w=0.86, h=0.42)]
  f += self._arrow((x - 0.55, 0.45), (x + 0.55, 0.45), ACCENT_A) + self._arrow((x + 0.55, -0.50), (x - 0.55, -0.50), ACCENT_B) + [self._sym(-0.02, "=", WARN, 22, x=x, w=0.4), self._sym(0.96, "M ₁", DIM, 15, x=x - 1.05, w=0.5), self._sym(0.96, "M ₂", DIM, 15, x=x + 1.05, w=0.5)]
  return self._page(f, [("ξ   =   ( 1 , 0 )", ACCENT_A), ("ψ ₍ * ₎ ξ   =   ( 2 , 1 )", ACCENT_A), ("ψ * f   =   f ∘ ψ", ACCENT_B)],
   ("在哪一邊算都一樣", "either side gives the same"),
   ("映射把切向量往前推，把函數往回拉。兩種做法，讓切向量碰到函數，得到同一個數",
    "a map pushes tangent vectors forward and pulls functions back; either way the vector meets the function in the same number",
    "左欄先把函數拉回第一個流形，再微分；右欄先把向量推到第二個流形，再微分",
    "one column pulls the function back to the first manifold and differentiates; the other pushes the vector to the second"),
   grid=(("f", "ψ * f", "ξ ( ψ * f )", "( ψ ₍ * ₎ ξ ) ( f )"), tab([(s, pb, frac(a), frac(b)) for s, pb, a, b in DUA])), xs=(1.20, 2.75, 4.28, 5.68), w=1.5)

 def _b10(self):
  w, z = self._two(((-0.15, -0.15), (1.7, 1.7)), ((-0.15, -0.15), (1.7, 1.7))); f = [self._seg(w, (0.25 * k, 0), (0.25 * k, 1.5), ACCENT_A, 1.6) for k in range(7)] + [self._seg(w, (0, 0.25 * k), (1.5, 0.25 * k), ACCENT_A, 1.6) for k in range(7)]
  f += [self._arc(z, 0, PI / 2, ACCENT_B, 1.6, r=0.3 * k) for k in range(1, 6)] + [self._seg(z, (0, 0), (1.5 * math.cos(PI * k / 12), 1.5 * math.sin(PI * k / 12)), ACCENT_B, 1.6) for k in range(7)]
  f += [self._top("( u , v )", ACCENT_A, x=LX, w=0.9), self._top("( r , θ )", ACCENT_B, x=RX, w=0.9)]
  return self._page(f, [("ψ ₍ * ₎   =   d ψ", INK), ("( r , θ )   ↦   ( r ² , 2 θ )", ACCENT_B), ("det J ₍ r θ ₎   =   4 r", ACCENT_B)],
   ("同一個映射，矩陣看卡而定", "one map; the matrix depends on charts"),
   ("很多書把切映射叫作微分，寫成 dψ。在平坦的空間、用原來的座標，它就是第三章的微分",
    "many books call the tangent map the differential and write it dψ; in flat space with its own coordinates it is just that",
    "但是矩陣要看用什麼卡。同一個平方映射，用極座標寫，連行列式都不同。下一集讓點流動起來",
    "but the matrix depends on the charts: in polar coordinates even its determinant changes. Next, points begin to flow"),
   grid=(("( u , v )", "det J ₍ u v ₎", "J ₍ r θ ₎", "det J ₍ r θ ₎"), tab([(vec(p), frac(a), "diag " + vec(b), frac(c)) for p, a, b, c in POL])))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


TOP_Y = 1.14
AdvCalcE109ZH, AdvCalcE109EN = make(AdvCalcE109Base, "109", prefix="AdvCalcE")

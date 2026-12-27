"""advcalc E105 -- chapter 9, introduction and section 1 (book pp. 363-367 middle).

Charts, atlases and transition functions: the sphere by two projections, the
circle by two angles, products, submanifolds as graphs, projective space (its
exercise is stated, not solved). All sphere numbers are exact rational points.

Ours, not the book's: the gas states, the determinant of the transition map,
the cube chart on the line, the arcs of the circle. Misprint, script notes
only: Example 4 writes U_i x V_j where the charts of N are called W_j.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, ms
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
LX, RX, HW = FIG[0] - 0.84, FIG[0] + 0.84, 1.50


def q(v):
 v = Q(v)
 s = str(abs(v.numerator)) + (f" / {v.denominator}" if v.denominator > 1 else "")
 return ("− " if v < 0 else "") + s


def pair(p):
 return "( " + " , ".join(q(c).replace(" ", "") for c in p) + " )"


# ── beat 1: T = p V; two states and two different midpoints ─────────
A, B = (Q(1), Q(1), Q(1)), (Q(2), Q(3), Q(6))                # (p, V, T)
MTV = ((A[1] + B[1]) / 2, (A[2] + B[2]) / 2); M1 = (MTV[1] / MTV[0], *MTV)
MPV = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); M2 = (*MPV, MPV[0] * MPV[1])
assert all(p * v == t for p, v, t in (A, B, M1, M2)) and M1 != M2

# ── beats 3 to 5: the sphere from its two poles ─────────────────────
F1 = lambda x: tuple(c / (1 + x[-1]) for c in x[:-1])
F2 = lambda x: tuple(c / (1 - x[-1]) for c in x[:-1])
n2 = lambda y: sum(c * c for c in y)
CIR = [(Q(3, 5), Q(4, 5)), (Q(4, 5), Q(3, 5)), (Q(1), Q(0)), (Q(4, 5), Q(-3, 5)), (Q(3, 5), Q(-4, 5))]
assert all(n2(p) == 1 for p in CIR)
SPH = [(Q(2, 7), Q(3, 7), Q(6, 7)), (Q(4, 9), Q(4, 9), Q(7, 9)), (Q(2, 3), Q(1, 3), Q(2, 3)), (Q(2, 7), Q(6, 7), Q(-3, 7))]
for p in SPH:
 y, z = F1(p), F2(p)
 assert n2(p) == 1 and n2(y) == (1 - p[-1]) / (1 + p[-1]) and z == tuple(c / n2(y) for c in y) and n2(y) * n2(z) == 1
INV = lambda y: tuple(c / n2(y) for c in y)
JAC = []
for y in ((Q(1, 2), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)), (Q(2), Q(1))):
 h = 1e-5; f = tuple(map(float, y))
 cols = [[(a - b) / (2 * h) for a, b in zip(INV((f[0] + h * (i == 0), f[1] + h * (i == 1))), INV((f[0] - h * (i == 0), f[1] - h * (i == 1))))] for i in (0, 1)]
 d = cols[0][0] * cols[1][1] - cols[0][1] * cols[1][0]
 assert abs(d + float(1 / n2(y) ** 2)) < 1e-6 and INV(INV(y)) == y
 JAC.append((y, INV(y), n2(y), -1 / n2(y) ** 2))

# ── beat 6: angles in quarters of pi; theta2 starts at pi/2 ─────────
ANG = []
for k in (1, 3, 4, 7):
 t2 = k + 8 if k < 2 else k
 assert 2 < t2 < 10 and (t2 - k) % 8 == 0
 ANG.append((k, t2))
piq = lambda k: {0: "0", 4: "π"}.get(k, f"{Q(k, 4).numerator if Q(k, 4).numerator != 1 else ''} π / {Q(k, 4).denominator}".strip() if k % 4 else f"{k // 4} π")

# ── beat 7: the cube root at 0 ──────────────────────────────────────
CUB = [(8 ** k, 2 ** k, 4 ** k) for k in (1, 2, 3, 4)]
assert all(r ** 3 == h and s == Q(h, r) for h, r, s in CUB)

# ── beat 9: the arc y > 0 against the arc x > 0 ─────────────────────
ARC = [(Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(8, 17), Q(15, 17)), (Q(20, 29), Q(21, 29))]
assert all(a * a + b * b == 1 for a, b in ARC)


def tab(rows, last=True):
 return [(r, ACCENT_A if last and k == len(rows) - 1 else ACCENT_B) for k, r in enumerate(rows)]


class AdvCalcE105Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 105

 MODE_LABEL = {
  0: {"zh": "一張地圖畫不完一個球", "en": "one map cannot show a whole sphere"},
  1: {"zh": "有些空間沒有天生的座標", "en": "some spaces come without natural coordinates"},
  2: {"zh": "座標卡、圖冊與兩條規則", "en": "charts, atlases and two rules"},
  3: {"zh": "例 2：從南極投影", "en": "Example 2: projecting from the south pole"},
  4: {"zh": "兩張卡之間怎麼換", "en": "changing from one chart to the other"},
  5: {"zh": "轉換函數是光滑的", "en": "the transition function is smooth"},
  6: {"zh": "例 3：圓上的兩個角度", "en": "Example 3: two angles on the circle"},
  7: {"zh": "兩張好卡，放在一起不一定合", "en": "two good charts need not fit together"},
  8: {"zh": "例 4：乘起來的圖冊", "en": "Example 4: products of atlases"},
  9: {"zh": "例 5：曲面一片一片都是圖形", "en": "Example 5: a surface is a graph, piece by piece"},
  10: {"zh": "通過原點的直線也是點", "en": "lines through the origin as points"},
 }

 def _circ(self, c, r, color, sw=2.6, a=0.0, b=2 * PI, sy=1.0, n=80):
  return self._curve([[c[0] + r * math.cos(a + (b - a) * k / n), c[1] + sy * r * math.sin(a + (b - a) * k / n), 0] for k in range(n + 1)], color, sw=sw)

 def _b0(self):
  c = (LX + 0.08, 0.05); f = [self._circ(c, 0.80, DIM, 2.0), self._circ(c, 0.80, DIM, 1.4, sy=0.28)]
  f += [self._circ((c[0], c[1] + 0.02), 0.72, ACCENT_A, 3.6, 0.10 * PI, 0.90 * PI), self._circ((c[0], c[1] - 0.02), 0.72, ACCENT_B, 3.6, 1.10 * PI, 1.90 * PI)]
  for y, col in ((0.46, ACCENT_A), (-0.40, ACCENT_B)):
   f += [self._circ((RX + 0.32, y), 0.36, col, 2.8), self._curve([[c[0] + 0.86, y, 0], [RX - 0.12, y, 0]], col, sw=2.0), self._curve([[RX - 0.22, y + 0.07, 0], [RX - 0.12, y, 0], [RX - 0.22, y - 0.07, 0]], col, sw=2.0)]
  f += [self._top("S ²", DIM, x=c[0], w=0.8), self._top("ℝ ²", INK, x=RX + 0.32, w=0.8)]
  return self._page(f, [("S ²   →   ℝ ²        ✗", WARN), ("U ₁   →   ℝ ²        ✓", ACCENT_A), ("U ₂   →   ℝ ²        ✓", ACCENT_B)],
   ("一整張不行，分成幾張就可以", "not in one piece, but in several"),
   ("球面緊緻，平面上的非空開集不緊緻，所以不可能用一張連續、一對一、反過來也連續的地圖攤平",
    "the sphere is compact and a nonempty open plane set is not, so no single map, continuous both ways, can flatten it",
    "解決的辦法跟地球儀一樣：畫好幾張互相重疊的地圖，再說清楚重疊的地方怎麼對起來",
    "the remedy is that of geography: several overlapping maps, and a clear account of how the overlaps match"),
   rows=[("S ²   =   { x ² + y ² + z ²   =   1 }", INK), ("S ²   =   U ₁  ∪  U ₂", ACCENT_A), ("φ ₁ : U ₁ → ℝ ²        φ ₂ : U ₂ → ℝ ²", ACCENT_B), ("φ ₂ ∘ φ ₁ ⁻ ¹        ?", WARN)])

 def _b1(self):
  at = self._graph(0.5, 3.5, 0, 6.6)
  f = [self._curve([at(0.5, 0), at(3.5, 0)], DIM, sw=1.6), self._curve([at(0.5, 0), at(0.5, 6.6)], DIM, sw=1.6), self._curve([at(1, 1), at(3, 6)], ACCENT_B, sw=2.6),
       self._plot(at, lambda v: v * (1 + (v - 1) / 2), 1, 3, ACCENT_A)]
  f += [self._dot(at(1, 1), INK), self._dot(at(3, 6), INK), self._dot(at(M1[1], M1[2]), ACCENT_B), self._dot(at(M2[1], M2[2]), ACCENT_A), self._top("( V , T )", DIM, w=1.2)]
  return self._page(f, [("T   =   p V", INK), ("( V , T )", ACCENT_B), ("( p , V )", ACCENT_A)],
   ("同兩個狀態，兩個不同的中點", "same two states, two midpoints"),
   ("氣體的狀態由壓力、體積、溫度中任兩個決定；用哪一對都行，但一邊的直線到另一邊就彎了",
    "a gas is fixed by any two of pressure, volume and temperature; any pair will do, but a line in one is a curve in the other",
    "所以說「可微的函數」有意義，說「線性的函數」就沒有：只有跟座標選擇無關的東西才算數",
    "so it makes sense to speak of differentiable functions but not of linear ones: only what survives the choice of coordinates counts"),
   grid=(("", "p", "V", "T"), [((s, q(p), q(v), q(t)), c) for (s, c), (p, v, t) in zip((("A", INK), ("B", INK), ("( V , T )", ACCENT_B), ("( p , V )", ACCENT_A)), (A, B, M1, M2))]))

 def _blob(self, cx, cy, rx, ry, color, sw=2.6, tilt=0.0):
  return self._curve([[cx + rx * math.cos(t) * math.cos(tilt) - ry * math.sin(t) * math.sin(tilt), cy + rx * math.cos(t) * math.sin(tilt) + ry * math.sin(t) * math.cos(tilt), 0]
                      for t in [2 * PI * k / 70 for k in range(71)]], color, sw=sw)

 def _b2(self):
  x = FIG[0]; f = [self._blob(x, 0.55, 1.35, 0.42, DIM, 1.8), self._blob(x - 0.40, 0.55, 0.62, 0.28, ACCENT_A), self._blob(x + 0.40, 0.55, 0.62, 0.28, ACCENT_B)]
  f += [self._blob(x - 0.95, -0.50, 0.55, 0.30, ACCENT_A), self._blob(x + 0.95, -0.50, 0.55, 0.30, ACCENT_B)]
  for s, c in ((-1, ACCENT_A), (1, ACCENT_B)):
   f += [self._curve([[x + s * 0.70, 0.25, 0], [x + s * 0.92, -0.16, 0]], c, sw=2.0), self._curve([[x + s * 0.79, -0.08, 0], [x + s * 0.92, -0.16, 0], [x + s * 0.94, -0.01, 0]], c, sw=2.0)]
  f += [self._curve([[x - 0.34, -0.50, 0], [x + 0.34, -0.50, 0]], WARN, sw=2.4), self._curve([[x + 0.24, -0.43, 0], [x + 0.34, -0.50, 0], [x + 0.24, -0.57, 0]], WARN, sw=2.4), self._top("M", DIM, w=0.6)]
  return self._page(f, [("φ ₁   :   U ₁   →   V", ACCENT_A), ("φ ₂   :   U ₂   →   V", ACCENT_B), ("φ ₂ ∘ φ ₁ ⁻ ¹", WARN)],
   ("重疊的地方，要能光滑地互換", "overlaps must match smoothly"),
   ("一張座標卡是 M 的一塊 U，加上一個把 U 一對一送到開集的映射；一批座標卡合起來叫圖冊",
    "a chart is a piece U of M with a one-to-one map of it onto an open set; a collection of charts is an atlas",
    "M 本來只是一個集合：沒有距離，也沒有連續可言，這些全部要靠座標卡帶進來",
    "M starts as a bare set, with no distance and no continuity: all of that is brought in by the charts"),
   rows=[("𝒜   =   { ( U ₍ i ₎ , φ ₍ i ₎ ) }", INK), ("A1   :   φ ₍ i ₎ ( U ₍ i ₎ ∩ U ₍ j ₎ )   ⊂   V", ACCENT_A), ("φ ₍ i ₎ ∘ φ ₍ j ₎ ⁻ ¹   ∈   C ᵏ", WARN), ("A2   :   ∪ U ₍ i ₎   =   M", ACCENT_B)])

 def _b3(self):
  w = self._fig(-1.8, -1.1, 2.2, 1.1, h=1.75); P = lambda *p: self._pt(w, *map(float, p))
  f = [self._path(w, [(math.cos(2 * PI * k / 80), math.sin(2 * PI * k / 80)) for k in range(81)], DIM, 2.2), self._seg(w, (-1.75, 0), (2.2, 0), INK, 1.8)]
  for p, c in ((CIR[0], ACCENT_A), (CIR[1], ACCENT_B), (CIR[3], ACCENT_C)):
   y = F1(p)[0]; end = p if p[1] > 0 else (y, Q(0))
   f += [self._seg(w, (0, -1), end, c, 2.0), self._dot(P(*p), c), self._dot(P(y, 0), c)]
  f += [self._dot(P(0, -1), WARN), self._top("( 0 , − 1 )", WARN, w=1.2)]
  return self._page(f, [("y   =   x / ( 1 + z )", ACCENT_A), ("U ₁   :   z   ≠   − 1", INK)],
   ("越靠近南極，落點越遠", "nearer the south pole, farther out"),
   ("從南極往球面上的點拉一條直線，看它穿過赤道面的哪裡：除了南極自己，每一點都有一個落點",
    "draw a line from the south pole through a point of the sphere and see where it meets the equatorial plane: all but that pole land",
    "圖上畫的是縱切面；上半球落在單位圓裡，下半球落在外面，赤道不動",
    "the picture is a vertical section: the upper half lands inside the unit circle, the lower half outside, and the equator stays"),
   grid=(("( x , z )", "y"), tab([(pair(p), q(F1(p)[0])) for p in CIR], False)), w=2.0)

 def _b4(self):
  w = self._fig(-2.4, -2.4, 2.4, 2.4, h=1.72); f = []
  for r, c, sw in ((1.0, INK, 2.4), (0.5, ACCENT_A, 2.4), (2.0, ACCENT_B, 2.4)):
   f.append(self._path(w, [(r * math.cos(2 * PI * k / 70), r * math.sin(2 * PI * k / 70)) for k in range(71)], c, sw))
  for t in (0.45, 2.2, 4.3):
   u = (math.cos(t), math.sin(t)); f += [self._seg(w, (0.5 * u[0], 0.5 * u[1]), (2 * u[0], 2 * u[1]), DIM, 1.6), self._dot(self._pt(w, 0.5 * u[0], 0.5 * u[1]), ACCENT_A), self._dot(self._pt(w, 2 * u[0], 2 * u[1]), ACCENT_B)]
  f.append(self._top("y   ↦   y / ‖ y ‖ ²", ACCENT_A, w=1.8))
  return self._page(f, [("φ ₁   =   x / ( 1 + z )", ACCENT_A), ("φ ₂   =   x / ( 1 − z )", ACCENT_B), ("‖ φ ₁ ‖  ‖ φ ₂ ‖   =   1", INK)],
   ("同方向，長度互為倒數", "same direction, reciprocal lengths"),
   ("另一張卡從北極投影；除了兩極，每一點在兩張卡上都有位置，方向相同，離原點的距離互為倒數",
    "the other chart projects from the north pole; away from the poles a point has a place in both, in reciprocal distances",
    "所以轉換就是把 y 除以長度的平方，定義在 y 不等於零的地方，兩張卡就足夠蓋住整個球面",
    "so the change divides y by its squared length, wherever y is not zero, and two charts are enough for the whole sphere"),
   grid=(("( x , y , z )", "φ ₁", "φ ₂", "‖ φ ₁ ‖ ²"), tab([(pair(p), pair(F1(p)), pair(F2(p)), q(n2(F1(p)))) for p in SPH], False)), xs=(1.55, 3.22, 4.62, 5.75), w=1.42)

 def _b5(self):
  p = self._fig(-1.8, -1.8, 1.8, 1.8, cx=LX - 0.05, w=1.5, h=1.5); r = self._fig(-1.15, -1.15, 1.15, 1.15, cx=RX + 0.05, w=1.5, h=1.5); f = []
  for k in (-3, -2, 2, 3):
   c = k / 2
   for g, col in ((lambda t: (c, t), ACCENT_B), (lambda t: (t, c), ACCENT_A)):
    f += [self._path(p, [g(-1.6 + 3.2 * i / 100) for i in range(101)], col, 1.8), self._path(r, [INV(g(math.tan(-1.55 + 3.10 * i / 200))) for i in range(201)], col, 1.8)]
  f += [self._top("y", INK, x=LX - 0.05, w=0.6), self._top("y / ‖ y ‖ ²", INK, x=RX + 0.05, w=1.2), self._dot(self._pt(r, 0, 0), WARN)]
  return self._page(f, [("y   ≠   0", WARN), ("det   =   − 1 / ‖ y ‖ ⁴", ACCENT_A)],
   ("行列式從來不是零", "the determinant is never zero"),
   ("直線送過去變成圓，但是沒有折角也沒有撕裂：在 y 不等於零的地方，它與反函數都無限次可微",
    "lines become circles, yet with no corner and no tear: away from y = 0 the map and its inverse are smooth to every order",
    "做兩次就回到原來的點；行列式是負的，表示兩張卡的方向相反，像從鏡子裡看。行列式這一欄是我們補的",
    "twice gives back the point; the negative determinant says the charts have opposite orientation, like a mirror (our addition)"),
   grid=(("y", "y / ‖ y ‖ ²", "‖ y ‖ ²", "det"), tab([(pair(y), pair(z), q(n), q(d)) for y, z, n, d in JAC], False)))

 def _b6(self):
  f = []
  for cx, st, col, s in ((LX, 0.0, ACCENT_A, "θ ₁"), (RX, PI / 2, ACCENT_B, "θ ₂")):
   c = (cx, -0.08); f += [self._circ(c, 0.68, col, 3.0, st + 0.09, st + 2 * PI - 0.09), self._ring(c[0] + 0.68 * math.cos(st), c[1] + 0.68 * math.sin(st), 0.06, WARN, 2.2, 20)]
   f += [self._circ(c, 0.34, DIM, 2.0, st, st + 1.5 * PI), self._curve([[c[0], c[1], 0], [c[0] + 0.62 * math.cos(st), c[1] + 0.62 * math.sin(st), 0]], DIM, sw=1.6), self._top(s, col, x=cx, w=0.8)]
  return self._page(f, [("θ ₁   ∈   ( 0 , 2 π )", ACCENT_A), ("θ ₂   ∈   ( π / 2 , 5 π / 2 )", ACCENT_B), ("○", WARN)],
   ("只有第一段要多加一圈", "only the first arc gains a turn"),
   ("繞一圈的角度會接不起來，所以每張卡都挖掉一點：第一張從右邊量起，第二張從頂端量起",
    "an angle cannot close up around the circle, so each chart omits a point: one starts at the right, the other at the top",
    "重疊的部分是兩段弧：一段上兩個角度相同，另一段差了一整圈；兩段都只是平移，當然光滑",
    "the overlap is two arcs: on one the angles agree, on the other they differ by a full turn; both are shifts, hence smooth"),
   grid=(("θ ₁", "θ ₂", "θ ₂ − θ ₁"), [((piq(a), piq(b), "2 π" if b - a else "0"), WARN if b - a else ACCENT_B) for a, b in ANG]))

 def _b7(self):
  at = self._graph(-1.3, 1.3, -1.2, 1.2)
  cb = lambda t: math.copysign(abs(t) ** (1 / 3), t)
  xs = [math.copysign(abs(k / 60) ** 3 * 1.3, k) for k in range(-60, 61)]
  f = [self._axis(at, -1.3, 1.3), self._plot(at, lambda t: t ** 3, -1.06, 1.06, ACCENT_B, 2.4), self._curve([at(x, cb(x)) for x in xs], WARN, sw=3.0), self._curve([at(0, -1.2), at(0, 1.2)], DIM, sw=1.4),
       self._dot(at(0, 0), WARN), self._top("x ³   ,   ∛ x", ACCENT_A, w=1.6)]
  return self._page(f, [("φ ( x )   =   x", ACCENT_A), ("ψ ( x )   =   x ³", ACCENT_B), ("φ ∘ ψ ⁻ ¹   =   ∛ x", WARN)],
   ("斜率一路衝到無窮大", "the slopes run off to infinity"),
   ("直線用 x 當座標可以，用 x 的立方當座標也可以，各自都是一本合格的圖冊",
    "on the line x may serve as a coordinate, and so may the cube of x: each alone makes a perfectly good atlas",
    "可是兩張放在一起就違反 A1：轉換是立方根，在零不可微。這個例子書上沒有，說明規則管的是「合不合」",
    "but together they break A1: the change is a cube root, not differentiable at zero. Not in the book; the rule is about fitting"),
   grid=(("h", "∛ h", "∛ h  /  h"), tab([(f"1 / {h}", f"1 / {r}", str(s)) for h, r, s in CUB])))

 def _b8(self):
  c = (LX, -0.02); f = []
  for y in (0.52, -0.56): f.append(self._circ((c[0], y), 0.42, ACCENT_B, 2.4, sy=0.26))
  for s in (-1, 1): f.append(self._curve([[c[0] + s * 0.42, 0.52, 0], [c[0] + s * 0.42, -0.56, 0]], ACCENT_B, sw=2.4))
  c = (RX + 0.05, -0.05); f += [self._circ(c, 0.92, ACCENT_A, 2.6, sy=0.62)]
  f += [self._circ((c[0], c[1] + 0.07), 0.44, ACCENT_A, 2.4, 1.05 * PI, 1.95 * PI, sy=0.44), self._circ((c[0], c[1] - 0.10), 0.36, ACCENT_A, 2.4, 0.08 * PI, 0.92 * PI, sy=0.44)]
  for t in (0.0, PI):
   f.append(self._circ((c[0] + 0.68 * math.cos(t), c[1]), 0.24, ACCENT_C, 2.0, sy=0.40))
  f.append(self._circ((c[0], c[1] - 0.34), 0.09, ACCENT_C, 2.0, sy=2.3))
  f += [self._top("( 0 , 1 )  ×  S ¹", ACCENT_B, x=LX, w=1.35), self._top("S ¹  ×  S ¹", ACCENT_A, x=RX + 0.05, w=1.4)]
  return self._page(f, [("( φ × ψ ) ( p , q )", INK), ("=   ( φ ( p ) , ψ ( q ) )", INK)],
   ("卡的張數相乘，維數相加", "charts multiply, dimensions add"),
   ("兩個集合各有圖冊，配對起來的集合就用配對的座標卡：線段乘圓是圓柱，圓乘圓是環面",
    "if two sets have atlases, pairs of points get pairs of charts: segment times circle is a cylinder, circle times circle a torus",
    "轉換函數也是兩邊各轉各的，所以規則自動滿足；環面用四張卡就蓋滿了",
    "the transition functions act on each side separately, so the rules hold at once; four charts cover the torus"),
   grid=(("M × N", "V", "#"), [(("( 0 , 1 )  ×  S ¹", "ℝ  ×  ℝ", "1 × 2   =   2"), ACCENT_B), (("S ¹  ×  S ¹", "ℝ  ×  ℝ", "2 × 2   =   4"), ACCENT_A), (("S ²  ×  S ¹", "ℝ ²  ×  ℝ", "2 × 2   =   4"), ACCENT_C)]), w=1.7)

 def _b9(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25, h=1.72); P = lambda a: (math.cos(a), math.sin(a)); f = []
  for a, r, c in ((0, 1.00, ACCENT_B), (1, 1.10, ACCENT_A), (2, 1.00, DIM), (3, 1.10, DIM)):
   s = a * PI / 2 - PI / 2 + 0.05; e = s + PI - 0.10
   f.append(self._path(w, [(r * P(s + (e - s) * k / 50)[0], r * P(s + (e - s) * k / 50)[1]) for k in range(51)], c, 3.0))
  p = (0.6, 0.8); f += [self._seg(w, p, (0.6, 0), ACCENT_A, 1.8), self._seg(w, p, (0, 0.8), ACCENT_B, 1.8), self._seg(w, (-1.1, 0), (1.1, 0), DIM, 1.2), self._seg(w, (0, -1.1), (0, 1.1), DIM, 1.2), self._dot(self._pt(w, *p), WARN)]
  f.append(self._top("x ² + y ²   =   1", INK, w=1.7))
  return self._page(f, [("y   >   0   :   x", ACCENT_A), ("x   >   0   :   y", ACCENT_B), ("y   =   √ ( 1 − x ² )", INK)],
   ("同一點，兩個座標", "one point, two coordinates"),
   ("第 3 章講的子流形，每一小片都是某個光滑函數的圖形；把圖形投影回定義域，就是一張座標卡",
    "each small piece of a submanifold of chapter 3 is the graph of a smooth function; projecting back to the domain gives a chart",
    "同一片換一個方向投影，兩個座標之間還是光滑函數，所以這些子流形全部都有圖冊；表中的點是我們挑的",
    "project the same piece another way and the two coordinates are still smoothly related, so all of these have atlases"),
   grid=(("( x , y )", "x", "√ ( 1 − x ² )"), tab([(pair(p), q(p[0]), q(p[1])) for p in ARC], False)), w=1.7)

 def _b10(self):
  w = self._fig(-1.5, -1.1, 1.5, 1.1, h=1.72); f = [self._seg(w, (-1.5, 0), (1.5, 0), DIM, 1.2), self._seg(w, (0, -1.1), (0, 1.1), DIM, 1.2)]
  for t, c in ((0.42, ACCENT_A), (1.15, ACCENT_B), (2.35, ACCENT_C)):
   L = min(1.5 / abs(math.cos(t)), 1.1 / abs(math.sin(t))); u = (math.cos(t), math.sin(t)); f.append(self._seg(w, (-L * u[0], -L * u[1]), (L * u[0], L * u[1]), c, 2.8))
  u = (math.cos(0.42), math.sin(0.42)); f += [self._dot(self._pt(w, k * u[0], k * u[1]), WARN) for k in (0.55, 1.1, -0.8)]
  f.append(self._top("ℙ ⁿ", ACCENT_A, w=0.8))
  return self._page(f, [("x   ~   λ x   ,   λ ≠ 0", WARN), ("U ₍ i ₎   :   x ᶦ   ≠   0", ACCENT_A)],
   ("每條直線算一個點", "each line counts as one point"),
   ("射影空間的一個點是一條通過原點的直線：線上任何非零向量都代表它，只差一個倍數",
    "a point of projective space is a line through the origin: any nonzero vector on it will represent it, up to a factor",
    "書上用除以第 i 個分量做出 n + 1 張座標卡，驗證留作習題；下一集在圖冊上談函數與收斂",
    "the book divides by the i-th component to make n + 1 charts and leaves the check as an exercise; next, functions and limits"),
   rows=[("ℙ ⁿ   =   { ℝ x   :   0  ≠  x  ∈  ℝ ⁿ ⁺ ¹ }", INK), ("α ₍ i ₎   :   U ₍ i ₎   →   ℝ ⁿ", ACCENT_A), ("ℙ ⁿ   =   U ₁  ∪  ···  ∪  U ₍ n+1 ₎", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE105ZH, AdvCalcE105EN = make(AdvCalcE105Base, "105", prefix="AdvCalcE")

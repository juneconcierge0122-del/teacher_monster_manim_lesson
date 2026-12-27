"""advcalc E106 -- chapter 9, section 2 (book pp. 367 lower - 369 middle).

Functions on a set with an atlas through their local expressions, the
transition law (2.2) and gluing, class C^l, convergence, the warning about
Cauchy sequences, and open sets. Exercises 2.1 and 2.2 are not solved.

Ours, not the book's: the mismatched pair in beat 4, z|z| in beat 6, the
interval in beat 9, the caps in beat 10. The book's p. 368 has small slips
(phi_j(x_k) in U_j for x_k in U_j; phi(x) without its index), script notes only.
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


# ── the two charts of the sphere, seen in a vertical section ────────
UP1 = lambda y: (2 * y / (1 + y * y), (1 - y * y) / (1 + y * y))      # inverse of phi_1
UP2 = lambda y: (2 * y / (1 + y * y), (y * y - 1) / (1 + y * y))      # inverse of phi_2
H1 = lambda y: 2 / (1 + y * y) - 1
H2 = lambda y: 1 - 2 / (1 + y * y)
RAD = [Q(0), Q(1, 3), Q(1, 2), Q(1), Q(2), Q(3)]
for y in RAD:
 (a, b), (c, d) = UP1(y), UP2(y)
 assert a * a + b * b == c * c + d * d == 1 and a / (1 + b) == y and c / (1 - d) == y
 assert b == H1(y) and d == H2(y)
 if y: assert H2(y) == H1(1 / y)
LOC = [(y, H1(y), H2(y)) for y in (Q(0), Q(1, 2), Q(1), Q(2), Q(3))]
LIFT = [(y, UP1(y)) for y in (Q(0), Q(1, 3), Q(1, 2), Q(1), Q(2))]
LAW = [(y, 1 / y, H1(1 / y), H2(y)) for y in (Q(1, 3), Q(1, 2), Q(2), Q(3))]

# ── beat 4: x = 2y/(1+y^2) in both charts fits; y^2 in both does not ─
GLU = []
for y in (Q(1, 3), Q(1, 2), Q(1), Q(2)):
 good = (2 * (1 / y) / (1 + 1 / y ** 2), 2 * y / (1 + y * y)); assert good[0] == good[1]
 GLU.append((y, good[1], (1 / y) ** 2, y * y))
assert [a == b for _, _, a, b in GLU] == [False, False, True, False]

# ── beat 6: z|z| in three charts, second derivatives on each side ───
zz = lambda z: z * abs(z)
CHA = [("φ ₁", lambda y: zz(H1(y)), 1.0), ("φ ₂", lambda y: zz(H2(y)), 1.0), ("θ", lambda t: zz(math.sin(t)), 0.0)]
SID = []
for s, g, c in CHA:
 h = 1e-4
 d = [(g(c + e * 2 * h) - 2 * g(c + e * h) + g(c)) / h ** 2 for e in (-1, 1)]
 first = (g(c + h) - g(c - h)) / (2 * h)
 assert abs(first) < 1e-3 and all(abs(abs(v) - 2) < 1e-2 for v in d) and d[0] * d[1] < 0
 SID.append((s, *[round(v) for v in d]))

# ── beats 7, 8 ──────────────────────────────────────────────────────
EQU = []
for k in (1, 2, 4, 8, 16):
 z = 1 / 2 ** k; a = math.sqrt((1 - z) / (1 + z)); assert abs(H1(a) - z) < 1e-12
 EQU.append((k, z, a, 1 / a))
POL = [(k, H1(Q(1, 2 ** k)), Q(1, 2 ** k), 2 ** k) for k in (1, 2, 3, 4)]
assert all(H2(Q(c)) == z for _, z, _, c in POL)

# ── beat 9: the open interval, x and log x ──────────────────────────
ITV = [(k, Q(1, 2 ** k), Q(1, 2 ** k) - Q(1, 2 ** (k + 1)), -k * math.log(2), math.log(2)) for k in (1, 2, 4, 8)]

# ── beat 10: the cap z > c is r < R in one chart, r > 1/R in the other
CAP = []
for c in (Q(-3, 5), Q(0), Q(3, 5), Q(4, 5)):
 R = {Q(-3, 5): Q(2), Q(0): Q(1), Q(3, 5): Q(1, 2), Q(4, 5): Q(1, 3)}[c]
 assert H1(R) == c == H2(1 / R) and H1(R / 2) > c and H2(2 / R) > c
 CAP.append((c, R, 1 / R))


def tab(rows, last=True):
 return [(r, ACCENT_A if last and k == len(rows) - 1 else ACCENT_B) for k, r in enumerate(rows)]


class AdvCalcE106Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 106

 MODE_LABEL = {
  0: {"zh": "(2.1)：函數在座標卡上的樣子", "en": "(2.1): a function seen in a chart"},
  1: {"zh": "從座標走回球面", "en": "from the coordinate back to the sphere"},
  2: {"zh": "同一個高度，兩條公式", "en": "one height, two formulas"},
  3: {"zh": "(2.2)：兩條公式不是各自獨立", "en": "(2.2): the two are not independent"},
  4: {"zh": "對得起來，就黏成一個函數", "en": "if they fit, they glue to one function"},
  5: {"zh": "看同一件東西的兩種方式", "en": "two ways to see one object"},
  6: {"zh": "可微幾次，跟座標卡無關", "en": "how often differentiable: chart independent"},
  7: {"zh": "收斂：挑一張卡來看", "en": "convergence: look in one chart"},
  8: {"zh": "警告：沒有 Cauchy 數列這回事", "en": "warning: there are no Cauchy sequences"},
  9: {"zh": "拿掉極限，還是一樣說不通", "en": "remove the limit, and it is no better"},
  10: {"zh": "開集與定義域", "en": "open sets and domains"},
 }

 def _sphere(self, w, col=DIM):
  return self._path(w, [(math.cos(2 * PI * k / 80), math.sin(2 * PI * k / 80)) for k in range(81)], col, 2.2)

 def _arrow(self, a, b, col, sw=2.2):
  d = math.hypot(b[0] - a[0], b[1] - a[1]); u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); g = 0.11
  return [self._curve([[*a, 0], [*b, 0]], col, sw=sw), self._curve([[b[0] - g * (u[0] + 0.6 * u[1]), b[1] - g * (u[1] - 0.6 * u[0]), 0], [*b, 0], [b[0] - g * (u[0] - 0.6 * u[1]), b[1] - g * (u[1] + 0.6 * u[0]), 0]], col, sw=sw)]

 def _b0(self):
  x = FIG[0]; f = [self._ring(x - 1.0, 0.25, 0.52, DIM, 2.4), self._ring(x - 1.0, -0.62, 0.20, ACCENT_B, 2.4)]
  f += [self._curve([[x - 1.0 + 0.44 * math.cos(t), 0.27 + 0.42 * math.sin(t), 0] for t in [PI * (0.12 + 0.76 * k / 40) for k in range(41)]], ACCENT_B, sw=4.0)]
  f += self._arrow((x - 0.40, 0.30), (x + 0.85, 0.30), ACCENT_A) + self._arrow((x - 1.0, 0.20), (x - 1.0, -0.36), ACCENT_B) + self._arrow((x - 0.72, -0.58), (x + 0.90, 0.10), WARN)
  f += [self._sym(0.52, "f", ACCENT_A, 16, x=x + 0.25, w=0.4), self._sym(-0.40, "φ ₍ i ₎", ACCENT_B, 15, x=x - 1.32, w=0.5), self._sym(-0.50, "f ₍ i ₎", WARN, 15, x=x + 0.35, w=0.5), self._sym(0.30, "ℝ", INK, 18, x=x + 1.10, w=0.4), self._top("M", DIM, x=x - 1.0, w=0.5)]
  return self._page(f, [("f   :   M   →   ℝ", ACCENT_A), ("φ ₍ i ₎   :   U ₍ i ₎   →   V", ACCENT_B), ("f ₍ i ₎   :   φ ₍ i ₎ ( U ₍ i ₎ )   →   ℝ", WARN)],
   ("先走回 M，再取 f 的值", "go back to M, then apply f"),
   ("M 上的函數不能直接微分，因為 M 只是集合；透過座標卡，它變成向量空間開集上的普通函數",
    "a function on M cannot be differentiated directly, M being a bare set; through a chart it becomes an ordinary function",
    "每張卡給一條公式，長相通常不同；這一集用球面的高度當例子，兩張卡就是上一集的兩個投影",
    "every chart gives its own formula, usually a different one; the example here is height on the sphere, with last time's two charts"),
   rows=[("f ₍ i ₎   =   f ∘ φ ₍ i ₎ ⁻ ¹", ACCENT_A), ("M   =   S ⁿ   ,   f ( x )   =   x ⁿ ⁺ ¹", INK), ("φ ₁ , φ ₂   :   y   =   x / ( 1 ± x ⁿ ⁺ ¹ )", ACCENT_B)])

 def _b1(self):
  w = self._fig(-1.3, -1.1, 2.4, 1.1, h=1.75); f = [self._sphere(w), self._seg(w, (-1.3, 0), (2.4, 0), INK, 1.8)]
  for y, c in ((Q(1, 3), ACCENT_A), (Q(2), ACCENT_C)):
   p = UP1(y); f += [self._seg(w, (0, -1), max(p, (y, 0), key=lambda r: r[1]), c, 2.0), self._dot(self._pt(w, y, 0), c), self._dot(self._pt(w, *p), c)]
  f += [self._dot(self._pt(w, 0, -1), WARN), self._top("φ ₁ ⁻ ¹", ACCENT_A, w=0.9)]
  return self._page(f, [("x   =   2 y / ( 1 + y ² )", ACCENT_A), ("z   =   ( 1 − y ² ) / ( 1 + y ² )", ACCENT_A)],
   ("分數進去，分數出來", "fractions in, fractions out"),
   ("要寫出 f 在卡上的公式，得先把投影倒過來：給平面上的 y，找出它是球面上哪一點投下來的",
    "to write f in the chart we must invert the projection: given y in the plane, find the point of the sphere it came from",
    "直線與球面有兩個交點，一個是南極，另一個就是答案；圖與表都是縱切面，只有一個 y",
    "the line meets the sphere twice, at the south pole and at the answer; picture and table show a section, with a single y"),
   grid=(("y", "( x , z )", "x ² + z ²"), tab([(q(y), pair(p), "1") for y, p in LIFT], False)))

 def _b2(self):
  at = self._graph(-4, 4, -1.15, 1.2)
  f = [self._axis(at, -4, 4), self._plot(at, H1, -4, 4, ACCENT_A), self._plot(at, H2, -4, 4, ACCENT_B), self._dot(at(1, 0), WARN), self._dot(at(-1, 0), WARN), self._top("f ₁   ,   f ₂", ACCENT_A, w=1.4)]
  return self._page(f, [("f ₁   =   2 / ( 1 + ‖ y ‖ ² )  −  1", ACCENT_A), ("f ₂   =   1  −  2 / ( 1 + ‖ y ‖ ² )", ACCENT_B)],
   ("只有赤道的公式值相同", "equal only on the equator"),
   ("第一張卡以北極為中心，所以高度從一往外降；第二張以南極為中心，所以從負一往外升",
    "the first chart is centred at the north pole, so height falls from one; the second at the south pole, so it rises from minus one",
    "兩條公式剛好差一個負號，可是它們說的是同一個函數：同一個 y 在兩張卡上，指的是不同的點",
    "the formulas are negatives of each other yet describe one function: the same y names different points in the two charts"),
   grid=(("‖ y ‖", "f ₁", "f ₂"), [((q(y), q(a), q(b)), WARN if a == b else ACCENT_B) for y, a, b in LOC]))

 def _b3(self):
  at = self._graph(0, 4, -1.15, 1.2)
  f = [self._axis(at, 0, 4), self._plot(at, H1, 0, 4, ACCENT_A), self._plot(at, H2, 0, 4, ACCENT_B)]
  y = 3.0; f += [self._curve([at(1 / y, H1(1 / y)), at(y, H2(y))], WARN, sw=2.0), self._dot(at(1 / y, H1(1 / y)), WARN), self._dot(at(y, H2(y)), WARN)]
  f += [self._curve([at(1 / y, 0), at(1 / y, H1(1 / y))], DIM, sw=1.6), self._curve([at(y, 0), at(y, H2(y))], DIM, sw=1.6), self._top("1 / 3        ↔        3", WARN, w=1.8)]
  return self._page(f, [("f ₁", ACCENT_A), ("f ₂", ACCENT_B), ("y   ↔   y / ‖ y ‖ ²", WARN)],
   ("換過座標，值就對上了", "change the coordinate and they agree"),
   ("先用轉換函數把座標換過去，再代進另一條公式，得到的值一定相同：這就是相容條件 (2.2)",
    "change the coordinate by the transition function, use the other formula, and the values agree: this is the condition (2.2)",
    "它不是額外的假設，從定義直接推出來：兩邊都是先回到 M 上的同一點，再取 f",
    "it is no extra assumption but follows from the definition: both sides return to the same point of M and apply f"),
   grid=(("‖ y ‖", "1 / ‖ y ‖", "f ₁ ( y / ‖ y ‖ ² )", "f ₂ ( y )"), tab([(q(y), q(r), q(a), q(b)) for y, r, a, b in LAW], False)), w=1.6)

 def _b4(self):
  p, r = self._graph(0, 3, -0.1, 1.2, cx=LX, w=HW), self._graph(0, 3, -0.3, 4.2, cx=RX, w=HW)
  s = lambda y: 2 * y / (1 + y * y)
  f = [self._axis(p, 0, 3), self._axis(r, 0, 3), self._plot(p, s, 0, 3, ACCENT_A, 2.8), self._plot(r, lambda y: y * y, 0, 2.05, ACCENT_B, 2.4), self._plot(r, lambda y: 1 / y ** 2, 0.49, 3, WARN, 2.4), self._dot(r(1, 1), INK)]
  f += [self._top("✓", ACCENT_A, x=LX, w=0.4), self._top("✗", WARN, x=RX, w=0.4)]
  return self._page(f, [("g ₁ = g ₂   =   2 y / ( 1 + y ² )", ACCENT_A), ("h ₁ = h ₂   =   y ²", WARN)],
   ("g 對得上，h 只在 y = 1 碰巧", "g fits, h only by chance at y = 1"),
   ("反過來也對：如果每張卡各給一條公式，而且彼此滿足 (2.2)，就恰好有一個 M 上的函數配得上它們",
    "the converse holds too: give a formula in every chart, subject to (2.2), and exactly one function on M belongs to them",
    "左邊合格，它是球面的橫座標；右邊兩張卡都寫 y 平方，換過去卻變成倒數，所以不是任何函數。例子是自己取的",
    "the left pair is the horizontal coordinate; the right pair, y² in both charts, disagrees and comes from no function (our example)"),
   grid=(("y", "g ₂", "h ₁ ( 1 / y )", "h ₂ ( y )"), [((q(y), q(g), q(a), q(b)), INK if a == b else ACCENT_B) for y, g, a, b in GLU]))

 def _b5(self):
  x = FIG[0]; f = [self._box(x, 0.62, "f", ACCENT_A, w=0.9, h=0.42)]
  for k, (dx, s, c) in enumerate(((-1.05, "f ₁", ACCENT_B), (0.0, "f ₂", ACCENT_C), (1.05, "f ₃", ACCENT_B))):
   f.append(self._box(x + dx, -0.50, s, c, w=0.78, h=0.42)); f += self._arrow((x + dx * 0.35, 0.37), (x + dx * 0.92, -0.25), DIM, 2.0)
  for dx in (-0.525, 0.525): f += [self._curve([[x + dx - 0.12, -0.50, 0], [x + dx + 0.12, -0.50, 0]], WARN, sw=3.0)]
  f.append(self._top("M", ACCENT_A, w=0.5))
  return self._page(f, [("f   :   M   →   ℝ", ACCENT_A), ("{ f ₍ i ₎ }", ACCENT_B), ("( 2.2 )", WARN)],
   ("這一章會一再用到這個對照", "the chapter will reuse this pattern"),
   ("一種是不提座標，直接說 M 上的東西；另一種是每張卡給一份資料，再加上資料之間怎麼換的規則",
    "one way names the object on M with no coordinates; the other gives data in each chart and a rule for passing between them",
    "函數的規則最簡單，只換座標；後面的切向量與微分形式也這樣描述，只是規則裡會多出轉換函數的導數",
    "for functions the rule only changes the coordinate; tangent vectors and forms will bring in the derivative of the transition"),
   rows=[("i )        f   :   M   →   ℝ", ACCENT_A), ("ii )        { f ₍ i ₎ }   ,   f ₍ i ₎ ∘ φ ₍ i ₎ ∘ φ ₍ j ₎ ⁻ ¹   =   f ₍ j ₎", ACCENT_B), ("i )   ⇒   ii )   ⇒   i )", WARN)])

 def _b6(self):
  at = self._graph(-1.4, 1.4, -1.05, 1.1); g = lambda t: zz(math.sin(t))
  f = [self._axis(at, -1.4, 1.4), self._plot(at, g, -1.4, 0, ACCENT_B), self._plot(at, g, 0, 1.4, ACCENT_A), self._dot(at(0, 0), WARN), self._top("z  | z |", ACCENT_A, w=1.0)]
  return self._page(f, [("f   =   z  | z |", ACCENT_A), ("z   =   0", WARN)],
   ("每張卡上都是正負 2 對跳", "in each chart a jump between ± 2"),
   ("函數在每張卡上都有 l 階連續導數，就說它屬於那一級；轉換函數夠光滑，所以換卡不會改變答案",
    "a function has class C to the l if every local expression does; the transitions are smooth, so changing charts changes nothing",
    "赤道兩側的二階導數，在三張卡上都對不起來：一階可以，二階不行。從此圖冊一律取無限次可微的",
    "across the equator the second derivatives disagree in all three charts: once, but not twice. From now on atlases are smooth"),
   grid=(("", "f ′", "f ″ ( − )", "f ″ ( + )"), tab([(s, "0", q(a), q(b)) for s, a, b in SID], False)))

 def _b7(self):
  p, r = self._fig(-1.35, -1.35, 1.35, 1.35, cx=LX, w=HW, h=1.5), self._fig(-1.9, -1.9, 1.9, 1.9, cx=RX, w=HW, h=1.5)
  f = [self._sphere(p, INK), self._sphere(r, INK)]
  for k, z, a, b in EQU:
   u = (math.cos(0.5), math.sin(0.5)); f += [self._dot(self._pt(p, a * u[0], a * u[1]), ACCENT_A, 0.045), self._dot(self._pt(r, b * u[0], b * u[1]), ACCENT_B, 0.045)]
  f += [self._top("φ ₁", ACCENT_A, x=LX, w=0.6), self._top("φ ₂", ACCENT_B, x=RX, w=0.6)]
  return self._page(f, [("z ₍ k ₎   =   1 / 2 ᵏ", INK), ("x ₍ k ₎   →   x", ACCENT_A)],
   ("一邊由內，一邊由外，都到一", "from inside and outside, both to one"),
   ("一列點收斂到 x：找一張含有 x 的卡，從某一項起都落在卡裡，而且座標收斂到 x 的座標",
    "points converge to x if, in some chart containing x, they all lie there from some term on and their coordinates converge",
    "換另一張含有 x 的卡，結論不變，因為轉換函數連續；這裡的點從北半球走向赤道",
    "any other chart containing x gives the same verdict, since transitions are continuous; here the points approach the equator"),
   grid=(("k", "z", "‖ φ ₁ ‖", "‖ φ ₂ ‖"), tab([(str(k), ms(z, ".5f"), ms(a, ".5f"), ms(b, ".5f")) for k, z, a, b in EQU])))

 def _b8(self):
  w = self._fig(-1.2, -1.1, 4.2, 1.15, h=1.75); f = [self._sphere(w), self._seg(w, (-1.2, 0), (4.2, 0), INK, 1.6), self._dot(self._pt(w, 0, 1), WARN)]
  for k, z, a, b in POL[:2]:
   p = UP1(a); c = ACCENT_B if k == 1 else ACCENT_A
   f += [self._seg(w, (0, 1), (b, 0), c, 1.8), self._dot(self._pt(w, *p), c), self._dot(self._pt(w, b, 0), c), self._dot(self._pt(w, a, 0), DIM)]
  f.append(self._top("x ₍ k ₎   →   ( 0 , 1 )", WARN, w=1.7))
  return self._page(f, [("φ ₁   →   0", ACCENT_A), ("φ ₂   →   ∞", WARN)],
   ("一張卡擠在一起，一張卡越拉越開", "packed in one chart, spread in the other"),
   ("一列點走向北極：第一張卡上座標走向零，彼此越來越近；第二張卡上卻跑向無窮遠，越離越開",
    "points run to the north pole: in the first chart they close in on zero, in the second they run off, ever farther apart",
    "所以「彼此越來越近」跟卡有關，在流形上沒有意義；收斂有意義，因為它只問極限附近的卡",
    "so getting close to one another depends on the chart and has no meaning on M; convergence does, asking only near the limit"),
   grid=(("k", "z", "φ ₁", "φ ₂"), tab([(str(k), q(z), q(a), str(b)) for k, z, a, b in POL])))

 def _b9(self):
  p, r = self._graph(0, 1, -1, 1, cx=FIG[0], w=2.9), self._graph(-4.4, 0, -1, 1, cx=FIG[0], w=2.9)
  a = lambda x: p(x, 0.42); b = lambda y: r(y, -0.42); f = [self._curve([a(0), a(1)], ACCENT_A, sw=2.6), self._curve([b(-4.4), b(0)], ACCENT_B, sw=2.6)]
  f += [self._ring(a(0)[0], a(0)[1], 0.06, WARN, 2.4, 20), self._ring(a(1)[0], a(1)[1], 0.06, WARN, 2.4, 20), self._ring(b(0)[0], b(0)[1], 0.06, WARN, 2.4, 20)]
  for k in range(1, 7):
   f += [self._dot(a(2.0 ** -k), ACCENT_A, 0.045)] + ([self._dot(b(-k * math.log(2)), ACCENT_B, 0.045), self._curve([a(2.0 ** -k), b(-k * math.log(2))], DIM, sw=1.2)])
  f.append(self._top("( 0 , 1 )", INK, w=1.0))
  return self._page(f, [("x", ACCENT_A), ("log  x", ACCENT_B)],
   ("間隔縮到零，換張卡卻固定", "gaps shrink in one, stay in the other"),
   ("書上把北極挖掉：這列點就沒有極限了，第一張卡上仍然越擠越近，第二張卡上依然不是",
    "the book removes the north pole: the points then have no limit, yet still bunch up in the first chart and not in the second",
    "這裡再補一個更簡單的：開區間用 x 或 log x 當座標，同一列點一邊擠在一起，一邊等距離地走遠",
    "a simpler example of ours: the open interval with coordinate x or log x, where the points bunch up or walk off in equal steps"),
   grid=(("k", "x", "Δ x", "log  x", "Δ log  x"), tab([(str(k), q(x), q(d), ms(l, ".4f"), ms(g, ".4f")) for k, x, d, l, g in ITV], False)), xs=(1.25, 2.15, 3.30, 4.55, 5.70), w=1.05)

 def _b10(self):
  p, r = self._fig(-1.35, -1.35, 1.35, 1.35, cx=LX, w=HW, h=1.5), self._fig(-3, -3, 3, 3, cx=RX, w=HW, h=1.5)
  f = [self._ring(self._pt(p, 0, 0)[0], self._pt(p, 0, 0)[1], abs(self._pt(p, R, 0)[0] - self._pt(p, 0, 0)[0]), c, 2.2) for R, c in ((0.5, ACCENT_A), (0.4, ACCENT_A), (0.3, ACCENT_A), (0.2, ACCENT_A), (0.1, ACCENT_A), (1, DIM))]
  f += [self._ring(self._pt(r, 0, 0)[0], self._pt(r, 0, 0)[1], abs(self._pt(r, R, 0)[0] - self._pt(r, 0, 0)[0]), c, 2.2) for R, c in ((2, ACCENT_B), (2.25, ACCENT_B), (2.5, ACCENT_B), (2.75, ACCENT_B), (3, ACCENT_B), (1, DIM))]
  f += [self._top("φ ₁ ( U )", ACCENT_A, x=LX, w=0.9), self._top("φ ₂ ( U )", ACCENT_B, x=RX, w=0.9)]
  return self._page(f, [("U   :   z   >   3 / 5", INK), ("‖ y ‖   <   1 / 2", ACCENT_A), ("‖ y ‖   >   2", ACCENT_B)],
   ("一邊是圓盤，一邊是圓盤之外", "a disk in one, its outside in the other"),
   ("一個集合在每張卡上的像都是開集，就叫開集；球面上的一頂帽子，在兩張卡上長得完全不同，但都是開的",
    "a set is open if its image in every chart is open; a cap of the sphere looks quite different in the two charts, open in both",
    "函數也可以只定義在開集上，把圖冊限制過去就行；下一集問：什麼時候兩本圖冊算是同一個流形",
    "a function may live on an open set only, with the atlas restricted to it; next: when do two atlases give the same manifold"),
   grid=(("z   >", "φ ₁", "φ ₂"), tab([(q(c), f"‖ y ‖   <   {q(a)}", f"‖ y ‖   >   {q(b)}") for c, a, b in CAP], False)), w=1.7)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE106ZH, AdvCalcE106EN = make(AdvCalcE106Base, "106", prefix="AdvCalcE")

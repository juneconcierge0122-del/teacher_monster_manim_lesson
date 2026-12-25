"""advcalc E97 -- chapter 8, section 10 (book pp. 338-342): contented functions.

The integral is forced on paved functions, and the class is then enlarged by
approximation, just as content was. The running example is

    f(x) = x^2 + (1/2) [x >= 1/3]   on [0, 1), zero elsewhere,

because its jump sits at a point no dyadic grid ever hits: every level has one
bad cell, and that cell is the set A of the definition. The integral is 2/3.

Two places where the printed proofs are not followed to the letter:
  Prop 10.2 -- the exceptional set is printed as |p|; it has to be B - |p|,
               the set whose content the same proof has just made small.
  Prop 10.3 -- the book corrects g by m e_P. The definition says nothing about
               g on the exceptional set, so g is first trimmed to |g| <= m, and
               then the gap can still be 2m; beat 6 shows m alone failing.
The exercises on p. 342 are not solved here.
"""
import math
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import fr, mu, runs
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, disc_cells, ms
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

J1, J2 = Q(1, 3), Q(2, 3)


def f1(x): return x * x + (Q(1, 2) if x >= J1 else 0) if 0 <= x < 1 else Q(0)
def f2(x): return 1 - x if 0 <= x < J2 else Q(0)


def F1(x):
 """An antiderivative of f1 on [0, 1]."""
 return x ** 3 / 3 + max(Q(0), x - J1) / 2


IF = F1(Q(1))
assert IF == Q(2, 3)

# ── beats 0, 1: paved functions ─────────────────────────────────────
STEP = [(Q(0), Q(1, 2), Q(1)), (Q(1, 2), Q(5, 4), Q(5, 2)), (Q(5, 4), Q(2), Q(3, 2))]
FINE = [(Q(0), Q(1, 3), Q(1)), (Q(1, 3), Q(1, 2), Q(1)), (Q(1, 2), Q(1), Q(5, 2)), (Q(1), Q(5, 4), Q(5, 2)), (Q(5, 4), Q(2), Q(3, 2))]


def isum(c): return sum((v * (b - a) for a, b, v in c), Q(0))
def at_step(c, x): return next((v for a, b, v in c if a <= x < b), Q(0))


assert all(at_step(STEP, Q(k, 48)) == at_step(FINE, Q(k, 48)) for k in range(-4, 100))
IST = isum(STEP)
assert IST == isum(FINE) == Q(7, 2)


# ── beats 2, 3, 4: paved approximations ─────────────────────────────
def approx(f, jump, r):
 """(cells of g, the exceptional cell): g is f at each left endpoint."""
 n = 2 ** r
 bad = int(jump * n)
 assert Q(bad, n) < jump < Q(bad + 1, n), "the jump is never on the grid"
 return [(Q(i, n), Q(i + 1, n), f(Q(i, n))) for i in range(n)], bad


def eps1(r):
 """sup |f1 - g1| off the bad cell: x^2 is increasing, so the last cell rules.
 The cells are half open, so the value is approached and never reached."""
 n = 2 ** r
 return Q(n * n - (n - 1) ** 2, n * n)


AP = []
for r in (3, 5, 7, 9):
 n = 2 ** r
 _, bad = approx(f1, J1, r)
 AP.append((r, eps1(r), Q(1, n)))
assert all(b[1] < a[1] and b[2] < a[2] for a, b in zip(AP, AP[1:]))
RG = 4
G1, B1 = approx(f1, J1, RG)
G2, B2 = approx(f2, J2, RG)
assert B1 != B2
N4 = 2 ** RG
EPS = max(eps1(RG), Q(1, N4))               # |f2 - g2| < 1/N off its own bad cell
_xs = [Q(16 * k + 5, 16 * 480) for k in range(480)]   # a grid off both jumps
OFF = [x for x in _xs if int(x * N4) not in (B1, B2)]
SUMERR = max(abs(f1(x) + f2(x) - at_step(G1, x) - at_step(G2, x)) for x in OFF)
PRODERR = max(abs(f1(x) * f2(x) - at_step(G1, x) * at_step(G2, x)) for x in OFF)
M = Q(3, 2)                                 # |f1| < 3/2 and |f2| <= 1 on [0, 1)
assert PRODERR < (2 * M + EPS) * EPS / 10, "the footer says under a tenth"
assert SUMERR < 2 * EPS and PRODERR < (2 * M + EPS) * EPS
assert all(abs(f1(x) - at_step(G1, x)) < EPS and abs(f2(x) - at_step(G2, x)) < EPS for x in OFF)
PB = []
for r in (4, 6, 8, 10):
 e = max(eps1(r), Q(1, 2 ** r))
 PB.append((r, e, 2 * e, (2 * M + e) * e, Q(2, 2 ** r)))

# ── beat 5: the characteristic function of a disc ───────────────────
CEN, RAD = (Q(1, 2), Q(1, 2)), Q(9, 20)
DISC = []
for r in (3, 5, 7, 9):
 a, b = disc_cells(CEN, RAD, r)
 DISC.append((r, Q(len(a), 4 ** r), math.pi * float(RAD) ** 2 - len(a) / 4 ** r))
assert all(0 < b[2] < a[2] for a, b in zip(DISC, DISC[1:])) and DISC[-1][2] < 0.005
D_IN = runs(disc_cells(CEN, RAD, 4)[0], 4)
assert mu(D_IN) == Q(len(disc_cells(CEN, RAD, 4)[0]), 256)


# ── beats 6, 7: paved functions on either side ──────────────────────
def hk(r):
 """The largest paved h below f1 and the smallest paved k above, at level r."""
 n = 2 ** r
 h, k = [], []
 for i in range(n):
  a, b = Q(i, n), Q(i + 1, n)
  h.append((a, b, f1(a)))
  k.append((a, b, b * b + (Q(1, 2) if b > J1 else 0)))
 return h, k


HK = []
for r in (2, 4, 6, 8, 10):
 h, k = hk(r)
 HK.append((r, isum(h), isum(k), isum(k) - isum(h)))
 assert HK[-1][1] < IF < HK[-1][2] and HK[-1][3] == Q(3, 2 * 2 ** r)
H3, K3 = hk(3)
assert all(at_step(H3, x) <= f1(x) <= at_step(K3, x) for x in _xs)
# the printed correction, on the exceptional set, with m = 1, f = -1, g = 1
assert 1 - 1 > -1 and 1 - 2 * 1 <= -1, "g - m is not below f; g - 2m is"

# ── beat 8: integrals over sets ─────────────────────────────────────
S1, S2 = (Q(0), Q(1, 2)), (Q(1, 4), Q(3, 4))
def over(s): return F1(s[1]) - F1(s[0])
OV = [over(S1), over(S2), over((S2[0], S1[1])), over((S1[0], S2[1]))]
assert OV[3] == OV[0] + OV[1] - OV[2]
SUPS1 = Q(1, 4) + Q(1, 2)                   # sup of f1 on [0, 1/2), not attained
assert OV[0] <= SUPS1 * Q(1, 2)

# ── beat 9: shrinking the cells ─────────────────────────────────────
XI = [(x, 1 - (1 - x) ** 2) for x in (Q(1, 4), Q(1, 8), Q(1, 16), Q(1, 32))]
assert all(b[1] < a[1] for a, b in zip(XI, XI[1:]))

# ── beat 10: a continuous function off one point, and Riemann sums ──
RS = []
for r in (2, 4, 6, 8):
 n = 2 ** r
 s = sum((f1(Q(2 * i + 1, 2 * n)) for i in range(n)), Q(0)) / n
 RS.append((r, s, abs(s - IF)))
assert RS[-1][2] < Q(1, 300)


class AdvCalcE97Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 97

 MODE_LABEL = {
  0: {"zh": "定義 10.1：最小的那一類，鋪砌函數", "en": "Definition 10.1: the smallest class, paved functions"},
  1: {"zh": "( 10.2 )：積分被公理逼出來，而且跟寫法無關", "en": "(10.2): the axioms force the integral, however f is written"},
  2: {"zh": "定義 10.2：除了一小塊，處處逼近", "en": "Definition 10.2: close everywhere except on a small set"},
  3: {"zh": "ℱ 1 的驗證：誤差相加，壞集合取聯集", "en": "checking ℱ 1: errors add, bad sets unite"},
  4: {"zh": "命題 10.1：相乘也封閉", "en": "Proposition 10.1: products stay in the class"},
  5: {"zh": "命題 10.2：有容量的集合給出有容量的函數", "en": "Proposition 10.2: contented sets give contented functions"},
  6: {"zh": "命題 10.3：上下各一個鋪砌函數夾住", "en": "Proposition 10.3: trapped between two paved functions"},
  7: {"zh": "定理 10.1：積分存在而且唯一", "en": "Theorem 10.1: the integral exists and is unique"},
  8: {"zh": "定義 10.3：在一個集合上積分", "en": "Definition 10.3: integrating over a set"},
  9: {"zh": "命題 10.4：除了一小塊，均勻連續", "en": "Proposition 10.4: uniformly continuous off a small set"},
  10: {"zh": "結論：不連續點容量為零就可以積", "en": "the upshot: discontinuities of content zero do no harm"},
 }

 def _fgraph(self, at, col=ACCENT_A, sw=3.2):
  return VGroup(self._plot(at, lambda x: x * x, 0.0, 1 / 3, col, sw), self._plot(at, lambda x: x * x + .5, 1 / 3, 1.0, col, sw))

 def _band(self, at, a, b, y0, y1, col, sw=1.6):
  return self._curve([at(a, y0), at(a, y1), at(b, y1), at(b, y0), at(a, y0)], col, sw=sw)

 def _b0(self):
  at = self._graph(0, 2, -0.1, 2.8)
  g = VGroup(self._axis(at, 0, 2), self._steps(at, STEP, ACCENT_A, 4.0))
  for (a, b, v), c in zip(STEP, (ACCENT_B, ACCENT_C, WARN)): g.add(self._curve([at(a, 0), at(a, v), at(b, v), at(b, 0)], c, sw=1.6))
  g.add(self._top("f   =   Σ  c ᵢ  e ₍ □ ᵢ ₎", ACCENT_A, w=2.0))
  g.add(self._side([(f"c ₁   =   {fr(STEP[0][2])}", ACCENT_B), (f"c ₂   =   {fr(STEP[1][2])}", ACCENT_C), (f"c ₃   =   {fr(STEP[2][2])}", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("e ₍ p ₎   ∈   ℱ", ACCENT_B), ("ℱ 1        ⇒        Σ  c ᵢ  e ₍ □ ᵢ ₎   ∈   ℱ", ACCENT_A), ("ℱ ₚ   ⊂   ℱ", ACCENT_A), ("𝔇 min        ↔        ℱ ₚ", DIM), ("𝔇 con        ↔        ℱ con", DIM)), y0=0.90, dy=0.36))
  g.add(self._cap("每一塊上是常數，塊數有限", "constant on each block, finitely many blocks"))
  return g.add(self._foot(
   "做法跟造容量時一模一樣：先看公理逼你收下哪些函數，那就是最小的理論",
   "the plan repeats the construction of content: first see which functions the axioms force on you",
   "矩形的特徵函數一定要收，線性組合也就一定要收，這些階梯函數叫鋪砌函數",
   "characteristic functions of rectangles are compulsory, hence so are their combinations: the paved functions"))

 def _b1(self):
  at = self._graph(0, 2, -0.1, 2.8)
  g = VGroup(self._axis(at, 0, 2), self._steps(at, STEP, ACCENT_A, 4.0))
  for a, b, v in FINE[1:]:
   g.add(self._curve([at(a, 0), at(a, v)], ACCENT_C if a in (Q(1, 3), Q(1)) else ACCENT_B, sw=2.2))
  g.add(self._top("p   ,   q", ACCENT_B, w=1.0))
  g.add(self._side([(f"| p |   :   {len(STEP)}  □", ACCENT_B), (f"| q |   :   {len(FINE)}  □", ACCENT_C), (f"∫  f   =   {fr(IST)}", ACCENT_A)], y0=0.50, dy=0.40))
  t = lambda c: "   +   ".join(f"{fr(v)} × {fr(b - a)}".replace(" / ", "/") for a, b, v in c)
  g.add(self._table((("∫  f   =   Σ  c ᵢ  μ ( □ ᵢ )", ACCENT_A), (t(STEP) + f"   =   {fr(IST)}", ACCENT_B), (t(FINE[:3]), ACCENT_C), ("+   " + t(FINE[3:]) + f"   =   {fr(isum(FINE))}", ACCENT_C)), y0=0.90, dy=0.36))
  g.add(self._cap("切成三塊或五塊，和是同一個數", "three blocks or five, the sum is the same number"))
  return g.add(self._foot(
   "線性加上「方塊的積分等於容量」，鋪砌函數的積分就只能是高度乘大小再加起來",
   "linearity and the value on rectangles leave one choice: height times size, summed over the blocks",
   "同一個函數可以有兩種切法，所以要檢查兩個和相等；辦法還是取共同細分",
   "one function can be cut two ways, so the two sums must be shown equal, and a common refinement does it again"))

 def _b2(self):
  at = self._graph(0, 1, -0.05, 1.6)
  n = N4
  g = VGroup(self._axis(at, 0, 1), self._fgraph(at), self._steps(at, [c for i, c in enumerate(G1) if i != B1], ACCENT_B, 3.0))
  g.add(self._band(at, Q(B1, n), Q(B1 + 1, n), 0, 1.5, WARN))
  g.add(self._top("| f  −  g |   <   ε            x   ∉   A", ACCENT_A, w=2.6))
  g.add(self._side([("f", ACCENT_A), ("g", ACCENT_B), ("A   ∋   1 / 3", WARN)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "ε", "μ ( A )"), [((str(r), ms(e, ".5f"), ms(d, ".5f")), ACCENT_A if r == 9 else ACCENT_B) for r, e, d in AP], (1.90, 3.50, 5.10), y0=0.90, dy=0.34, w=1.5))
  g.add(self._cap("跳躍永遠關在一格裡，那一格越來越小", "the jump stays in one cell, and that cell shrinks"))
  return g.add(self._foot(
   "只收階梯函數太少。放寬的辦法是：容許一小塊集合 A 上完全不管，其餘地方誤差小於 ε",
   "step functions are too few, so relax: ignore a small set A altogether and ask for an error under epsilon elsewhere",
   "這個例子在三分之一處跳了二分之一，二進的格線永遠切不到那一點，所以每一層都剛好有一格要丟",
   "the example jumps by one half at one third, a point no dyadic grid reaches, so every level discards exactly one cell"))

 def _b3(self):
  at = self._graph(0, 1, -0.05, 1.95); n = N4
  g = VGroup(self._axis(at, 0, 1))
  s = lambda x: (x * x + (.5 if x >= 1 / 3 else 0)) + (1 - x if x < 2 / 3 else 0)
  for a, b in ((0.0, .3333), (.3334, .6666), (.6667, .9999)): g.add(self._plot(at, s, a, b, ACCENT_A, 3.2))
  g.add(self._steps(at, [(a, b, v + G2[i][2]) for i, (a, b, v) in enumerate(G1) if i not in (B1, B2)], ACCENT_B, 2.6))
  for b in (B1, B2): g.add(self._band(at, Q(b, n), Q(b + 1, n), 0, 1.75, WARN))
  g.add(self._top("f ₁  +  f ₂", ACCENT_A, w=1.4))
  g.add(self._side([("f ₁  +  f ₂", ACCENT_A), ("g ₁  +  g ₂", ACCENT_B), ("A ₁   ∪   A ₂", WARN)], y0=0.50, dy=0.40))
  g.add(self._table(((f"r   =   {RG}            ε   =   {ms(EPS)}", DIM), ("| ( f ₁ + f ₂ )  −  ( g ₁ + g ₂ ) |   <   2 ε", ACCENT_A), (f"{ms(SUMERR)}   <   {ms(2 * EPS)}", ACCENT_B),
                     (f"μ ( A ₁ ∪ A ₂ )   =   2 / {n}   =   {ms(Q(2, n))}", WARN), ("ℱ 2        ( T g , T A )", ACCENT_C)), y0=0.90, dy=0.36))
  g.add(self._cap("兩個跳躍，兩格壞的，其餘都逼得住", "two jumps, two bad cells, and control everywhere else"))
  return g.add(self._foot(
   "兩個都逼得住，和也逼得住：誤差最多兩倍，丟掉的集合取聯集，大小最多也是兩倍",
   "if two functions can be approximated so can their sum: at most twice the error, and at most twice the discarded set",
   "平移更簡單，把階梯函數和壞集合一起搬過去就好；三條公理就這樣過關",
   "translation is simpler still, since the step function and the bad set move together, and the axioms check out"))

 def _b4(self):
  at = self._graph(0, 1, -0.05, 0.75); n = N4
  p = lambda x: (x * x + (.5 if x >= 1 / 3 else 0)) * (1 - x if x < 2 / 3 else 0)
  g = VGroup(self._axis(at, 0, 1))
  for a, b in ((0.0, .3333), (.3334, .6666), (.6667, 1.0)): g.add(self._plot(at, p, a, b, ACCENT_A, 3.2))
  g.add(self._steps(at, [(a, b, v * G2[i][2]) for i, (a, b, v) in enumerate(G1) if i not in (B1, B2)], ACCENT_B, 2.6))
  for b in (B1, B2): g.add(self._band(at, Q(b, n), Q(b + 1, n), 0, .68, WARN))
  g.add(self._top("f ₁  f ₂", ACCENT_A, w=1.0))
  g.add(self._side([("f ₁  f ₂", ACCENT_A), ("g ₁  g ₂", ACCENT_B), (f"r   =   {RG}   :   {ms(PRODERR)}", INK), (f"( 2 M + ε ) ε   =   {ms((2 * M + EPS) * EPS)}", DIM)], y0=0.62, dy=0.36))
  g.add(self._sym(0.98, "| f ₁ f ₂  −  g ₁ g ₂ |   ≤   | f ₁ | | f ₂  −  g ₂ |  +  | g ₂ | | f ₁  −  g ₁ |", INK, 15, x=3.55, w=5.2))
  g.add(self._grid(("r", "ε", "( 2 M + ε ) ε", "μ ( A ₁ ∪ A ₂ )"), [((str(r), ms(e, ".5f"), ms(b, ".5f"), ms(d, ".5f")), ACCENT_A if r == 10 else ACCENT_B) for r, e, _, b, d in PB], (1.40, 2.60, 4.05, 5.60), y0=0.62, dy=0.29, w=1.4))
  g.add(self._cap("常數 M 是二分之三，兩欄一起往零走", "with M equal to three halves, both columns go to zero"))
  return g.add(self._foot(
   "相乘也封閉：把誤差拆成兩項，一項靠第一個函數有界，另一項靠第二個階梯函數也有界",
   "products work too: split the error in two, one part using a bound on the first function, the other on the second step function",
   "圖旁邊那個小數是取樣看到的誤差，不到保證上限的十分之一；上限不必緊，會往零走就夠了",
   "the sampled error beside the figure is under a tenth of the guaranteed bound; a bound need only tend to zero"))

 def _b5(self):
  w = self._fig(0, 0, 1, 1)
  c = self._pt(w, *CEN)
  g = VGroup(self._draw(w, D_IN, ACCENT_B, sw=0.8, fill=0.32), self._ring(c[0], c[1], float(RAD) * w[2], ACCENT_A, sw=3.0))
  g.add(self._top("B   −   |  p  |", WARN, w=1.4))
  g.add(self._side([("e ₍ B ₎", ACCENT_A), ("e ₍ p ₎", ACCENT_B), ("A   =   B  −  | p |", WARN)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "μ ( p )", "μ ( B − | p | )"), [((str(r), ms(a, ".5f"), ms(d, ".5f")), ACCENT_A if r == 9 else ACCENT_B) for r, a, d in DISC], (1.70, 3.30, 5.10), y0=0.90, dy=0.34, w=1.6))
  g.add(self._cap("沒塗到的那一圈就是要丟掉的集合", "the unshaded rim is the set thrown away"))
  return g.add(self._foot(
   "有容量的集合，特徵函數就是有容量的函數：用內鋪砌的特徵函數去逼，只在沒蓋到的那一圈上不同",
   "for a contented set, the function of an inner paving differs from that of the set only on the uncovered rim",
   "書上這裡把壞集合印成內鋪砌本身；照證明的上一行，應該是集合扣掉內鋪砌，畫面用後者",
   "the book prints the inner paving itself as the bad set; by the line before it must be the difference, as shown here"))

 def _b6(self):
  at = self._graph(0, 1, -0.05, 1.6)
  g = VGroup(self._axis(at, 0, 1), self._steps(at, H3, ACCENT_B, 3.0), self._steps(at, K3, ACCENT_C, 3.0), self._fgraph(at, ACCENT_A, 2.4))
  g.add(self._top("h   ≤   f   ≤   k", ACCENT_A, w=1.6))
  g.add(self._side([("k", ACCENT_C), ("f", ACCENT_A), ("h", ACCENT_B), (f"∫ ( k − h )   =   {fr(HK[0][3] / 2)}", INK)], y0=0.62, dy=0.36))
  g.add(self._table((("f   ∈   ℱ con        ⇔        ∀ ε   ∃  h  ,  k   ∈   ℱ ₚ", ACCENT_A), ("h   ≤   f   ≤   k            ∫ ( k  −  h )   <   ε", ACCENT_A), ("h  ,  k   =   g   ∓   ( ε  e ₍ R ₎   +   2 m  e ₍ P ₎ )", ACCENT_C),
                     ("| g |   ≤   m            | f |   ≤   m            A   ⊂   P", DIM), ("m  =  1 ,  f  =  − 1 ,  g  =  1   :      g − m  =  0  >  f", WARN)), y0=0.95, dy=0.36))
  g.add(self._cap("只扣一個 m 不夠，最後一行就是反例", "subtracting a single m is not enough, as the last line shows"))
  return g.add(self._foot(
   "另一種說法更好用：上下各找一個階梯函數把它夾住，兩者的積分要多近有多近",
   "a handier form: step functions above and below, with integrals as close as one likes",
   "書上的修正量寫一個 m；壞集合上兩者最多差兩個 m，所以這裡先把 g 截到 m 以內，再用 2m",
   "the book corrects by m, but on the bad set the two may differ by twice that, so g is trimmed to m and 2m is used"))

 def _b7(self):
  at = self._graph(0, 1, -0.05, 1.6)
  h, k = hk(5)
  g = VGroup(self._axis(at, 0, 1), self._steps(at, h, ACCENT_B, 2.4), self._steps(at, k, ACCENT_C, 2.4))
  g.add(self._top("lub  ∫ h   =   ∫ f   =   glb  ∫ k", ACCENT_A, w=2.7))
  g.add(self._side([("∫ f   =   1/3  +  1/2 × 2/3", INK), (f"=   {fr(IF)}", ACCENT_A), ("Δ   =   3 / 2 N", DIM)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "∫  h", "∫  k", "Δ"), [((str(r), ms(a, ".5f"), ms(b, ".5f"), ms(d, ".5f")), ACCENT_A if r == 10 else ACCENT_B) for r, a, b, d in HK], (1.50, 2.90, 4.30, 5.70), y0=0.95, dy=0.31))
  g.add(self._cap("從上從下都走向三分之二", "from above and from below, both reach two thirds"))
  return g.add(self._foot(
   "任何滿足公理的積分都要保持大小順序，所以一定落在每一對階梯積分之間，值就唯一了",
   "any integral obeying the axioms keeps order, so it lies between every such pair, and its value is forced",
   "反過來，就把那個共同的極限定義成積分，四條公理都從階梯函數那邊繼承過來",
   "conversely, define the integral as that common limit, and the four axioms are inherited from the step functions"))

 def _b8(self):
  at = self._graph(0, 1, -0.32, 1.6)
  g = VGroup(self._axis(at, 0, 1), self._fgraph(at))
  g.add(self._curve([at(S1[0], -.12), at(S1[1], -.12)], ACCENT_B, sw=6), self._curve([at(S2[0], -.25), at(S2[1], -.25)], ACCENT_C, sw=6))
  for x, c in ((S1[1], ACCENT_B), (S2[0], ACCENT_C), (S2[1], ACCENT_C)): g.add(self._curve([at(x, 0), at(x, f1(x))], c, sw=1.6))
  g.add(self._top("∫ ₍ A ₎  f   =   ∫  e ₍ A ₎  f", ACCENT_A, w=2.3))
  g.add(self._side([("A ₁   =   [ 0 , 1/2 )", ACCENT_B), ("A ₂   =   [ 1/4 , 3/4 )", ACCENT_C)], y0=0.40, dy=0.45))
  F = lambda q: fr(q).replace(" / ", "/")
  g.add(self._table(((f"∫ ₍ A ₁ ₎ f   =   {F(OV[0])}            ∫ ₍ A ₂ ₎ f   =   {F(OV[1])}", INK), (f"∫ ₍ A ₁ ∩ A ₂ ₎ f   =   {F(OV[2])}", WARN), (f"∫ ₍ A ₁ ∪ A ₂ ₎ f   =   {F(OV[3])}", ACCENT_A),
                     (f"{F(OV[0])}  +  {F(OV[1])}  −  {F(OV[2])}   =   {F(OV[3])}", ACCENT_A), (f"| ∫ ₍ A ₁ ₎ f |   ≤   {F(SUPS1)}  ×  1/2   =   {F(SUPS1 / 2)}", DIM)), y0=0.95, dy=0.36))
  g.add(self._cap("重疊的部分算了兩次，扣掉一次", "the overlap is counted twice, so subtract it once"))
  return g.add(self._foot(
   "在集合上積分，就是先乘上那個集合的特徵函數再積；前面證過乘積封閉，所以沒有新東西要造",
   "to integrate over a set, multiply by its characteristic function first; products are in the class, so nothing new is needed",
   "聯集的積分等於兩個相加扣掉交集；大小不超過函數在集合上的上確界乘以集合的容量",
   "over a union, add the two and take off the intersection; the size is at most the sup on the set times its content"))

 def _b9(self):
  w = self._fig(0, 0, 3, 1.6)
  xs, ys, xi = (0, .8, 2.0, 3.0), (0, .7, 1.6), .25
  big = [((a, c), (b, d)) for a, b in zip(xs, xs[1:]) for c, d in zip(ys, ys[1:])]
  def sh(r):
   (a, c), (b, d) = r
   return ((a + (b - a) * xi / 2, c + (d - c) * xi / 2), (b - (b - a) * xi / 2, d - (d - c) * xi / 2))
  g = VGroup(self._draw(w, big, WARN, sw=1.4, fill=0.16), self._draw(w, [sh(r) for r in big], ACCENT_B, sw=2.0, fill=0.30))
  g.add(self._top("□ ′ ᵢ   ⊂   □ ᵢ", ACCENT_B, w=1.4))
  g.add(self._side([("1  −  ξ", ACCENT_B), ("μ ( □ ′ )   =   ( 1 − ξ ) ⁿ  μ ( □ )", ACCENT_B), ("ξ   =   1 / 4", DIM)], y0=0.50, dy=0.40))
  g.add(self._sym(0.95, "| f ( x )  −  f ( y ) |   <   ε        ⇐        ‖ x − y ‖   <   η  ,   x , y   ∉   A", ACCENT_A, 15, x=3.55, w=5.2))
  g.add(self._grid(("ξ", "1  −  ( 1 − ξ ) ²"), [((fr(x), ms(l, ".5f")), ACCENT_A if x == Q(1, 32) else ACCENT_B) for x, l in XI], (2.40, 4.60), y0=0.58, dy=0.29, w=2.2))
  g.add(self._cap("縫有寬度，所以夠近的兩點不會分屬兩塊", "the gaps have width, so close points share a block"))
  return g.add(self._foot(
   "把每一塊往中心縮一點，塊與塊之間就有了縫；兩點近到跨不過縫，就一定在同一塊裡",
   "shrink each block toward its centre and gaps open up; two points too close to cross a gap are in the same block",
   "同一塊裡階梯函數值相同，原函數就差不到 ε；縫的總容量隨 ξ 往零走，併進壞集合",
   "on one block the step function is constant, so f varies by less than epsilon, and the gaps join the small bad set"))

 def _b10(self):
  at = self._graph(0, 1, -1.1, 1.1)
  pts = [0.02 * (1 / 0.02) ** (k / 380) for k in range(381)]
  g = VGroup(self._axis(at, 0, 1), self._path_at(at, [(x, math.sin(1 / x)) for x in pts], ACCENT_A), self._band(at, 0, 0.05, -1, 1, WARN))
  g.add(self._top("sin ( 1 / x )            ( 0 , 1 ]", ACCENT_A, w=2.2))
  g.add(self._side([("A   =   [ 0 , δ )", WARN), ("μ ( A )   =   δ", WARN)], y0=0.40, dy=0.45))
  g.add(self._sym(0.98, "f   =   x ²  +  ( 1/2 )  [ x  ≥  1/3 ]            ∫ f   =   2 / 3", DIM, 15, x=3.55, w=5.2))
  g.add(self._grid(("r", "Σ  f ( x ᵢ )  μ ( □ ᵢ )", "| ∫ f  −  Σ |"), [((str(r), ms(s, ".6f"), ms(d, ".6f")), ACCENT_A if r == 8 else ACCENT_B) for r, s, d in RS], (1.50, 3.20, 5.20), y0=0.65, dy=0.30, w=1.8))
  g.add(self._cap("有跳躍的函數，照樣積得出來", "a function with a jump integrates all the same"))
  return g.add(self._foot(
   "有界、支集緊緻、不連續點的容量是零，這樣的函數都積得出來；左邊那個在零附近震盪不停，也算數",
   "bounded, compactly supported, discontinuous only on a null set: that is enough, even for the oscillation on the left",
   "右表是取中點的 Riemann 和；下一節是這一章的主定理，換變數時積分怎麼變",
   "the table shows midpoint Riemann sums; next comes the main theorem of the chapter, change of variables"))

 def _path_at(self, at, pts, color, sw=1.8):
  return self._curve([at(*p) for p in pts], color, sw=sw, maxn=400)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE97ZH, AdvCalcE97EN = make(AdvCalcE97Base, "97", prefix="AdvCalcE")

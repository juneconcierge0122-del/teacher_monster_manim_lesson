"""advcalc E102 -- chapter 8, section 13 (book pp. 351-355 upper half).

Absolutely integrable functions: truncation, the definition, the two power
criteria, uniform absolute integrability, Propositions 13.1 and 13.3, and the
change of variables formula. Exercises 13.1-13.3 (the Gaussian among them) are
mentioned as such and not solved.

All examples are ours except f_k = k^-n e_box. Closed forms are checked against
quadrature. Misprints on p. 352 that do not affect the statements (Cl_n for
C Omega_n, a missing minus sign in ||x - x0||^k, C^(n-1) for C^n and an exponent
over n that should be over k) are recorded in the script notes.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import PANEL_X, PanelArt, SQ, ms
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi


def simpson(f, a, b, n=2000):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


# ── beats 0 to 2: x^-1/2 up to 1, then x^-2; the total is 3 ─────────
FN = lambda x: x ** -0.5 if x <= 1 else x ** -2
CUT = []
for m in (2, 4, 16, 64, 256):
 good, bad = 3 - 2 / m, 1 + 2 * math.log(m)
 if m <= 16:
  p = [0, 1 / m ** 2, 1 / m, 1, m]
  assert abs(sum(simpson(lambda x: min(m, FN(max(x, 1e-12))), a, b) for a, b in zip(p, p[1:])) - good) < 1e-3
  assert abs(sum(simpson(lambda x: min(m, 1 / max(x, 1e-12)), a, b) for a, b in zip(p, p[1:])) - bad) < 1e-3
 CUT.append((m, good, bad))
AEP = [(k, 2 / 2 ** k, 1 / 2 ** k, 3 - 3 / 2 ** k) for k in (2, 4, 6, 8)]   # delta = 4^-k, R = 2^k
assert abs(simpson(FN, 1 / 16, 1) + simpson(FN, 1 + 1e-12, 4) - AEP[0][3]) < 1e-6

# ── beats 3, 4: powers of the distance in the plane ─────────────────
FAR = [(R, 2 * PI * (R - 1), 2 * PI * math.log(R), 2 * PI * (1 - 1 / R)) for R in (10, 100, 1000, 10000)]
NEAR = [(d, 2 * PI * (1 - 1 / d), 2 * PI * math.log(d), 2 * PI * (d - 1)) for d in (10, 100, 1000, 10000)]
for k in (1, 2, 3):
 assert abs(2 * PI * simpson(lambda r: r ** (1 - k), 1, 10) - FAR[0][k]) < 1e-3
 assert abs(2 * PI * simpson(lambda r: r ** (1 - k), 0.1, 1) - NEAR[0][k]) < 1e-3

# ── beat 6: cos(x/k) / (1 + x^2) ────────────────────────────────────
UNI = []
for k in (1, 2, 4, 8, 16):
 v = PI * math.exp(-1 / k)
 num = 2 * simpson(lambda x: math.cos(x / k) / (1 + x * x), 0, 400, 40000)
 assert abs(num - v) < 2e-2
 sup = max((1 - math.cos(x / k)) / (1 + x * x) for x in [i / 100 for i in range(5000)])
 assert sup <= 1 / (2 * k * k)
 UNI.append((k, 1 / (2 * k * k), v))

# ── beat 7: exp(-xy) over 1 <= x <= 2, y >= 0 ───────────────────────
SWP = []
for Y in (1, 2, 4, 8, 12):
 a = simpson(lambda x: (1 - math.exp(-x * Y)) / x, 1, 2)
 b = simpson(lambda y: (math.exp(-y) - math.exp(-2 * y)) / y if y else 1.0, 0, Y)
 assert abs(a - b) < 1e-9 and 0 < math.log(2) - a < math.exp(-Y)
 SWP.append((Y, a, b, math.exp(-Y)))

# ── beat 8: (x^2 - y^2) / (x^2 + y^2)^2 on the unit square ──────────
ff = lambda x, y: (x * x - y * y) / (x * x + y * y) ** 2
ABS = []
for q in (2, 4, 8, 16, 32):
 x = 1 / q
 v = 1 / x - 1 / (1 + x * x)
 assert abs(simpson(lambda y: ff(x, y), 0, 1) - 1 / (1 + x * x)) < 1e-6
 assert abs(simpson(lambda y: ff(x, y), 0, x) - simpson(lambda y: ff(x, y), x, 1) - v) < 1e-6
 ABS.append((q, 1 / (1 + x * x), v))
assert abs(simpson(lambda x: 1 / (1 + x * x), 0, 1) - PI / 4) < 1e-12

# ── beat 9: F(t, x) = exp(-t |x|), so f(t) = 2/t ────────────────────
T0 = Q(3, 2)
DF = float(-2 / T0 ** 2)
assert abs(-2 * simpson(lambda x: x * math.exp(-1.5 * x), 0, 40) - DF) < 1e-6
assert abs(2 * simpson(lambda x: math.exp(-1.5 * x), 0, 40) - 4 / 3) < 1e-6
QUO = [(k, float((2 / (T0 + Q(1, 2 ** k)) - 2 / T0) * 2 ** k)) for k in (4, 6, 8, 10)]
assert abs(QUO[-1][1] - DF) < 1e-3

# ── beat 10: 1 / (1 + x^2 + y^2)^2 over disks and over squares ──────


def line(x, R):
 c = math.sqrt(1 + x * x)
 return 2 * (R / (2 * c * c * (c * c + R * R)) + math.atan(R / c) / (2 * c ** 3))


EXH = []
for R in (1, 2, 4, 8, 16):
 d = PI * R * R / (1 + R * R); s = 2 * simpson(lambda x: line(x, R), 0, R)
 assert abs(2 * PI * simpson(lambda r: r / (1 + r * r) ** 2, 0, R) - d) < 1e-6 and d < s < PI
 EXH.append((R, d, s))


class AdvCalcE102Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 102

 MODE_LABEL = {
  0: {"zh": "太高或太遠：先切掉再說", "en": "too tall or too long: cut first"},
  1: {"zh": "放寬切口，看會不會停", "en": "relax the cut and see whether it settles"},
  2: {"zh": "絕對可積：剩下的都很小", "en": "absolutely integrable: the rest is small"},
  3: {"zh": "跑到無窮遠：要降得比維數快", "en": "at infinity: decay faster than the dimension"},
  4: {"zh": "在一點爆掉：要比維數慢", "en": "at a point: blow up slower than the dimension"},
  5: {"zh": "均勻收斂還不夠", "en": "uniform convergence is not enough"},
  6: {"zh": "均勻絕對可積：同一塊集合管全部", "en": "uniformly absolutely integrable: one set for all"},
  7: {"zh": "命題 13.1：換積分順序", "en": "Proposition 13.1: changing the order"},
  8: {"zh": "條件拿掉，順序就會改變答案", "en": "drop the hypothesis and the order matters"},
  9: {"zh": "命題 13.3：在積分裡面微分", "en": "Proposition 13.3: differentiating inside"},
  10: {"zh": "變數變換公式照樣成立", "en": "the change of variables formula survives"},
 }

 def _hump(self, at, M=None, a=0.02, b=4.0):
  n = 160; x = [a * (b / a) ** (k / n) for k in range(n + 1)]
  return [at(t, min(M, FN(t)) if M else FN(t)) for t in x]

 def _b0(self):
  at = self._graph(0, 4, 0, 3.4); M = 2.0; A = 2.8
  g = VGroup(self._axis(at, 0, 4), self._curve(self._hump(at, None, 1 / 3.3 ** 2), DIM, sw=2.0))
  g.add(self._curve([at(0, 0), at(0, M)] + self._hump(at, M, 0.01, A) + [at(A, 0)], ACCENT_A, sw=3.2))
  g.add(self._curve([at(0, M), at(1.6, M)], WARN, sw=1.6))
  g.add(self._top("f   ,   f ₍ A ₎ ᴹ", ACCENT_A, w=1.3))
  g.add(self._side([("x   ≤   1   :   x ⁻ ¹ ᐟ ²", DIM), ("x   >   1   :   x ⁻ ²", DIM), ("M   =   2", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("x   ∉   A        :        0", DIM), ("x   ∈   A   ,   | f ( x ) |   >   M        :        M", WARN), ("x   ∈   A   ,   | f ( x ) |   ≤   M        :        f ( x )", ACCENT_A), ("f ₍ A ₎ ᴹ   ∈   ℱ con", ACCENT_B)), y0=0.88, dy=0.42))
  g.add(self._cap("切完之後有界，支集也緊緻", "after the cut: bounded, with compact support"))
  return g.add(self._foot(
   "前面只積有界、支集緊緻的函數；這條曲線在零的旁邊衝到無窮高，右邊的尾巴又拖到無窮遠",
   "so far functions were bounded with compact support; this one shoots up near zero and trails off to infinity",
   "辦法是切：集合 A 外面改成零，高過 M 的地方壓到 M，切完就是積得出來的函數",
   "the remedy is to cut: zero outside a set A, flattened to M wherever it is taller, and what remains can be integrated"))

 def _b1(self):
  at = self._graph(0, 4, 0, 3.4); g = VGroup(self._axis(at, 0, 4))
  for M, c in ((1.0, DIM), (2.0, ACCENT_C), (3.2, ACCENT_A)):
   g.add(self._curve([at(0, 0), at(0, M)] + self._hump(at, M, 0.01, 1 + 0.9 * M) + [at(1 + 0.9 * M, 0)], c, sw=2.4))
  g.add(self._top("M   →   ∞   ,   A   →   ( 0 , ∞ )", ACCENT_A, w=2.6))
  g.add(self._side([("A   =   ( 0 , M ]", INK), ("∫ f ₍ A ₎ ᴹ   =   3  −  2 / M", ACCENT_A), ("∫ h ₍ A ₎ ᴹ   =   1  +  2  log  M", WARN)], y0=0.50, dy=0.40))
  g.add(self._grid(("M", "f", "h   =   1 / x"), [((str(m), ms(a, ".5f"), ms(b, ".5f")), ACCENT_A if m == 256 else ACCENT_B) for m, a, b in CUT], (1.70, 3.35, 5.10), y0=0.95, dy=0.31, w=1.6))
  g.add(self._cap("一欄停在三，另一欄一直長", "one column stops at three, the other keeps growing"))
  return g.add(self._foot(
   "把切口慢慢放寬，左欄的積分停在三；右欄換成 1/x，每放寬一次就再長一截",
   "relax the cut and the first column settles at three; with 1/x instead, every relaxation adds another piece",
   "所以有些函數切掉的部分越來越不重要，有些永遠重要；下面的定義要分辨的就是這個",
   "for some functions what is cut off matters less and less, for others it always matters: that is what the definition detects"))

 def _b2(self):
  at = self._graph(0, 4, 0, 3.4); g = VGroup(self._axis(at, 0, 4), self._curve(self._hump(at, None, 1 / 3.3 ** 2), DIM, sw=1.8)); d, R = 0.25, 2.8
  g.add(self._curve([at(d, 0)] + self._hump(at, None, d, R) + [at(R, 0)], ACCENT_A, sw=3.2), self._curve([at(d, 0), at(R, 0)], ACCENT_A, sw=5))
  g.add(self._top("A ₍ ε ₎   =   [ δ , R ]", ACCENT_A, w=1.7))
  g.add(self._side([("( 0 , δ )   :   2 √ δ", WARN), ("( R , ∞ )   :   1 / R", WARN), ("2 √ δ  +  1 / R   ≤   ε", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "B  ∩  A ₍ ε ₎   =   ∅        ⇒        ∫  | f ₍ B ₎ ᴹ |   <   ε            ∀  M", ACCENT_A, 15, x=PANEL_X, w=4.9))
  g.add(self._grid(("δ", "R", "2 √ δ  +  1 / R", "∫  f ₍ [δ,R] ₎"), [((f"1 / {4 ** k}", str(2 ** k), ms(a + b, ".5f"), ms(v, ".5f")), ACCENT_A if k == 8 else ACCENT_B) for k, a, b, v in AEP], (1.55, 2.60, 4.05, 5.60), y0=0.68, dy=0.25, w=1.6))
  g.add(self._cap("中間留得夠多，兩頭就可以不管", "keep enough of the middle and the ends do not matter"))
  return g.add(self._foot(
   "定義：任給 ε，都找得到一塊集合 A，f 在上面有界，而不管在外面怎麼取、怎麼切，積分都小於 ε",
   "the definition: for every ε there is a set A on which f is bounded, while off A every choice and every cut integrates below ε",
   "兩種不同的切法最多差 2ε，所以極限跟切法無關，這個極限就叫作 f 的積分",
   "two ways of cutting differ by at most 2ε, so the limit does not depend on the way, and it is called the integral of f"))

 def _b3(self):
  at = self._graph(1, 6, 0, 1.15); g = VGroup(self._axis(at, 1, 6))
  for k, c in ((1, WARN), (2, ACCENT_C), (3, ACCENT_A)): g.add(self._plot(at, lambda r: r ** (1 - k), 1, 6, c))
  g.add(self._top("r  ×  r ⁻ ᵏ        n  =  2", INK, w=2.0))
  g.add(self._side([("k   =   1", WARN), ("k   =   2", ACCENT_C), ("k   =   3   >   n", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._grid(("R", "k   =   1", "k   =   2", "k   =   3"), [((str(R), ms(a, ".1f"), ms(b, ".4f"), ms(c, ".4f")), ACCENT_A if R == 10000 else ACCENT_B) for R, a, b, c in FAR], (1.50, 2.85, 4.30, 5.70), y0=0.92, dy=0.36, w=1.4))
  g.add(self._cap("只有最右欄停下來，停在 2π", "only the last column stops, at 2π"))
  return g.add(self._foot(
   "平面上離原點 1 到 R 的環，積距離的負 k 次方；環的周長隨 r 變大，所以函數要降得比維數還快",
   "integrate the distance to the power −k over the ring from 1 to R: the ring lengthens with r, so decay must beat the dimension",
   "判準：f 有界、在每塊有容量的集合上可積，而且乘上距離的 k 次方仍然有界，其中 k 大於 n，就絕對可積",
   "the test: f bounded, integrable on contented sets, and still bounded after multiplying by the k-th power, for some k above n"))

 def _b4(self):
  at = self._graph(0, 1, 0, 5); g = VGroup(self._axis(at, 0, 1))
  g.add(self._plot(at, lambda r: 1.0, 0.0, 1, ACCENT_A), self._plot(at, lambda r: 1 / r, 0.21, 1, ACCENT_C), self._plot(at, lambda r: r ** -2, 0.46, 1, WARN))
  g.add(self._top("r  ×  r ⁻ ᵏ        n  =  2", INK, w=2.0))
  g.add(self._side([("k   =   1   <   n", ACCENT_A), ("k   =   2", ACCENT_C), ("k   =   3", WARN)], y0=0.50, dy=0.40))
  g.add(self._grid(("δ", "k   =   1", "k   =   2", "k   =   3"), [((f"1 / {d}", ms(a, ".4f"), ms(b, ".4f"), ms(c, ".1f")), ACCENT_A if d == 10000 else ACCENT_B) for d, a, b, c in NEAR], (1.50, 2.85, 4.30, 5.70), y0=0.92, dy=0.36, w=1.4))
  g.add(self._cap("這次停下來的是最左欄", "this time it is the first column that stops"))
  return g.add(self._foot(
   "同樣的函數，改看原點附近：挖掉半徑 δ 的小圓盤再讓它縮小，這次要 k 小於維數才停得下來",
   "the same functions near the origin: remove a disk of radius δ and shrink it; now k has to be below the dimension",
   "奇異的地方如果是 l 維的平面而不是一點，就改成 k 小於 n − l；兩個判準的方向剛好相反",
   "if the trouble sits on a plane of dimension l instead of a point, k must be below n − l: the two tests point opposite ways"))

 def _b5(self):
  at = self._graph(0, 8, 0, 1.1); g = VGroup(self._axis(at, 0, 8))
  for k, c in ((1, WARN), (2, ACCENT_C), (4, ACCENT_B), (8, ACCENT_A)): g.add(self._curve([at(0, 0), at(0, 1 / k), at(k, 1 / k), at(k, 0)], c, sw=2.8))
  g.add(self._top("f ₖ   =   ( 1 / k )  e ₍ [0,k) ₎", ACCENT_A, w=2.2))
  g.add(self._side([("k   =   1", WARN), ("k   =   2", ACCENT_C), ("k   =   4", ACCENT_B), ("k   =   8", ACCENT_A)], y0=0.62, dy=0.36))
  g.add(self._grid(("k", "sup  f ₖ", "∫  f ₖ"), [((str(k), ms(1 / k, ".5f"), "1"), ACCENT_A if k == 1000 else ACCENT_B) for k in (1, 10, 100, 1000)] + [(("→ ∞", "0", "1"), WARN)], (1.70, 3.35, 5.10), y0=0.95, dy=0.31, w=1.5))
  g.add(self._cap("越來越扁，面積卻一直是一", "flatter and flatter, and the area stays one"))
  return g.add(self._foot(
   "這一串函數均勻地走向零，可是每一個的積分都是一，極限的積分是零：積分沒有跟著走",
   "these functions tend to zero uniformly, yet each integrates to one while the limit integrates to zero",
   "量沒有消失，是攤到越來越遠的地方去了；沒有一塊固定的集合能同時管住它們",
   "nothing was lost, it was spread farther and farther out, and no fixed set can hold all of them at once"))

 def _b6(self):
  at = self._graph(-6, 6, -0.25, 1.1); g = VGroup(self._axis(at, -6, 6), self._plot(at, lambda x: 1 / (1 + x * x), -6, 6, ACCENT_A, 3.0))
  for k, c in ((1, WARN), (2, ACCENT_C), (4, ACCENT_B)): g.add(self._plot(at, lambda x: math.cos(x / k) / (1 + x * x), -6, 6, c, 2.0))
  g.add(self._top("| f ₖ |   ≤   g", ACCENT_A, w=1.4))
  g.add(self._side([("cos ( x / k )  /  ( 1 + x ² )", ACCENT_B), ("g   =   1  /  ( 1 + x ² )", ACCENT_A), (f"∫  g   =   π   =   {ms(PI, '.5f')}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "| ∫ f ₖ  −  ∫ f |   ≤   ε  +  ε  +  δ  μ ( A ₍ ε ₎ )", ACCENT_A, 15, x=PANEL_X, w=4.8))
  g.add(self._grid(("k", "| f ₖ  −  g |   ≤", "∫  f ₖ"), [((str(k), ms(s, ".5f"), ms(v, ".5f")), ACCENT_A if k == 16 else ACCENT_B) for k, s, v in UNI], (1.70, 3.35, 5.10), y0=0.68, dy=0.25, w=1.7))
  g.add(self._cap("同一個 g 壓在上面，誰也跑不掉", "with one g above them all, none can escape"))
  return g.add(self._foot(
   "如果同一塊集合 A 對每一個 k 都管用，就叫均勻絕對可積；常見的驗法是找一個可積的 g 壓住全部",
   "if one set A serves every k the family is uniformly absolutely integrable; the usual test is one integrable g above all",
   "這時均勻收斂就夠了：外面各差 ε，裡面差 δ 乘上 A 的大小，先選 A 再選 δ",
   "then uniform convergence suffices: ε outside for each, δ times the size of A inside; choose A first, then δ"))

 def _b7(self):
  at = self._graph(0, 4, 0, 1.05); g = VGroup(self._axis(at, 0, 4))
  for x, c in ((1.0, ACCENT_A), (1.5, ACCENT_C), (2.0, ACCENT_B)): g.add(self._plot(at, lambda y: math.exp(-x * y), 0, 4, c))
  g.add(self._top("f ( x , · )   =   exp ( − x y )", ACCENT_A, w=2.2))
  g.add(self._side([("x   ∈   K   =   [ 1 , 2 ]", INK), ("0   ≤   f   ≤   exp ( − y )", ACCENT_A), (f"log  2   =   {ms(math.log(2), '.5f')}", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._grid(("y   ≤", "d y   ,   d x", "d x   ,   d y", "exp ( − y )"), [((str(Y), ms(a, ".5f"), ms(b, ".5f"), ms(e, ".5f")), ACCENT_A if Y == 12 else ACCENT_B) for Y, a, b, e in SWP], (1.35, 2.75, 4.30, 5.70), y0=0.95, dy=0.31, w=1.45))
  g.add(self._cap("左右兩欄分開算，都走向 log 2", "computed apart, both columns reach log 2"))
  return g.add(self._foot(
   "x 只在有界的集合 K 裡走，每一條切片都被同一個函數壓住，兩種積分順序就相同",
   "x stays in a bounded set K and one function lies above every slice: then the two orders of integration agree",
   "先積 y 得到 1/x，再積得到 log 2；先積 x 得到的函數沒有初等反導數，答案卻已經知道了",
   "over y first gives 1/x and then log 2; over x first there is no elementary antiderivative, yet the answer is already known"))

 def _b8(self):
  w = self._fig(0, 0, 1, 1); g = VGroup(self._poly(w, SQ, DIM, 1.6), self._seg(w, (0, 0), (1, 1), INK, 2.4), self._dot(self._pt(w, 0, 0), WARN))
  for k in range(1, 9): g.add(self._seg(w, (k / 9, 0), (k / 9, k / 9), ACCENT_B, 2.0), self._seg(w, (0, k / 9), (k / 9, k / 9), WARN, 2.0))
  g.add(self._top("( x ² − y ² )  /  ( x ² + y ² ) ²", INK, w=2.4))
  g.add(self._side([("x   >   y   :   +", ACCENT_B), ("x   <   y   :   −", WARN), ("( 0 , 0 )", WARN)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "∫ ( ∫ f  d y ) d x   =   π / 4            ∫ ( ∫ f  d x ) d y   =   − π / 4", WARN, 15, x=PANEL_X, w=4.9))
  g.add(self._grid(("x", "∫  f  d y", "∫  | f |  d y"), [((f"1 / {q}", ms(a, ".5f"), ms(v, ".5f")), ACCENT_A if q == 32 else ACCENT_B) for q, a, v in ABS], (1.70, 3.35, 5.10), y0=0.68, dy=0.25, w=1.6))
  g.add(self._cap("絕對值的那一欄沒有上限", "the column of absolute values has no bound"))
  return g.add(self._foot(
   "這個例子書上沒有：正負兩半互為鏡像，先積哪一個變數，答案的正負號就相反",
   "not in the book: the positive and negative halves mirror each other, and the order of integration decides the sign",
   "毛病在原點：x 越靠近零，切片的絕對值積分越大，沒有一個可積的函數能同時壓住它們",
   "the trouble is at the origin: as x nears zero the slices grow without bound in absolute value, and no function dominates them"))

 def _b9(self):
  at = self._graph(-4, 4, -0.62, 1.05); g = VGroup(self._axis(at, -4, 4), self._plot(at, lambda x: math.exp(-1.5 * abs(x)), -4, 4, ACCENT_A), self._plot(at, lambda x: -abs(x) * math.exp(-1.5 * abs(x)), -4, 4, ACCENT_C), self._plot(at, lambda x: -abs(x) * math.exp(-abs(x)), -4, 4, DIM, 1.8))
  g.add(self._top("F ( t , x )   =   exp ( − t | x | )", ACCENT_A, w=2.4))
  g.add(self._side([("∂ F / ∂ t   =   − | x |  F", ACCENT_C), ("≤   | x |  exp ( − | x | )", DIM), ("t   ∈   [ 1 , 2 ]", INK)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "f ( t )   =   ∫  F   =   2 / t            ∫  ∂ F / ∂ t   =   − 2 / t ²", ACCENT_A, 15, x=PANEL_X, w=4.8))
  g.add(self._grid(("s", "( f ( t + s )  −  f ( t ) )  /  s"), [((f"1 / {2 ** k}", ms(v, ".5f")), ACCENT_B) for k, v in QUO] + [(("∫  ∂ F / ∂ t", ms(DF, ".5f")), ACCENT_A)], (1.90, 4.30), y0=0.68, dy=0.25, w=2.6))
  g.add(self._cap("t = 3/2 的差商，走向裡面微分的積分", "at t = 3/2, quotients reach the inside derivative"))
  return g.add(self._foot(
   "F 與它對 t 的導數都連續，而且導數這一族被同一個可積函數壓住，就可以把微分搬進積分裡",
   "F and its derivative in t are continuous, and one integrable function lies above that family: then d/dt moves inside",
   "證明只有兩步：把導數的積分換順序，得到 f 的增量，再用微積分基本定理",
   "the proof has two steps: swap the order for the integral of the derivative to get the increment of f, then differentiate"))

 def _b10(self):
  w = self._fig(-2, -2, 2, 2, h=1.70); T = 2 * PI; g = VGroup()
  for R, c in ((1, ACCENT_C), (2, ACCENT_A)):
   g.add(self._path(w, [(R * math.cos(T * k / 60), R * math.sin(T * k / 60)) for k in range(61)], c, 2.6), self._poly(w, ((-R, -R), (R, -R), (R, R), (-R, R)), c, 1.6))
  g.add(self._top("1  /  ( 1 + x ² + y ² ) ²", ACCENT_A, w=2.0))
  g.add(self._side([("f ∘ φ   =   1 / ( 1 + r ² ) ²", ACCENT_C), ("2 π  ∫  r / ( 1 + r ² ) ²  d r", ACCENT_C), (f"=   π   =   {ms(PI, '.5f')}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "∫ ₍ V ₎  f   =   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |", ACCENT_A, 15, x=PANEL_X, w=4.8))
  g.add(self._grid(("R", "○", "□"), [((str(R), ms(a, ".5f"), ms(b, ".5f")), ACCENT_A if R == 16 else ACCENT_B) for R, a, b in EXH], (1.70, 3.35, 5.10), y0=0.68, dy=0.25, w=1.6))
  g.add(self._cap("用圓盤或用方塊去填，極限相同", "fill the plane by disks or squares, same limit"))
  return g.add(self._foot(
   "定理原封不動：f 絕對可積，搬回去乘上行列式也絕對可積，兩邊的積分相等",
   "the theorem carries over unchanged: if f is absolutely integrable so is its pullback times the determinant, with equal integrals",
   "整個平面上的積分用極座標一行算完；書上把最有名的那一個留作習題，下一節用這些工具做 Fourier 變換",
   "an integral over the whole plane falls in one line; the most famous one is left as an exercise, and Fourier transforms come next"))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE102ZH, AdvCalcE102EN = make(AdvCalcE102Base, "102", prefix="AdvCalcE")

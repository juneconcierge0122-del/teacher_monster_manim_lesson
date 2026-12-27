"""advcalc E104 -- chapter 8, section 14, second half (book pp. 360 middle - 362).

Sobolev norms: weights on the frequencies, whole numbers and derivatives, the
operator K, the spaces H_s and their duality, Sobolev's inequality and the
compact inclusion. Exercises 14.18-14.30 are stated and tested on functions of
our own; none is proved here.

Misprints: in 14.18 the numerator R should be R! (shown on screen, checked at
R = 3). In the script notes only: (f, g)_s lacks the factor (2 pi)^-n and a
bar on g^, (15.3) should be (14.3), K has x_1 for x_i, the last norm of the
hint in 14.24 should carry -s, and d xi in 14.25 stands outside the root.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, ms
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI, RP, R2 = math.pi, math.sqrt(math.pi), math.sqrt(2 * math.pi)


def simpson(f, a, b, n=1200):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


bell = lambda x: math.exp(-x * x / 2)
bellh = lambda t: R2 * math.exp(-t * t / 2)
wave = lambda k: (lambda x: bell(x) * math.cos(k * x))
waveh = lambda k: (lambda t: (bellh(t - k) + bellh(t + k)) / 2)


def sq(h, s, L=30, n=3000):
 """||f||_s^2 from the transform h."""
 return simpson(lambda t: (1 + t * t) ** s * h(t) ** 2, -L, L, n) / (2 * PI)


# ── beats 0 and 2: the same bell carrying faster and faster waves ───
OSC = []
for k in (1, 2, 4, 8, 16):
 v = [math.sqrt(sq(waveh(k), s, k + 14, 4000)) for s in (-1, 0, 1)]
 assert v[0] <= v[1] <= v[2]
 OSC.append((k, *v))
assert OSC[-1][0] * OSC[-1][1] / OSC[-1][2] - 1 < 0.02 and abs(OSC[-1][3] / OSC[-1][2] / 16 - 1) < 0.02

# ── beat 1: whole s against derivatives, in units of sqrt(pi) ───────
MOM = [Q(1), Q(1, 2), Q(3, 4), Q(15, 8), Q(105, 16)]      # moments of xi^2k under exp(-xi^2)
DN = [bell, lambda x: -x * bell(x), lambda x: (x * x - 1) * bell(x), lambda x: (3 * x - x ** 3) * bell(x)]
for m, d in zip(MOM, DN):
 assert abs(simpson(lambda x: d(x) ** 2, -12, 12) / RP - m) < 1e-9
INT = []
for R in (0, 1, 2, 3):
 right = sum(math.comb(R, a) * MOM[a] for a in range(R + 1))
 printed = sum(Q(max(R, 1), math.factorial(a) * math.factorial(R - a)) * MOM[a] for a in range(R + 1))
 assert abs(sq(bellh, R, 14) / RP - right) < 1e-9
 INT.append((R, float(right), float(printed)))
assert INT[2][1] == INT[2][2] and INT[3][1] == 2 * INT[3][2] == 6.625

# ── beats 3, 4: K n = (2 - x^2) n ───────────────────────────────────
kn = lambda x: (2 - x * x) * bell(x)
KON = []
for x in (0, 0.5, 1, 2):
 v = simpson(lambda t: (1 + t * t) * bellh(t) * math.cos(x * t), -14, 14) / (2 * PI)
 h = 1e-3; assert abs(bell(x) - (bell(x + h) - 2 * bell(x) + bell(x - h)) / h ** 2 - kn(x)) < 1e-5
 assert abs(v - kn(x)) < 1e-9
 KON.append((x, bell(x), kn(x), v))
KD = [kn, lambda x: (x ** 3 - 4 * x) * bell(x), lambda x: (-x ** 4 + 7 * x * x - 4) * bell(x)]
KS = [simpson(lambda x: d(x) ** 2, -12, 12) for d in KD]
ISO = []
for t in (0, 1, 2):
 a = sum(math.comb(t, j) * KS[j] for j in range(t + 1)); b = sq(bellh, t + 2, 16)
 assert abs(a - b) < 1e-7
 ISO.append((t, math.sqrt(a), math.sqrt(b)))

# ── beat 5: a corner and a jump ─────────────────────────────────────
# exp(-|x|) has transform 2/(1+t^2); the box on [-1,1] has 2 sin t / t
CUT = []
for R in (10, 100, 1000, 10000):
 c1, c2 = 4 / PI * math.atan(R), 4 / PI * R
 CUT.append((R, c1, c2))
assert abs(simpson(lambda t: (1 + t * t) * (2 / (1 + t * t)) ** 2, -10, 10, 4000) / (2 * PI) - CUT[0][1]) < 1e-9
assert abs(2 * simpson(lambda x: math.exp(-2 * x), 0, 20, 4000) * 2 - 2) < 1e-6            # int f^2 + int f'^2 = 2

# ── beat 6: u = n against v = n cos 2x ──────────────────────────────
PAIR = simpson(lambda x: bell(x) * wave(2)(x), -12, 12)
assert abs(PAIR - RP * math.exp(-1)) < 1e-9
DUA = []
for s in (-1, 0, 1, 2):
 p = math.sqrt(sq(bellh, s, 16) * sq(waveh(2), -s, 16)); assert p >= PAIR
 DUA.append((s, p))
uh = lambda t: waveh(2)(t) / (1 + t * t)                    # u = K^-1 v
lhs = simpson(lambda t: uh(t) * waveh(2)(t), -16, 16) / (2 * PI)
rhs = math.sqrt(sq(uh, 1, 16) * sq(waveh(2), -1, 16))
assert abs(lhs - rhs) < 1e-9

# ── beat 7: n = 1, s = 1; the constant is 1/sqrt 2 ──────────────────
assert abs(math.sqrt(2 * math.atan(1e6) / (2 * PI)) - 1 / math.sqrt(2)) < 1e-6
SOB = [("n", 1.0, math.sqrt(sq(bellh, 1, 16) / 2)), ("n  cos  4 x", 1.0, math.sqrt(sq(waveh(4), 1, 20) / 2)),
       ("x  n", math.exp(-0.5), math.sqrt(sq(lambda t: t * bellh(t), 1, 16) / 2)), ("exp ( − | x | )", 1.0, 1.0)]
assert all(b >= a for _, a, b in SOB) and SOB[0][2] > 1

# ── beat 8: s = 1/2 is not enough on the line ───────────────────────
EDG = []
for e in (1, 2, 4, 8, 16):
 v = math.asinh(10.0 ** e) / PI                            # both f(0) and ||f||^2
 EDG.append((e, v, math.sqrt(v)))
assert abs(simpson(lambda t: (1 + t * t) ** -0.5, -10, 10, 4000) / (2 * PI) - EDG[0][1]) < 1e-9

# ── beat 9: the hat function lives on [-1, 1] ───────────────────────
hatf = lambda x: max(0.0, 1 - abs(x))
hath = lambda t: (math.sin(t / 2) / (t / 2)) ** 2 if t else 1.0
BD = math.sqrt(2 * Q(2, 3))
SUP = []
for s, t in (("0", 0), ("π / 2", PI / 2), ("π", PI), ("3 π", 3 * PI)):
 assert abs(simpson(lambda x: hatf(x) * math.cos(x * t), -1, 1) - hath(t)) < 1e-4
 d = abs(simpson(lambda x: x * hatf(x) * math.sin(x * t), -1, 1)); assert hath(t) <= BD and d <= BD
 SUP.append((s, hath(t), d))

# ── beat 10: sines on (0,1) with ||.||_1 = 1, against sliding bells ─
CPT = []
for k in (1, 2, 4, 8, 16):
 a = 1 / math.sqrt(1 + (k * PI) ** 2); b = math.sqrt(2 * RP * (1 - math.exp(-k * k / 4)) / (1.5 * RP))
 num = simpson(lambda x: (bell(x - k) - bell(x)) ** 2, -12, k + 12, 4000) / (1.5 * RP)
 assert abs(math.sqrt(num) - b) < 1e-8
 CPT.append((k, a, b))


def tab(rows, last=True):
 return [(r, ACCENT_A if last and k == len(rows) - 1 else ACCENT_B) for k, r in enumerate(rows)]


class AdvCalcE104Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 104

 MODE_LABEL = {
  0: {"zh": "在頻率上加權重", "en": "put weights on the frequencies"},
  1: {"zh": "s 是整數：就是在量導數", "en": "whole s: it measures derivatives"},
  2: {"zh": "s 是負的：不在乎快速擺動", "en": "negative s: fast ripples hardly count"},
  3: {"zh": "算子 K：乘上權重", "en": "the operator K: multiply by the weight"},
  4: {"zh": "K 在各層之間搬家，大小不變", "en": "K moves between levels and keeps size"},
  5: {"zh": "補滿之後：空間 H", "en": "filled in: the spaces H"},
  6: {"zh": "正負 s 互相配對", "en": "s and −s are paired"},
  7: {"zh": "Sobolev 不等式", "en": "Sobolev's inequality"},
  8: {"zh": "剛好一半就不行", "en": "exactly one half is not enough"},
  9: {"zh": "導數，與固定的一塊區域", "en": "derivatives, and a fixed region"},
  10: {"zh": "緊緻的嵌入", "en": "a compact inclusion"},
 }

 def _b0(self):
  at = self._graph(-6, 6, -0.1, 3.2); r = waveh(4); f = [self._axis(at, -6, 6)]
  f += [self._curve([at(t, 0), at(t, r(t) ** 2 * 1.4)], DIM, sw=3.0) for t in [k / 5 for k in range(-30, 31)] if r(t) > 0.12]
  for s, c, L in ((-1, WARN, 6), (0, ACCENT_C, 6), (0.5, ACCENT_B, 3.0), (1, ACCENT_A, 1.45)):
   f.append(self._plot(at, lambda t: (1 + t * t) ** s, -L, L, c, 2.4))
  f.append(self._top("( 1 + ξ ² ) ˢ", ACCENT_A, w=1.5))
  return self._page(f, [("s   =   1", ACCENT_A), ("s   =   1 / 2", ACCENT_B), ("s   =   0", ACCENT_C), ("s   =   − 1", WARN)],
   ("s 越大，越在意高頻率", "larger s cares more about high frequencies"),
   ("先看每個頻率有多少，乘上權重再加起來：s 是正的就放大高頻率，s 是負的就壓低它",
    "take the amount at each frequency, weight it and add: positive s magnifies the high frequencies, negative s plays them down",
    "灰色是一個函數的頻率分布，四條曲線是四種權重；s = 0 就是普通的平方積分",
    "the grey bars show where one function has its frequencies, the curves are four weights; s = 0 is the plain square integral"),
   rows=[("s   =   0   :   ‖ f ‖ ₍ 0 ₎ ²   =   ∫  | f | ²", ACCENT_C), ("s   ≤   t        ⇒        ‖ f ‖ ₍ s ₎   ≤   ‖ f ‖ ₍ t ₎", ACCENT_A), ("s   ∈   ℝ", INK)])

 def _b1(self):
  at = self._graph(-4, 4, -1.5, 1.45); f = [self._axis(at, -4, 4)]
  for d, c in zip(DN, (ACCENT_A, ACCENT_B, ACCENT_C, DIM)): f.append(self._plot(at, d, -4, 4, c, 2.4))
  f.append(self._top("n   ,   n ′   ,   n ″   ,   n ⁽ ³ ⁾", ACCENT_A, w=2.4))
  return self._page(f, [("R   =   1   :   1 , 1", ACCENT_B), ("R   =   2   :   1 , 2 , 1", ACCENT_C), ("R   =   3   :   1 , 3 , 3 , 1", ACCENT_A)],
   ("R = 3 時，書上印的少了一半", "at R = 3 the printed one is half"),
   ("s 是整數 R 的時候，這個範數就是 f 與它直到 R 階導數的平方積分，照二項式係數加起來",
    "for a whole number R the norm adds the square integrals of f and its derivatives up to order R, with binomial coefficients",
    "書上係數的分子印成 R，應該是 R!：R 不超過 2 時兩者相同，R = 3 就看得出來（表中除以 √π）",
    "the book prints R in the numerator where R! is needed: equal up to R = 2, but not at R = 3 (values divided by √π)"),
   grid=(("R", "‖ n ‖ ₍ R ₎ ²", "R !", "R"), [((str(R), ms(sq(bellh, R, 14) / RP, ".4f"), ms(a, ".4f"), ms(b, ".4f")), WARN if R == 3 else ACCENT_B) for R, a, b in INT[1:]]))

 def _b2(self):
  at = self._graph(-4, 4, -1.1, 1.15)
  f = [self._axis(at, -4, 4), self._plot(at, wave(8), -4, 4, WARN, 1.8, 260), self._plot(at, wave(2), -4, 4, ACCENT_A, 2.8), self._top("n  cos  k x", ACCENT_A, w=1.6)]
  return self._page(f, [("k   =   2", ACCENT_A), ("k   =   8", WARN)],
   ("同一個函數，三種大小", "one function, three sizes"),
   ("鐘形曲線帶著越來越快的波：普通的大小不變，s = 1 跟著 k 變大，s = − 1 卻像 1/k 一樣縮小",
    "a bell with faster and faster waves: the plain size stays, s = 1 grows like k, and s = − 1 shrinks like 1/k",
    "所以負的 s 量的是抹平之後還剩多少：擺得越快，抵銷得越乾淨",
    "so a negative s measures what is left after smearing: the faster the ripple, the more it cancels"),
   grid=(("k", "s   =   − 1", "s   =   0", "s   =   1"), [((str(k), ms(a, ".5f"), ms(b, ".5f"), ms(c, ".4f")), ACCENT_A if k == 16 else ACCENT_B) for k, a, b, c in OSC]))

 def _b3(self):
  at = self._graph(-4, 4, -0.7, 2.15)
  f = [self._axis(at, -4, 4), self._plot(at, bell, -4, 4, ACCENT_B), self._plot(at, kn, -4, 4, ACCENT_A), self._top("n   ,   K n", ACCENT_A, w=1.4)]
  return self._page(f, [("n", ACCENT_B), ("K n   =   ( 2 − x ² )  n", ACCENT_A), ("K ˢ ⁺ ᵗ   =   K ˢ ∘ K ᵗ", ACCENT_C)],
   ("微分算的，與頻率算的相同", "by derivatives and by frequencies"),
   ("K 的 s 次方，就是在頻率那邊乘上權重的 s 次方；s = 1 的時候，它是 f 減掉所有二階導數的和",
    "the power s of K multiplies the frequencies by the weight to the power s; at s = 1 it is f minus its second derivatives",
    "次方可以相加，所以 − s 次方就是反算子：連微分算子都可以開根號、可以倒過來",
    "powers add, so the power − s undoes the power s: even a differential operator can have roots and an inverse"),
   grid=(("x", "n", "n  −  n ″", "∫ ( 1 + ξ ² ) n̂"), tab([(f"{x:g}", ms(a, ".5f"), ms(b, ".5f"), ms(c, ".5f")) for x, a, b, c in KON], False)), w=1.25)

 def _b4(self):
  f = []; x0, x1 = FIG[0] - 1.25, FIG[0] + 0.55; ys = [-0.72 + 0.37 * k for k in range(5)]
  for k, y in enumerate(ys):
   c = (DIM, ACCENT_C, ACCENT_B, ACCENT_B, ACCENT_A)[k]
   f += [self._curve([[x0, y, 0], [x1, y, 0]], c, sw=3.0), self._sym(y, f"H ₍ {('−2', '−1', '0', '1', '2')[k]} ₎", c, 15, x=x1 + 0.45, w=0.7)]
  for a, b, x, c in ((4, 2, x0 + 0.5, ACCENT_A), (3, 1, x0 + 1.0, ACCENT_B), (2, 0, x0 + 1.5, ACCENT_C)):
   ya, yb = ys[a] - 0.05, ys[b] + 0.05
   f += [self._curve([[x, ya, 0], [x, yb, 0]], c, sw=2.6), self._curve([[x - 0.07, yb + 0.11, 0], [x, yb, 0], [x + 0.07, yb + 0.11, 0]], c, sw=2.6)]
  f.append(self._top("K", ACCENT_A, x=FIG[0] - 0.35, w=0.6))
  return self._page(f, [("K   :   H ₍ t ₎   →   H ₍ t−2 ₎", ACCENT_A), ("K ⁻ ¹   :   H ₍ t−2 ₎   →   H ₍ t ₎", ACCENT_C)],
   ("降兩層，範數一點也沒變", "two levels down, same norm"),
   ("K 把 t 層的函數送到低兩層的地方，長度完全不變，而且可以走回去",
    "K carries level t two levels down without changing any length, and there is a way back",
    "表裡用 n 來試：左邊對 K n 直接積導數，右邊在頻率上算，兩種算法沒有共用",
    "the table tries n: the left column integrates derivatives of K n, the right one works on the frequencies"),
   grid=(("t", "‖ K n ‖ ₍ t ₎", "‖ n ‖ ₍ t+2 ₎"), tab([(str(t), ms(a, ".5f"), ms(b, ".5f")) for t, a, b in ISO], False)))

 def _b5(self):
  at = self._graph(-3, 3, -0.05, 1.15)
  f = [self._axis(at, -3, 3), self._plot(at, lambda x: math.exp(-abs(x)), -3, 3, ACCENT_A, 3.0, 120),
       self._curve([at(-3, 0), at(-1, 0), at(-1, 0.6), at(1, 0.6), at(1, 0), at(3, 0)], ACCENT_C, sw=2.4), self._dot(at(0, 1), WARN), self._top("exp ( − | x | )", ACCENT_A, w=1.6)]
  return self._page(f, [("s   <   3 / 2", ACCENT_A), ("s   <   1 / 2", ACCENT_C), ("𝒮   ⊂   H ₍ s ₎", INK)],
   ("s = 1 停在 2，s = 2 停不下來", "s = 1 settles at 2, s = 2 never"),
   ("把 𝒮 在這個範數底下補滿，就得到 H：裡面的東西可以有尖角、有跳躍，s 是負的時候甚至不是函數",
    "completing 𝒮 in this norm gives H: its members may have corners or jumps, and for negative s need not be functions",
    "尖角可以待到 s 小於 3/2，跳躍只能待到 1/2；表裡把頻率加到 R 為止，例子是自己取的",
    "a corner is allowed for s below 3/2, a jump only below 1/2; the table stops the frequencies at R, and the examples are ours"),
   grid=(("R", "‖ · ‖ ₍ 1 ₎ ²", "‖ · ‖ ₍ 2 ₎ ²"), tab([(str(R), ms(a, ".5f"), ms(b, ".1f")) for R, a, b in CUT])), xs=(1.45, 3.10, 5.20), w=1.95)

 def _b6(self):
  at = self._graph(-4, 4, -0.7, 1.1); v = wave(2)
  f = [self._axis(at, -4, 4), self._plot(at, bell, -4, 4, ACCENT_B, 2.4), self._plot(at, v, -4, 4, ACCENT_C, 2.4)]
  f += [self._curve([at(x, 0), at(x, bell(x) * v(x))], ACCENT_A, sw=2.4) for x in [k / 8 for k in range(-22, 23)] if abs(bell(x) * v(x)) > 0.015]
  f.append(self._top("u   ,   v   ,   u v", ACCENT_A, w=1.8))
  return self._page(f, [("u   =   n", ACCENT_B), ("v   =   n  cos  2 x", ACCENT_C), (f"( u , v ) ₍ 0 ₎   =   {ms(PAIR, '.5f')}", ACCENT_A)],
   ("最後一列挑對了 u，剛好相等", "the last row picks u well: equality"),
   ("一個放寬高頻率、一個收緊高頻率，正好互補：普通的內積不超過兩個範數相乘",
    "one norm magnifies high frequencies and the other plays them down, so the plain product is at most the product of the two",
    "而且 H 上每一個有界線性函數都是這樣來的：負 s 的空間，就是正 s 的空間的對偶",
    "and every bounded linear function on H arises in this way: the space for − s is the dual of the space for s"),
   grid=(("s", "u", "( u , v ) ₍ 0 ₎", "‖ u ‖ ₍ s ₎ ‖ v ‖ ₍ −s ₎"), [((ms(s, ".0f"), "n", ms(PAIR, ".5f"), ms(p, ".5f")), ACCENT_B) for s, p in DUA] + [(("1", "K ⁻ ¹ v", ms(lhs, ".5f"), ms(rhs, ".5f")), ACCENT_A)]), w=1.6)

 def _b7(self):
  at = self._graph(-4, 4, -1.05, 1.5)
  f = [self._axis(at, -4, 4), self._curve([at(-4, 1), at(4, 1)], WARN, sw=1.6), self._plot(at, lambda x: math.exp(-abs(x)), -4, 4, ACCENT_A, 3.0, 120),
       self._plot(at, bell, -4, 4, ACCENT_B, 2.2), self._plot(at, wave(4), -4, 4, ACCENT_C, 1.8, 160), self._top("sup  | f |", WARN, w=1.2)]
  return self._page(f, [("ℝ ¹   ,   s   =   1", INK), ("C   =   1 / √ 2", ACCENT_A)],
   ("尖角的那個函數剛好碰到上限", "the one with a corner meets the bound"),
   ("如果 2 s 大於維數，函數的最大值就被範數壓住：平方積分的資訊，竟然管得住每一點的高度",
    "if 2 s exceeds the dimension the norm bounds the largest value: square integrals end up controlling the height at every point",
    "所以這樣的 H 裡都是真正的連續函數；直線上 s = 1 時，最好的常數是 1/√2",
    "so the members of such an H are honest continuous functions; on the line with s = 1 the best constant is 1/√2"),
   grid=(("f", "sup  | f |", "‖ f ‖ ₍ 1 ₎  /  √ 2"), tab([(s, ms(a, ".5f"), ms(b, ".5f")) for s, a, b in SOB])), w=1.7)

 def _b8(self):
  at = self._graph(-3, 3, -0.6, 3.1); f = [self._axis(at, -3, 3)]
  for R, c in ((3, ACCENT_C), (10, ACCENT_B), (100, ACCENT_A)):
   N = 200 * max(1, R // 10)
   g = lambda x: simpson(lambda t: math.cos(x * t) / math.sqrt(1 + t * t), 0, R, N) / PI
   xs = [0.0] + [3 * (k / 60) ** 2 for k in range(1, 61)]
   ys = [g(x) for x in xs]
   f.append(self._curve([at(-x, y * 1.5) for x, y in reversed(list(zip(xs, ys)))] + [at(x, y * 1.5) for x, y in zip(xs, ys)], c, sw=2.2))
  f.append(self._top("f ₍ R ₎", ACCENT_A, w=0.9))
  return self._page(f, [("R   =   3", ACCENT_C), ("R   =   10", ACCENT_B), ("R   =   100", ACCENT_A)],
   ("高度贏過範數，沒有常數擋得住", "height outruns the norm: no constant"),
   ("直線上 s = 1/2 剛好在界線上：這一串函數在零的高度，正好是範數的平方，於是比值沒有上限",
    "on the line s = 1/2 is the borderline: for these functions the height at zero is the square of the norm, so the ratio is unbounded",
    "例子是自己取的：變換取 (1 + ξ²) 的 − 1/2 次方，切在 R；長得很慢，但是不會停",
    "the example is ours: the transform is (1 + ξ²) to the power − 1/2, cut at R; the growth is slow but never ends"),
   grid=(("R", "f ₍ R ₎ ( 0 )", "‖ f ₍ R ₎ ‖ ₍ 1/2 ₎", "÷"), tab([("10" + "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)] for c in str(e)), ms(a, ".5f"), ms(b, ".5f"), ms(a / b, ".5f")) for e, a, b in EDG])))

 def _b9(self):
  p, q = self._graph(-1.8, 1.8, -0.1, 1.15, cx=FIG[0] - 0.84, w=1.5), self._graph(-16, 16, -0.45, 1.2, cx=FIG[0] + 0.84, w=1.5)
  f = [self._axis(p, -1.8, 1.8), self._axis(q, -16, 16), self._plot(p, hatf, -1.8, 1.8, ACCENT_B, 2.6, 180), self._curve([p(-1, 0), p(1, 0)], ACCENT_C, sw=5),
       self._plot(q, hath, -16, 16, ACCENT_A, 2.4, 160), self._curve([q(-16, BD), q(16, BD)], WARN, sw=1.8), self._top("φ", ACCENT_B, x=FIG[0] - 0.84, w=0.8), self._top("φ̂", ACCENT_A, x=FIG[0] + 0.84, w=0.8)]
  return self._page(f, [("Ω   =   ( − 1 , 1 )", ACCENT_C), ("μ ( Ω )   =   2", ACCENT_C), (f"√ ( 2 × 2 / 3 )   =   {ms(BD, '.4f')}", WARN)],
   ("兩欄都在 1.1547 以下", "both columns stay below 1.1547"),
   ("同樣的不等式對導數也成立：s 每多出一個整數，就多保證一階連續的導數，這是 (14.4)",
    "the inequality holds for derivatives too: each whole number added to s buys one more continuous derivative, which is (14.4)",
    "如果函數都待在同一塊有界的 Ω 裡，變換與它的導數也有共同的上限，跟哪個函數無關，只看範數",
    "if the functions all live in one bounded Ω, their transforms and derivatives are bounded too, in terms of the norm alone"),
   grid=(("ξ", "| φ̂ ( ξ ) |", "| φ̂ ′ ( ξ ) |"), tab([(s, ms(a, ".5f"), ms(b, ".5f") if s != "0" else "0") for s, a, b in SUP], False)))

 def _b10(self):
  p, q = self._graph(-0.1, 1.1, -0.36, 0.5, cx=FIG[0] - 0.84, w=1.5), self._graph(-3, 11, -0.1, 1.15, cx=FIG[0] + 0.84, w=1.5)
  f = [self._axis(p, -0.1, 1.1), self._axis(q, -3, 11)]
  for k, c in ((1, ACCENT_C), (2, ACCENT_B), (8, ACCENT_A)):
   f += [self._plot(p, lambda x: math.sqrt(2 / (1 + (k * PI) ** 2)) * math.sin(k * PI * x), 0, 1, c, 2.2, 120), self._plot(q, lambda x: bell(x - k), -3, 11, c, 2.2)]
  f += [self._top("Ω   =   ( 0 , 1 )", ACCENT_A, x=FIG[0] - 0.84, w=1.5), self._top("Ω   =   ℝ", WARN, x=FIG[0] + 0.84, w=1.2)]
  return self._page(f, [("‖ φ ₍ k ₎ ‖ ₍ 1 ₎   =   1", INK), ("s   =   0   <   t   =   1", ACCENT_A)],
   ("困在區域裡就會靠攏，跑掉就不會", "trapped they gather; running off, never"),
   ("都住在同一塊有界的 Ω 裡、t 層的範數不超過一，就挑得出一串，在低一點的 s 層收斂",
    "living in one bounded Ω with norm at most one at level t, a sequence has a part that converges at any lower level s",
    "中欄是 Ω 裡越擺越快的正弦，走向零；右欄是一路往右跑的鐘形，跟第一個的距離不會縮小。這一章到此為止",
    "middle: faster sines inside Ω tend to zero; right: bells running off, whose distance never shrinks. That ends the chapter"),
   grid=(("k", "‖ φ ₍ k ₎ ‖ ₍ 0 ₎", "‖ ψ ₍ k ₎  −  ψ ₍ 0 ₎ ‖ ₍ 0 ₎"), tab([(str(k), ms(a, ".5f"), ms(b, ".5f")) for k, a, b in CPT])), w=1.7)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE104ZH, AdvCalcE104EN = make(AdvCalcE104Base, "104", prefix="AdvCalcE")

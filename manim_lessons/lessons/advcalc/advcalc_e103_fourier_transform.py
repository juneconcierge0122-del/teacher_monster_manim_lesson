"""advcalc E103 -- chapter 8, section 14, first half (book pp. 355 lower - 360 upper).

The Fourier transform on rapidly decreasing functions: definition, derivatives
and multiplication, translation, the bell, inversion (14.2), convolution, and
the Plancherel formula (14.3). The whole section is a problem set, so the
statements are shown on functions of our own and tested by quadrature; no
exercise is solved here, and the caption says where the proofs are left.
"""
import cmath, math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, ms
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI, R2 = math.pi, math.sqrt(2 * math.pi)
LX, RX, HW = FIG[0] - 0.84, FIG[0] + 0.84, 1.50          # two small graphs side by side


def simpson(f, a, b, n=1200):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


def hat(f, xi, L=12, n=1200):
 """The transform straight from the definition."""
 return simpson(lambda x: cmath.exp(-1j * x * xi) * f(x), -L, L, n)


bell = lambda x: math.exp(-x * x / 2)
bellh = lambda t: R2 * math.exp(-t * t / 2)

# ── beats 0 and 6: a bell carrying a wave of frequency 3 ────────────
sig = lambda x: bell(x) * math.cos(3 * x)
sigh = lambda t: (bellh(t - 3) + bellh(t + 3)) / 2
PEAK = [(t, sigh(t)) for t in (0, 1, 2, 3, 4)]
for t, v in PEAK:
 assert abs(hat(sig, t) - v) < 1e-9
assert max(PEAK, key=lambda p: p[1])[0] == 3
part = lambda y, R: simpson(lambda t: sigh(t) * math.cos(y * t), -R, R, 600) / (2 * PI)
BACK = [(R, part(0, R), part(1, R)) for R in (1, 2, 3, 4, 6)]
assert abs(BACK[-1][1] - 1) < 2e-3 and abs(BACK[-1][2] - sig(1)) < 2e-3

# ── beat 1 ──────────────────────────────────────────────────────────
DEC = [(x, x ** 4 * math.exp(-x * x), x ** 4 / (1 + x * x)) for x in (1, 2, 3, 4)]
assert DEC[-1][1] < 1e-4 and DEC[-1][2] > 15

# ── beat 2: (1 + x) times the bell has a complex transform ──────────
lop = lambda x: (1 + x) * bell(x)
BND = simpson(lambda x: abs(lop(x)), -12, -1) + simpson(lambda x: abs(lop(x)), -1, 12)
CPX = []
for t in (0, 0.5, 1, 2):
 z = hat(lop, t)
 assert abs(z - bellh(t) * (1 - 1j * t)) < 1e-9 and abs(z) <= BND + 1e-12
 CPX.append((t, z.real, z.imag, abs(z)))
assert abs(CPX[0][1] - R2) < 1e-9 and CPX[0][1] < BND

# ── beat 3: f = x times the bell, both sides by separate quadratures ─
DER = []
for t in (0.5, 1, 2, 3):
 left = simpson(lambda x: (1 - x * x) * bell(x) * math.cos(x * t), -12, 12)
 right = t * simpson(lambda x: x * bell(x) * math.sin(x * t), -12, 12)
 assert abs(left - right) < 1e-9
 DER.append((t, left, right))

# ── beat 4: the bell moved by 2 ─────────────────────────────────────
MOV = []
for t in (0, 0.5, 1, 1.5):
 z = hat(lambda x: bell(x - 2), t, 16, 1600)
 assert abs(z - cmath.exp(-2j * t) * bellh(t)) < 1e-9
 MOV.append((t, bellh(t), abs(z), cmath.phase(z)))

# ── beat 5: bells of width a ────────────────────────────────────────
WID = []
for a in (0.5, 1, 2, 4):
 g = lambda x: bell(x / a)
 assert abs(hat(g, 0, 12 * a) - a * R2) < 1e-8
 assert abs(hat(g, 1 / a, 12 * a) / hat(g, 0, 12 * a) - bell(1)) < 1e-9     # width 1/a
 WID.append((a, a * R2, 1 / a))

# ── beat 7: the integral of sin x / x ───────────────────────────────
sinc = lambda x: math.sin(x) / x if x else 1.0
SI = [(s, simpson(sinc, 0, X, n)) for s, X, n in
      (("π", PI, 400), ("2 π", 2 * PI, 400), ("10 π", 10 * PI, 2000), ("100 π", 100 * PI, 20000), ("1000 π", 1000 * PI, 200000))]
assert abs(SI[-1][1] - PI / 2) < 1e-3 and SI[0][1] > PI / 2 > SI[1][1]

# ── beats 8, 9: a ripple of frequency 6 smoothed by a narrow bell ───
rough = lambda x: math.exp(-x * x / 8) * (1 + 0.5 * math.cos(6 * x))
ker = lambda x: math.sqrt(2 / PI) * math.exp(-2 * x * x)
kerh = lambda t: math.exp(-t * t / 8)
roughh = lambda t: 2 * R2 * (math.exp(-2 * t * t) + 0.25 * (math.exp(-2 * (t - 6) ** 2) + math.exp(-2 * (t + 6) ** 2)))
assert abs(simpson(ker, -8, 8) - 1) < 1e-9
smooth = lambda x: simpson(lambda y: ker(x - y) * rough(y), x - 5, x + 5, 240)
SMO = [(s, rough(x), smooth(x), math.exp(-x * x / 8)) for s, x in (("0", 0), ("π / 6", PI / 6), ("π / 3", PI / 3), ("π / 2", PI / 2))]
assert (SMO[0][1] - SMO[1][1]) > 5 * abs(SMO[0][2] - SMO[1][2])
CON = []
for t in (0, 1, 2, 6):
 assert abs(hat(rough, t, 20, 1600) - roughh(t)) < 1e-8 and abs(hat(ker, t) - kerh(t)) < 1e-8
 h = simpson(lambda x: smooth(x) * math.cos(x * t), -18, 18, 720)
 assert abs(h - roughh(t) * kerh(t)) < 1e-6
 CON.append((t, roughh(t), kerh(t), h))

# ── beat 10: both sides of (14.3) ───────────────────────────────────
PLA = []
for s, f, h, L in (("n", bell, bellh, 12), ("( 1 + x )  n", lop, lambda t: bellh(t) * math.hypot(1, t), 12),
                   ("n  cos  3 x", sig, sigh, 14), ("f", rough, roughh, 20)):
 a = simpson(lambda x: f(x) ** 2, -L, L, 2000)
 b = simpson(lambda t: h(t) ** 2, -L, L, 2000) / (2 * PI)
 assert abs(a - b) < 1e-7
 PLA.append((s, a, b))


def tab(rows, last=True):
 """All rows in one colour, the last one lit."""
 return [(r, ACCENT_A if last and k == len(rows) - 1 else ACCENT_B) for k, r in enumerate(rows)]


class AdvCalcE103Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 103

 MODE_LABEL = {
  0: {"zh": "一個函數裡藏了哪些頻率", "en": "which frequencies hide in a function"},
  1: {"zh": "先選一批好函數", "en": "first choose well-behaved functions"},
  2: {"zh": "兩個馬上看得到的事實", "en": "two facts at once"},
  3: {"zh": "微分變成乘法", "en": "differentiation becomes multiplication"},
  4: {"zh": "平移只轉動角度", "en": "a translation only turns the phase"},
  5: {"zh": "鐘形曲線變成鐘形曲線", "en": "a bell goes to a bell"},
  6: {"zh": "(14.2)：從變換找回函數", "en": "(14.2): recovering the function"},
  7: {"zh": "常數從哪裡來", "en": "where the constant comes from"},
  8: {"zh": "摺積：拿一個函數去抹另一個", "en": "convolution: smearing one function by another"},
  9: {"zh": "摺積變成乘法", "en": "convolution becomes multiplication"},
  10: {"zh": "(14.3)：平方積分不變", "en": "(14.3): the square integral is kept"},
 }

 def _two(self, f, h, a, b, fy, hy, cf=ACCENT_B, ch=ACCENT_A):
  """f on the left, its transform on the right, each with its own scale."""
  p, q = self._graph(-a, a, *fy, cx=LX, w=HW), self._graph(-b, b, *hy, cx=RX, w=HW)
  return [self._axis(p, -a, a), self._axis(q, -b, b), self._plot(p, f, -a, a, cf, 2.6), self._plot(q, h, -b, b, ch, 2.6)], p, q

 def _b0(self):
  f, p, q = self._two(sig, sigh, 4, 6, (-1.05, 1.1), (-0.1, 1.4))
  f += [self._top("f", ACCENT_B, x=LX, w=1.2), self._top("f̂", ACCENT_A, x=RX, w=1.2), self._dot(q(3, sigh(3)), WARN), self._dot(q(-3, sigh(3)), WARN)]
  return self._page(f, [("f   =   n ( x )  cos  3 x", ACCENT_B), ("n   =   exp ( − x ² / 2 )", DIM), ("ξ   =   ± 3", WARN)],
   ("在三的地方最高", "highest at three"),
   ("Fourier 變換拿每一個頻率 ξ 的波去乘，再積分：f 裡有多少這個頻率，積出來就有多大",
    "the Fourier transform multiplies by a wave of each frequency ξ and integrates: the size tells how much of it f contains",
    "例子是自己取的：鐘形曲線乘上頻率 3 的波，變換果然在正負 3 各有一個峰",
    "the example is ours: a bell times a wave of frequency 3, and the transform indeed peaks at plus and minus 3"),
   grid=(("ξ", "f̂ ( ξ )"), [((str(t), ms(v, ".5f")), WARN if t == 3 else ACCENT_B) for t, v in PEAK]))

 def _b1(self):
  at = self._graph(-3, 3, 0, 1.1)
  f = [self._axis(at, -3, 3), self._plot(at, lambda x: math.exp(-x * x), -3, 3, ACCENT_A), self._plot(at, lambda x: 1 / (1 + x * x), -3, 3, WARN, 2.0),
       self._plot(at, lambda x: math.exp(-abs(x)), -3, 3, DIM, 2.0), self._top("n   ∈   𝒮", ACCENT_A, w=1.4)]
  return self._page(f, [("exp ( − x ² )        ✓", ACCENT_A), ("1 / ( 1 + x ² )        ✗", WARN), ("exp ( − | x | )        ✗", DIM)],
   ("一欄歸零，另一欄一直長", "one column dies, the other grows"),
   ("𝒮 收的是無限次可微、而且連同各階導數都比任何多項式的倒數降得更快的函數",
    "𝒮 holds the smooth functions that, with all their derivatives, fall faster than the inverse of any polynomial",
    "紅線降得不夠快，灰線在零有個尖角，都不合格；鐘形曲線兩樣都過關",
    "the red curve falls too slowly and the grey one has a corner at zero, so both fail; the bell passes on both counts"),
   grid=(("x", "x ⁴  exp ( − x ² )", "x ⁴ / ( 1 + x ² )"), tab([(str(x), ms(a, ".5f"), ms(b, ".5f")) for x, a, b in DEC])), xs=(1.45, 3.15, 5.25), w=1.75)

 def _b2(self):
  at = self._graph(-4, 4, -1.7, 2.8)
  f = [self._axis(at, -4, 4), self._plot(at, lambda t: bellh(t), -4, 4, ACCENT_B, 2.4), self._plot(at, lambda t: -t * bellh(t), -4, 4, ACCENT_C, 2.4),
       self._plot(at, lambda t: bellh(t) * math.hypot(1, t), -4, 4, ACCENT_A, 2.8), self._top("| f̂ |   ,   Re   ,   Im", ACCENT_A, w=2.0)]
  return self._page(f, [("f   =   ( 1 + x )  n ( x )", INK), (f"∫  f   =   {ms(R2, '.5f')}", ACCENT_B), (f"∫  | f |   =   {ms(BND, '.5f')}", ACCENT_A)],
   ("大小從來不超過絕對值的積分", "never above the integral of the absolute value"),
   ("頻率取零，波就是常數一，所以零處的值就是 f 的積分；而波的大小是一，所以變換不超過絕對值的積分",
    "at frequency zero the wave is the constant one, so the value is the integral of f; waves have size one, which gives the bound",
    "變換通常是複數：這個 f 左右不對稱，所以有虛部；偶函數的變換才只剩餘弦那一半",
    "the transform is complex in general: this f is lopsided and has an imaginary part, while an even f keeps only the cosine"),
   grid=(("ξ", "Re  f̂", "Im  f̂", "| f̂ |"), tab([(f"{t:g}", ms(a, ".5f"), ms(b, ".5f") if t else "0", ms(c, ".5f")) for t, a, b, c in CPX], False)))

 def _b3(self):
  f, p, q = self._two(lambda x: x * bell(x), lambda t: t * t * bellh(t), 4, 4, (-0.8, 1.1), (-0.15, 2.0), ch=ACCENT_A)
  f += [self._plot(p, lambda x: (1 - x * x) * bell(x), -4, 4, ACCENT_A, 2.2), self._top("f   ,   f ′", ACCENT_B, x=LX, w=1.2), self._top("i ξ  f̂ ( ξ )", ACCENT_A, x=RX, w=1.3)]
  return self._page(f, [("f   =   x  n ( x )", ACCENT_B), ("∂ / ∂ x        ⟷        i ξ", ACCENT_A), ("− i x        ⟷        d / d ξ", ACCENT_C)],
   ("兩欄分開積，結果相同", "integrated apart, the columns agree"),
   ("在 x 那邊微分一次，在 ξ 那邊就是乘上 i ξ；反過來，在 x 那邊乘上 − i x，就是對 ξ 微分",
    "differentiating in x is multiplying by i ξ on the other side; and multiplying by − i x is differentiating in ξ",
    "所以 f 越光滑，變換降得越快；f 降得越快，變換越光滑：𝒮 送過去還是 𝒮。證明是書上的習題",
    "so smoothness of f is decay of its transform and the other way round, and 𝒮 goes to 𝒮; the proofs are exercises in the book"),
   grid=(("ξ", "( f ′ ) ^ ( ξ )", "i ξ  f̂ ( ξ )"), tab([(f"{t:g}", ms(a, ".5f"), ms(b, ".5f")) for t, a, b in DER], False)))

 def _b4(self):
  at = self._graph(-3, 5, -0.05, 1.1)
  f = [self._axis(at, -3, 5), self._plot(at, bell, -3, 5, ACCENT_B), self._plot(at, lambda x: bell(x - 2), -3, 5, ACCENT_A),
       self._curve([at(0, 1.0), at(2, 1.0)], WARN, sw=2.2), self._top("n ( x )   ,   n ( x − 2 )", ACCENT_A, w=2.2)]
  return self._page(f, [("ω   =   2", WARN), ("| exp ( − i ω ξ ) |   =   1", ACCENT_B), ("∠   =   − 2 ξ", ACCENT_A)],
   ("大小一樣，角度是 − 2 ξ", "same size, angle − 2 ξ"),
   ("把函數往右移 ω，每個頻率的份量都不變，只是各自轉一個角度，轉多少跟頻率成正比",
    "move the function by ω and every frequency keeps its amount; each only turns, by an angle proportional to the frequency",
    "所以只看變換的大小，看不出函數在哪裡：位置的資訊全部藏在角度裡",
    "so the size of the transform cannot tell where the function sits: the position is hidden entirely in the angles"),
   grid=(("ξ", "| n̂ ( ξ ) |", "| ( T n ) ^ |", "∠"), tab([(f"{t:g}", ms(a, ".5f"), ms(b, ".5f"), f"{ms(c, '.1f')}" if t else "0") for t, a, b, c in MOV], False)))

 def _b5(self):
  f, p, q = self._two(lambda x: bell(x), lambda t: bellh(t), 6, 6, (-0.05, 1.1), (-0.25, 5.4), cf=ACCENT_B, ch=ACCENT_B)
  f += [self._plot(p, lambda x: bell(x / 2), -6, 6, ACCENT_A, 2.6), self._plot(q, lambda t: 2 * bellh(2 * t), -6, 6, ACCENT_A, 2.6),
        self._plot(p, lambda x: bell(2 * x), -6, 6, ACCENT_C, 2.2), self._plot(q, lambda t: bellh(t / 2) / 2, -6, 6, ACCENT_C, 2.2),
        self._top("n ( x / a )", ACCENT_A, x=LX, w=1.3), self._top("a  n̂ ( a ξ )", ACCENT_A, x=RX, w=1.3)]
  return self._page(f, [("a   =   1 / 2", ACCENT_C), ("a   =   1", ACCENT_B), ("a   =   2", ACCENT_A)],
   ("寬度相乘永遠是一", "the widths multiply to one"),
   ("這條鐘形曲線的變換還是同一條鐘形曲線，只多出一個常數 √(2π)；書上用一條微分方程引導，留作習題",
    "the transform of this bell is the same bell times √(2π); the book leads to it through a differential equation, as an exercise",
    "把它拉寬，變換就變窄變高：函數與變換不可能同時都很窄",
    "stretch it and the transform becomes narrow and tall: a function and its transform cannot both be narrow"),
   grid=(("a", "a √ ( 2 π )", "1 / a", "×"), tab([(f"{a:g}", ms(h, ".5f"), f"{b:g}", "1") for a, h, b in WID], False)))

 def _b6(self):
  at = self._graph(-4, 4, -1.05, 1.15)
  f = [self._axis(at, -4, 4), self._plot(at, sig, -4, 4, DIM, 5.0)]
  for R, c in ((2, WARN), (3, ACCENT_C), (6, ACCENT_A)):
   f.append(self._plot(at, lambda y: part(y, R), -4, 4, c, 2.2))
  f.append(self._top("| ξ |   ≤   R", ACCENT_A, w=1.4))
  return self._page(f, [("R   =   2", WARN), ("R   =   3", ACCENT_C), ("R   =   6", ACCENT_A), ("f", DIM)],
   ("頻率收得越多，越像原來的 f", "more frequencies, closer to f"),
   ("反過來，把每個頻率的波按份量加回去，就得到原來的函數；只差指數的正負號與前面的常數",
    "the other way: add the waves back, each with its amount, and f returns; only a sign and a constant are different",
    "圖上只加到頻率 R 為止：主要的頻率在 3，所以 R 沒有越過 3 之前，根本不像",
    "here the waves are added only up to R: the main frequency is 3, so before R passes 3 there is little resemblance"),
   grid=(("R", "y   =   0", "y   =   1"), [((str(R), ms(a, ".5f"), ms(b, ".5f")), ACCENT_B) for R, a, b in BACK[1:]] + [(("f", "1.00000", ms(sig(1), ".5f")), ACCENT_A)]))

 def _b7(self):
  at = self._graph(-6, 6, -1.6, 6.3)
  f = [self._axis(at, -6, 6)]
  for R, c in ((2, WARN), (6, ACCENT_A)):
   f.append(self._plot(at, lambda u: R * sinc(R * u), -6, 6, c, 2.2))
  f.append(self._top("sin ( R u )  /  u", ACCENT_A, w=1.8))
  return self._page(f, [("R   =   2", WARN), ("R   =   6", ACCENT_A), (f"π / 2   =   {ms(PI / 2, '.5f')}", ACCENT_C)],
   ("上下擺動，走向二分之 π", "swinging, and settling at one half of π"),
   ("只加到頻率 R，等於拿這條曲線去跟 f 加權：R 越大，尖峰越高越窄，總面積卻始終不變",
    "stopping at R amounts to averaging f against this curve: larger R makes the peak taller and narrower with the same area",
    "所以極限只看得到尖峰所在的那一點；半邊的面積是 π/2，這就是 (14.2) 前面 2π 的來源",
    "so in the limit only the point under the peak matters; half the area is π/2, which is where the 2π in (14.2) comes from"),
   grid=(("X", "∫ ₍ 0≤x≤X ₎  sin x / x"), tab([(s, ms(v, ".5f")) for s, v in SI])), w=2.4)

 def _b8(self):
  at = self._graph(-4, 4, -0.05, 1.6)
  f = [self._axis(at, -4, 4), self._plot(at, rough, -4, 4, DIM, 2.0, 200), self._plot(at, smooth, -4, 4, ACCENT_A, 3.0, 80),
       self._plot(at, ker, -4, 4, ACCENT_C, 2.0), self._top("f   ,   k   ,   k ★ f", ACCENT_A, w=2.0)]
  return self._page(f, [("f", DIM), ("k ,        ∫  k   =   1", ACCENT_C), ("k ★ f", ACCENT_A)],
   ("波紋沒了，形狀還在", "the ripple goes, the shape stays"),
   ("摺積在每一點拿 k 當權重，把附近的 f 平均一次；k 是面積為一的窄鐘形，所以細的波紋被抹平",
    "at each point the convolution averages the nearby f with weight k; k is a narrow bell of area one, so fine ripples are smeared out",
    "兩個 𝒮 裡的函數，摺積還在 𝒮 裡；例子是自己取的，波紋的頻率是 6",
    "for two functions in 𝒮 the convolution is again in 𝒮; the example is ours, with a ripple of frequency 6"),
   grid=(("x", "f", "k ★ f", "exp ( − x ² / 8 )"), tab([(s, ms(a, ".5f"), ms(b, ".5f"), ms(c, ".5f")) for s, a, b, c in SMO], False)), w=1.4)

 def _b9(self):
  at = self._graph(-8, 8, -0.2, 5.3)
  f = [self._axis(at, -8, 8), self._plot(at, roughh, -8, 8, DIM, 2.4, 240), self._plot(at, lambda t: 5 * kerh(t), -8, 8, ACCENT_C, 1.8),
       self._plot(at, lambda t: roughh(t) * kerh(t), -8, 8, ACCENT_A, 2.8, 240), self._dot(at(6, roughh(6)), WARN), self._dot(at(-6, roughh(6)), WARN),
       self._top("f̂   ,   5  k̂   ,   k̂  f̂", ACCENT_A, w=2.2)]
  return self._page(f, [("f̂", DIM), ("5  k̂", ACCENT_C), ("k̂  f̂", ACCENT_A), ("ξ   =   ± 6", WARN)],
   ("頻率 6 只剩百分之一", "one percent of frequency 6 survives"),
   ("換到頻率那邊，抹平就只是相乘：k 的變換在零附近接近一，在 6 已經很小，所以只壓掉波紋",
    "among the frequencies smearing is a plain product: the transform of k is near one at zero and small at 6, so only the ripple goes",
    "最右欄先做摺積、再照定義做變換，得到的正好是中間兩欄相乘",
    "the last column convolves first and then transforms from the definition, and equals the product of the two before it"),
   grid=(("ξ", "f̂", "k̂", "( k ★ f ) ^"), [((str(t), ms(a, ".5f"), ms(b, ".5f"), ms(c, ".5f")), WARN if t == 6 else ACCENT_B) for t, a, b, c in CON]))

 def _b10(self):
  f, p, q = self._two(lambda x: sig(x) ** 2, lambda t: sigh(t) ** 2 / (2 * PI), 4, 6, (-0.05, 1.1), (-0.05, 1.1))
  for at, g, a, c in ((p, lambda x: sig(x) ** 2, 4, ACCENT_B), (q, lambda t: sigh(t) ** 2 / (2 * PI), 6, ACCENT_A)):
   f += [self._curve([at(x, 0), at(x, g(x))], c, sw=1.6) for x in [a * k / 24 for k in range(-23, 24)] if g(x) > 0.02]
  f += [self._top("| f | ²", ACCENT_B, x=LX, w=1.2), self._top("| f̂ | ²  /  2 π", ACCENT_A, x=RX, w=1.4)]
  return self._page(f, [("f   =   n  cos  3 x", INK), ("∫  | f | ²   =   0.88634", ACCENT_A)],
   ("四個函數，兩邊都相等", "four functions, equal on both sides"),
   ("f 的平方積分，等於變換的平方積分除以 (2π)ⁿ：變換不改變大小，只是換一種方式分配",
    "the square integral of f equals that of its transform over (2π)ⁿ: the size is unchanged, only distributed differently",
    "書上從摺積公式與反演公式推出它，也是習題；下一集在頻率上加權重，做出 Sobolev 範數",
    "the book gets it from convolution and inversion, again as an exercise; next, weights on the frequencies give Sobolev norms"),
   grid=(("", "∫  | f | ²", "∫  | f̂ | ²  /  2 π"), tab([(s, ms(a, ".5f"), ms(b, ".5f")) for s, a, b in PLA], False)), w=1.7)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE103ZH, AdvCalcE103EN = make(AdvCalcE103Base, "103", prefix="AdvCalcE")

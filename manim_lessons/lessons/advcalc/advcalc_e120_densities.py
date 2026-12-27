"""advcalc E120 -- chapter 10, section 3 (book pp. 408 - 411 middle).

Why functions cannot be integrated, Definition 3.1, atlases, sign and support,
Theorem 3.1 with both halves of its proof, content zero, the sphere cut open.

Ours: the charts x, x², 1/x on an interval, the circle with two charts, the
densities and all the numbers. (3.6) in the book claims equality of supports;
only the inclusion holds, and beat 4 shows a counterexample.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab
from manim_lessons.lessons.advcalc.space import SpaceArt, sph
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi


def integ(f, a, b, n=4000):
 """Simpson's rule."""
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))

# ── beats 0, 1: the interval 1 < x < 2 in the charts x, y = x², w = 1/x ─
CH = {"x": (1, 2, lambda x: x, lambda v: 1.0), "y": (1, 4, lambda y: math.sqrt(y), lambda y: 1 / (2 * math.sqrt(y))), "w": (.5, 1, lambda w: 1 / w, lambda w: 1 / w ** 2)}
FUN = {c: (integ(lambda v: 1.0, a, b), integ(pt, a, b)) for c, (a, b, pt, _) in CH.items()}
DEN = {c: (integ(r, a, b), integ(lambda v: pt(v) * r(v), a, b)) for c, (a, b, pt, r) in CH.items()}
assert abs(FUN["y"][1] - 14 / 3) < 1e-9 and abs(FUN["w"][1] - math.log(2)) < 1e-9 and all(abs(p - 1) < 1e-9 and abs(q - 1.5) < 1e-9 for p, q in DEN.values())

# ── beat 2: |dy/dx| |dw/dy| = |dw/dx| ────────────────────────────────
CHA = [(x, 2 * x, 1 / (2 * x ** 3), 1 / x ** 2) for x in (Q(1, 2), Q(1), Q(2), Q(3))]; assert all(a * b == c for _, a, b, c in CHA)

# ── beat 5: a density supported in 1 <= x <= 2, computed in each chart ─
TH = {c: integ(lambda v: (pt(v) - 1) * (2 - pt(v)) * r(v), a, b) for c, (a, b, pt, r) in CH.items()}; assert all(abs(v - 1 / 6) < 1e-9 for v in TH.values())

# ── beats 6, 7: the circle, two charts, a partition with gap d ───────
def f0(u): return math.exp(-1 / u) if u > 0 else 0.0
def a1(t, d): t %= 2 * PI; return f0(t - d) * f0(2 * PI - d - t)
def a2(t, d): return a1(t + PI, d)
def g1(t, d): return a1(t, d) / (a1(t, d) + a2(t, d))
rho = lambda t: 1 + math.cos(t)
PCS = []
for d in (0.5, 1.0, 1.4):
 p = integ(lambda t: g1(t, d) * rho(t), 0, 2 * PI); q = integ(lambda t: (1 - g1(t, d)) * rho(t), -PI, PI)
 L = math.tan((PI - d) / 2); s = integ(lambda s: (1 - g1(2 * math.atan(s), d)) * rho(2 * math.atan(s)) * 2 / (1 + s * s), -L, L)
 assert abs(p + q - 2 * PI) < 1e-7 and abs(q - s) < 1e-7, (d, p, q, s); PCS.append((d, p, q, s))

# ── beat 9: midpoint sums over the rectangle ─────────────────────────
SPH = [(n, sum(math.sin((k + .5) * PI / n) * math.cos((k + .5) * PI / n) ** 2 for k in range(n)) * PI / n * 2 * PI) for n in (3, 6, 12, 24)]
assert abs(SPH[-1][1] - 4 * PI / 3) < 0.02


class AdvCalcE120Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 120

 MODE_LABEL = {
  0: {"zh": "函數不能積分", "en": "functions cannot be integrated"},
  1: {"zh": "定義 3.1：密度", "en": "Definition 3.1: densities"},
  2: {"zh": "給一組圖冊就夠了", "en": "an atlas is enough"},
  3: {"zh": "(3.2)：有正負，沒有大小", "en": "(3.2): a sign, but no value"},
  4: {"zh": "(3.3) 到 (3.6)：相加，乘函數", "en": "(3.3) to (3.6): sums and multiples"},
  5: {"zh": "定理 3.1：積分只有一種", "en": "Theorem 3.1: there is one integral"},
  6: {"zh": "(3.8)：切開，再加起來", "en": "(3.8): cut up, then add"},
  7: {"zh": "(3.9)：哪張卡都一樣", "en": "(3.9): any chart will do"},
  8: {"zh": "(3.10)、(3.11)：可以忽略的集合", "en": "(3.10), (3.11): sets we may ignore"},
  9: {"zh": "球面：拿掉一條經線", "en": "the sphere: remove one meridian"},
  10: {"zh": "低維度的東西都可以忽略", "en": "anything of lower dimension is ignored"},
 }

 def _b0(self):
  y0 = (0.62, 0.05, -0.52); f = []; x0 = FIG[0] - 1.35; k = 0.72
  for y, (c, (a, b, *_)), col in zip(y0, CH.items(), (ACCENT_B, ACCENT_A, WARN)):
   f += [self._curve([[x0, y, 0], [x0 + 4.1 * k, y, 0]], DIM, sw=1.3), self._curve([[x0 + a * k, y, 0], [x0 + b * k, y, 0]], col, sw=5.0), self._sym(y + 0.24, c, col, 15, x=x0 + (a + b) / 2 * k, w=0.4)]
  return self._page(f, [("y   =   x ²", ACCENT_A), ("w   =   1 / x", WARN), ("1   <   x   <   2", ACCENT_B)],
   ("同一個函數，三個答案", "one function, three answers"),
   ("想在流形上積分，最直接的想法是在座標卡上積分函數。可是換一張卡，答案就變了",
    "to integrate on a manifold one might simply integrate the function in a chart. But another chart gives another answer",
    "右表是同一段區間，用三張卡去積同樣的兩個函數。連常數 1 都量出三種長度，所以函數不能積分",
    "the table integrates the same two functions over one interval in three charts. Even the constant 1 gives three lengths"),
   grid=(("", "", "∫  1", "∫  f ,   f = x"), [((c, f"( {frac(Q(a))} , {frac(Q(b))} )", ms(FUN[c][0]), ms(FUN[c][1])), col) for (c, (a, b, *_)), col in zip(CH.items(), (ACCENT_B, ACCENT_A, WARN))]))

 def _b1(self):
  f = []
  for cx, (c, (a, b, pt, r)), col in zip((-1.1, 0, 1.1), CH.items(), (ACCENT_B, ACCENT_A, WARN)):
   at = self._graph(0, 4.2, 0, 4.2, cx=FIG[0] + cx, w=0.95, h=1.35); n = 24
   f += [self._axis(at, 0, 4.2), self._curve([at(0, 0), at(0, 4.2)], DIM, sw=1.2)] + [self._curve([at(a + (b - a) * k / n, 0), at(a + (b - a) * k / n, r(a + (b - a) * k / n))], col, sw=1.3) for k in range(n + 1)] + [self._plot(at, r, a, b, col, 2.6, n=30), self._top(c, col, x=FIG[0] + cx, w=0.5)]
  return self._page(f, [("ρ ₍ x ₎   =   1", ACCENT_B), ("ρ ₍ y ₎   =   1 / ( 2 √ y )", ACCENT_A), ("ρ ₍ w ₎   =   1 / w ²", WARN)],
   ("三張卡，答案一樣", "three charts, the same answer"),
   ("密度在每張卡上給一個函數，換卡時多乘 Jacobi 行列式的絕對值。這正是變數變換裡多出來的那一項",
    "a density gives a function in each chart, and changing charts multiplies by the absolute Jacobian: just the factor in change of variables",
    "左圖是同一個密度在三張卡上的樣子，高低寬窄都不同，面積卻相同。這樣的東西才能積分",
    "on the left, one density in three charts. Heights and widths differ, but the areas agree. This is what can be integrated"),
   grid=(("", "ρ", "∫  ρ", "∫  f ρ ,   f = x"), [((c, t, ms(DEN[c][0]), ms(DEN[c][1])), col) for c, t, col in (("x", "1", ACCENT_B), ("y", "1 / ( 2 √ y )", ACCENT_A), ("w", "1 / w ²", WARN))]))

 def _b2(self):
  x = FIG[0]; f = [self._sbox(x, 0.62, "x", ACCENT_B, w=0.7), self._sbox(x - 1.0, -0.42, "y", ACCENT_A, w=0.7), self._sbox(x + 1.0, -0.42, "w", WARN, w=0.7)]
  f += self._arrow((x - 0.28, 0.36), (x - 0.86, -0.16), ACCENT_A) + self._arrow((x - 0.6, -0.42), (x + 0.6, -0.42), DIM) + self._arrow((x + 0.28, 0.36), (x + 0.86, -0.16), WARN)
  return self._page(f, [("| d y / d x |   =   2 x", ACCENT_A), ("| d w / d y |   =   1 / ( 2 x ³ )", DIM), ("| d w / d x |   =   1 / x ²", WARN)],
   ("中間兩欄相乘，等於最後一欄", "the middle two multiply to the last"),
   ("不必每張卡都給。只要在一組圖冊的卡上給，而且彼此符合 (3.1)，其他的卡就照 (3.1) 算出來",
    "we need not give every chart. Functions on the charts of one atlas that obey (3.1) are enough; (3.1) then yields all the others",
    "會不會從不同的卡算出不同的答案？不會。連鎖律說 Jacobi 矩陣相乘，行列式也跟著相乘，走哪條路都一樣",
    "could two routes disagree? No: by the chain rule Jacobian matrices multiply, and so do determinants. Either route gives the same"),
   grid=(("x", "| d y / d x |", "| d w / d y |", "| d w / d x |"), tab([tuple(frac(v) for v in r) for r in CHA])))

 def _b3(self):
  at = self._graph(-1.2, 1.2, -1.2, 1.2); f = [self._axis(at, -1.2, 1.2), self._curve([at(0, -1.2), at(0, 1.2)], DIM, sw=1.4)] + [self._plot(at, lambda t: t / k, -1.15, 1.15, c, 2.8, n=2) for k, c in ((1, ACCENT_B), (2, ACCENT_A), (3, WARN))]
  R = [(str(p).replace("-", "− "), frac(Q(p)), frac(Q(p, 2)), frac(Q(p, 3))) for p in (-1, 0, 1)]
  return self._page(f, [("ρ ₍ x ₎   =   x", ACCENT_B), ("u = 2 x   :   ρ ₍ u ₎ = ρ ₍ x ₎ / 2", ACCENT_A), ("v = − 3 x   :   ρ ₍ v ₎ = ρ ₍ x ₎ / 3", WARN)],
   ("數值不同，正負相同", "different values, the same sign"),
   ("密度在一點的值沒有意義，換一張卡就變了。可是乘上去的是絕對值，永遠是正的，所以正負號有意義",
    "the value of a density at a point means nothing: it changes with the chart. But the factor is positive, so its sign does make sense",
    "於是可以說密度在哪裡是零。不是零的那些點，取閉包，就是密度的支集，跟函數的支集一樣",
    "so we can say where a density is zero. The closure of the points where it is not zero is its support, just as for a function"),
   grid=(("x ( p )", "ρ ₍ x ₎", "ρ ₍ u ₎", "ρ ₍ v ₎"), tab(R)))

 def _b4(self):
  at = self._graph(-0.2, 2.2, 0, 1.1, h=1.3); b = lambda x, a: max(0.0, 4 * (x - a) * (a + 1 - x))
  f = [self._axis(at, -0.2, 2.2), self._plot(at, lambda x: b(x, 0), 0, 1, ACCENT_B, 3.0), self._plot(at, lambda x: b(x, 1), 1, 2, ACCENT_A, 3.0), self._dot(at(1, 0), WARN, 0.07)]
  return self._page(f, [("f", ACCENT_B), ("ρ", ACCENT_A), ("f ρ   =   0", WARN)],
   ("第三列：交集有一點，左邊是空的", "third row: a point against the empty set"),
   ("密度可以相加，也可以乘上函數，都是在每張卡上照做。換卡的規則自動成立，得到的還是密度",
    "densities can be added, and multiplied by functions, chart by chart. The rule for changing charts holds, so the results are densities",
    "書上 (3.6) 說乘積的支集等於兩個支集的交集，其實只能寫包含於。左圖的兩個函數不同時大於零，乘起來是零",
    "the book's (3.6) says the support of a product equals the intersection. Only inclusion holds: these two are never both positive"),
   grid=(("supp f", "supp ρ", "∩", "supp f ρ"), [(("[ 0 , 2 ]", "[ 1 , 3 ]", "[ 1 , 2 ]", "[ 1 , 2 ]"), ACCENT_B), (("ℝ", "[ 0 , 1 ]", "[ 0 , 1 ]", "[ 0 , 1 ]"), ACCENT_B), (("[ 0 , 1 ]", "[ 1 , 2 ]", "{ 1 }", "∅"), WARN)]))

 def _b5(self):
  at = self._graph(0.8, 2.2, 0, 0.28); f = [self._axis(at, 0.8, 2.2), self._plot(at, lambda x: (x - 1) * (2 - x), 1, 2, ACCENT_A, 3.0)] + [self._curve([at(1 + k / 30, 0), at(1 + k / 30, k / 30 * (1 - k / 30))], ACCENT_A, sw=1.2) for k in range(1, 30)]
  return self._page(f, [("∫  a ρ ₁ + b ρ ₂", INK), ("=   a ∫ ρ ₁  +  b ∫ ρ ₂", INK), ("supp  ρ   ⊂   U", ACCENT_A)],
   ("支集在卡裡，就在那張卡上積分", "support in one chart: integrate there"),
   ("考慮支集緊緻、局部絕對可積的密度。定理 3.1：積分是唯一的一個線性函數，支集在一張卡裡的時候，就是在那張卡上積分",
    "take locally absolutely integrable densities of compact support. Theorem 3.1: just one linear function agrees with (3.7) in each chart",
    "左圖這個密度在三張卡上積分，都是六分之一。難的是支集太大，一張卡裝不下的時候",
    "the density drawn here integrates to one sixth in all three charts. The hard case is a support too large for any single chart"),
   grid=(("", "ρ", "∫  ρ"), [((c, t, ms(TH[c])), col) for c, t, col in (("x", "( x − 1 ) ( 2 − x )", ACCENT_B), ("y", "( √ y − 1 ) ( 2 − √ y ) / ( 2 √ y )", ACCENT_A), ("w", "( 1/w − 1 ) ( 2 − 1/w ) / w ²", WARN))]), xs=(1.20, 3.25, 5.45), w=2.5)

 def _b6(self):
  w = self._win([((-1.3, -1.3), (1.3, 1.3))], FIG[0] - 0.84, FIG[1], 1.45, 1.5); d = 1.0
  f = [self._arc(w, 0, 2 * PI, INK, 1.8), self._arc(w, d, 2 * PI - d, ACCENT_B, 3.0, r=1.2), self._arc(w, -PI + d, PI - d, ACCENT_A, 3.0, r=0.8)]
  at = self._graph(0, 2 * PI, 0, 1.15, cx=FIG[0] + 0.84, w=1.45, h=1.2); f += [self._axis(at, 0, 2 * PI), self._plot(at, lambda t: g1(t, d), 0, 2 * PI, ACCENT_B, 2.6), self._plot(at, lambda t: 1 - g1(t, d), 0, 2 * PI, ACCENT_A, 2.6)]
  return self._page(f, [("ρ   =   1 + cos θ", INK), ("supp  g ₁   ⊂   U ₁", ACCENT_B), ("supp  g ₂   ⊂   U ₂", ACCENT_A)],
   ("切法不同，總和都是 2 π", "cut differently, the sum is 2 π"),
   ("支集太大，就用單位分割切開：每一塊在一張卡裡，用那張卡積分，再加起來。線性逼得答案只能是這樣，所以唯一",
    "if the support is too big, cut with a partition of unity, integrate each piece in its chart, and add. Linearity forces this: uniqueness",
    "圓需要兩張卡。右表換了三種切法，δ 是每一塊離缺口多遠；兩塊的大小會變，加起來不變",
    "the circle needs two charts. The table uses three partitions, δ being the gap each piece leaves; the pieces change, the sum does not"),
   grid=(("δ", "∫  g ₁ ρ", "∫  g ₂ ρ", "Σ"), tab([(ms(d, ".1f"), ms(p), ms(q), ms(p + q)) for d, p, q, _ in PCS])))

 def _b7(self):
  at = self._graph(-PI, PI, 0, 2.2, cx=FIG[0] - 0.84, w=1.45, h=1.3); d, L = 1.0, math.tan((PI - 1) / 2)
  f = [self._axis(at, -PI, PI), self._plot(at, lambda t: (1 - g1(t, d)) * rho(t), -PI, PI, ACCENT_A, 2.8), self._top("θ", ACCENT_A, x=FIG[0] - 0.84, w=0.5)]
  at = self._graph(-2.2, 2.2, 0, 4.4, cx=FIG[0] + 0.84, w=1.45, h=1.3); f += [self._axis(at, -2.2, 2.2), self._plot(at, lambda s: (1 - g1(2 * math.atan(s), d)) * rho(2 * math.atan(s)) * 2 / (1 + s * s), -2.2, 2.2, ACCENT_B, 2.8), self._top("s", ACCENT_B, x=FIG[0] + 0.84, w=0.5)]
  return self._page(f, [("s   =   tan ( θ / 2 )", INK), ("| d θ / d s |   =   2 / ( 1 + s ² )", INK), ("g ₂ ρ", ACCENT_A)],
   ("每一塊，兩張卡算的都一樣", "each piece agrees in both charts"),
   ("還要檢查這個答案真的符合 (3.7)。一塊如果同時在兩張卡裡，換卡時多出的行列式，剛好就是變數變換要的",
    "it remains to check that this really satisfies (3.7). If a piece lies in two charts, the extra determinant is what the substitution needs",
    "所以一塊一塊都相等，加起來也相等，積分就存在。左圖是同一塊在兩張卡上的樣子，直的比例不同",
    "so the pieces agree one by one, and so do the sums: the integral exists. Here is one piece in two charts, with different vertical scales"),
   grid=(("δ", "θ   :   ∫  g ₂ ρ", "s   :   ∫  g ₂ ρ"), tab([(ms(d, ".1f"), ms(q), ms(s)) for d, _, q, s in PCS])), w=1.8)

 def _b8(self):
  n = 6; w = self._fig(0, 0, 1, 1); f = [self._path(w, [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], DIM, 1.6)] + [self._path(w, [(k / n, k / n), ((k + 1) / n, k / n), ((k + 1) / n, (k + 1) / n), (k / n, (k + 1) / n), (k / n, k / n)], ACCENT_B, 2.0) for k in range(n)] + [self._seg(w, (0, 0), (1, 1), WARN, 3.2)]
  return self._page(f, [("∫ ₍ B ₎  ρ   =   ∫  e ₍ B ₎ ρ", INK), ("A   :   μ  =  0", WARN), ("∫ ₍ A ₎  ρ   =   0", WARN)],
   ("蓋住斜線的面積，要多小有多小", "the diagonal fits in as little as we like"),
   ("從 (3.8) 還得到：密度比較大，積分就比較大。在一塊 B 上積分，就是先乘上 B 的特徵函數",
    "(3.8) also shows that a larger density has a larger integral. To integrate over a set B, first multiply by its characteristic function",
    "如果一個集合能分成有限塊，每塊緊緻、在一張卡裡容量是零，那麼在它上面積分就是零，可以直接忽略",
    "if a set splits into finitely many compact parts, each of content zero in some chart, the integral over it is zero. Ignore it"),
   grid=(("n", "#", "1 / n ²", "Σ"), tab([(str(n), str(n), frac(Q(1, n * n)), frac(Q(1, n))) for n in (2, 6, 10, 100)])))

 def _b9(self):
  w = self._win([((-1.05, -1.05), (1.05, 1.05))], FIG[0] - 0.84, FIG[1], 1.4, 1.5); f = self._ball(w, (45, 90, 135), (0, 45, 90, 135)) + self._split(w, [sph(PI * k / 40, 0.3) for k in range(41)], WARN, 3.6, back=WARN, bsw=3.6)
  v = self._win([((-0.3, -0.3), (2 * PI + 0.2, PI + 0.3))], FIG[0] + 0.88, FIG[1], 1.5, 1.3); f += [self._path(v, [(0, 0), (2 * PI, 0), (2 * PI, PI), (0, PI), (0, 0)], ACCENT_A, 2.4)] + [self._seg(v, (2 * PI * k / 8, 0), (2 * PI * k / 8, PI), DIM, 1.0) for k in range(1, 8)] + [self._seg(v, (0, PI * k / 4), (2 * PI, PI * k / 4), DIM, 1.0) for k in range(1, 4)]
  return self._page(f, [("0   <   φ   <   2 π", INK), ("0   <   θ   <   π", INK), ("ρ ₍ α ₎   =   sin θ cos ² θ", ACCENT_A)],
   ("一張卡就算完，答案是 4 π / 3", "one chart is enough: the answer is 4 π / 3"),
   ("實際計算很少真的用單位分割。球面拿掉一條經線，剩下的用極座標攤成長方形，一張卡就算完",
    "in practice one seldom uses the partition. Remove a meridian from the sphere, and polar coordinates open the rest into one rectangle",
    "書上拿掉的 A 是整個大圓，其實像圖上只拿半圈就夠；多拿的也是容量零，答案不變。密度是我們取的",
    "the book removes a whole great circle A; half of it, as drawn, is enough, and the rest has content zero anyway. The density is ours"),
   grid=(("n", "Σ", "4 π / 3"), tab([(str(n), ms(v), ms(4 * PI / 3)) for n, v in SPH])))

 def _b10(self):
  w = self._fig(-1.6, -1.0, 1.6, 1.0); C = lambda t: (1.45 * math.sin(t), 0.8 * math.sin(2 * t)); n = 34; f = []
  for k in range(n):
   (x, y), s = C(2 * PI * (k + .5) / n), 0.16; f.append(self._path(w, [(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s), (x - s, y - s)], DIM, 1.0))
  f.append(self._path(w, [C(2 * PI * k / 160) for k in range(161)], ACCENT_A, 3.0))
  return self._page(f, [("n ᵏ   :   #", INK), ("( c / n ) ᵐ", INK), ("k   <   m   ⇒   → 0", ACCENT_B)],
   ("k 比 m 小，總和就趨近零", "with k below m the sum tends to 0"),
   ("把維度比較低的流形光滑地送進來，緊緻的部分送出來容量都是零，這是第八章的命題 7.3，所以積分時可以忽略",
    "map a manifold of lower dimension smoothly into M: by Proposition 7.3 of chapter 8, compact parts have images of content zero",
    "現在知道什麼可以積分了。可是密度從哪裡來？如果流形有 Riemann 度量，就有一個天生的密度，下一集講",
    "now we know what can be integrated. Where do densities come from? A Riemann metric supplies one, and that is the next episode"),
   grid=(("k", "m", "n ᵏ ( c / n ) ᵐ", ""), [(("1", "2", "c ² / n", "→  0"), ACCENT_B), (("1", "3", "c ³ / n ²", "→  0"), ACCENT_B), (("2", "3", "c ³ / n", "→  0"), ACCENT_B), (("2", "2", "c ²", "✗"), WARN)]))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE120ZH, AdvCalcE120EN = make(AdvCalcE120Base, "120", prefix="AdvCalcE")

"""advcalc E119 -- chapter 10, section 2 (book pp. 405 middle - 407).

Definition 2.1, Proposition 2.1, subordinate partitions, the function e^(-1/u),
bumps on boxes, the lemma, and the proof of Theorem 2.1 followed on one example.

Ours: the partition of the line by integers, the test families, the ring in the
plane, the covers of the line and every number in the tables.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

E = math.exp


def f0(u): return E(-1 / u) if u > 0 else 0.0
def bump(x, a, b): return f0(x - a) * f0(b - x)

# ── beats 0 - 2: one bump on (j - 1, j + 1) for each integer j, divided by the sum ─
def B(j, x): return bump(x, j - 1, j + 1)
def G(j, x): return B(j, x) / sum(B(k, x) for k in range(math.floor(x) - 2, math.floor(x) + 4))
XS = (1.0, 1.25, 1.5, 1.75)
assert all(abs(G(1, x) + G(2, x) - 1) < 1e-12 for x in XS) and G(1, 1.0) == 1 and abs(G(1, 1.5) - .5) < 1e-12
def meets(a, b): return len([j for j in range(-50, 50) if j + 1 >= a and j - 1 <= b])
CNT = [meets(Q(1, 3), Q(2, 3)), meets(0, 1), meets(0, 10)]; assert CNT == [2, 4, 13]

# ── beats 4, 5: derivatives of e^(-1/u) are P_k(s) e^(-s), s = 1/u ──
P = [{0: 1}]
for _ in range(3):
 p, n = P[-1], {}
 for e, c in p.items():
  n[e + 2] = n.get(e + 2, 0) + c
  if e: n[e + 1] = n.get(e + 1, 0) - e * c
 P.append(n)
assert P[1:] == [{2: 1}, {4: 1, 3: -2}, {6: 1, 5: -6, 4: 6}] and all(max(p) == 2 * k for k, p in enumerate(P))
def Pe(k, s): return sum(c * s ** e for e, c in P[k].items()) * E(-s)
for k in range(3):   # the recursion is the derivative
 u, h = 0.4, 1e-5
 assert abs((Pe(k, 1 / (u + h)) - Pe(k, 1 / (u - h))) / (2 * h) - Pe(k + 1, 1 / u)) < 1e-6

# ── beat 7: the ring 1 < x² + y² < 4 ─────────────────────────────────
RING = [((x, y), x * x + y * y, bump(float(x * x + y * y), 1, 4)) for x, y in ((Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)), (Q(3, 2), Q(0)), (Q(2), Q(0)))]
assert all((g > 0) == (1 < r < 4) for _, r, g in RING)

# ── beats 8 - 10: W_i = (c_i - 1, c_i + 1), f_i the bump scaled to height 1 ─
CEN = [0, 1, -1, 2, -2, 3, -3, 4, -4]
def fi(i, x): return bump(x, CEN[i - 1] - 1, CEN[i - 1] + 1) * E(2)
def first(x): return next(i for i in range(1, 10) if fi(i, x) > 0)   # the q of the proof
def inV(r, x): return fi(r, x) > 0 and all(fi(i, x) < 1 / r for i in range(1, r))
QS = []
for x in (0.0, 0.5, 0.9, 1.0):
 q = first(x); v = fi(q, x); QS.append((x, q, v, max(q, math.floor(2 / v)) + 1)); assert inV(q, x)
assert [q for _, q, *_ in QS] == [1, 1, 1, 2] and [r for *_, r in QS][:2] == [3, 4]
def edge(i, h, a, b):
 """Where f_i falls to h between a (above) and b (below)."""
 for _ in range(60):
  m = (a + b) / 2
  if fi(i, m) > h: a = m
  else: b = m
 return a
V2 = (edge(1, 1 / 2, 0, 1), 2.0); V3 = (-2.0, -edge(1, 1 / 3, 0, 1))
assert all(inV(2, x) for x in (V2[0] + 1e-6, 1.9)) and not inV(2, V2[0] - 1e-6) and inV(3, V3[1] - 1e-6) and not inV(3, V3[1] + 1e-6)
def gb(r, x): return bump(fi(r, x), 0, 2) * math.prod(bump(fi(i, x), -1, 1 / r) for i in range(1, r))
def gj(r, x): return gb(r, x) / sum(gb(k, x) for k in range(1, 10))
for k in range(-150, 151):
 x = k / 100; assert all((gb(r, x) > 0) <= inV(r, x) for r in range(1, 6)) and any(gb(r, x) > 0 for r in range(1, 6)), x
GT = [(x, [gj(r, x) for r in (1, 2, 3)]) for x in (-1.0, -0.7, 0.0, 0.7, 1.0)]
assert all(abs(sum(g) - 1) < 1e-9 for _, g in GT)


class AdvCalcE119Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 119

 MODE_LABEL = {
  0: {"zh": "把函數切成小塊", "en": "breaking a function into pieces"},
  1: {"zh": "定義 2.1：四個條件", "en": "Definition 2.1: four conditions"},
  2: {"zh": "命題 2.1：緊緻集只碰到有限個", "en": "Proposition 2.1: a compact set meets finitely many"},
  3: {"zh": "定義 2.2、定理 2.1：配合一個覆蓋", "en": "Definition 2.2, Theorem 2.1: fitting a cover"},
  4: {"zh": "一個關鍵的函數", "en": "the key function"},
  5: {"zh": "為什麼在 0 也光滑", "en": "why it is smooth at 0 too"},
  6: {"zh": "(2.2)：方塊上的小山", "en": "(2.2): a hill over a box"},
  7: {"zh": "引理：用不等式圍出的開集", "en": "the lemma: open sets cut out by inequalities"},
  8: {"zh": "證明一：每一點放一個小方塊", "en": "proof, part 1: a small box at each point"},
  9: {"zh": "證明二：削掉重複的部分", "en": "proof, part 2: trimming the overlaps"},
  10: {"zh": "證明三：除以總和", "en": "proof, part 3: divide by the sum"},
 }

 def _iv(self, w, a, b, y, col, sw=3.0, ends="()", r=0.04):
  f = [self._seg(w, (a, y), (b, y), col, sw)]
  for x, e in ((a, ends[0]), (b, ends[1])):
   p = self._pt(w, x, y); f.append(self._dot(p, col, r) if e in "[]" else self._ring(p[0], p[1], r, col, 1.8, 24))
  return f

 def _b0(self):
  at = self._graph(1, 3, 0, 9); f = [self._axis(at, 1, 3), self._plot(at, lambda x: x * x, 1, 3, INK, 2.2)]
  for j, c in ((1, ACCENT_B), (2, ACCENT_A), (3, WARN)): f.append(self._plot(at, lambda x: G(j, x) * x * x, max(j - 1, 1), min(j + 1, 3), c, 2.8))
  return self._page(f, [("f   =   x ²", INK), ("g ₁ f", ACCENT_B), ("g ₂ f", ACCENT_A), ("g ₃ f", WARN)],
   ("兩塊加起來，就是原來的函數", "the two pieces add up to the function"),
   ("要在流形上積分，得把函數或向量場切成小塊，每一塊只在一張卡裡。辦法是乘上一組總和是 1 的函數",
    "to integrate on a manifold we cut functions into pieces, each inside one chart: multiply by functions whose sum is 1",
    "左圖白線是 x 的平方，三條彩色的線是切出來的小塊。切口都是光滑的，例子是我們取的",
    "white is x squared and the coloured curves are its pieces. Every cut is smooth, and the example is ours"),
   grid=(("x", "g ₁ f", "g ₂ f", "x ²"), tab([(ms(x, ".2f"), ms(G(1, x) * x * x), ms(G(2, x) * x * x), ms(x * x)) for x in XS])))

 def _b1(self):
  at = self._graph(-0.4, 3.4, 0, 1.15, h=1.45); f = [self._axis(at, -0.4, 3.4), self._curve([at(-0.4, 1), at(3.4, 1)], INK, sw=1.8)]
  for j, c in ((0, DIM), (1, ACCENT_B), (2, ACCENT_A), (3, WARN), (4, DIM)): f.append(self._plot(at, lambda x: G(j, x), max(j - 1, -0.4), min(j + 1, 3.4), c, 2.6))
  ok = lambda s: tuple("✓" if c == "1" else "✗" for c in s)
  return self._page(f, [("i )   g ₍ j ₎   ≥   0", INK), ("ii )   supp  g ₍ j ₎   ⊂   [ a , b ]", INK), ("iii )   #   <   ∞", INK), ("iv )   Σ  g ₍ j ₎   =   1", INK)],
   ("四個條件，缺一個都不行", "drop any one condition and it fails"),
   ("單位分割：每個函數不是負的，支集緊緻，每一點附近只有有限個不是零，而且加起來處處是 1",
    "a partition of unity: no function is negative, supports are compact, near each point finitely many are nonzero, and the sum is 1",
    "支集是函數不為零的點，再取閉包。右表都是我們取的：後四列各自違反一條，B 是還沒有除以總和的小山",
    "the support is the closure of where the function is nonzero. The last four rows each break one rule; B is a hill before dividing"),
   grid=(("", "i )", "ii )", "iii )", "iv )"), [(("{ g ₍ j ₎ }",) + ok("1111"), ACCENT_B), (("{ 2 g ₍ j ₎ , − g ₍ j ₎ }",) + ok("0111"), WARN), (("{ 1 }",) + ok("1011"), WARN), (("{ g ₍ j ₎ / 2 ᵏ }",) + ok("1101"), WARN), (("{ B ₍ j ₎ }",) + ok("1110"), WARN)]), xs=(1.60, 3.05, 3.90, 4.75, 5.60))

 def _b2(self):
  w = self._fig(-2.4, -1.15, 3.4, 0.65); f = [self._seg(w, (-2.4, 0.45), (3.4, 0.45), DIM, 1.2)] + self._iv(w, 0, 1, 0.45, WARN, 5.0, "[]", 0.06)
  for k, j in enumerate(range(-2, 4)): f += self._iv(w, max(j - 1, -2.4), min(j + 1, 3.4), 0.1 - 0.23 * k, ACCENT_B if -1 <= j <= 2 else DIM, 2.8, "[]", 0.035)
  return self._page(f, [("A   =   [ 0 , 1 ]", WARN), ("[ j − 1 , j + 1 ]", ACCENT_B)],
   ("緊緻就有限；整條直線不是", "compact: finite. The whole line: not"),
   ("條件 iii 只管每一點的附近。可是緊緻的集合，用有限個這樣的鄰域就蓋得滿，所以整個集合也只碰到有限個支集",
    "condition iii is only about a small neighbourhood. A compact set is covered by finitely many of these, so it meets finitely many supports",
    "所以在緊緻集上，無限多個函數的和其實是有限的和，微分和積分都不會出問題。這是命題 2.1",
    "so on a compact set the infinite sum is really a finite one, and may be differentiated or integrated freely: Proposition 2.1"),
   grid=(("A", "#"), tab([("[ 1 / 3 , 2 / 3 ]", str(CNT[0])), ("[ 0 , 1 ]", str(CNT[1])), ("[ 0 , 10 ]", str(CNT[2]))]) + [(("ℝ", "∞"), WARN)]))

 def _b3(self):
  w = self._fig(-2.3, -1.15, 2.3, 0.75); f = [self._seg(w, (-2.3, 0.6), (1, 0.6), ACCENT_B, 3.0), self._seg(w, (-1, 0.35), (2.3, 0.35), ACCENT_A, 3.0)]
  for x, y, c in ((1, 0.6, ACCENT_B), (-1, 0.35, ACCENT_A)): p = self._pt(w, x, y); f.append(self._ring(p[0], p[1], 0.05, c, 1.8, 24))
  f += self._iv(w, -1, 1, -0.1, WARN, 3.4, "[]") + sum([self._iv(w, (j - 1) / 2, (j + 1) / 2, -0.45 - 0.22 * k, INK, 2.8, "[]") for k, j in enumerate((-1, 0, 1))], [])
  return self._page(f, [("U ₁   =   ( − ∞ , 1 )", ACCENT_B), ("U ₂   =   ( − 1 , ∞ )", ACCENT_A)],
   ("紅色那個太寬，要切得更細", "the red one is too wide: cut finer"),
   ("單位分割配合一個開覆蓋，意思是每個支集都整個落在某一個開集裡。定理 2.1：任何開覆蓋都有這樣的分割",
    "a partition is subordinate to an open cover if each support lies inside one of the sets. Theorem 2.1: every open cover has one",
    "先給覆蓋，再找分割。覆蓋取成座標卡，每一塊就都活在一張卡裡。接下來照書上的證明，一步一步造出來",
    "the cover comes first. Take the charts as the cover, and each piece lives in one chart. We now build it, following the book's proof"),
   grid=(("supp", "⊂  U ₁", "⊂  U ₂"), [(("[ − 2 , 0 ]", "✓", "✗"), ACCENT_B), (("[ − 1 , 1 ]", "✗", "✗"), WARN), (("[ 0 , 2 ]", "✗", "✓"), ACCENT_B), (("[ − 1/2 , 1/2 ]", "✓", "✓"), INK)]))

 def _b4(self):
  at = self._graph(-1, 3, 0, 0.8); f = [self._axis(at, -1, 3), self._curve([at(0, 0), at(0, 0.8)], DIM, sw=1.4), self._curve([at(-1, 0), at(0, 0)], ACCENT_A, sw=4.0), self._plot(at, f0, 0.0, 3, ACCENT_A, 3.0)]
  return self._page(f, [("u   ≤   0   :   0", INK), ("u   >   0   :   exp ( − 1 / u )", ACCENT_A)],
   ("越靠近 0，每一欄都變成 0", "near 0 every column goes to 0"),
   ("要切得光滑，需要一個函數：左邊完全是零，過了 0 才慢慢長出來，而且要多少次微分都可以",
    "to cut smoothly we need a function that is exactly zero on the left, grows only after 0, and can be differentiated any number of times",
    "左圖就是它。看起來在 0 附近貼著橫軸，其實只要 u 大於 0 就是正的。右表是它的值和前兩階導數",
    "here it is. Near 0 it seems to lie on the axis, yet it is positive as soon as u is. The table gives it and two derivatives"),
   grid=(("u", "f", "f ′", "f ″"), tab([(s,) + tuple(ms(Pe(k, 1 / u), ".5f") for k in range(3)) for s, u in (("1", 1), ("0.5", .5), ("0.2", .2), ("0.1", .1), ("0.05", .05))])))

 def _b5(self):
  at = self._graph(0, 26, -0.45, 1.05); f = [self._axis(at, 0, 26)]
  for k, c in ((1, ACCENT_B), (2, ACCENT_A), (3, WARN)):
   m = max(abs(Pe(k, s / 20)) for s in range(521)); f.append(self._plot(at, lambda s: Pe(k, s) / m, 0, 26, c, 2.8, n=130))
  T = ("1", "s ²", "s ⁴ − 2 s ³", "s ⁶ − 6 s ⁵ + 6 s ⁴")
  return self._page(f, [("s   =   1 / u", INK), ("u → 0   :   s → ∞", INK), ("2 k   =   2 , 4 , 6", DIM)],
   ("多項式再大，也輸給指數", "no polynomial beats the exponential"),
   ("每微分一次，前面就多出一個多項式，次數是 2k。u 趨近 0 就是 s 趨近無限大，而指數比任何多項式都快",
    "each derivative puts a polynomial of degree 2k in front. As u goes to 0, s goes to infinity, and the exponential wins every time",
    "所以每一階導數從右邊都趨近 0，跟左邊的零接得上。圖上三條線是前三階，各自縮放到同樣的高度",
    "so every derivative tends to 0 from the right and meets the zero on the left. Derivatives one to three are drawn, each rescaled"),
   grid=(("k", "P ₍ k ₎ ( s )", "s = 20", "s = 40"), tab([(str(k), T[k], ms(Pe(k, 20), ".5f"), ms(Pe(k, 40), ".5f")) for k in range(4)])), xs=(1.20, 2.85, 4.55, 5.70), w=1.75)

 def _b6(self):
  at = self._graph(-0.3, 1.3, 0, 1.1, cx=FIG[0] - 0.84, w=1.45, h=1.3); f = [self._axis(at, -0.3, 1.3), self._plot(at, lambda x: bump(x, 0, 1) * E(4), -0.3, 1.3, ACCENT_A, 2.8)]
  w = self._win([((-0.15, -0.15), (1.15, 1.15))], FIG[0] + 0.84, FIG[1], 1.45, 1.45); f.append(self._path(w, [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], DIM, 1.8))
  for h, c in ((0.05, ACCENT_B), (0.3, ACCENT_B), (0.7, ACCENT_A)):
   lev = []
   for k in range(73):
    a = 2 * math.pi * k / 72; lo, hi = 0.0, 0.5 / max(abs(math.cos(a)), abs(math.sin(a)))
    for _ in range(40):
     m = (lo + hi) / 2
     if bump(.5 + m * math.cos(a), 0, 1) * bump(.5 + m * math.sin(a), 0, 1) * E(8) > h: lo = m
     else: hi = m
    lev.append((.5 + lo * math.cos(a), .5 + lo * math.sin(a)))
   f.append(self._path(w, lev, c, 2.2))
  return self._page(f, [("a   <   x   <   b", INK), ("f ( x − a )  f ( b − x )", ACCENT_A), ("ℝ ᵏ   :   g ₁ g ₂ ⋯ g ₍ k ₎", ACCENT_B)],
   ("只在 0 和 1 中間才不是零", "nonzero only between 0 and 1"),
   ("兩個這樣的函數，一左一右乘起來，就是一座小山：在 a、b 中間是正的，外面完全是零，處處光滑",
    "multiply two of these, one from each side, and you get a hill: positive between a and b, exactly zero outside, smooth throughout",
    "每個座標各做一座，再乘起來，就得到方塊上的小山，這是 (2.2)。右圖是方塊裡的三條等高線",
    "do it in each coordinate and multiply: a hill over a box, which is (2.2). On the right, three level curves inside a square"),
   grid=(("x", "f ( x )", "f ( 1 − x )", "g"), tab([(s,) + tuple(ms(v, ".5f") for v in (f0(x), f0(1 - x), bump(x, 0, 1))) for s, x in (("0", 0), ("0.25", .25), ("0.5", .5), ("0.75", .75), ("1", 1))])))

 def _b7(self):
  w = self._fig(-2.2, -2.2, 2.2, 2.2); f = [self._arc(w, 0, 2 * math.pi, DIM, 1.8, r=r) for r in (1, 2)] + [self._arc(w, 0, 2 * math.pi, c, 2.2, r=r) for r, c in ((1.2, ACCENT_B), (1.4, ACCENT_A), (1.6, ACCENT_A), (1.8, ACCENT_B))]
  f += [self._dot(self._pt(w, *p), WARN if g == 0 else INK, 0.045) for p, _, g in RING]
  return self._page(f, [("f ₁   =   x ² + y ²", INK), ("W   =   { 1 < f ₁ < 4 }", ACCENT_B), ("g   =   f ( f ₁ − 1 )", ACCENT_A), ("·   f ( 4 − f ₁ )", ACCENT_A)],
   ("g 是正的，剛好就是在 W 裡", "g is positive exactly on W"),
   ("引理：用有限個光滑函數的不等式圍出來的開集，都有一個光滑函數，剛好在裡面是正的，外面是零",
    "the lemma: an open set cut out by inequalities on finitely many smooth functions has a smooth function positive exactly there",
    "做法只是把小山套在這些函數外面。左圖是一個圓環，兩個邊界圓上的點也算在外面。例子是我們取的",
    "just compose the hill with those functions. Here W is a ring, and points on its two boundary circles count as outside (our example)"),
   grid=(("( x , y )", "f ₁", "g", "∈ W"), [((vec(p), frac(r), ms(g), "✓" if g > 0 else "✗"), ACCENT_B if g > 0 else WARN) for p, r, g in RING]))

 def _b8(self):
  w = self._fig(-3.2, -1.2, 3.2, 1.1); f = [self._seg(w, (-3.2, 0.9), (2, 0.9), ACCENT_B, 3.0), self._seg(w, (-2, 0.62), (3.2, 0.62), ACCENT_A, 3.0)]
  for x, y, c in ((2, 0.9, ACCENT_B), (-2, 0.62, ACCENT_A)): p = self._pt(w, x, y); f.append(self._ring(p[0], p[1], 0.05, c, 1.8, 24))
  for i in range(1, 6): c = CEN[i - 1]; f += self._iv(w, c - 1, min(c + 1, 3.2), 0.2 - 0.3 * (i - 1), INK, 2.6)
  return self._page(f, [("U ₁   =   ( − ∞ , 2 )", ACCENT_B), ("U ₂   =   ( − 2 , ∞ )", ACCENT_A), ("f ₍ i ₎   :   W ₍ i ₎", INK)],
   ("每一段連閉包都在一個開集裡", "each closure lies in one of the sets"),
   ("每一點選一個含它的開集，再在座標卡裡放一個小方塊，連閉包都在那個開集裡。這些方塊蓋滿流形",
    "at each point pick a set of the cover, and in a chart a small box whose closure stays inside that set. The boxes cover M",
    "上一集的命題 1.2 說，可數個方塊就夠了，排成一列。引理給每個方塊一個函數，剛好在方塊裡是正的",
    "by Proposition 1.2 of the last episode countably many are enough: list them. The lemma gives each box a function positive exactly there"),
   grid=(("i", "W ₍ i ₎", "⊂"), tab([(str(i), f"( {frac(CEN[i-1]-1)} , {frac(CEN[i-1]+1)} )", "U ₁" if CEN[i - 1] + 1 < 2 else "U ₂") for i in (1, 2, 3, 4)])))

 def _b9(self):
  w = self._fig(-2.2, -1.2, 2.2, 0.75); f = []
  for i, y, v, c in ((1, 0.5, (-1, 1), ACCENT_B), (2, -0.15, V2, ACCENT_A), (3, -0.8, V3, WARN)):
   a = CEN[i - 1]; f += self._iv(w, a - 1, a + 1, y, DIM, 1.6) + self._iv(w, *v, y - 0.24, c, 4.0)
  return self._page(f, [("V ₁   =   W ₁", ACCENT_B), ("V ₂   :   f ₁ < 1 / 2", ACCENT_A), ("V ₃   :   f ₁ , f ₂ < 1 / 3", WARN)],
   ("從第 r 個起，都碰不到 x 附近", "from this r on, none comes near x"),
   ("方塊重疊太多，要削：第 r 個只留下前面那些函數都小於 1/r 的地方。灰線是原來的，彩色是削過的",
    "the boxes overlap too much. Trim: of the r-th keep only where all earlier functions are below 1/r. Grey before, coloured after",
    "每一點 x 都還在：看第一個在 x 是正的函數，編號 q。它在附近夠大，編號大的就都被削開，條件 iii 成立",
    "x is still covered, by the first function positive there, number q. That one stays large nearby and pushes later sets away: rule iii"),
   grid=(("x", "q", "f ₍ q ₎ ( x )", "r  ≥"), tab([(ms(x, ".1f"), str(q), ms(v, ".5f"), str(r)) for x, q, v, r in QS])))

 def _b10(self):
  at = self._graph(-2, 2, 0, 1.12, h=1.45); f = [self._axis(at, -2, 2), self._curve([at(-2, 1), at(2, 1)], INK, sw=1.4)]
  for r, c in ((1, ACCENT_B), (2, ACCENT_A), (3, WARN), (4, DIM), (5, DIM)):
   f.append(self._plot(at, lambda x: gj(r, x), -2, 2, c, 2.6 if r < 4 else 1.6, n=240))
  return self._page(f, [("ḡ ₍ j ₎   >   0   :   V ₍ j ₎", INK), ("g   =   Σ  ḡ ₍ j ₎   >   0", INK), ("g ₍ j ₎   =   ḡ ₍ j ₎ / g", ACCENT_A)],
   ("每一列加起來都是 1", "every row adds up to 1"),
   ("削過的集合，引理再各給一個函數。它們的和處處是正的，每一點附近又是有限和，所以光滑。除以它就完成了",
    "the lemma gives each trimmed set a function. Their sum is positive and locally finite, hence smooth. Divide by it, and we are done",
    "左圖是照這個證明一步步算出來的結果。有了單位分割，下一集就可以問：流形上，能積分的到底是什麼",
    "the picture is computed by following the proof literally. With partitions in hand, the next episode asks what can be integrated on M"),
   grid=(("x", "g ₁", "g ₂", "g ₃"), tab([(ms(x, ".2f"),) + tuple(ms(v) for v in g) for x, g in GT])))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE119ZH, AdvCalcE119EN = make(AdvCalcE119Base, "119", prefix="AdvCalcE")

"""advcalc E139 -- chapter 12, section 3 (book pp. 477 bottom - 479 middle).

The maximum principle from the mean value property, harmonic functions are
determined by their boundary values, and the statement of Dirichlet's problem.

Ours: all functions, regions and numbers; the two examples showing that
connectedness and boundedness are needed; and the grid experiment.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import lap, relax
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")

# ── beat 0: the largest value on | x | <= r ─────────────────────────
H = [("x ² − y ²", lambda x, y: x * x - y * y), ("e ˣ cos y", lambda x, y: math.exp(x) * math.cos(y)), ("x ³ − 3 x y ²", lambda x, y: x ** 3 - 3 * x * y * y)]
def biggest(u, r, n=60):
 return max((u(r * i / n * math.cos(PI * k / 90), r * i / n * math.sin(PI * k / 90)), i) for i in range(n + 1) for k in range(180))
R0 = []
for s, u in H:
 v = [biggest(u, r) for r in (0.25, 0.5, 1.0)]; assert all(i == 60 for _, i in v) and abs(lap(lambda p: u(*p), (0.3, 0.2))) < 1e-4; R0.append((s, *(N(a) for a, _ in v)))

# ── beat 1: one dip pulls the average down ──────────────────────────
def dip(c, w, d, n=20000):
 return sum(c - d * max(0.0, 1 - abs((2 * PI * (k + 0.5) / n) - PI) / w) for k in range(n)) / n
R1 = [(d, w, dip(1, w, d)) for d, w in ((0, 0.5), (1, 0.5), (1, 0.1), (0.1, 0.1))]
for d, w, v in R1: assert abs(v - (1 - d * w / 2 / PI)) < 1e-4

# ── beat 2: a chain of discs along a curve ──────────────────────────
WD = lambda t: 0.62 + 0.18 * math.sin(3 * t)                        # the radius allowed at the parameter t
CU = lambda t: (-1.7 + 3.4 * t, 0.35 * math.sin(5 * t))
def chain(f):
 t, out = 0.0, []
 while True:
  c, r = CU(t), f * WD(t); out.append((c, r))
  if math.dist(c, CU(1)) <= r: return out
  a, b = t, 1.0
  for _ in range(60):
   m = (a + b) / 2; a, b = (m, b) if math.dist(c, CU(m)) < r else (a, m)
  t = a
CH = [(f, len(chain(f))) for f in (1.0, 0.5, 0.1)]

# ── beat 4: where the maximum over a square is ──────────────────────
def square(u, n=40):
 v = [(u(i / n, j / n), i / n, j / n) for i in range(-n, n + 1) for j in range(-n, n + 1)]; return max(v), min(v)
SQ = [("x + y", lambda x, y: x + y), ("x ² − y ²", H[0][1]), ("e ˣ cos y", H[1][1]), ("x y", lambda x, y: x * y)]; R4 = []
for s, u in SQ:
 M, m = square(u); assert all(max(abs(q[1]), abs(q[2])) == 1 for q in (M, m)); R4.append((s, N(M[0], 3), N(m[0], 3)))

# ── beat 7: boundary values that are close ──────────────────────────
def onsq(f): return relax(f, 41, (4000,))[1]
F0 = lambda a, b: a * a - b * b; U0 = onsq(F0); R7 = []
for e, k in ((0.1, 3), (0.1, 9), (0.01, 3)):
 W = onsq(lambda a, b: F0(a, b) + e * math.sin(k * (a + 2 * b))); dif = abs(W - U0); inner = dif[1:-1, 1:-1].max(); edge = max(dif[0].max(), dif[-1].max(), dif[:, 0].max(), dif[:, -1].max()); mid = dif[20, 20]
 assert inner < edge; R7.append((f"{e:g}", str(k), N(edge), N(inner), N(dif[10:31, 10:31].max())))

# ── beat 8: not harmonic ────────────────────────────────────────────
R8 = [("1 − x ² − y ²", -4, "O"), ("x ² − y ²", 0, "∂ U"), ("x ² + y ²", 4, "∂ U")]
assert near([lap(f, (0.2, 0.1)) for f in (lambda p: 1 - p[0] ** 2 - p[1] ** 2, lambda p: p[0] ** 2 - p[1] ** 2, lambda p: p[0] ** 2 + p[1] ** 2)], (-4, 0, 4), 1e-4)

# ── beat 9: Dirichlet's problem on a grid ───────────────────────────
R9, G9 = relax(lambda a, b: 1.0 if a >= 1 else 0.0, 41, (0, 100, 500, 3000)); assert abs(R9[-1][1] - 0.25) < 1e-3


class AdvCalcE139Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 139

 MODE_LABEL = {
  0: {"zh": "裡面沒有最高點", "en": "no highest point inside"},
  1: {"zh": "平均等於最大值", "en": "the average equals the maximum"},
  2: {"zh": "一個球接著一個球", "en": "one ball after another"},
  3: {"zh": "命題 3.1：要連通", "en": "Proposition 3.1: connected"},
  4: {"zh": "(3.1)：最大值在邊界", "en": "(3.1): the maximum is on the boundary"},
  5: {"zh": "最小值也一樣", "en": "the minimum as well"},
  6: {"zh": "命題 3.3：邊界決定一切", "en": "Proposition 3.3: the boundary decides"},
  7: {"zh": "邊界差一點，裡面也差一點", "en": "a small change stays small"},
  8: {"zh": "沒有界，就不唯一", "en": "unbounded, not unique"},
  9: {"zh": "Dirichlet 問題", "en": "Dirichlet's problem"},
  10: {"zh": "唯一有了，存在呢", "en": "unique, but does it exist?"},
 }

 def _b0(self):
  from manim_lessons.lessons.advcalc.space import iso
  w = self._win([((-1.5, -1.3), (1.5, 1.35))], FIG[0], FIG[1], 3.0, 1.70); z = lambda x, y: 0.75 * (x * x - y * y); f = []
  for k in range(-4, 5):
   c = 0.25 * k; f += [self._space(w, [(c, j / 8, z(c, j / 8)) for j in range(-8, 9)], ACCENT_B, 1.3), self._space(w, [(j / 8, c, z(j / 8, c)) for j in range(-8, 9)], ACCENT_B, 1.3)]
  f += [self._dot(self._pt(w, *iso(p)), WARN, 0.07) for p in ((1, 0, 0.75), (-1, 0, 0.75))]
  return self._page(f, [("x ² − y ²", ACCENT_B), ("max", WARN)],
   ("半徑一大，最大值就更大", "a larger disc, a larger maximum"),
   ("調和函數在每一點的值，都是周圍的平均。所以它的圖形沒有山頂，也沒有谷底，只能像馬鞍一樣",
    "a harmonic function is the average of its surroundings at every point. So its graph has no peaks and no pits, only saddles",
    "右表是圓盤 | x | ≤ r 上的最大值，都出現在邊上。這一集證明它，再看它的用處",
    "the table gives the maximum over the disc | x | ≤ r, always found on the edge. We prove this, and then put it to use"),
   grid=(("u", "r = 1 / 4", "r = 1 / 2", "r = 1"), tab(R0)), xs=(1.25, 2.85, 4.30, 5.65), w=(1.6, 1.2, 1.2, 1.2))

 def _b1(self):
  w = self._fig(-0.3, -0.5, 6.6, 1.6); f = self._cross(w, 0, 6.5, -0.4, 1.5); T = [2 * PI * k / 100 for k in range(101)]
  f += [self._seg(w, (0, 1.15), (2 * PI, 1.15), WARN, 1.8), self._path(w, [(t, 1.15 - 0.9 * max(0, 1 - abs(t - PI) / 0.7)) for t in T], ACCENT_A, 3)]
  return self._page(f, [("u ( x ₀ )", WARN), ("u   :   S ₍ a ₎", ACCENT_A)],
   ("有一點比較低，平均就比較低", "one lower point, a lower average"),
   ("假設 u 在 x ₀ 最大。在 x ₀ 周圍的小球面上，每一點都不超過 u ( x ₀ )，可是平均又剛好等於 u ( x ₀ )",
    "suppose u is largest at x ₀. On a small sphere around it no value exceeds u ( x ₀ ), and yet the average equals u ( x ₀ ) exactly",
    "只要有一點比較低，由連續性，附近都比較低，平均就不夠了。右表：最大值 1，凹下 d，半寬 h",
    "if one value were lower, continuity makes its neighbours lower too, and the average falls short. In the table the maximum is 1, the dip d deep and h half-wide"),
   grid=(("d", "h", "∫ u d S / ∫ d S"), tab([(f"{d:g}", f"{h:g}", N(v, 5)) for d, h, v in R1])), xs=(1.45, 3.00, 5.00), w=(1.2, 1.2, 1.9))

 def _b2(self):
  w = self._fig(-2.6, -1.15, 2.6, 1.15); f = []
  for (c, r) in chain(1.0): f += [self._arc(w, 0, 2 * PI, ACCENT_A, 2.0, r=r, c=c), self._dot(self._pt(w, *c), ACCENT_A, 0.04)]
  f += [self._path(w, [CU(k / 50) for k in range(51)], ACCENT_B, 2.6), self._dot(self._pt(w, *CU(0)), INK, 0.065), self._dot(self._pt(w, *CU(1)), WARN, 0.065)]
  return self._page(f, [("x ₀", INK), ("C", ACCENT_B), ("y", WARN)],
   ("球再小，也只要有限個", "however small, finitely many"),
   ("在 x ₀ 周圍的球上，u 都等於最大值。走到球面上的一點，那裡也是最大值，再畫下一個球，一路走到 y",
    "on the ball around x ₀ the function equals its maximum. Step to a point on that sphere, where it is again maximal, draw the next ball, and reach y",
    "曲線是緊緻的，所以有限步就走得到。右表把左圖的球縮小，數一數要幾個",
    "the curve is compact, so finitely many steps suffice. The table shrinks the balls in the picture and counts how many are needed"),
   grid=(("a / a ₀", "k"), tab([(f"{a:g}", str(k)) for a, k in CH])), w=1.5)

 def _b3(self):
  w = self._fig(-2.1, -1.1, 2.1, 1.1); f = [self._arc(w, 0, 2 * PI, ACCENT_A, 3, r=0.85, c=(-1.05, 0)), self._arc(w, 0, 2 * PI, ACCENT_B, 3, r=0.85, c=(1.05, 0))]
  for c, s, col in ((-1.05, "1", ACCENT_A), (1.05, "0", ACCENT_B)): p = self._pt(w, c, 0); f += [self._sym(float(p[1]), s, col, x=float(p[0]), w=0.5)]
  return self._page(f, [("W ₁   :   u   =   1", ACCENT_A), ("W ₂   :   u   =   0", ACCENT_B)],
   ("走不過去，就不必相同", "no path, no need to agree"),
   ("命題 3.1：u 在連通的開集 W 上調和，如果在 W 裡某一點達到最大值，它就是常數",
    "Proposition 3.1: if u is harmonic in a connected open set W and takes its maximum at some point of W, then u is constant",
    "連通是必要的。左圖兩個分開的圓盤，u 一邊是 1、一邊是 0，調和、有最大值，但不是常數",
    "connectedness is needed. On the two separate discs u is 1 and 0: harmonic, with a maximum inside, and not constant"),
   rows=[("u   ≤   u ( x ₀ )   ,   x ₀ ∈ W", INK), ("u ( x ₀ )   =   u ( x ₁ )   =   …   =   u ( y )", ACCENT_A), ("W   :   u   =   u ( x ₀ )", ACCENT_B)])

 def _b4(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._path(w, [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)], ACCENT_B, 3)]
  for c in (0.15, 0.4, 0.7):
   for s in (1, -1):
    X = [math.sqrt(c) + (1 - math.sqrt(c)) * k / 20 for k in range(21)]; f += [self._path(w, [(s * x, math.sqrt(max(0, x * x - c))) for x in X], DIM, 1.3), self._path(w, [(s * x, -math.sqrt(max(0, x * x - c))) for x in X], DIM, 1.3), self._path(w, [(math.sqrt(max(0, x * x - c)), s * x) for x in X], DIM, 1.3), self._path(w, [(-math.sqrt(max(0, x * x - c)), s * x) for x in X], DIM, 1.3)]
  f += [self._dot(self._pt(w, a, 0), WARN, 0.07) for a in (-1, 1)] + [self._dot(self._pt(w, 0, a), ACCENT_A, 0.07) for a in (-1, 1)]
  return self._page(f, [("x ² − y ²", DIM), ("max", WARN), ("min", ACCENT_A)],
   ("八個極值，全在邊上", "all eight extremes on the edge"),
   ("命題 3.2：U 連通，閉包緊緻，u 連續到邊界。那麼 u 在裡面的每一點，都嚴格小於邊界上的最大值，除非是常數",
    "Proposition 3.2: let U be connected with compact closure, and u continuous up to the boundary. Inside, u is strictly below its boundary maximum, unless constant",
    "緊緻保證最大值存在，命題 3.1 說它不在裡面。右表是正方形 | x | , | y | ≤ 1，用格點找",
    "compactness makes the maximum exist, and Proposition 3.1 keeps it out of the inside. The table searches the square | x | , | y | ≤ 1 on a grid"),
   grid=(("u", "max", "min"), tab(R4)), xs=(1.45, 3.45, 5.25), w=1.6)

 def _b5(self):
  w = self._fig(-1.2, -1.2, 1.2, 1.2); f = self._cross(w, -1.1, 1.1, -1.1, 1.1); T = [k / 20 for k in range(-20, 21)]
  f += [self._path(w, [(t, 0.9 * t) for t in T], ACCENT_A, 3), self._path(w, [(t, -0.9 * t) for t in T], ACCENT_B, 3)]
  return self._page(f, [("u", ACCENT_A), ("− u", ACCENT_B)],
   ("裡面被邊界夾住", "the inside is held between"),
   ("u 調和，− u 也調和。把剛才的結果用在 − u 上，就知道最小值也在邊界。所以裡面的值，夾在邊界的最小和最大之間",
    "if u is harmonic so is − u. Applying the result to − u puts the minimum on the boundary too, so inside values lie between the boundary extremes",
    "如果邊界上全是零，裡面也只能是零。這一句話，就是下面唯一性的全部證明",
    "if the boundary values are all zero, then u is zero inside as well. That sentence is the whole proof of uniqueness, which comes next"),
   rows=[("min ₍ ∂U ₎ u   ≤   u ( x )   ≤   max ₍ ∂U ₎ u", INK), ("∂ U   :   u   =   0", ACCENT_A), ("U   :   u   =   0", ACCENT_B)])

 def _b6(self):
  f = [self._sbox(FIG[0] - 0.62, 0.60, "u", ACCENT_A, 0.9), self._sbox(FIG[0] + 0.62, 0.60, "v", ACCENT_B, 0.9), self._sbox(FIG[0], -0.14, "u − v", INK, 1.3), self._sbox(FIG[0], -0.84, "0", DIM, 0.9)]
  f += self._arrow((FIG[0] - 0.55, 0.37), (FIG[0] - 0.25, 0.10), DIM) + self._arrow((FIG[0] + 0.55, 0.37), (FIG[0] + 0.25, 0.10), DIM) + self._arrow((FIG[0], -0.38), (FIG[0], -0.60), DIM)
  return self._page(f, [("∂ U   :   u   =   v", INK)],
   ("最多只有一個答案", "at most one answer"),
   ("命題 3.3：兩個調和函數，在邊界上相同，裡面就處處相同。因為它們的差也是調和的，而且在邊界上是零",
    "Proposition 3.3: two harmonic functions that agree on the boundary agree everywhere inside, since their difference is harmonic and zero on the boundary",
    "所以調和函數完全由邊界的值決定。上一集的公式還需要法向導數，現在知道那是多餘的資料",
    "so a harmonic function is determined by its boundary values. The formula of the last episode also used normal derivatives; they turn out to be redundant"),
   rows=[("∂ U   :   u − v   =   0", ACCENT_A), ("U   :   u − v   ≤   0   ,   v − u   ≤   0", ACCENT_B), ("U   :   u   =   v", INK)])

 def _b7(self):
  w = self._fig(-0.2, -0.45, 6.5, 1.5); f = self._cross(w, 0, 6.4, -0.35, 1.4); T = [6.2 * k / 120 for k in range(121)]; g = lambda t: 0.65 + 0.4 * math.sin(t)
  f += [self._path(w, [(t, g(t)) for t in T], ACCENT_A, 3), self._path(w, [(t, g(t) + 0.13 * math.sin(7 * t)) for t in T], ACCENT_B, 2), self._path(w, [(t, g(t) + 0.16) for t in T], DIM, 1.2), self._path(w, [(t, g(t) - 0.16) for t in T], DIM, 1.2)]
  return self._page(f, [("f", ACCENT_A), ("g", ACCENT_B), ("f ± ε", DIM)],
   ("越往裡面，差得越少", "the deeper inside, the less"),
   ("同一個理由還說明：邊界的值差不超過 ε，裡面的值也差不超過 ε。量測有一點誤差，答案不會亂跳",
    "the same argument says that if boundary values differ by at most ε, so do the values inside. A small error in the data does no harm",
    "右表在正方形上用格點算，邊界加上 ε sin k ( x + 2 y )。最後一欄是中間那個一半大的正方形",
    "the table is computed on a grid in a square, with ε sin k ( x + 2 y ) added on the edge. The last column is the middle square of half the size"),
   grid=(("ε", "k", "∂ U", "U", "U / 2"), tab(R7)), xs=(1.10, 2.00, 3.20, 4.55, 5.80), w=(0.8, 0.5, 1.2, 1.2, 1.1))

 def _b8(self):
  w = self._fig(-2.2, -0.35, 2.2, 3.35); f = [self._seg(w, (-2.1, 0), (2.1, 0), ACCENT_B, 3), self._seg(w, (-2.1, 3.14), (2.1, 3.14), ACCENT_B, 3)]
  for x in (-1.6, -0.8, 0, 0.8, 1.6): L = 0.30 * math.exp(0.62 * x); f += self._vec(w, (x, 1.57 - L), (0, 2 * L), ACCENT_A, 2.4, 0.07)
  return self._page(f, [("∂ U   :   u   =   0", ACCENT_B), ("u   =   e ˣ sin y", ACCENT_A)],
   ("邊界都是 0，裡面卻不是", "zero on the edge, not inside"),
   ("閉包要緊緻，這也不能省。在無限長的帶狀區域 0 < y < π 上，e ˣ sin y 調和，邊界是零，裡面卻可以很大",
    "the compact closure matters too. In the infinite strip 0 < y < π the function e ˣ sin y is harmonic and zero on the edge, yet large inside",
    "在上半平面，y 也是這樣的例子。無界的區域，要另外規定函數在遠處的樣子",
    "in the upper half plane, y is another example. For unbounded regions one must also say how the function behaves far away"),
   grid=(("x", "u ( x , 0 )", "u ( x , π / 2 )"), tab([(str(x), "0", N(math.exp(x), 3)) for x in (0, 1, 2, 5)])), xs=(1.45, 3.35, 5.25), w=1.6)

 def _b9(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._path(w, [(1, -1), (-1, -1), (-1, 1), (1, 1)], ACCENT_B, 3), self._seg(w, (1, -1), (1, 1), WARN, 3.6)]
  n = G9.shape[0]; g = [-1 + 2 * k / (n - 1) for k in range(n)]
  for lev in (0.1, 0.25, 0.5, 0.75):
   P = []
   for j in range(1, n - 1):
    c = [G9[i, j] for i in range(n)]
    for i in range(n - 1):
     if c[i] < lev <= c[i + 1]: P.append((g[i] + (lev - c[i]) / (c[i + 1] - c[i]) * (g[1] - g[0]), g[j])); break
   f += [self._path(w, P, ACCENT_A, 2)]
  return self._page(f, [("f   =   1", WARN), ("f   =   0", ACCENT_B), ("u = 0.1 , … , 0.75", ACCENT_A)],
   ("中心趨近 1 / 4", "the centre tends to 1 / 4"),
   ("反過來問：邊界上任意給一個連續函數 f，有沒有一個調和函數，邊界的值剛好是 f？這就是 Dirichlet 問題",
    "now the converse: given any continuous f on the boundary, is there a harmonic function with these boundary values? This is Dirichlet's problem",
    "右表試著做：在 41 × 41 的格點上，反覆把每一點換成四個鄰居的平均。這裡的 f 在角上不連續，只是示範",
    "an experiment: on a 41 × 41 grid, replace each value by the average of its four neighbours, over and over. Here f jumps at two corners; it is only a demonstration"),
   grid=(("k", "u ( 0 , 0 )", "u ( − 1 / 2 , 0 )"), tab([(str(k), N(a), N(b)) for k, a, b in R9])), xs=(1.45, 3.35, 5.25), w=1.6)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("u ( x )   =   ∫ u d S / ∫ d S", DIM), ("u   <   max ₍ ∂U ₎ u", ACCENT_A), ("f   →   u", ACCENT_B)))] + self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("Δ u   =   0", INK)],
   ("存在性要等到第九節", "existence waits for section 9"),
   ("整理一下：調和函數沒有內部的極值，所以邊界的值決定了整個函數，答案最多一個",
    "to sum up: harmonic functions have no extremes inside, so boundary values determine the whole function, and there is at most one answer",
    "第九節會證明答案存在。下一集先問：如果有答案，能不能寫成一條公式",
    "section 9 will prove that an answer exists. Next we ask whether, if there is an answer, it can be written as a formula"),
   rows=[("x ₀ ∈ U   :   u   =   u ( x ₀ )", ACCENT_A), ("∂ U   :   u = v      ⇒      U   :   u = v", ACCENT_B), ("f   →   u   ?", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE139ZH, AdvCalcE139EN = make(AdvCalcE139Base, "139", prefix="AdvCalcE")

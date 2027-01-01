"""advcalc E143 -- chapter 12, section 7 (book pp. 487 - 489).

Harnack's inequality (7.1) for harmonic functions that are not negative, and
Harnack's theorem for monotone sequences (Propositions 7.1 and 7.2).
Ours: every function and number, the sharpness example, the look at R -> oo
(the book leaves the theorem behind it to exercise 2 on page 503).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import area, circle, lap, poisson
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
LO = lambda n, a, R=1.0: (R * R - a * a) * R ** (n - 2) / (R + a) ** n
HI = lambda n, a, R=1.0: (R * R - a * a) * R ** (n - 2) / (R - a) ** n
on = lambda a, t: (a * math.cos(t), a * math.sin(t))
RING = [2 * PI * k / 720 for k in range(720)]

# ── beat 0: the largest and smallest value on |x| = 1/2, with u(0) = 1
R0 = []
for name, u in (("1 + x / 2", lambda p: 1 + p[0] / 2), ("1 + x ² − y ²", lambda p: 1 + p[0] ** 2 - p[1] ** 2), ("1 + 9 x", lambda p: 1 + 9 * p[0]), ("1 + 99 x", lambda p: 1 + 99 * p[0])):
 assert abs(lap(u, (0.2, 0.1))) < 1e-5 and abs(u((0, 0)) - 1) < 1e-12
 v = [u(on(0.5, t)) for t in RING]; R0.append((name, N(min(v), 2), N(max(v), 2), N(min(u(on(1, t)) for t in RING), 2)))
assert all(LO(2, 0.5) - 1e-9 <= float(r[1].replace("−", "-")) and float(r[2]) <= HI(2, 0.5) + 1e-9 for r in R0[:2])

# ── beat 1: the distance from x to the sphere, R = 1, R1 = 1/2 ──────
R1 = []
for s, t in (("0", 0), ("π / 3", PI / 3), ("π / 2", PI / 2), ("π", PI)):
 d = math.hypot(math.cos(t) - 0.5, math.sin(t)); assert 0.5 - 1e-9 <= d <= 1.5 + 1e-9; R1.append((s, "0.5", N(d), "1.5"))

# ── beat 3: the two factors ─────────────────────────────────────────
R3 = [(f"{a:g}", N(LO(2, a), 3), N(HI(2, a), 3), N(LO(3, a), 3), N(HI(3, a), 3)) for a in (0.1, 0.5, 0.9, 0.99)]
# ── beat 4: the bounds are reached by the kernel itself ─────────────
R4 = []
for a in (0.1, 0.5, 0.9):
 k = lambda x: 2 * PI * poisson(x, (1.0, 0.0)); assert abs(k((1e-9, 0)) - 1) < 1e-6 and abs(lap(k, (0.2, 0.3))) < 1e-3
 lo, hi = k((-a, 0.0)), k((a, 0.0)); assert abs(lo - LO(2, a)) < 1e-9 and abs(hi - HI(2, a)) < 1e-9; R4.append((f"{a:g}", N(lo, 3), N(LO(2, a), 3), N(hi, 3), N(HI(2, a), 3)))
# ── beat 5: the same point in larger and larger balls ───────────────
R5 = [(str(R), N(LO(3, 1, R), 5), N(HI(3, 1, R), 5)) for R in (2, 10, 100, 1000)]
# ── beats 6, 7: u_k = sum 2^-j ( 1 + Re z^j ) , increasing because |z| < 1
def uk(k, p): return sum(2.0 ** -j * (1 + (complex(*p) ** j).real) for j in range(1, k + 1))
R6 = []
for i, j in ((1, 2), (2, 4), (4, 8), (8, 16)):
 m = max(uk(j, on(0.5, t)) - uk(i, on(0.5, t)) for t in RING[::4]); c = uk(j, (0, 0)) - uk(i, (0, 0)); assert 0 <= c <= m <= 3 * c + 1e-12; R6.append((f"{i} , {j}", N(c, 5), N(m, 5), N(3 * c, 5)))
LIM = lambda p: 1 + (lambda z: (z / 2 / (1 - z / 2)).real)(complex(*p)); PT = ((0.0, 0.0), (0.5, 0.0), (0.0, 0.9)); assert abs(lap(LIM, (0.2, 0.4))) < 1e-4
R7 = [(str(k), *[N(uk(k, p), 5) for p in PT]) for k in (1, 4, 16)] + [("∞", *[N(LIM(p), 5) for p in PT])]; assert all(abs(uk(40, p) - LIM(p)) < 1e-9 for p in PT)
R8 = [(str(k), "0", N(k * 0.5, 1), N(-k * 0.5, 1)) for k in (1, 10, 100, 1000)]


class AdvCalcE143Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 143

 MODE_LABEL = {
  0: {"zh": "多一個條件：不是負的", "en": "one more condition: not negative"},
  1: {"zh": "距離夾在中間", "en": "distances are squeezed"},
  2: {"zh": "(7.1)：Harnack 不等式", "en": "(7.1): Harnack's inequality"},
  3: {"zh": "兩個倍數有多大", "en": "how large the factors are"},
  4: {"zh": "不能再改進", "en": "it cannot be improved"},
  5: {"zh": "球越大，越接近 1", "en": "larger balls, factors near 1"},
  6: {"zh": "遞增的數列", "en": "increasing sequences"},
  7: {"zh": "命題 7.1：Harnack 定理", "en": "Proposition 7.1: Harnack's theorem"},
  8: {"zh": "沒有遞增就不行", "en": "without monotonicity it fails"},
  9: {"zh": "命題 7.2：有上界就夠", "en": "Proposition 7.2: a bound is enough"},
  10: {"zh": "一點控制全部", "en": "one point controls all"},
 }

 def _two_rings(self, t=1.0):
  w = self._fig(-1.25, -1.25, 1.25, 1.25)
  return w, [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._arc(w, 0, 2 * PI, ACCENT_A, 2.2, r=0.5)]

 def _b0(self):
  w, f = self._two_rings(); f += [self._dot(self._pt(w, 0, 0), INK, 0.06), self._dot(self._pt(w, *on(0.5, 0.7)), WARN, 0.075)]
  return self._page(f, [("‖ y ‖ = 1", ACCENT_B), ("‖ x ‖ = 1 / 2", ACCENT_A), ("u ( 0 )   =   1", INK)],
   ("下面兩列在邊界上有負的值", "the lower two are negative somewhere"),
   ("這一集只多假設 u ≥ 0。u 在球心的值已知時，u 在別的點能有多大？如果允許負的值，就沒有任何限制",
    "this episode assumes one thing more, u ≥ 0. Given u at the centre, how large can it be elsewhere? If negative values are allowed there is no limit at all",
    "右表的函數都調和，在球心都是 1。中間兩欄是內圈上的最小和最大值，最後一欄是單位圓上的最小值",
    "all functions in the table are harmonic and equal 1 at the centre. The middle columns are the extremes on the inner circle, the last is the minimum on the unit circle"),
   grid=(("u", "min ₍ 1/2 ₎", "max ₍ 1/2 ₎", "min ₍ 1 ₎"), tab(R0)), xs=(1.45, 3.05, 4.40, 5.65), w=(1.5, 1.1, 1.1, 1.0))

 def _b1(self):
  w, f = self._two_rings(); x = (0.5, 0.0); y = on(1, 1.1)
  f += [self._seg(w, x, y, WARN, 2.8), self._seg(w, (-1, 0), x, DIM, 1.8), self._seg(w, x, (1, 0), INK, 2.6), self._dot(self._pt(w, *x), ACCENT_A, 0.075), self._dot(self._pt(w, *y), ACCENT_B, 0.065), self._dot(self._pt(w, 0, 0), DIM, 0.05)]
  return self._page(f, [("‖ y − x ‖", WARN), ("R − R ₁", INK), ("R + R ₁", DIM)],
   ("最近 0.5，最遠 1.5", "nearest 0.5, farthest 1.5"),
   ("x 在半徑 R ₁ 的球面上，y 在半徑 R 的球面上。兩點的距離，最近是 R − R ₁，最遠是 R + R ₁",
    "let x lie on the sphere of radius R ₁ and y on the sphere of radius R. Their distance is at least R − R ₁ and at most R + R ₁",
    "Poisson 公式裡，跟 y 有關的只有這個距離的 n 次方，所以積分核也夾在兩個數之間。右表 R = 1、R ₁ = 1 / 2",
    "in the Poisson formula y enters only through the n-th power of this distance, so the kernel lies between two numbers. The table has R = 1 and R ₁ = 1 / 2"),
   grid=(("θ", "R − R ₁", "‖ y − x ‖", "R + R ₁"), tab(R1)), xs=(1.35, 2.75, 4.20, 5.60), w=1.2)

 def _b2(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("R − R ₁ ≤ ‖ y − x ‖ ≤ R + R ₁", ACCENT_B), ("∫ u P d S", DIM), ("∫ ₍ S ₎ u d S / ∫ ₍ S ₎ d S   =   u ( 0 )", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("u   ≥   0", WARN), ("‖ x ‖   =   R ₁", INK)],
   ("u ≥ 0 才能保持不等號", "u ≥ 0 keeps the inequality"),
   ("把積分核換成它的上界和下界，因為 u ≥ 0，不等號不會變。剩下的積分是球面上的平均，由平均值性質就是 u ( 0 )",
    "replace the kernel by its bounds. Since u ≥ 0 the inequalities survive, and what is left is the average over the sphere, which is u ( 0 ) by the mean value property",
    "這就是 Harnack 不等式：兩個倍數只跟 n、R 和 R ₁ 有關，跟 u 是哪一個函數無關",
    "this is Harnack's inequality: the two factors depend on n, R and R ₁ only, and not on the function u"),
   rows=[("( R ² − R ₁ ² ) R ⁿ ⁻ ² / ( R + R ₁ ) ⁿ · u ( 0 )   ≤   u ( x )", ACCENT_B), ("u ( x )   ≤   ( R ² − R ₁ ² ) R ⁿ ⁻ ² / ( R − R ₁ ) ⁿ · u ( 0 )", ACCENT_A)])

 def _b3(self):
  at = self._graph(0, 1, 0, 8); f = [self._axis(at, 0, 1)]; f += [self._curve([at(0, 0), at(0, 8)], DIM, sw=1.5), self._curve([at(0, 1), at(1, 1)], DIM, sw=1.2)]
  f += [self._plot(at, lambda t: HI(2, t), 0, 0.77, ACCENT_A, 3), self._plot(at, lambda t: LO(2, t), 0, 1, ACCENT_B, 3)]
  return self._page(f, [("( R + R ₁ ) / ( R − R ₁ )", ACCENT_A), ("( R − R ₁ ) / ( R + R ₁ )", ACCENT_B), ("n = 2", DIM)],
   ("靠近邊界，就沒有限制了", "near the boundary the limits fade"),
   ("在平面上，兩個倍數化簡成 ( R − R ₁ ) / ( R + R ₁ ) 和它的倒數。在中心附近兩個都接近 1，靠近邊界一個到零、一個到無限大",
    "in the plane the factors simplify to ( R − R ₁ ) / ( R + R ₁ ) and its reciprocal. Near the centre both are close to 1; near the boundary one tends to 0, the other to infinity",
    "右表 R = 1，左邊兩欄是平面，右邊兩欄是空間。維度越高，範圍越寬",
    "the table has R = 1, with the plane in the left pair of columns and space in the right pair. In higher dimension the range is wider"),
   grid=(("R ₁", "c ₁ , n = 2", "c ₂ , n = 2", "c ₁ , n = 3", "c ₂ , n = 3"), tab(R3)), xs=(1.05, 2.20, 3.40, 4.55, 5.75), w=1.0)

 def _b4(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, DIM, 2.4)]
  for c, col in ((0.2, ACCENT_A), (0.5, ACCENT_A), (0.8, ACCENT_A)): f.append(self._arc(w, 0, 2 * PI, col, 1.9, r=1 - c, c=(c, 0)))
  f += [self._dot(self._pt(w, 1, 0), WARN, 0.08), self._dot(self._pt(w, 0, 0), INK, 0.05)]
  return self._page(f, [("y ₀", WARN), ("P ( x , y ₀ )", ACCENT_A)],
   ("左邊一對、右邊一對都相同", "each pair of columns agrees"),
   ("這兩個界不能再改進。固定邊界上一點 y ₀，積分核 P ( x , y ₀ ) 本身就是正的調和函數，它剛好碰到兩個界",
    "the bounds cannot be improved. Fix a boundary point y ₀: the kernel P ( x , y ₀ ) is itself a positive harmonic function, and it reaches both bounds",
    "右表在平面上，把它在球心調成 1：在 x = ( − R ₁ , 0 ) 是最小值，在 ( R ₁ , 0 ) 是最大值。這個例子是我們加的",
    "the table is for the plane, scaled to be 1 at the centre: smallest at ( − R ₁ , 0 ), largest at ( R ₁ , 0 ). The example is ours; the picture shows its level circles"),
   grid=(("R ₁", "u ( − R ₁ , 0 )", "( 7.1 )", "u ( R ₁ , 0 )", "( 7.1 )"), tab(R4)), xs=(1.05, 2.25, 3.45, 4.65, 5.75), w=(0.6, 1.25, 0.9, 1.2, 0.9))

 def _b5(self):
  w = self._fig(-1.3, -1.3, 1.3, 1.3); f = [self._arc(w, 0, 2 * PI, ACCENT_B, b, r=r) for r, b in ((0.45, 1.6), (0.8, 2.2), (1.2, 2.8))] + [self._dot(self._pt(w, 0, 0), INK, 0.055), self._dot(self._pt(w, 0.2, 0.12), WARN, 0.065)]
  return self._page(f, [("R   →   ∞", ACCENT_B), ("x", WARN), ("0", INK)],
   ("兩欄都趨近 1", "both columns tend to 1"),
   ("固定 x，把球放大。如果 u 在整個空間都調和，而且 u ≥ 0，那麼 R 可以任意大，兩個倍數都趨近 1，u ( x ) 就被夾到 u ( 0 )",
    "fix x and enlarge the ball. If u is harmonic and u ≥ 0 on all of space, R may be as large as we like, both factors tend to 1, and u ( x ) is squeezed to u ( 0 )",
    "所以全空間上不是負的調和函數，只有常數。書上 503 頁的習題是相近的事，這裡只看數字。右表 n = 3、‖ x ‖ = 1",
    "so on all of space only constants are harmonic and not negative. An exercise on page 503 is close to this; here we just watch the numbers, for n = 3 and ‖ x ‖ = 1"),
   grid=(("R", "( R ² − 1 ) R / ( R + 1 ) ³", "( R ² − 1 ) R / ( R − 1 ) ³"), tab(R5)), xs=(1.20, 3.05, 5.15), w=(0.8, 1.9, 1.9))

 def _b6(self):
  at = self._graph(-0.9, 0.9, 0, 2.2); f = [self._axis(at, -0.9, 0.9)] + [self._plot(at, lambda t, k=k: uk(k, (t, 0.0)), -0.9, 0.9, c, b) for k, c, b in ((1, DIM, 1.8), (2, ACCENT_B, 2.1), (4, ACCENT_B, 2.5), (16, ACCENT_A, 3.2))]
  return self._page(f, [("u ₁", DIM), ("u ₂   ,   u ₄", ACCENT_B), ("u ₁₆", ACCENT_A)],
   ("中間一欄不超過最後一欄", "the third column stays below the last"),
   ("一列遞增的調和函數，後項減前項就不是負的，可以用 (7.1)。所以在小一點的球裡，差距被球心的差距控制",
    "in an increasing sequence of harmonic functions, later minus earlier is not negative, so (7.1) applies: in a smaller ball the gaps are controlled by the gap at the centre",
    "右表 u ₖ = Σ ( 1 + Re z ʲ ) / 2 ʲ 加到第 k 項，在 ‖ x ‖ ≤ 1 / 2 上，倍數 d 是 3",
    "the table has u ₖ, the sum of ( 1 + Re z ʲ ) / 2 ʲ up to the k-th term, on ‖ x ‖ ≤ 1 / 2, where the factor d is 3"),
   grid=(("i , j", "u ₍ j ₎ ( 0 ) − u ₍ i ₎ ( 0 )", "max ( u ₍ j ₎ − u ₍ i ₎ )", "3 ×"), tab(R6)), xs=(1.10, 2.60, 4.30, 5.70), w=(0.7, 1.5, 1.5, 1.0))

 def _b7(self):
  w = self._fig(-1.85, -1.15, 1.85, 1.15); B = lambda t: ((1.65 + 0.14 * math.cos(3 * t)) * math.cos(t), (1.0 + 0.08 * math.sin(2 * t)) * math.sin(t)); f = [self._path(w, [B(2 * PI * k / 90) for k in range(91)], DIM, 2.4)]
  f += [self._arc(w, 0, 2 * PI, ACCENT_A, 1.9, r=r, c=c) for c, r in (((-1.1, -0.1), 0.42), ((-0.7, 0.05), 0.5), ((-0.2, 0.1), 0.6), ((0.35, 0.05), 0.66), ((0.9, 0.0), 0.5))] + [self._dot(self._pt(w, -1.1, -0.1), WARN, 0.07)]
  return self._page(f, [("p", WARN), ("U", DIM)],
   ("一點收斂，就到處收斂", "one point converges, so do all"),
   ("命題 7.1：U 連通，一列遞增的調和函數在某一點 p 收斂，那麼在每個緊緻集上均勻收斂，極限也調和",
    "Proposition 7.1: on a connected U, if an increasing sequence of harmonic functions converges at one point p, it converges uniformly on every compact set to a harmonic limit",
    "用一串球從 p 傳出去，再用上一集的命題 6.4。右表是同一列函數在三個點的值，最後一列是極限的公式",
    "a chain of balls carries it away from p, and Proposition 6.4 of the last episode does the rest. The table follows the same sequence at three points; the last row is the limit"),
   grid=(("k", "( 0 , 0 )", "( 0.5 , 0 )", "( 0 , 0.9 )"), tab(R7, True)), xs=(1.10, 2.60, 4.15, 5.65), w=1.3)

 def _b8(self):
  at = self._graph(-1, 1, -3, 3); f = [self._axis(at, -1, 1), self._curve([at(0, -3), at(0, 3)], DIM, sw=1.5)] + [self._plot(at, lambda t, k=k: k * t, -min(1, 3 / k), min(1, 3 / k), c, 2.6, 4) for k, c in ((1, DIM), (3, ACCENT_B), (10, ACCENT_A))] + [self._dot(at(0, 0), WARN, 0.07)]
  return self._page(f, [("u ₖ   =   k x", ACCENT_A), ("u ₖ ( 0 )   =   0", WARN)],
   ("只在一條線上收斂", "it converges on one line only"),
   ("遞增不能省。u ₖ = k x 全部調和，在原點全部是零，當然收斂，可是離開 x = 0 就發散",
    "being increasing cannot be dropped. The functions u ₖ = k x are harmonic and all zero at the origin, so they converge there, yet they diverge away from x = 0",
    "常數列 u ₖ = k 是遞增的，但沒有一點收斂。所以「在某一點收斂」也不能省。這兩個例子是我們加的",
    "the constants u ₖ = k increase, but converge nowhere, so convergence at one point cannot be dropped either. Both examples are ours"),
   grid=(("k", "u ₖ ( 0 , 0 )", "u ₖ ( 0.5 , 0 )", "u ₖ ( − 0.5 , 0 )"), tab(R8)), xs=(1.10, 2.55, 4.05, 5.50), w=1.3)

 def _b9(self):
  at = self._graph(0, 10, 0, 1.25); f = [self._axis(at, 0, 10), self._curve([at(0, 1.12), at(10, 1.12)], WARN, sw=2.4)] + [self._dot(at(k, 1 - 0.75 ** k), ACCENT_A, 0.055) for k in range(1, 10)]
  return self._page(f, [("M", WARN), ("u ₖ ( x )", ACCENT_A)],
   ("單調又有界，就有極限", "monotone and bounded: a limit exists"),
   ("命題 7.2：遞增的調和函數，如果全部小於同一個常數 M，就不必再假設在哪一點收斂，結論一樣成立",
    "Proposition 7.2: if increasing harmonic functions all stay below one constant M, no point of convergence has to be assumed, and the same conclusion holds",
    "在每一點 x，u ₖ ( x ) 是遞增又有上界的實數列，自動收斂，再用命題 7.1。下兩集要用的就是這個形式",
    "at every x the numbers u ₖ ( x ) increase and are bounded, so they converge by themselves; then apply Proposition 7.1. This is the form we need in the next two episodes"),
   rows=[("u ₁ ( x )   ≤   u ₂ ( x )   ≤   …   <   M", ACCENT_A), ("lim u ₖ ( x )   :   x ∈ U", ACCENT_B), ("Δ ( lim u ₖ )   =   0", INK)])

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("u ≥ 0   ,   Δ u = 0", DIM), ("c ₁ u ( 0 ) ≤ u ( x ) ≤ c ₂ u ( 0 )", ACCENT_A), ("u ₁ ≤ u ₂ ≤ …   :   lim u ₖ", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("( 7.1 )", ACCENT_A), ("7.1   ,   7.2", ACCENT_B)],
   ("一個點的資訊，傳到全部", "what one point knows, all know"),
   ("整理一下：不是負的調和函數，任兩點的值互相控制。所以遞增的數列只要一點收斂，就整個收斂",
    "to sum up: for harmonic functions that are not negative, the values at any two points control each other, so an increasing sequence that converges at one point converges everywhere",
    "下一集把等號放鬆：函數的值只要不超過周圍的平均。這種函數很好造，是解 Dirichlet 問題的材料",
    "the next episode relaxes the equality: a value need only be at most the average around it. Such functions are easy to build, and they are the material for solving Dirichlet's problem"),
   rows=[("u ≥ 0   :   c ₁ u ( 0 ) ≤ u ( x ) ≤ c ₂ u ( 0 )", ACCENT_A), ("u ₁ ≤ u ₂ ≤ …   ,   u ₖ ( p ) → a", INK), ("⇒      Δ ( lim u ₖ )   =   0", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE143ZH, AdvCalcE143EN = make(AdvCalcE143Base, "143", prefix="AdvCalcE")

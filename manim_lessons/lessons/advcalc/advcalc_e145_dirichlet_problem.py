"""advcalc E145 -- chapter 12, section 9 (book pp. 491 - 495).

Dirichlet's problem for regions with touchable boundary, by Perron's method:
the class W_f, its least upper bound u_f, why u_f is harmonic, the function b
that forces the boundary values, (9.1) - (9.3), Theorem 9.1 and the remarks.

Page 492 says |w| < M for all w in W_f; only w < M follows (a subharmonic w
may be very negative), and only that is used. Ours: the one-dimensional
picture, all numbers, the shrinking inner circle and the remark that a
segment does no harm in the plane.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import circle, poisson
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
# ── beat 6: b(x) = ln ( R / |x - z| ) , the unit disc touched at p = (1,0) by the unit disc about z = (2,0)
Z = (2.0, 0.0); b = lambda x: -math.log(math.hypot(x[0] - Z[0], x[1] - Z[1])); on = lambda a, t: (a * math.cos(t), a * math.sin(t))
R6 = []
for s, t in (("0", 0.0), ("0.1", 0.1), ("π / 4", PI / 4), ("π / 2", PI / 2), ("π", PI)):
 v = b(on(1, t)); assert v <= 1e-12; R6.append((s, N(math.exp(-v)), N(v)))
# ── beat 7: f = |theta| , f(p) = 0 , epsilon = 0.2 ──────────────────
EPS, M = 0.2, 3.2; rim = math.hypot(math.cos(EPS) - 2, math.sin(EPS)); Kb = -math.log(rim); ang = lambda y: abs(math.atan2(y[1], y[0]))
assert all(ang(on(1, t / 1000)) < 2 * M / Kb * b(on(1, t / 1000)) + EPS for t in range(-3141, 3142))
TOP = next(t / 1000 for t in range(1, 3000) if 2 * M / Kb * b(on(1, t / 1000)) + EPS > 8.9)
R7 = []
for r in (0.9, 0.99, 0.999, 0.9999):
 # the harmonic extension of |theta| along the axis: pi/2 - (4/pi) sum r^k / k^2 , k odd
 u = PI / 2 - 4 / PI * sum(r ** k / k ** 2 for k in range(1, 60001, 2)); B = 2 * M / Kb * b((r, 0.0)) + EPS; assert 0 < u < B; R7.append((f"{r:g}", N(u), N(B)))
assert abs(PI / 2 - 4 / PI * sum(0.9 ** k / k ** 2 for k in range(1, 999, 2)) - circle(lambda y, _: ang(y) * poisson((0.9, 0.0), y), n=4000)) < 1e-5
# ── beat 9: value 1 on a small inner circle of radius q, 0 on the unit circle, read at 1/2
R9 = [(s, N(math.log(0.5) / math.log(q), 5), N((2 - 1) / (1 / q - 1), 5)) for s, q in (("0.1", 0.1), ("0.001", 1e-3), ("10 ⁻ ⁶", 1e-6), ("10 ⁻ ¹²", 1e-12))]


class AdvCalcE145Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 145

 MODE_LABEL = {
  0: {"zh": "一般的區域", "en": "general regions"},
  1: {"zh": "摸得到的邊界點", "en": "boundary points that can be touched"},
  2: {"zh": "從下面收集", "en": "collect from below"},
  3: {"zh": "取最小上界", "en": "take the least upper bound"},
  4: {"zh": "它是調和的：先看一點", "en": "it is harmonic: first at one point"},
  5: {"zh": "再看另一點", "en": "then at another point"},
  6: {"zh": "只在 p 是零的函數", "en": "a function zero only at p"},
  7: {"zh": "(9.3)：夾住邊界的值", "en": "(9.3): squeezing the boundary value"},
  8: {"zh": "定理 9.1", "en": "Theorem 9.1"},
  9: {"zh": "邊界要有條件", "en": "some condition is needed"},
  10: {"zh": "存在，而且唯一", "en": "it exists, and is unique"},
 }

 def _blob(self, w, col=DIM, sw=2.6):
  B = lambda t: ((1.45 + 0.14 * math.cos(3 * t)) * math.cos(t) - 0.35, (0.95 + 0.08 * math.sin(2 * t)) * math.sin(t)); return self._path(w, [B(2 * PI * k / 90) for k in range(91)], col, sw)

 def _b0(self):
  w = self._fig(-2.0, -1.15, 1.7, 1.15); f = [self._blob(w, ACCENT_B, 3.2)]
  return self._page(f, [("∂ U   :   f", ACCENT_B), ("U   :   Δ u   =   0", ACCENT_A)],
   ("從球到一般的區域", "from balls to general regions"),
   ("Dirichlet 問題：邊界上給連續函數 f，找裡面調和、接得上 f 的函數。球已經解決了，這一集解決一般的區域",
    "Dirichlet's problem: given a continuous f on the boundary, find a function harmonic inside that matches it. Balls are done; this episode treats general regions",
    "方法是 Perron 的：不用公式，從下面用次調和函數推上去。證明要用到前兩集的全部結果",
    "the method is Perron's: no formula, but subharmonic functions pushing up from below. The proof uses everything from the last two episodes"),
   rows=[("B ₍ R ₎   :   u ( x )   =   ∫ f ( y ) P ( x , y ) d S", DIM), ("U   :   u   =   ?", WARN)])

 def _b1(self):
  w = self._fig(-2.0, -1.2, 2.0, 1.2); q = lambda c: [(c - 0.55 + 0.5 * math.cos(t), 0.72 * math.sin(t)) for t in [2 * PI * k / 60 for k in range(61)]]
  f = [self._path(w, q(-0.75), ACCENT_B, 2.8), self._arc(w, 0, 2 * PI, ACCENT_A, 2.2, r=0.26, c=(-0.54, 0)), self._dot(self._pt(w, -0.8, 0), WARN, 0.06)]
  g = [(1.0 + 0.85 * math.cos(t), 0.8 * math.sin(t)) for t in [0.45 + (2 * PI - 0.9) * k / 60 for k in range(61)]]; f += [self._path(w, g + [(1.0, 0.0), g[0]], ACCENT_B, 2.8), self._dot(self._pt(w, 1.0, 0), WARN, 0.06)]
  return self._page(f, [("p", WARN), ("B", ACCENT_A), ("U", ACCENT_B)],
   ("左邊可以，右邊的尖角不行", "left yes, the right corner no"),
   ("如果有一個球從外面碰到 U 的閉包，而且只碰到 p 一點，就說 p 是摸得到的。每一點都摸得到，就說邊界摸得到",
    "if some ball outside touches the closure of U in the single point p, we say that p can be touched. If this holds for every boundary point, the boundary is touchable",
    "平滑的邊界都可以，凸的角也可以。往裡面凹進去的尖角，或伸進來的線段，球就塞不進去",
    "smooth boundaries qualify, and so do convex corners. Into a corner that points inward, or onto a segment that sticks in, no ball can fit"),
   rows=[("( B ∪ ∂ B )   ∩   ( U ∪ ∂ U )   =   { p }", ACCENT_A), ("p ∈ ∂ U", INK)])

 def _b2(self):
  at = self._graph(-1, 1, -1.3, 1.1); f = [self._axis(at, -1, 1, -1.2)] + [self._plot(at, g, -1, 1, c, 2.2) for g, c in ((lambda t: -1.2, DIM), (lambda t: 0.9 * t * t - 0.9 + 0.2 * t, ACCENT_B), (lambda t: max(-0.9, 1.2 * t - 0.6), ACCENT_B), (lambda t: 0.3 * (t + 1) ** 2 - 0.8, ACCENT_B))] + [self._dot(at(-1, 0.2), WARN, 0.07), self._dot(at(1, 0.8), WARN, 0.07)]
  return self._page(f, [("f", WARN), ("w ∈ W ₍ f ₎", ACCENT_B), ("− M", DIM)],
   ("全部在 f 的下面", "all of them lie below f"),
   ("設 | f | < M。把所有次調和、走近邊界時不超過 f 的函數，收集成一個集合。常數 − M 在裡面，所以不是空的",
    "let | f | < M. Collect all subharmonic functions that do not exceed f when the boundary is approached. The constant − M is one of them, so the collection is not empty",
    "由極大值原理，每一個 w 都小於 M。書上 492 頁寫 | w | < M，其實下界不一定對，不過後面只用到上界",
    "by the maximum principle every w is below M. Page 492 says | w | < M; the lower bound need not hold, but only the upper one is used"),
   rows=[("lim sup ₍ x→p ₎ w ( x )   ≤   f ( p )", WARN), ("− M   ∈   W ₍ f ₎", DIM), ("w   <   M", ACCENT_B)])

 def _b3(self):
  at = self._graph(-1, 1, -1.3, 1.1); L = lambda t: 0.5 + 0.3 * t; f = [self._axis(at, -1, 1, -1.2)] + [self._plot(at, lambda t, c=c: L(t) - c * (1 - t * t), -1, 1, ACCENT_B, 1.8) for c in (1.4, 0.9, 0.5, 0.2)] + [self._plot(at, L, -1, 1, ACCENT_A, 3.6), self._dot(at(-1, 0.2), WARN, 0.07), self._dot(at(1, 0.8), WARN, 0.07)]
  return self._page(f, [("w", ACCENT_B), ("u ₍ f ₎", ACCENT_A), ("f", WARN)],
   ("一維時，就是連接兩端的直線", "in one dimension: the straight line"),
   ("在每一點 x，取所有 w ( x ) 的最小上界，這就是候選的答案。它不超過 M，所以有意義",
    "at each point x take the least upper bound of all the values w ( x ). This is the candidate for the solution. It is at most M, so it makes sense",
    "左圖是一個變數的情形：兩端不超過 f 的凸函數，最大的就是直線。要證明兩件事：它調和，而且接得上 f",
    "the picture shows one variable: among convex functions below f at the ends, the largest is the line. Two things must be proved: it is harmonic, and it matches f"),
   rows=[("u ₍ f ₎ ( x )   =   sup { w ( x )   :   w ∈ W ₍ f ₎ }", ACCENT_A), ("( a )      Δ u ₍ f ₎   =   0", INK), ("( b )      x → p      ⇒      u ₍ f ₎ ( x ) → f ( p )", INK)])

 def _b4(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("w ₁ , w ₂ , …   :   w ₖ ( x ) → u ₍ f ₎ ( x )", DIM), ("w ₁ ∨ … ∨ w ₖ", ACCENT_B), ("w ₍ B ₎   :   Δ = 0", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("x ∈ B", WARN), ("B ⊂ U", DIM)],
   ("遞增、調和、小於 M", "increasing, harmonic, below M"),
   ("取一個球 B 和裡面一點 x。選一列 w，在 x 的值趨近最小上界；依序取最大值，讓它遞增；再在 B 裡換成調和的",
    "take a ball B and a point x in it. Choose functions w whose values at x tend to the supremum, take maxima to make them increase, then make each harmonic in B",
    "這兩個動作都不會變小，也都留在集合裡。所以在 B 裡得到遞增、有上界的調和函數，由命題 7.2，極限 u 調和",
    "neither move lowers anything or leaves the collection. So in B we have increasing, bounded harmonic functions, and by Proposition 7.2 their limit u is harmonic"),
   rows=[("w ₁   ≤   w ₁ ∨ w ₂   ≤   …   <   M", ACCENT_B), ("B   :   lim   =   u   ,   Δ u = 0", ACCENT_A), ("u ( x )   =   u ₍ f ₎ ( x )   ,   u   ≤   u ₍ f ₎", INK)])

 def _b5(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, DIM, 2.6), self._dot(self._pt(w, -0.35, 0.2), ACCENT_A, 0.075), self._dot(self._pt(w, 0.45, -0.3), ACCENT_B, 0.075)]
  return self._page(f, [("x", ACCENT_A), ("y", ACCENT_B), ("B", DIM)],
   ("最大值在裡面達到，就相等", "a maximum inside forces equality"),
   ("換一點 y，同樣得到調和函數 v，在 y 等於最小上界。再把兩列合起來取最大值，得到調和函數 s，它不小於 u 和 v",
    "at another point y the same steps give a harmonic v that equals the supremum at y. Merge the two sequences by maxima: this gives a harmonic s, at least as large as u and v",
    "在 x 點 u − s 是零，已經是最大值，由極大值原理 u = s。同理 v = s。所以在 B 的每一點，u 都等於最小上界",
    "at x the difference u − s is zero, its largest possible value, so u = s by the maximum principle. Likewise v = s. So u equals the supremum at every point of B"),
   rows=[("u   ≤   s   ,   u ( x )   =   s ( x )      ⇒      u   =   s", ACCENT_A), ("v   ≤   s   ,   v ( y )   =   s ( y )      ⇒      v   =   s", ACCENT_B), ("B   :   u   =   u ₍ f ₎", INK)])

 def _b6(self):
  w = self._fig(-1.1, -1.25, 3.1, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._arc(w, 0, 2 * PI, ACCENT_A, 2.4, c=Z), self._arc(w, 0, 2 * PI, DIM, 1.5, r=1.22, c=Z), self._dot(self._pt(w, 1, 0), WARN, 0.08), self._dot(self._pt(w, *Z), INK, 0.05)]
  return self._page(f, [("p", WARN), ("z", INK), ("R", ACCENT_A), ("R ₁", DIM)],
   ("離開 p 就是負的", "negative away from p"),
   ("現在看邊界。球從外面在 p 碰到 U，球心是 z。用 x 到 z 的距離造函數 b：它調和，在 p 是零，在 U 的其他地方都是負的",
    "now the boundary. A ball about z touches U at p from outside. From the distance to z we build b: harmonic, zero at p, and negative at all other points of U",
    "離 z 超過 R ₁ 的地方，b 不超過一個負的常數 K。右表 U 是單位圓盤，p = ( 1 , 0 )、z = ( 2 , 0 )、R = 1",
    "where the distance exceeds R ₁, b is at most a negative constant K. In the table U is the unit disc, p = ( 1 , 0 ), z = ( 2 , 0 ) and R = 1"),
   grid=(("θ", "‖ q − z ‖", "b ( q )   =   ln ( R / ‖ q − z ‖ )"), tab(R6)), xs=(1.30, 2.75, 4.85), w=(0.8, 1.3, 2.4))

 def _b7(self):
  at = self._graph(-PI, PI, 0, 9); g = lambda t: 2 * M / Kb * b(on(1, t)) + EPS; f = [self._axis(at, -PI, PI), self._plot(at, g, -TOP, TOP, ACCENT_B, 2.8), self._plot(at, abs, -PI, PI, WARN, 3), self._dot(at(0, 0), INK, 0.06)]
  return self._page(f, [("f ( q )", WARN), ("( 2 M / K ) b + ε", ACCENT_B), ("p", INK)],
   ("兩欄都往下降，只差 ε", "both go down, up to ε"),
   ("在邊界上，f 被 f ( p ) + ε + ( 2 M / K ) b 蓋住：靠近 p 因為 f 連續，離開 p 因為 b 夠負。所以裡面每個 w 也被蓋住",
    "on the boundary f is covered by f ( p ) + ε + ( 2 M / K ) b: near p since f is continuous, farther away since b is negative enough. So inside every w is covered too",
    "從下面也一樣，所以差距不超過 ( 2 M / K ) b + ε，走到 p 就趨近 ε。右表 f = | θ |、ε = 0.2，x 沿著半徑走到 p",
    "from below it is the same, so the difference is at most ( 2 M / K ) b + ε, which tends to ε at p. The table has f = | θ |, ε = 0.2 and x moving along the radius to p"),
   grid=(("‖ x ‖", "| u ₍ f ₎ ( x ) − f ( p ) |", "( 2 M / K ) b ( x ) + ε"), tab(R7)), xs=(1.25, 3.05, 5.10), w=(0.9, 1.7, 1.9))

 def _b8(self):
  w = self._fig(-2.0, -1.15, 1.7, 1.15); f = [self._blob(w, ACCENT_B, 3.2), self._path(w, [(-0.35 + 0.9 * math.cos(t), 0.55 * math.sin(t)) for t in [2 * PI * k / 60 for k in range(61)]], ACCENT_A, 2), self._path(w, [(-0.35 + 0.45 * math.cos(t), 0.27 * math.sin(t)) for t in [2 * PI * k / 60 for k in range(61)]], ACCENT_A, 2)]
  return self._page(f, [("f", ACCENT_B), ("u ₍ f ₎", ACCENT_A)],
   ("任意維度、任意連續的 f", "any dimension, any continuous f"),
   ("定理 9.1：U 的閉包緊緻，邊界摸得到，f 在邊界上連續。那麼恰好有一個函數，在裡面調和、連續到邊界，而且等於 f",
    "Theorem 9.1: let the closure of U be compact, the boundary touchable, and f continuous. Then exactly one function is harmonic inside, continuous up to the boundary, and equal to f there",
    "注意：證明它調和的時候，完全沒有用到邊界的形狀，也沒有用到 f 連續；這兩個條件只在接邊界時需要",
    "note that the proof of harmonicity used neither the shape of the boundary nor the continuity of f. Both are needed only to match the boundary values"),
   rows=[("U   :   Δ u   =   0", ACCENT_A), ("∂ U   :   u   =   f", ACCENT_B), ("∃ !   u", INK)])

 def _b9(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._arc(w, 0, 2 * PI, WARN, 2.6, r=0.12), self._arc(w, 0, 2 * PI, DIM, 1.6, r=0.5)]
  return self._page(f, [("f = 0", ACCENT_B), ("f = 1   ,   r = q", WARN), ("r = 1 / 2", DIM)],
   ("洞縮成一點，就沒有影響了", "a hole shrunk to a point has no effect"),
   ("邊界不能完全任意。如果有一個孤立點 p，那裡的值不能指定：裡面的函數看不到它。證明其實只需要 b，從外面碰到一個圓錐也夠",
    "the boundary cannot be arbitrary. At an isolated point p the value cannot be prescribed: the function does not notice it. The proof only needs b, and a cone touching from outside is enough",
    "右表：小圓上是 1、大圓上是 0，在 r = 1 / 2 的值。三維裡伸進來的細針也沒有影響；但在平面上，線段不成問題",
    "the table has 1 on the small circle, 0 on the large one, read at r = 1 / 2. In space a thin needle has no effect either; in the plane, however, a segment causes no trouble"),
   grid=(("q", "n = 2", "n = 3"), tab(R9)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("w ∈ W ₍ f ₎", ACCENT_B), ("u ₍ f ₎   =   sup w", ACCENT_A), ("b   :   u ₍ f ₎ → f", WARN)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("( a )   Δ u = 0", ACCENT_A), ("( b )   u → f", WARN)],
   ("第三節的問題解決了", "the question of section 3 is settled"),
   ("整理一下：次調和函數從下面往上推，最小上界調和；邊界上的函數 b 保證它接得上 f。所以解存在，而且唯一",
    "to sum up: subharmonic functions push up from below, and their supremum is harmonic. The function b at the boundary makes it match f. So a solution exists, and it is unique",
    "不過 Green 函數的公式還需要導數。下一集證明：邊界夠平滑的時候，解的導數也能一直延續到邊界上",
    "the formulas with Green's function, however, need derivatives. The next episode shows that for smooth boundaries the derivatives of the solution also extend to the boundary"),
   rows=[("W ₍ f ₎      →      u ₍ f ₎   =   sup w", ACCENT_A), ("Δ u ₍ f ₎ = 0   ,   u ₍ f ₎ = f", INK), ("∂ u / ∂ n   :   ?", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE145ZH, AdvCalcE145EN = make(AdvCalcE145Base, "145", prefix="AdvCalcE")

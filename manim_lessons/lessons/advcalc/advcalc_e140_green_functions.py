"""advcalc E140 -- chapter 12, section 4 (book pp. 479 bottom - 481).

Green's function of a domain: the singular part K, the harmonic correction that
makes it zero on the boundary, symmetry (4.3), and the representation (4.4),
(4.6).

Book page 480 is missing from our copy; the definition of G and the start of
the proof of (4.3) are reconstructed from pages 479 and 481 and from the
standard theory. Sign: the book's K_n for n >= 3 lacks a minus sign; with it,
* d K = tau / A, the n = 2 case and (4.4), (4.6) all agree.

Ours: the one-dimensional example, the half plane, and every number.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import K, about, circle, cube, dot, gauss, grad, green, lap, poisson, sphere
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
I = lambda v: f"{v:g}".replace("-", "− ")

# ── beat 1: K and its flux ──────────────────────────────────────────
Z2, Z3 = (0.0, 0.0), (0.0, 0.0, 0.0)
FL = [circle(lambda p, n: dot(grad(lambda y: K(Z2, y), p), n), 1.7), sphere(lambda p, n: dot(grad(lambda y: K(Z3, y), p), n), 0.6), cube(lambda p, n: dot(grad(lambda y: K(Z3, y), p), n))]
assert near(FL, (1, 1, 1)) and abs(lap(lambda y: K(Z3, y), (0.5, 0.4, -0.3))) < 1e-3

# ── beat 3: the half plane, by reflection ───────────────────────────
GH = lambda x, y: K(x, y) - K((x[0], -x[1]), y)
R3 = [(t, K((0.0, 1.0), (t, 0.0)), -K((0.0, -1.0), (t, 0.0)), GH((0.0, 1.0), (t, 0.0))) for t in (0.0, 1.0, 3.0)]; assert all(abs(r[3]) < 1e-12 for r in R3)

# ── beat 4: dimension one, where everything is elementary ───────────
G1 = lambda x, y: -min(x, y) * (1 - max(x, y))
def one(f, a, b, x):
 return gauss(lambda y: G1(x, y) * f(y), 0, x) + gauss(lambda y: G1(x, y) * f(y), x, 1) + a * (1 - x) + b * x
E4 = [("x ²", lambda t: 2.0, 0, 1, lambda t: t * t), ("x ³ + 1", lambda t: 6 * t, 1, 2, lambda t: t ** 3 + 1), ("sin π x", lambda t: -PI ** 2 * math.sin(PI * t), 0, 0, lambda t: math.sin(PI * t))]; R4 = []
for s, f, a, b, u in E4:
 i = one(f, 0, 0, 0.5); e = one(lambda t: 0.0, a, b, 0.5); assert abs(i + e - u(0.5)) < 1e-9 and abs(one(f, a, b, 0.3) - u(0.3)) < 1e-9; R4.append((s, N(i), N(e), N(u(0.5))))

# ── beat 5: symmetry ────────────────────────────────────────────────
R5 = []
for x, y in (((0.5, 0.0), (0.0, 0.2)), ((0.9, 0.0), (-0.3, 0.4)), ((0.5, 0.0, 0.0), (0.0, 0.0, 0.8))):
 a, b = green(x, y), green(y, x); assert abs(a - b) < 1e-12 and a < 0; R5.append((x, y, a, b))

# ── beat 7: (4.4) on the unit disc ──────────────────────────────────
W = [("x ²", lambda p: p[0] ** 2, 2.0), ("x ² + y ²", lambda p: dot(p, p), 4.0), ("x ² − y ²", lambda p: p[0] ** 2 - p[1] ** 2, 0.0), ("x ⁴", lambda p: p[0] ** 4, None)]; X = (0.5, 0.2); R7 = []
for s, u, c in W:
 i = about(lambda y: green(X, y) * (c if c is not None else 12 * y[0] ** 2), X) if c != 0 else 0.0; e = circle(lambda y, n: u(y) * poisson(X, y)); assert abs(i + e - u(X)) < 2e-4, (s, i, e, u(X)); R7.append((s, N(i), N(e), N(u(X))))

# ── beat 8: Delta F = 1 with F = 0 on the circle ────────────────────
R8 = []
for a in (0.0, 0.5, 0.9):
 v = about(lambda y: green((a, 0.0), y), (a, 0.0)); assert abs(v - (a * a - 1) / 4) < 1e-4; R8.append((f"{a:g}", N(v), N((a * a - 1) / 4)))

# ── beat 9: * dG as a distribution of weight on the circle ──────────
def share(a, lo, hi):
 return gauss(lambda t: poisson((a, 0.0), (math.cos(t), math.sin(t))), lo, hi)
R9 = []
for a in (0.0, 0.5, 0.9):
 r, l = 2 * share(a, 0, PI / 2), 2 * share(a, PI / 2, PI); assert abs(r + l - 1) < 1e-4; R9.append((f"{a:g}", N(r), N(l), N(r + l, 3)))
for y in ((0.6, 0.8), (-1.0, 0.0)): assert abs(dot(grad(lambda q: green((0.5, 0.2), q), y), y) - poisson((0.5, 0.2), y)) < 1e-5
V = lambda p: "( " + " , ".join(I(c) for c in p) + " )"


class AdvCalcE140Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 140

 MODE_LABEL = {
  0: {"zh": "只用邊界的值，可以嗎", "en": "from boundary values alone?"},
  1: {"zh": "有奇點的函數 K", "en": "the singular function K"},
  2: {"zh": "補一個調和函數", "en": "add a harmonic function"},
  3: {"zh": "例子：上半平面", "en": "an example: the upper half plane"},
  4: {"zh": "例子：一維", "en": "an example in dimension one"},
  5: {"zh": "(4.3)：x 和 y 可以交換", "en": "(4.3): x and y may be exchanged"},
  6: {"zh": "為什麼對稱", "en": "why it is symmetric"},
  7: {"zh": "(4.4)：還原任何函數", "en": "(4.4): recovering any function"},
  8: {"zh": "解 Δ F = f", "en": "solving Δ F = f"},
  9: {"zh": "(4.6)：邊界上的權重", "en": "(4.6): weights on the boundary"},
  10: {"zh": "一個函數，解所有問題", "en": "one function for all problems"},
 }

 def _dom(self, pts=(), r=0.22):
  w = self._fig(-1.75, -1.15, 1.75, 1.15); B = lambda t: ((1.55 + 0.16 * math.cos(3 * t)) * math.cos(t), (0.98 + 0.10 * math.sin(2 * t)) * math.sin(t)); f = [self._path(w, [B(2 * PI * k / 90) for k in range(91)], ACCENT_B, 3)]
  for p, c in pts: f += [self._arc(w, 0, 2 * PI, c, 2.4, r=r, c=p), self._dot(self._pt(w, *p), c, 0.055)]
  return w, f

 def _b0(self):
  w, f = self._dom(); f += [self._dot(self._pt(w, 0.3, 0.1), WARN, 0.07)]
  return self._page(f, [("∂ U   :   u , * d u", ACCENT_B), ("u ( x )", WARN)],
   ("兩份資料，一份就夠", "two data, where one is enough"),
   ("(2.4) 用邊界上的 u 和它的法向導數，算出裡面的值。可是上一集知道，只要 u 在邊界的值，就決定了一切",
    "(2.4) finds the inside values from u and its normal derivative on the boundary. But we have seen that the boundary values of u alone decide everything",
    "所以要找一條只用 u 的公式。辦法是換掉公式裡的那個特別函數，讓它在邊界上是零",
    "so we look for a formula with u alone. The trick is to replace the special function in the formula by one that is zero on the boundary"),
   rows=[("u ( x )   =   ∫ ₍ ∂U ₎ u * d K − K * d u", INK), ("∂ U   :   K   →   0   ?", WARN)])

 def _b1(self):
  w = self._fig(-0.1, -2.4, 3.1, 0.7); f = self._cross(w, 0, 3.0, -2.3, 0.6)
  f += [self._path(w, [(r / 50, math.log(r / 50)) for r in range(6, 88)], ACCENT_A, 3), self._path(w, [(r / 50, -50 / r) for r in range(22, 150)], ACCENT_B, 3)]
  return self._page(f, [("n = 2   :   log r", ACCENT_A), ("n = 3   :   − 1 / r", ACCENT_B)],
   ("總流量都是 1", "the total flux is always 1"),
   ("固定 x，把上一集的特別函數除以適當的常數，叫作 K。它的 * d K，就是繞著 x 的立體角，除以整個球面",
    "fix x and divide the special function of the last episodes by a suitable constant: call it K. Its * d K is the solid angle about x over that of the whole sphere",
    "書上 479 頁，n ≥ 3 的 K 少一個負號；補上之後，* d K 和 (4.4) 的正負號才對，也跟 n = 2 一致",
    "on page 479 the K for n ≥ 3 lacks a minus sign. With it, the signs of * d K and of (4.4) are right, and agree with the case n = 2"),
   grid=(("n", "K ( x , y )", "∫ ₍ ∂U ₎ * d K"), tab([("2", "log r / 2 π", N(FL[0])), ("3", "− 1 / 4 π r", N(FL[1])), ("n", "− 1 / ( n − 2 ) A r ⁿ ⁻ ²", "1")])), xs=(1.05, 3.20, 5.40), w=(0.5, 2.6, 1.5))

 def _b2(self):
  f = [self._sbox(FIG[0] - 0.68, 0.55, "K", ACCENT_A, 1.0), self._sbox(FIG[0] + 0.68, 0.55, "h", ACCENT_B, 1.0), self._sym(0.55, "+", DIM, x=FIG[0], w=0.3), self._sbox(FIG[0], -0.45, "G   =   K + h", INK, 1.8)]
  f += self._arrow((FIG[0] - 0.6, 0.31), (FIG[0] - 0.3, -0.20), DIM) + self._arrow((FIG[0] + 0.6, 0.31), (FIG[0] + 0.3, -0.20), DIM)
  return self._page(f, [("Δ K   =   0   ,   y ≠ x", ACCENT_A), ("Δ h   =   0", ACCENT_B)],
   ("G 帶著奇點，在邊界是零", "G is singular at x, zero on ∂ U"),
   ("Green 函數 G 就是 K 加上一個在整個 U 上調和的 h，讓總和在邊界上是零。h 的邊界值是 − K",
    "Green's function G is K plus a function h that is harmonic in all of U and makes the sum zero on the boundary. So h has the boundary values − K",
    "找 h 本身就是一個 Dirichlet 問題。由極大值原理，G 只有一個。這一頁的定義，是依前後文重建的",
    "finding h is itself a Dirichlet problem, and by the maximum principle there is only one G. Our copy lacks page 480, so this definition is a reconstruction"),
   rows=[("G ( x , y )   =   K ( x , y ) + h ( x , y )", INK), ("U   :   Δ h ( x , · )   =   0", ACCENT_B), ("∂ U   :   G ( x , · )   =   0", ACCENT_A)])

 def _b3(self):
  w = self._fig(-2.2, -1.3, 2.2, 1.3); f = [self._seg(w, (-2.1, 0), (2.1, 0), ACCENT_B, 3), self._dot(self._pt(w, 0, 0.9), ACCENT_A, 0.075), self._dot(self._pt(w, 0, -0.9), WARN, 0.075), self._dot(self._pt(w, 1.3, 0), INK, 0.055)]
  f += [self._seg(w, (0, 0.9), (1.3, 0), DIM, 1.8), self._seg(w, (0, -0.9), (1.3, 0), DIM, 1.8)]
  return self._page(f, [("x", ACCENT_A), ("x ′", WARN), ("y   ∈   ∂ U", INK)],
   ("兩個距離相等，剛好抵銷", "equal distances, exact cancellation"),
   ("上半平面可以直接寫出來：把 x 對邊界作鏡射，得到 x ′。邊界上的點到兩邊一樣遠，所以 K ( x , y ) 減 K ( x ′ , y ) 是零",
    "for the upper half plane we can write it down. Reflect x in the boundary to get x ′. Boundary points are equally far from both, so the two K cancel",
    "x ′ 在外面，所以第二項在裡面調和。右表取 x = ( 0 , 1 )。區域無界，但這個想法下一集用在球上",
    "x ′ lies outside, so the second term is harmonic inside. The table has x = ( 0 , 1 ). The region is unbounded, but the next episode uses the same idea for balls"),
   grid=(("y", "K ( x , y )", "− K ( x ′ , y )", "G"), tab([(V((t, 0)), N(a), N(b), N(c, 0)) for t, a, b, c in R3])), xs=(1.20, 2.85, 4.50, 5.80), w=(1.1, 1.3, 1.5, 0.6))

 def _b4(self):
  w = self._fig(-0.06, -0.30, 1.06, 0.08); f = [self._seg(w, (0, 0), (1, 0), ACCENT_B, 2.6)] + [self._dot(self._pt(w, a, 0), ACCENT_B, 0.05) for a in (0, 1)]
  for x, c in ((0.25, DIM), (0.5, ACCENT_A), (0.75, DIM)): f += [self._path(w, [(0, 0), (x, G1(x, x)), (1, 0)], c, 3 if c == ACCENT_A else 1.6)]
  return self._page(f, [("G ( 1 / 2 , y )", ACCENT_A), ("G ( x , y )   :   0 ≤ y ≤ 1", DIM)],
   ("中間兩欄相加，就是 u", "the middle columns add up to u"),
   ("一維更簡單，是我們加的例子。U 是區間 ( 0 , 1 )，Δ u 就是 u ″，G 是一個尖角：在 x 處斜率跳了 1，兩端是零",
    "dimension one is simpler still; the example is ours. U is the interval ( 0 , 1 ), Δ u is u ″, and G is a wedge: its slope jumps by 1 at x, and it is zero at the ends",
    "把 G 乘上 u ″ 積分，再加上兩端的平均，就還原 u。右表在 x = 1 / 2",
    "integrate G times u ″, add the weighted end values, and u is recovered. The table is for x = 1 / 2"),
   grid=(("u", "∫ G u ″", "∂ U", "u ( 1 / 2 )"), tab(R4)), xs=(1.25, 2.80, 4.25, 5.65), w=(1.3, 1.2, 1.2, 1.3))

 def _b5(self):
  w, f = self._dom(); a, b = (-0.7, 0.25), (0.6, -0.3); f += [self._dot(self._pt(w, *a), ACCENT_A, 0.075), self._dot(self._pt(w, *b), WARN, 0.075)] + self._vec(w, (-0.55, 0.28), (1.05, -0.38), DIM, 2.0, 0.08) + self._vec(w, (0.45, -0.36), (-1.05, 0.38), DIM, 2.0, 0.08)
  return self._page(f, [("x", ACCENT_A), ("y", WARN)],
   ("來源和觀測者互換", "source and observer swap places"),
   ("G 在 x 有奇點，當成 y 的函數來看是調和的。對稱說明：把 y 固定，當成 x 的函數，它也是調和的",
    "G is singular at x and harmonic as a function of y. Symmetry says that with y fixed it is harmonic as a function of x as well",
    "在物理上，x 處的電荷在 y 造成的電位，等於 y 處的電荷在 x 造成的。右表用單位圓盤和單位球，公式下一集推導",
    "in physics: a charge at x produces at y the potential that the same charge at y produces at x. The table uses the unit disc and ball, with formulas derived next time"),
   grid=(("x", "y", "G ( x , y )", "G ( y , x )"), tab([(V(x), V(y), N(a, 5), N(b, 5)) for x, y, a, b in R5])), xs=(1.20, 2.75, 4.35, 5.75), w=(1.35, 1.35, 1.2, 1.2))

 def _b6(self):
  w, f = self._dom((((-0.7, 0.2), ACCENT_A), ((0.6, -0.2), WARN)), 0.3)
  return self._page(f, [("∂ B ₍ x ₎", ACCENT_A), ("∂ B ₍ y ₎", WARN), ("∂ U   :   0", ACCENT_B)],
   ("兩個小球，兩個值", "two small balls, two values"),
   ("在 x 和 y 各挖掉一個小球，剩下的地方，G ( x , · ) 和 G ( y , · ) 都調和。用 (2.2)：∂ U 上兩個都是零，只剩兩個小球面",
    "remove small balls about x and y. On the rest G ( x , · ) and G ( y , · ) are harmonic. In (2.2) both vanish on ∂ U, and only the small spheres remain",
    "球縮小時，每個小球面上只有一項留下來：繞著 x 的給出 G ( y , x )，繞著 y 的給出 G ( x , y )",
    "as the balls shrink one term survives on each: the sphere about x gives G ( y , x ), and the sphere about y gives G ( x , y )"),
   rows=[("∂ B ₍ x ₎   :   ∫ G ( y , · ) * d G ( x , · )   →   G ( y , x )", ACCENT_A), ("∂ B ₍ y ₎   :   ∫ G ( x , · ) * d G ( y , · )   →   G ( x , y )", WARN), ("G ( x , y ) − G ( y , x )   =   0", INK)])

 def _b7(self):
  w, f = self._dom((((0.3, 0.1), WARN),), 0.3)
  return self._page(f, [("∂ U   :   G   =   0", ACCENT_B), ("∂ B ₍ ε ₎", WARN)],
   ("一項在裡面，一項在邊界", "one term inside, one on the edge"),
   ("對任何光滑的 u，用 (2.2) 配上 v = G，再把小球縮到零。因為 G 在邊界是零，含有 * d u 的那一項消失了",
    "for any smooth u, apply (2.2) with v = G and let the small ball shrink. Since G is zero on the boundary, the term with * d u has disappeared",
    "右表在單位圓盤，x = ( 0.5 , 0.2 )，兩項分開積分，相加就是 u ( x )",
    "the table is for the unit disc and x = ( 0.5 , 0.2 ). The two terms are integrated separately and add up to u ( x )"),
   grid=(("u", "∫ ₍ U ₎ G Δ u", "∫ ₍ ∂U ₎ u * d G", "u ( x )"), tab(R7)), xs=(1.20, 2.70, 4.35, 5.75), w=(1.3, 1.4, 1.6, 0.9))

 def _b8(self):
  w = self._fig(-1.15, -0.30, 1.15, 0.08); f = [self._seg(w, (-1.1, 0), (1.1, 0), DIM, 1.6), self._path(w, [(k / 30, ((k / 30) ** 2 - 1) / 4) for k in range(-30, 31)], ACCENT_A, 3)] + [self._dot(self._pt(w, a, 0), ACCENT_B, 0.06) for a in (-1, 1)]
  return self._page(f, [("F", ACCENT_A), ("∂ U   :   F   =   0", ACCENT_B)],
   ("鼓面受到均勻的力", "a drumhead under an even load"),
   ("取邊界是零的函數，(4.4) 只剩裡面那一項。所以如果 Δ F = f 有解，而且邊界是零，那麼 F 就是 G 乘上 f 的積分",
    "for functions that are zero on the boundary only the inner term of (4.4) is left. So if Δ F = f has a solution that is zero there, F is the integral of G times f",
    "例子是單位圓盤，f = 1。直接驗算，答案是 ( r ² − 1 ) / 4。右表用 G 積分，結果相同",
    "the example is f = 1 on the unit disc. One checks directly that ( r ² − 1 ) / 4 is the answer, and the integral of G in the table agrees"),
   grid=(("r", "∫ G ( x , y ) d y", "( r ² − 1 ) / 4"), tab(R8)), xs=(1.35, 3.20, 5.20), w=(0.9, 1.8, 1.7))

 def _b9(self):
  w = self._fig(-1.35, -1.25, 1.35, 1.25); f = [self._arc(w, 0, 2 * PI, DIM, 1.5)]
  for k in range(36):
   t = 2 * PI * k / 36; c, s = math.cos(t), math.sin(t); L = 0.24 * poisson((0.5, 0.0), (c, s)) * 2 * PI * 0.33; f += [self._seg(w, (c, s), ((1 + L) * c, (1 + L) * s), ACCENT_A, 2.6)]
  f += [self._dot(self._pt(w, 0.5, 0), WARN, 0.07)]
  return self._page(f, [("x", WARN), ("* d G ( x , · )", ACCENT_A)],
   ("離得近，分量就重", "nearer points weigh more"),
   ("如果 Δ u = 0，只剩邊界那一項：u ( x ) 是邊界值的加權平均，權重是 * d G。權重都是正的，總和是 1",
    "if Δ u = 0 only the boundary term is left: u ( x ) is a weighted average of the boundary values, with the weights * d G. They are positive and add up to 1",
    "右表在單位圓盤，x = ( r , 0 )，算右半圓和左半圓各佔多少。從中心往右走，右邊越來越重",
    "the table is for the unit disc and x = ( r , 0 ): the weight of the right and the left half circle. Moving right from the centre, the right side gains"),
   grid=(("r", "x > 0", "x < 0", "Σ"), tab(R9)), xs=(1.25, 2.80, 4.30, 5.65), w=1.2)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.60, "G ( x , y )", INK, 1.7)] + [self._sbox(FIG[0] + dx, -0.45, s, c, 1.5) for dx, s, c in ((-0.85, "Δ F   =   f", ACCENT_A), (0.85, "∂ U : u = f", ACCENT_B))] + self._arrow((FIG[0] - 0.3, 0.36), (FIG[0] - 0.75, -0.18), DIM) + self._arrow((FIG[0] + 0.3, 0.36), (FIG[0] + 0.75, -0.18), DIM)
  return self._page(f, [("G ( x , y )   =   G ( y , x )", INK)],
   ("前提是 G 存在", "provided that G exists"),
   ("整理一下：只要知道區域 U 的 Green 函數，兩種問題的答案都是積分。這些公式的前提，是 G 存在，而且解也存在",
    "to sum up: once the Green's function of U is known, the answers to both problems are integrals. All this assumes that G exists, and the solutions too",
    "下一集對球把 G 明確寫出來，得到 Poisson 積分公式，而且真的證明它是解",
    "next we write G down for a ball. This gives the Poisson integral formula, and there we really prove that it solves the problem"),
   rows=[("F ( x )   =   ∫ ₍ U ₎ G ( x , y ) f ( y ) d y", ACCENT_A), ("u ( x )   =   ∫ ₍ ∂U ₎ f * d G ( x , · )", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE140ZH, AdvCalcE140EN = make(AdvCalcE140Base, "140", prefix="AdvCalcE")

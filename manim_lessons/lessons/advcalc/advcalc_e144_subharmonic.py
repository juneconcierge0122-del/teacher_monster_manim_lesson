"""advcalc E144 -- chapter 12, section 8 (book pp. 489 - 491).

Subharmonic functions: the definition through the maximum principle, the
average, w1 v w2, and w_B, which is w made harmonic inside a ball.
Ours: every function and number, the one-dimensional picture, and the link
with Delta w >= 0 and with convex functions, which the book does not mention.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import circle, lap, poisson
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
avg = lambda u, c, r, n=2000: circle(lambda p, _: u(p), r, c, n) / (2 * PI * r)
SQ = lambda p: p[0] ** 2 + p[1] ** 2; AX = lambda p: abs(p[0]); HA = lambda p: p[0] ** 2 - p[1] ** 2; NG = lambda p: -p[0] ** 2

# ── beat 0: value against average, centre ( 0.3 , 0.1 ), radius 1/2 ─
C = (0.3, 0.1); R0 = []
for s, u, sg in (("x ² − y ²", HA, 0), ("x ² + y ²", SQ, 1), ("| x |", AX, 1), ("− x ²", NG, -1)):
 a, b = u(C), avg(u, C, 0.5); assert (b - a) * sg > 1e-3 or (sg == 0 and abs(a - b) < 1e-9); R0.append((s, N(a), N(b), "=" if sg == 0 else ("<" if sg > 0 else ">")))
# ── beat 2: w - v has no maximum inside unless constant; w = x^2 + y^2 on the unit disc, on a grid
def peak(g):
 pts = [(i / 40, j / 40) for i in range(-40, 41) for j in range(-40, 41) if i * i + j * j <= 1600]; m = max(pts, key=g); return g(m), math.hypot(*m)
R2 = []
for s, v in (("0", lambda p: 0), ("x", lambda p: p[0]), ("x ² − y ²", HA), ("3 x y", lambda p: 3 * p[0] * p[1])):
 m, r = peak(lambda p: SQ(p) - v(p)); assert r > 0.97; M = max(SQ(q) - v(q) for q in ((math.cos(t / 500), math.sin(t / 500)) for t in range(3142))); R2.append((s, N(SQ((0, 0)) - v((0, 0))), N(M)))
# ── beat 3: w <= v inside, v harmonic with the same values on the circle
HARM = lambda w, x, c=(0.0, 0.0), R=1.0: circle(lambda y, _: w((c[0] + R * y[0], c[1] + R * y[1])) * poisson(((x[0] - c[0]) / R, (x[1] - c[1]) / R), y), n=1200)
R3 = []
for p in ((0.0, 0.0), (0.5, 0.0), (0.0, 0.5), (0.8, 0.3)):
 a, b = AX(p), HARM(AX, p); assert a <= b + 1e-4; R3.append((f"( {p[0]:g} , {p[1]:g} )", N(a), N(b)))
assert abs(HARM(AX, (0.0, 0.0)) - 2 / PI) < 1e-4
# ── beat 5: the maximum of two ──────────────────────────────────────
W1 = lambda p: p[0]; W2 = lambda p: p[1] ** 2 - p[0] ** 2; MX = lambda p: max(W1(p), W2(p)); MN = lambda p: min(W1(p), W2(p)); R5 = []
for c, r in (((0.0, 0.0), 0.5), ((0.0, 0.0), 1.0), ((0.5, 0.2), 0.5)):
 assert avg(MX, c, r) >= MX(c) - 1e-9 and avg(MN, c, r) <= MN(c) + 1e-9; R5.append((f"( {c[0]:g} , {c[1]:g} )", f"{r:g}", N(MX(c)), N(avg(MX, c, r)), N(avg(MN, c, r))))
# ── beats 7, 8: w_B for w = |x| and B of radius 1/2 about 0 ─────────
def wB(p): return HARM(AX, p, (0.0, 0.0), 0.5) if math.hypot(*p) < 0.5 - 1e-9 else AX(p)
R7 = [(f"{t:g}", N(AX((t, 0.0))), N(wB((t, 0.0))), "B" if t < 0.5 else "U − B") for t in (0.0, 0.2, 0.4, 0.5, 0.8)]; assert all(AX((t / 20, 0.0)) <= wB((t / 20, 0.0)) + 1e-3 for t in range(20))
R8 = []
for c, r in (((0.5, 0.0), 0.2), ((0.5, 0.0), 0.4), ((0.35, 0.35), 0.3)):
 a, b = wB(c), avg(wB, c, r, 160); assert b >= a - 1e-4; R8.append((f"( {c[0]:g} , {c[1]:g} )", f"{r:g}", N(a), N(b)))


class AdvCalcE144Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 144

 MODE_LABEL = {
  0: {"zh": "不超過平均", "en": "at most the average"},
  1: {"zh": "一維的樣子：直線和凸函數", "en": "in one dimension: lines and convexity"},
  2: {"zh": "定義：減掉調和函數也沒有山頂", "en": "definition: no peaks, even after subtracting"},
  3: {"zh": "被同邊界的調和函數蓋住", "en": "below the harmonic function"},
  4: {"zh": "所以不超過平均", "en": "hence at most the average"},
  5: {"zh": "取兩個的最大值", "en": "the maximum of two"},
  6: {"zh": "為什麼還是次調和", "en": "why it stays subharmonic"},
  7: {"zh": "在一個球裡換成調和的", "en": "made harmonic inside a ball"},
  8: {"zh": "接縫也沒有問題", "en": "the seam does no harm"},
  9: {"zh": "三個性質", "en": "three properties"},
  10: {"zh": "可以一直往上推", "en": "always pushing upwards"},
 }

 def _b0(self):
  w = self._fig(-1.3, -1.3, 1.3, 1.3); S = lambda u, v: (u, v, 0.55 * (u * u + v * v)); f = [self._mesh(w, S, [-0.9 + 0.3 * k for k in range(7)], [-0.9 + 0.3 * k for k in range(7)], ACCENT_B, 1.4)]
  return self._page(f, [("x ² + y ²", ACCENT_B)],
   ("中間兩列比平均低", "the middle two lie below"),
   ("調和函數的值，等於周圍的平均。現在放鬆條件：只要求不超過平均。這種函數叫作次調和函數",
    "a harmonic function equals its average around every point. Now relax this and ask only that the value is at most the average. Such functions are called subharmonic",
    "右表的圓心是 ( 0.3 , 0.1 )，半徑 1 / 2。第一列調和，中間兩列次調和，最後一列相反",
    "the circles in the table have centre ( 0.3 , 0.1 ) and radius 1 / 2. The first function is harmonic, the next two are subharmonic, the last is the opposite"),
   grid=(("w", "w ( z )", "∫ w d S / ∫ d S", "w ( z ) ? ∫"), tab(R0)), xs=(1.35, 2.75, 4.25, 5.65), w=(1.2, 1.2, 1.5, 1.1))

 def _b1(self):
  at = self._graph(-1.2, 1.2, -0.15, 1.5); W = lambda t: t * t; f = [self._axis(at, -1.2, 1.2), self._plot(at, W, -1.15, 1.15, ACCENT_A, 3.2), self._curve([at(-0.8, W(-0.8)), at(1.0, W(1.0))], ACCENT_B, sw=2.8), self._dot(at(-0.8, 0.64), ACCENT_B, 0.06), self._dot(at(1, 1), ACCENT_B, 0.06)]
  return self._page(f, [("w", ACCENT_A), ("w ″   =   0", ACCENT_B)],
   ("凸函數在弦的下面", "a convex function lies below chords"),
   ("先看一個變數。調和就是二階導數為零，只有直線。次調和的條件變成：在任何區間上，都在連接兩端的直線下面",
    "look at one variable first. Harmonic means that the second derivative is zero: straight lines. Subharmonic becomes: on every interval, below the line joining the ends",
    "這就是凸函數。所以次調和函數，可以想成高維度的凸函數。這個對照是我們加的，書上沒有提",
    "these are the convex functions. So subharmonic functions may be seen as convexity in higher dimension. The comparison is ours; the book does not make it"),
   rows=[("w ″ = 0   :   w = a t + b", ACCENT_B), ("w ( ( a + b ) / 2 )   ≤   ( w ( a ) + w ( b ) ) / 2", ACCENT_A), ("Δ w   ≥   0", DIM)])

 def _b2(self):
  w = self._fig(-1.85, -1.15, 1.85, 1.15); B = lambda t: ((1.65 + 0.14 * math.cos(3 * t)) * math.cos(t), (1.0 + 0.08 * math.sin(2 * t)) * math.sin(t))
  f = [self._path(w, [B(2 * PI * k / 90) for k in range(91)], DIM, 2.4), self._path(w, [(0.25 + 0.75 * math.cos(t) + 0.1 * math.cos(2 * t), 0.5 * math.sin(t)) for t in [2 * PI * k / 60 for k in range(61)]], ACCENT_A, 2.8), self._dot(self._pt(w, 0.25, 0.05), WARN, 0.065)]
  return self._page(f, [("U", DIM), ("W", ACCENT_A), ("x ₀", WARN)],
   ("最大值永遠在圓周上", "the maximum is always on the rim"),
   ("書上的定義：u 連續，而且對任何連通的開集 W、W 上任何調和函數 v，u − v 在 W 裡面達到最大值，就只能是常數",
    "the book's definition: u is continuous, and for every connected open W and every harmonic v on W, the difference u − v can have a maximum inside W only if it is constant",
    "右表 u = x ² + y ²，在單位圓盤上減掉四個調和函數：中間一欄是圓心的值，最後一欄是最大值",
    "the table takes u = x ² + y ² on the unit disc and subtracts four harmonic functions: the value at the centre, then the maximum, found on the circle"),
   grid=(("v", "( u − v ) ( 0 )", "max ( u − v )"), tab(R2)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b3(self):
  at = self._graph(-1, 1, 0, 1.1); f = [self._axis(at, -1, 1), self._plot(at, abs, -1, 1, ACCENT_A, 3.2), self._plot(at, lambda t: HARM(AX, (t, 0.0)) if abs(t) < 0.985 else abs(t), -1, 1, ACCENT_B, 2.8, 60)]
  return self._page(f, [("u   =   | x |", ACCENT_A), ("v", ACCENT_B), ("∂ B   :   v   =   u", DIM)],
   ("裡面 u ≤ v", "inside, u ≤ v"),
   ("取一個球，用 Poisson 公式造出調和函數 v，在球面上跟 u 一樣。u − v 在球面上是零，由定義，裡面就不會超過零",
    "take a ball and use the Poisson formula to build the harmonic v that agrees with u on the sphere. Then u − v is zero on the sphere, and by the definition it is not positive inside",
    "右表 u = | x |，在單位圓盤上。左圖沿著水平的直徑看：調和函數 v 把尖角蓋住了",
    "the table has u = | x | on the unit disc. The picture follows the horizontal diameter, where the harmonic v covers the corner"),
   grid=(("x", "u ( x )", "v ( x )"), tab(R3)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b4(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("∂ B   :   v = u", DIM), ("u ( z )   ≤   v ( z )", ACCENT_A), ("v ( z )   =   ∫ u d S / ∫ d S", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("z", INK), ("B ₍ R ₎ ⊂ U", DIM)],
   ("兩步就得到", "two steps are enough"),
   ("在球心 z 上，v ( z ) 是它在球面上的平均，而 v 在球面上就是 u。所以 u ( z ) 不超過 u 在球面上的平均",
    "at the centre z the value v ( z ) is the average of v over the sphere, where v equals u. So u ( z ) is at most the average of u over the sphere",
    "很多書把這個性質當作定義，連續的條件也會放寬。這裡的定義，對接下來的證明比較方便",
    "many books take this property as the definition and relax the continuity. The definition used here is more convenient for the proofs that follow"),
   rows=[("u ( z )   ≤   v ( z )", ACCENT_A), ("v ( z )   =   ∫ ₍ S ₎ v d S / ∫ ₍ S ₎ d S", ACCENT_B), ("u ( z )   ≤   ∫ ₍ S ₎ u d S / ∫ ₍ S ₎ d S", INK)])

 def _b5(self):
  at = self._graph(-1.2, 1.2, -1.3, 1.3); a = lambda t: 0.8 * t; b = lambda t: -0.9 * t + 0.2
  f = [self._axis(at, -1.2, 1.2, -1.3), self._plot(at, a, -1.15, 1.15, DIM, 1.8), self._plot(at, b, -1.15, 1.15, DIM, 1.8), self._plot(at, lambda t: max(a(t), b(t)), -1.15, 1.15, ACCENT_A, 3.6, 200)]
  return self._page(f, [("w ₁   ,   w ₂", DIM), ("w ₁ ∨ w ₂", ACCENT_A)],
   ("最大值可以，最小值不行", "the maximum works, the minimum does not"),
   ("兩個次調和函數，每一點取比較大的，記作 w ₁ ∨ w ₂，還是次調和函數。調和函數就沒有這個性質，會出現折角",
    "take the larger of two subharmonic functions at each point, written w ₁ ∨ w ₂. It is subharmonic again. Harmonic functions do not have this property: a crease appears",
    "右表 w ₁ = x、w ₂ = y ² − x ²，兩個都調和。第四欄不比第三欄小；最後一欄是取最小值的平均，方向就反了",
    "the table has w ₁ = x and w ₂ = y ² − x ², both harmonic. The fourth column is at least the third; the last is the average of the minimum, which goes the other way"),
   grid=(("z", "R", "w ₁ ∨ w ₂", "∫ w ₁ ∨ w ₂", "∫ min"), tab(R5)), xs=(1.25, 2.30, 3.40, 4.65, 5.75), w=(1.1, 0.6, 1.1, 1.2, 0.9))

 def _b6(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.7) for k, (s, c) in enumerate((("w ₁ ∨ w ₂ ( x ₀ )   =   w ₁ ( x ₀ )", DIM), ("w ₁ − v   ≤   w ₁ ( x ₀ ) − v ( x ₀ )", ACCENT_B), ("w ₁ − v   =   c", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("x ₀   :   max", WARN), ("v   :   Δ v = 0", DIM)],
   ("夾在兩個相等的數中間", "squeezed between two equal numbers"),
   ("假設 w ₁ ∨ w ₂ − v 在 x ₀ 最大，而且在那裡是 w ₁ 比較大。那麼 w ₁ − v 也在 x ₀ 最大，所以它是常數",
    "suppose w ₁ ∨ w ₂ − v is largest at x ₀, and there w ₁ is the larger of the two. Then w ₁ − v is also largest at x ₀, so it is constant",
    "w ₁ ∨ w ₂ − v 夾在 w ₁ − v 和它在 x ₀ 的值中間，兩邊相等，所以也是常數。連續性是直接的",
    "w ₁ ∨ w ₂ − v lies between w ₁ − v and its value at x ₀. The two are equal, so it is constant as well. Continuity is direct"),
   rows=[("w ₁ − v   ≤   w ₁ ∨ w ₂ − v", ACCENT_B), ("w ₁ ∨ w ₂ − v   ≤   w ₁ ( x ₀ ) − v ( x ₀ )", ACCENT_A), ("w ₁ − v   =   w ₁ ( x ₀ ) − v ( x ₀ )", INK)])

 def _b7(self):
  at = self._graph(-1, 1, 0, 1.1); f = [self._axis(at, -1, 1), self._plot(at, abs, -1, 1, DIM, 2.2), self._plot(at, lambda t: wB((t, 0.0)) if abs(t) < 0.49 else abs(t), -1, 1, ACCENT_A, 3.4, 80), self._curve([at(-0.5, 0), at(0.5, 0)], ACCENT_B, sw=4.5)]
  return self._page(f, [("w   =   | x |", DIM), ("w ₍ B ₎", ACCENT_A), ("B", ACCENT_B)],
   ("只在球裡面變大", "it grows only inside the ball"),
   ("再一個造法：選一個球 B，在 B 裡面把 w 換成同邊界值的調和函數，外面不動。這個新函數不會比 w 小",
    "another construction: choose a ball B, replace w inside B by the harmonic function with the same boundary values, and leave the rest alone. The result, written w with index B, is at least w",
    "右表 w = | x |，B 是圓心在原點、半徑 1 / 2 的圓盤，沿著水平的直徑取值",
    "the table has w = | x | and B the disc of radius 1 / 2 about the origin; the points lie on the horizontal diameter"),
   grid=(("x", "w", "w ₍ B ₎", ""), tab(R7)), xs=(1.35, 2.70, 4.10, 5.50), w=1.2)

 def _b8(self):
  w = self._fig(-1.3, -1.2, 1.7, 1.2); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2.8, r=0.85, c=(0, 0)), self._path(w, [(0.85 + 0.5 * math.cos(t), 0.35 + 0.35 * math.sin(t) + 0.08 * math.cos(2 * t)) for t in [2 * PI * k / 60 for k in range(61)]], ACCENT_A, 2.8), self._dot(self._pt(w, 0.55, 0.3), WARN, 0.065), self._dot(self._pt(w, 0.85 * math.cos(0.4), 0.85 * math.sin(0.4)), INK, 0.06)]
  return self._page(f, [("B", ACCENT_B), ("W", ACCENT_A), ("x ₀", WARN), ("y ∈ ∂ B", INK)],
   ("圓心在接縫上，也不超過平均", "centres on the seam pass as well"),
   ("新函數還是次調和。如果它減掉 v 的最大點在 B 外面，用 w 的性質；如果在 B 裡面，它在 B 裡是常數，一直到球面上",
    "the new function is subharmonic again. If its difference with v is largest at a point outside B, use the property of w. If inside B, it is constant in B, up to the sphere",
    "球面上的點就成了新的最大點，回到前一種情形。右表的圓，圓心都在接縫上或旁邊",
    "then a point of the sphere is a maximum as well, and we are back in the first case. The circles in the table are centred on the seam or next to it"),
   grid=(("z", "R", "w ₍ B ₎ ( z )", "∫ w ₍ B ₎ d S / ∫ d S"), tab(R8)), xs=(1.35, 2.50, 3.75, 5.35), w=(1.3, 0.6, 1.2, 1.6))

 def _b9(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("w   ≤   w ₍ B ₎", ACCENT_A), ("B   :   Δ w ₍ B ₎ = 0", ACCENT_B), ("U − B   :   w ₍ B ₎ = w", DIM)))]
  return self._page(f, [("w", DIM), ("w ₍ B ₎", ACCENT_A)],
   ("順序也保持", "the order is kept, too"),
   ("整理這個造法：新函數不比 w 小，在 B 裡調和，在 B 外面跟 w 相同。而且 w ₁ ≤ w ₂ 的話，換過以後順序不變",
    "the construction in short: the new function is at least w, harmonic inside B, and equal to w outside. And if w ₁ ≤ w ₂, the order is the same after the replacement",
    "最後一點是因為 Poisson 積分核是正的：邊界的值比較大，裡面的值也比較大",
    "the last point holds because the Poisson kernel is positive: larger boundary values give larger values inside"),
   rows=[("w   ≤   w ₍ B ₎", ACCENT_A), ("w ₁   ≤   w ₂      ⇒      w ₍ 1B ₎   ≤   w ₍ 2B ₎", ACCENT_B), ("P ( x , y )   >   0", DIM)])

 def _b10(self):
  f = [self._sbox(FIG[0] - 0.85, 0.55, "w ₁ ∨ w ₂", ACCENT_A, 1.3), self._sbox(FIG[0] + 0.85, 0.55, "w ₍ B ₎", ACCENT_B, 1.3), self._sbox(FIG[0], -0.45, "w   ↑   u", INK, 1.5)] + self._arrow((FIG[0] - 0.75, 0.31), (FIG[0] - 0.25, -0.19), DIM) + self._arrow((FIG[0] + 0.75, 0.31), (FIG[0] + 0.25, -0.19), DIM)
  return self._page(f, [("∨", ACCENT_A), ("B", ACCENT_B)],
   ("兩個動作，都不會變小", "two moves, and neither goes down"),
   ("整理一下：次調和函數不超過平均。取最大值、在球裡換成調和的，都還是次調和，而且都只會變大",
    "to sum up: subharmonic functions are at most their averages. Taking the larger of two, or making one harmonic in a ball, keeps them subharmonic and never lowers them",
    "所以可以從下面一直往上推。下一集把邊界值不超過 f 的次調和函數全部收集起來，取最大的，就是 Dirichlet 問題的解",
    "so we can push up from below. The next episode collects all subharmonic functions with boundary values at most f; the largest of them solves Dirichlet's problem"),
   rows=[("w   ≤   ∫ w d S / ∫ d S", INK), ("w ₁ , w ₂   ≤   w ₁ ∨ w ₂", ACCENT_A), ("w   ≤   w ₍ B ₎", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE144ZH, AdvCalcE144EN = make(AdvCalcE144Base, "144", prefix="AdvCalcE")

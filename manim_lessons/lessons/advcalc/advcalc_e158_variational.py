"""advcalc E158 -- chapter 13, section 9 (book pp. 532 - 536).

Variational principles: the action, its derivative under a flow, Proposition
9.1 (a minimum is a trajectory), and curves between two submanifolds.

Misprints: p. 535 should say "(9.7) and (9.8) are exactly (5.1)"; on p. 536 the
matrix has second derivatives of L. Ours: every example and number, and the
oscillator for which a trajectory is not a minimum (beat 7).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, der
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

def integ(f, a, b, n=2000):
 """Simpson's rule."""
 h = (b - a) / n; return h / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * f(a + k * h) for k in range(n + 1))
def act(q, L, a, b, h=1e-4): return integ(lambda t: L(q(t), (q(t + h) - q(t - h)) / 2 / h), a, b)
# beat 1: a stone thrown up, L = v^2 / 2 - q , back after 2 seconds
q0 = lambda t: t * (2 - t) / 2; Lg = lambda q, v: v * v / 2 - q; VAR = (("sin ( π t / 2 )", lambda t: math.sin(PI * t / 2)), ("sin π t", lambda t: math.sin(PI * t)), ("t ( 2 − t ) ²", lambda t: t * (2 - t) ** 2)); I0 = act(q0, Lg, 0, 2); R1 = []
for s, g in VAR:
 d = [act(lambda t: q0(t) + e * g(t), Lg, 0, 2) for e in (-0.2, 0.0, 0.2)]; assert d[0] > d[1] < d[2]; R1.append((s, *[N(x) for x in d]))
# beat 2: (9.2) for three curves, L = v^2 / 2 - q^2 / 2 on [ 0 , 1 ]
Lo = lambda q, v: (v * v - q * q) / 2; R2 = []
for s, q, v in (("t", lambda t: t, lambda t: 1.0), ("t ²", lambda t: t * t, lambda t: 2 * t), ("sin t", math.sin, math.cos)):
 pts = [(q(k / 4000), v(k / 4000)) for k in range(4001)]; th = sum((a[1] + b[1]) / 2 * (b[0] - a[0]) for a, b in zip(pts, pts[1:])); H = integ(lambda t: (v(t) ** 2 + q(t) ** 2) / 2, 0, 1); I = act(q, Lo, 0, 1); assert abs(th - H - I) < 1e-5; R2.append((s, N(th), N(H), N(th - H), N(I)))
# beat 4: (9.5), curve q = t^2 on [ 0 , 1 ], L = v^2 / 2 - q^2 / 2 , Z = psi d/dq , pushed by q + s psi ( q ) to first order
R4 = []
for s, f in (("1", lambda q: 1.0), ("q", lambda q: q), ("q ²", lambda q: q * q), ("q ( 1 − q )", lambda q: q * (1 - q))):
 e = 1e-3; num = (act(lambda t: t * t + e * f(t * t), Lo, 0, 1) - act(lambda t: t * t - e * f(t * t), Lo, 0, 1)) / 2 / e; a = -integ(lambda t: f(t * t) * (2 + t * t), 0, 1); b = 2 * f(1.0) - 0 * f(0.0); assert abs(num - a - b) < 1e-4, (num, a, b); R4.append((s, N(num), N(a), N(b), N(a + b)))
# beat 5: the same with psi = 0 at the ends, along a trajectory and along other curves from 0 to sin 1
c1 = math.sin(1.0); CU = (("sin t", math.sin), ("c t", lambda t: c1 * t), ("c t ²", lambda t: c1 * t * t)); BU = (lambda q: q * (c1 - q), lambda q: q * q * (c1 - q)); R5 = []
for s, q in CU: e = 1e-3; R5.append((s, *[N((act(lambda t: q(t) + e * f(q(t)), Lo, 0, 1) - act(lambda t: q(t) - e * f(q(t)), Lo, 0, 1)) / 2 / e, 5) for f in BU], N(act(q, Lo, 0, 1), 5)))
assert float(R5[0][1].replace("−", "-")) == 0 and float(R5[0][2].replace("−", "-")) == 0
# beat 7: the oscillator at rest against eps sin( pi t / T )
R7 = []
for s, T in (("1", 1.0), ("2", 2.0), ("π", PI), ("4", 4.0)): i = act(lambda t: 0.5 * math.sin(PI * t / T), Lo, 0, T); j = 0.25 * (PI * PI / T - T) / 4; assert abs(i - j) < 1e-6; R7.append((s, N(0.0, 1), N(i), N(j)))
# beat 8: free motion in unit time from the circle | x | = 1 to the line x + y = 4 ; endpoint ( 2 + u , 2 - u ) , start at angle w
def conn(w, u): a, b = (math.cos(w), math.sin(w)), (2 + u, 2 - u); d = (b[0] - a[0], b[1] - a[1]); return (d[0] ** 2 + d[1] ** 2) / 2, -d[0] * math.sin(w) + d[1] * math.cos(w), (d[0] - d[1]) / math.sqrt(2)
R8 = []
for s, w, u in (("( 0 , 1 )", 0.0, 1.0), ("( π / 4 , 1 )", PI / 4, 1.0), ("( 0 , 0 )", 0.0, 0.0), ("( π / 4 , 0 )", PI / 4, 0.0)): R8.append((s, *[N(x) for x in conn(w, u)]))
assert min((conn(PI * i / 180, 0.02 * j)[0], i, j) for i in range(0, 91) for j in range(-60, 61))[1:] == (45, 0)
# beat 9: second derivative in v for L = sqrt( 1 + v^2 ) and L = v
R9 = []
for v in (0.0, 0.5, 1.0, 2.0): f = lambda x: math.sqrt(1 + x * x); g = (f(v + 1e-3) - 2 * f(v) + f(v - 1e-3)) / 1e-6; assert abs(g - (1 + v * v) ** -1.5) < 1e-5; R9.append((f"{v:g}", N(f(v)), N(v / f(v)), N(g), N(1.0, 1)))


class AdvCalcE158Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 158

 MODE_LABEL = {
  0: {"zh": "(9.1)：每條曲線一個數", "en": "(9.1): a number for each curve"},
  1: {"zh": "丟一顆石頭", "en": "throwing a stone"},
  2: {"zh": "(9.2)：改用餘切叢計算", "en": "(9.2): on the cotangent bundle"},
  3: {"zh": "(9.3)：把曲線推一推", "en": "(9.3): push the curve"},
  4: {"zh": "(9.5)：變化率的公式", "en": "(9.5): the rate of change"},
  5: {"zh": "(9.6)：兩端固定", "en": "(9.6): with the ends fixed"},
  6: {"zh": "命題 9.1：最小的是運動", "en": "Proposition 9.1: minima are motions"},
  7: {"zh": "反過來不一定", "en": "the converse may fail"},
  8: {"zh": "(9.10)：兩端可以滑動", "en": "(9.10): ends that may slide"},
  9: {"zh": "一般的 L 也可以", "en": "other functions L"},
  10: {"zh": "沒有位能的時候", "en": "when there is no potential"},
 }

 def _b0(self):
  w = self._fig(0, -0.2, 3, 1.5); f = []
  for h, c, s in ((1.3, DIM, 1.8), (0.9, DIM, 1.8), (0.2, DIM, 1.8), (0.55, ACCENT_A, 3.2)): f.append(self._path(w, [(0.2 + 2.6 * k / 40, 0.1 + 0.4 * k / 40 + h * 4 * (k / 40) * (1 - k / 40) * 0.8) for k in range(41)], c, s))
  return self._page(f + [self._dot(self._pt(w, 0.2, 0.1), WARN, 0.085), self._dot(self._pt(w, 2.8, 0.5), WARN, 0.085)], [("p   ,   q", WARN), ("C", ACCENT_A)],
   ("哪一條最小？", "which one is smallest?"),
   ("固定兩點 p 和 q，還有出發和到達的時間。每一條連接它們的曲線，把 L 沿著它積分，得到一個數 I [ C ]",
    "fix two points p and q and the times of start and arrival. For every curve between them integrate L along it: a number I [ C ]",
    "L 是切叢上的函數，曲線的位置和速度合起來正好是切叢裡的點，所以可以代進去。這個數叫作作用量",
    "L is a function on the tangent bundle, and position with velocity is a point there, so this makes sense. The number is called the action"),
   rows=[("C ( t ₍ 1 ₎ ) = p   ,   C ( t ₍ 2 ₎ ) = q", INK), ("I [ C ]   =   ∫ L ( C ′ ( t ) ) d t", ACCENT_A)])

 def _b1(self):
  at = self._graph(0, 2, -0.2, 0.9); f = [self._axis(at, 0, 2)]
  for e, c, s in ((-0.2, DIM, 2), (0.2, DIM, 2), (0.0, ACCENT_A, 3.2)): f.append(self._plot(at, lambda t: q0(t) + e * math.sin(PI * t / 2), 0, 2, c, s))
  return self._page(f + [self._dot(at(0, 0), WARN, 0.08), self._dot(at(2, 0), WARN, 0.08)], [("ε = 0", ACCENT_A), ("ε = ± 0.2", DIM)],
   ("中間一欄最小", "the middle column is smallest"),
   ("把石頭往上丟，兩秒後接住。取 L = v ² / 2 − q，真正的運動是拋物線 q = t ( 2 − t ) / 2",
    "throw a stone up and catch it after two seconds. With L = v ² / 2 − q the actual motion is the parabola q = t ( 2 − t ) / 2",
    "右表把它加上 ε 倍的小變化，兩端不動。三種變化，往哪一邊都讓 I 變大。這個例子是我們加的",
    "the table adds ε times a small change with the ends fixed. For all three changes, either direction makes I larger. The example is ours"),
   grid=(("g ( t )", "ε = − 0.2", "ε = 0", "ε = 0.2"), tab(R1)), xs=(1.45, 3.00, 4.25, 5.50), w=(1.3, 1.1, 1.1, 1.1))

 def _b2(self):
  w = self._fig(-0.2, -0.3, 1.4, 1.4); pts = [(math.sin(k / 40), math.cos(k / 40)) for k in range(41)]
  return self._page(self._cross(w, -0.2, 1.4, -0.2, 1.4) + [self._poly(w, [(0, 0)] + pts + [(pts[-1][0], 0)], DIM, 1.3), self._path(w, pts, ACCENT_A, 3.2), self._dot(self._pt(w, *pts[0]), WARN, 0.07), self._dot(self._pt(w, *pts[-1]), WARN, 0.07)], [("C ( t ) = ( q , p )", ACCENT_A), ("∫ θ", DIM)],
   ("最後兩欄相同", "the last two columns agree"),
   ("因為 L = p q̇ − H，把曲線搬到餘切叢，I 就分成兩項：基本線性形式 θ 的積分，減掉能量的積分",
    "since L = p q̇ − H, move the curve to the cotangent bundle and I splits in two: the integral of the form θ minus the integral of the energy",
    "右表在 0 到 1 秒，L = ( v ² − q ² ) / 2，三條曲線。∫ θ 就是左圖曲線下面的面積",
    "the table has L = ( v ² − q ² ) / 2 on the time from 0 to 1 and three curves. ∫ θ is the area under the curve on the left"),
   grid=(("q ( t )", "∫ θ", "∫ H d t", "∫ θ − ∫ H d t", "I"), tab(R2)), xs=(1.10, 2.15, 3.25, 4.45, 5.60), w=(0.6, 1.0, 1.0, 1.25, 1.0))

 def _b3(self):
  w = self._fig(0, -0.2, 3, 1.5); f = []
  for e, c, s in ((0.0, ACCENT_A, 3), (0.25, DIM, 1.9), (0.5, DIM, 1.9)): f.append(self._path(w, [(0.2 + 2.6 * k / 40, 0.3 + 0.3 * math.sin(4 * k / 40) + e * 4 * (k / 40) * (1 - k / 40)) for k in range(41)], c, s))
  for k in (10, 20, 30): f += self._vec(w, (0.2 + 2.6 * k / 40, 0.3 + 0.3 * math.sin(4 * k / 40)), (0, 0.5 * 4 * (k / 40) * (1 - k / 40)), ACCENT_B, 2.2, 0.08)
  return self._page(f, [("C", ACCENT_A), ("Z", ACCENT_B), ("φ ₍ s ₎ ∘ C", DIM)],
   ("最小的地方，導數是零", "at a minimum it is zero"),
   ("要比較附近的曲線，就取 M 上的向量場 Z，用它的流 φₛ 推整條曲線，看 I 怎麼隨著 s 改變",
    "to compare with nearby curves take a vector field Z on M, push the whole curve by its flow φₛ, and watch how I changes with s",
    "如果 C 是最小的，那麼對每一個 Z，在 s = 0 的導數都要是零。接下來就把這個導數算出來",
    "if C is a minimum, the derivative at s = 0 must be zero for every Z. The next step is to compute this derivative"),
   rows=[("( φ ₍ s ₎ ∘ C ) ′   =   T ( φ ₍ s ₎ ) C ′", INK), ("d I [ φ ₍ s ₎ ∘ C ] / d s   =   0", ACCENT_A)])

 def _b4(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("d I / d s   =   A + B", INK), ("A   =   − ∫ ψ ( ṗ + ∂ H / ∂ q ) d t", ACCENT_A), ("B = ⟨ Z , p ⟩ ( t ₍ 2 ₎ ) − ⟨ Z , p ⟩ ( t ₍ 1 ₎ )", ACCENT_B)))]
  return self._page(f, [("Z   =   ψ ∂ / ∂ q", INK)],
   ("第二欄等於最後一欄", "columns two and five agree"),
   ("用 θ 的 Lie 導數展開，結果有兩部分：A 沿著整條曲線，裡面是 Hamilton 方程式；B 只看兩個端點",
    "expand by the Lie derivative of θ. Two parts appear: A runs along the curve and contains Hamilton's equation, B looks at the end points only",
    "右表的曲線是 q = t ²，不是真正的運動。第二欄把曲線真的推一點，再做數值微分",
    "the table takes the curve q = t ², which is not an actual motion. The second column really pushes the curve a little and differentiates"),
   grid=(("ψ", "d I / d s", "A", "B", "A + B"), tab(R4)), xs=(1.20, 2.35, 3.50, 4.60, 5.65), w=(0.9, 1.0, 1.0, 1.0, 0.95))

 def _b5(self):
  at = self._graph(0, 1, -0.1, 0.9); f = [self._axis(at, 0, 1)]
  for (s, q), c, l in zip(CU, (ACCENT_A, ACCENT_B, WARN), (3.2, 2.2, 2.2)): f.append(self._plot(at, q, 0, 1, c, l))
  return self._page(f + [self._dot(at(0, 0), INK, 0.07), self._dot(at(1, c1), INK, 0.07)], [("sin t", ACCENT_A), ("c t", ACCENT_B), ("c t ²", WARN)],
   ("只有第一列全是零", "only the first row has zeros"),
   ("兩端固定，就是 Z 在端點等於零，B 不見了。剩下的積分要對每一個 ψ 都是零，只能括號裡本身是零",
    "fixed ends mean that Z is zero there, and B disappears. The remaining integral must vanish for every ψ, so the bracket itself must be zero",
    "右表三條曲線都從 0 到 c = sin 1。只有 sin t 是真正的運動，兩個 ψ 的導數都是零，而且 I 最小",
    "three curves from 0 to c = sin 1. Only sin t is an actual motion: both derivatives are zero, and its I is the smallest"),
   grid=(("q ( t )", "ψ = q ( c − q )", "ψ = q ² ( c − q )", "I"), tab(R5)), xs=(1.15, 2.60, 4.20, 5.60), w=(0.7, 1.35, 1.45, 1.0))

 def _b6(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("I [ C ]   =   min", ACCENT_A), ("∫ ψ ( ṗ + ∂ H / ∂ q ) d t   =   0", INK), ("ṗ   =   − ∂ H / ∂ q", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("( 9.7 )", INK), ("( 9.8 )", ACCENT_B)],
   ("一個條件，全部的方程式", "one condition, all equations"),
   ("命題 9.1：如果 C 讓 I 最小，那麼 C 就是力學系統的軌道。另一條方程式 q̇ = ∂ H / ∂ p，由造法自動成立",
    "Proposition 9.1: if C makes I smallest, it is a trajectory of the mechanical system. The other equation, q̇ = ∂ H / ∂ p, holds by construction",
    "書上 535 頁說 (9.6) 和 (9.8) 就是 (5.2)，應該是 (9.7) 和 (9.8)，而且是 (5.1)",
    "page 535 says that (9.6) and (9.8) are exactly (5.2); it should be (9.7) and (9.8), and (5.1)"),
   rows=[("d q / d t   =   ∂ H / ∂ p", INK), ("d p / d t   =   − ∂ H / ∂ q", ACCENT_B)])

 def _b7(self):
  at = self._graph(0, 4, -0.2, 0.7); f = [self._axis(at, 0, 4)]
  for T, c in ((2.0, ACCENT_B), (PI, INK), (4.0, ACCENT_A)): f.append(self._plot(at, lambda t: 0.5 * math.sin(PI * t / T), 0, T, c, 2.5))
  return self._page(f, [("T = 2", ACCENT_B), ("T = π", INK), ("T = 4", ACCENT_A)],
   ("最後一列比零小", "the last row is below zero"),
   ("反過來對嗎？不一定。振子靜止不動是真正的運動，I = 0。拿 sin ( π t / T ) / 2 來比，兩端都是零",
    "is the converse true? Not always. An oscillator at rest is an actual motion with I = 0. Compare it with sin ( π t / T ) / 2, zero at both ends",
    "時間短的時候，靜止最小；超過半個週期 π，就有別的曲線更小。書上只說這個問題比較複雜，例子是我們的",
    "for short times rest is the minimum; beyond half a period, π, another curve is smaller. The book only says that the question is complicated; the example is ours"),
   grid=(("T", "q = 0", "q = sin ( π t / T ) / 2", "( π ² / T − T ) / 16"), tab(R7)), xs=(1.00, 1.90, 3.45, 5.40), w=(0.4, 0.75, 1.65, 1.35))

 def _b8(self):
  w = self._fig(-1.1, -1.05, 4.1, 3.0); q = math.sqrt(0.5); f = [self._arc(w, 0, 2 * PI, ACCENT_A, 2.6), self._seg(w, (1.0, 3.0), (4.0, 0.0), ACCENT_B, 2.6), self._seg(w, (1, 0), (3, 1), DIM, 2), self._seg(w, (q, q), (2, 2), WARN, 3.2)] + [self._dot(self._pt(w, *z), INK, 0.055) for z in ((1, 0), (3, 1), (q, q), (2, 2))]
  return self._page(f, [("N ₍ 1 ₎", ACCENT_A), ("N ₍ 2 ₎", ACCENT_B), ("min", WARN)],
   ("最小時，兩個內積都是零", "at the minimum both are 0"),
   ("如果兩端可以在子流形 N₁、N₂ 上滑動，B 也要是零。所以最小的曲線，在兩端都跟子流形垂直",
    "if the ends may slide on submanifolds N₁ and N₂, B must be zero as well. So a minimal curve is orthogonal to both of them at its ends",
    "右表沒有位能，從單位圓走到直線 x + y = 4。起點在角度 ω，終點是 ( 2 + u , 2 − u )",
    "the table has no potential and goes from the unit circle to the line x + y = 4, from the angle ω to the point ( 2 + u , 2 − u )"),
   grid=(("( ω , u )", "I", "( ξ , C ′ )", "( η , C ′ )"), tab(R8)), xs=(1.25, 2.55, 3.95, 5.45), w=(1.0, 1.0, 1.35, 1.35))

 def _b9(self):
  at = self._graph(-2.2, 2.2, -0.2, 2.5); f = [self._axis(at, -2.2, 2.2), self._plot(at, lambda v: math.sqrt(1 + v * v), -2.2, 2.2, ACCENT_A, 3), self._plot(at, lambda v: v * v / 2, -2.2, 2.2, DIM, 2)]
  return self._page(f, [("√ ( 1 + v ² )", ACCENT_A), ("v ² / 2", DIM)],
   ("第四欄永遠不是零", "the fourth column is never 0"),
   ("L 不一定要是 K − U。只要 L 對速度的二階導數組成的矩陣可逆，速度和動量還是可以互換，前面的論證都成立",
    "L need not be K − U. As long as the matrix of its second derivatives in the velocity is invertible, velocity and momentum can be exchanged and all arguments hold",
    "書上 536 頁的矩陣只印了一次微分，應該是二次。右表 L = √ ( 1 + v ² )，也就是圖形的長度",
    "page 536 prints a first derivative in the matrix; it should be the second. The table has L = √ ( 1 + v ² ), the length of a graph"),
   grid=(("v", "L", "∂ L / ∂ v", "∂ ² L / ∂ v ²", "∂ ² K / ∂ v ²"), tab(R9)), xs=(1.00, 1.95, 3.05, 4.25, 5.55), w=(0.4, 0.95, 1.0, 1.05, 1.05))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("min   I [ C ]", ACCENT_A), ("d ( ∂ L / ∂ q̇ ) / d t = ∂ L / ∂ q", ACCENT_B), ("U   =   0   :   ?", WARN)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("I", ACCENT_A), ("L = K", WARN)],
   ("下一集：測地線", "next: geodesics"),
   ("整理一下：真正的運動，讓 I 在小的變化下不增不減；兩端能滑動時，還要跟兩邊垂直。全部都來自 (9.5)",
    "to sum up: for an actual motion I does not change to first order, and if the ends may slide it meets both sides orthogonally. All of this comes from (9.5)",
    "如果沒有位能，L 就是動能，軌道只由度量決定。下一集證明，這些曲線在小範圍裡就是最短的路",
    "without a potential L is the kinetic energy, and the metric alone decides the trajectories. The next episode shows that these curves are locally the shortest"),
   rows=[("d I / d s   =   0", ACCENT_A), ("I [ C ]   =   ∫ θ − ∫ H d t", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE158ZH, AdvCalcE158EN = make(AdvCalcE158Base, "158", prefix="AdvCalcE")

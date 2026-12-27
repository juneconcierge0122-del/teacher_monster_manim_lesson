"""advcalc E111 -- chapter 9, section 5, second half (book pp. 380 middle - 384 middle).

A smooth field need not generate a one-parameter group: the plane with a closed
set removed, and (1, -y^2) on the whole plane. Flows (Definition 5.1),
Proposition 5.1, integral curves, Lemma 5.1 and the maximal interval.

Ours: the numbers throughout, the interval (0, 1) in beat 4, the successive
approximations in beat 5, the two charts in beat 6, y' = 3 y^(2/3) in beat 7,
the line with two origins in beat 8, the halving steps in beat 9.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import FieldArt
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab, vec
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
INF = None
iv = lambda a, b: "( " + ("− ∞" if a is INF else frac(a)) + " , " + ("∞" if b is INF else frac(b)) + " )"

# ── beat 0: from (-2, y) to the right, with the unit disc removed ───
CUT = [(Q(0), Q(1)), (Q(3, 5), Q(6, 5)), (Q(4, 5), Q(7, 5)), (Q(1), Q(2)), (Q(5, 4), INF)]
for y, t in CUT: assert (t is INF and y > 1) or ((t - 2) ** 2 + y * y == 1 and t <= 2)


# ── beats 1 to 3: y' = -y^2, y(0) = c, valid while 1 + c t > 0 ──────
def sol(c, t):
 return None if c is None or 1 + c * t <= 0 else c / (1 + c * t)


for c in (1.0, -1.0, 2.0):
 for t in (0.0, 0.3): assert abs((sol(c, t + 1e-6) - sol(c, t - 1e-6)) / 2e-6 + sol(c, t) ** 2) < 1e-6
RUN = [(t, sol(Q(1), t), sol(Q(-1), t)) for t in (Q(0), Q(1, 2), Q(3, 4), Q(9, 10), Q(1))]
assert RUN[3][2] == -10 and RUN[4][2] is None
LIFE = [(Q(-2), INF, Q(1, 2)), (Q(-1), INF, Q(1)), (Q(0), INF, INF), (Q(1), Q(-1), INF), (Q(2), Q(-1, 2), INF)]
for c, a, b in LIFE:
 for e, s in ((a, 1), (b, -1)):
  if e is not INF: assert sol(c, e) is None and sol(c, e + s * Q(1, 1000)) is not None
ADD = [(c, s, t, sol(sol(c, s), t), sol(c, s + t)) for c, s, t in ((Q(1), Q(1), Q(1)), (Q(1), Q(-1, 2), Q(1)), (Q(-1), Q(1, 2), Q(1, 4)), (Q(1), Q(-2), Q(2)))]
assert all(a == b for *_, a, b in ADD[:3]) and ADD[3][3:] == (None, 1)
SH = lambda v: "—" if v is None else frac(v)


# ── beat 5: successive approximations to v' = -v^2, v(0) = 1 ────────
def step(p):
 q = [Q(0)] * (2 * len(p) - 1)
 for i, a in enumerate(p):
  for j, b in enumerate(p): q[i + j] += a * b
 return [Q(1)] + [-c / (k + 1) for k, c in enumerate(q)]


PIC = [[Q(1)]]
for _ in range(4): PIC.append(step(PIC[-1]))
ev = lambda p, t: sum(c * t ** k for k, c in enumerate(p))
VAL = [ev(p, Q(1, 2)) for p in PIC]
assert VAL[:3] == [1, Q(1, 2), Q(17, 24)] and all(abs(b - Q(2, 3)) < abs(a - Q(2, 3)) for a, b in zip(VAL, VAL[1:]))

# ── beat 9: always step through half of the time that is left ──────
CH, s, x = [], Q(0), Q(-1)
for i in range(1, 6):
 d = -1 / x / 2; s, x = s + d, sol(x, d); CH.append((i, d, s, x)); assert x == sol(Q(-1), s) == -2 ** i


class AdvCalcE111Base(FieldArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 111

 MODE_LABEL = {
  0: {"zh": "挖掉一塊，就走不下去", "en": "remove a piece and the motion stops"},
  1: {"zh": "沒有挖洞，也會走不下去", "en": "nothing removed, and it still stops"},
  2: {"zh": "定義 5.1：流", "en": "Definition 5.1: a flow"},
  3: {"zh": "時間相加，只要兩邊都有意義", "en": "times add, where both sides exist"},
  4: {"zh": "沒有一個時間，對所有點都行", "en": "no single time works for every point"},
  5: {"zh": "命題 5.1：先在一張卡上解方程", "en": "Proposition 5.1: solve in one chart"},
  6: {"zh": "(5.5)、(5.6)：積分曲線", "en": "(5.5), (5.6): integral curves"},
  7: {"zh": "引理 5.1：同一點出發只有一條", "en": "Lemma 5.1: one curve through a point"},
  8: {"zh": "證明裡，兩點要能分開", "en": "the proof needs points to be separated"},
  9: {"zh": "(5.7)：能接就一直接下去", "en": "(5.7): extend as far as possible"},
  10: {"zh": "向量場與流，一一對應", "en": "vector fields and flows correspond"},
 }

 def _b0(self):
  w = self._fig(-3, -1.6, 3, 1.6); f = [self._ring(*self._pt(w, 0, 0)[:2], w[2], INK, 2.6), self._sym(FIG[1], "C", INK, 17, x=FIG[0], w=0.3)]
  for y, t in CUT:
   y = float(y); e = 2.7 if t is INF else -2 + float(t); c = ACCENT_A if t is INF else ACCENT_B
   f += self._arrow(self._pt(w, -2, y), self._pt(w, e, y), c, 2.4, 0.09) + [self._dot(self._pt(w, -2, y), c, 0.045)]
  return self._page(f, [("X   =   ( 1 , 0 )", ACCENT_A), ("M   =   ℝ ²  −  C", INK), ("φ ₍ t ₎ ( x , y )   =   ( x + t , y )", ACCENT_B)],
   ("前四點碰到 C，時間就停了", "the first four reach C and stop"),
   ("反過來問：每個光滑的向量場，都來自單參數群嗎？不是。平移的場很光滑，但只要挖掉一塊閉集 C",
    "conversely, does every smooth field come from a one-parameter group? No: take translation and remove a closed set C",
    "對準 C 的點，走到邊緣就離開了流形，再往後的時間沒有定義。數字是我們取的，C 是單位圓盤",
    "points heading for C leave the manifold at its edge, and later times are undefined (our numbers, C is the unit disc)"),
   grid=(("p", "I ₍ p ₎"), [((vec((-2, y)), iv(INF, t)), ACCENT_A if t is INF else ACCENT_B) for y, t in CUT]), w=2.2)

 def _b1(self):
  at = self._graph(-1, 3, -4.2, 4.2); g = lambda c: (lambda t: c / (1 + c * t)); f = [self._axis(at, -1, 3), self._curve([at(0, -4.1), at(0, 4.1)], DIM, sw=1.6), self._dash(at(1, -4.1), at(1, 4.1), WARN, 14, 2.0)]
  for c, a, b, k in ((1, -0.75, 3, ACCENT_A), (2.5, -0.15, 3, DIM), (-1, -1, 0.75, WARN), (-0.4, -1, 2.25, DIM)): f += [self._plot(at, g(c), a, b, k), self._dot(at(0, c), k)]
  return self._page(f, [("X   =   ( 1 , − y ² )", INK), ("y ( t )   =   1 / ( t + 1 / y ₀ )", ACCENT_A), ("t   →   1", WARN)],
   ("從 − 1 出發，時間 1 之前就跑到無窮遠", "from − 1 it runs off before time 1"),
   ("有人會說：那是因為挖了洞。可是整個平面也會出事，第二個座標的速度是負的 y 平方",
    "someone may object that a piece was missing. But it happens on the whole plane too: let y move with speed − y ²",
    "離原點越遠走得越快，從 − 1 出發的點，在有限的時間內就跑到無窮遠。場很光滑，運動卻不完整",
    "the farther out, the faster: the point starting at − 1 reaches infinity in finite time, however smooth the field"),
   grid=(("t", "y ₀   =   1", "y ₀   =   − 1"), [((frac(t), SH(a), SH(b)), WARN if b is None else ACCENT_B) for t, a, b in RUN]))

 def _b2(self):
  at = self._graph(-3, 3, -3, 3); f = [self._plot(at, lambda y: -1 / y, 1 / 3, 3, WARN, 2.4), self._plot(at, lambda y: -1 / y, -3, -1 / 3, WARN, 2.4)]
  for k in range(-11, 12):
   y = k / 4; a, b = (-3 if y <= 0 else max(-3, -1 / y)), (3 if y >= 0 else min(3, -1 / y))
   f.append(self._curve([at(y, a), at(y, b)], ACCENT_B, sw=1.6))
  f += [self._curve([at(-3, 0), at(3, 0)], INK, sw=3.0), self._top("U", ACCENT_B, w=0.4)]
  return self._page(f, [("M × { 0 }", INK), ("U", ACCENT_B), ("t   =   − 1 / y", WARN)],
   ("每個起點，有自己的一段時間", "each start has its own stretch of time"),
   ("所以放寬要求：流只要定義在一個開集 U 上，U 包含每一點的時間零，其他的規則都一樣",
    "so ask for less: a flow is defined on an open set U that contains time zero for every point; the other rules stay",
    "左圖橫軸是起點，縱軸是時間，藍線是可以走的時間。紅線之外，運動已經不存在了",
    "across: the starting point; up: time. The blue lines are the times allowed; beyond the red curves there is no motion"),
   grid=(("y ₀", "I ₍ y ₎"), tab([(frac(c), iv(a, b)) for c, a, b in LIFE])), w=2.2)

 def _b3(self):
  at = self._graph(-0.9, 3, -0.3, 3.2); g = lambda t: 1 / (1 + t); f = [self._axis(at, -0.9, 3), self._curve([at(0, -0.2), at(0, 3.1)], DIM, sw=1.6), self._plot(at, g, -0.69, 3, ACCENT_A)]
  for t, c in ((-0.5, ACCENT_B), (0, INK), (0.5, WARN)): f.append(self._dot(at(t, g(t)), c, 0.06))
  f += self._arrow(at(0, -0.17), at(-0.5, -0.17), ACCENT_B, 2.4, 0.08) + self._arrow(at(-0.5, 2.45), at(0.5, 2.45), WARN, 2.4, 0.08)
  return self._page(f, [("s   =   − 1 / 2", ACCENT_B), ("t   =   1", WARN), ("s + t   =   1 / 2", INK)],
   ("最後一列：左邊沒有，右邊有", "last row: only the right side exists"),
   ("流的規則還是時間相加：先走 s 再走 t，等於走 s + t，但只在兩邊都有定義的時候要求",
    "the rule for a flow is still that times add, s then t equals s + t, but only when both sides are defined",
    "最後一列先往回走兩個單位，中途已經跑出去，就回不來了；直接走 0，當然還在原地",
    "in the last row, going back two units already runs off, and there is no return; moving by 0 of course stays put"),
   grid=(("y ₀", "s", "t", "φ ₍ t ₎ ( φ ₍ s ₎ ( y ₀ ) )", "φ ₍ s+t ₎ ( y ₀ )"), [((frac(c), frac(a), frac(b), SH(u), SH(v)), WARN if u is None else ACCENT_B) for c, a, b, u, v in ADD]), xs=(1.15, 1.85, 2.50, 3.85, 5.42), w=1.42)

 def _b4(self):
  at = self._graph(-0.15, 1.15, -1.1, 1.1); f = [self._axis(at, -0.1, 1.1)]
  for k in range(1, 20): f.append(self._curve([at(k / 20, -k / 20), at(k / 20, 1 - k / 20)], ACCENT_B, sw=1.8))
  f += [self._curve([at(0, 0), at(0, 1), at(1, 0), at(1, -1), at(0, 0)], WARN, sw=2.2), self._curve([at(0, 0), at(1, 0)], INK, sw=3.0), self._curve([at(-0.1, 0.5), at(1.1, 0.5)], ACCENT_A, sw=2.4), self._top("t   =   1 / 2", ACCENT_A, w=1.0)]
  return self._page(f, [("M   =   ( 0 , 1 )", INK), ("X   =   1", INK), ("− x   <   t   <   1 − x", ACCENT_B)],
   ("每一點都有時間，但沒有共同的時間", "each has some time, none is shared"),
   ("最極端的情形：在開區間上等速往右走。沒有一點可以走到所有的時間，也沒有一個時間適用所有的點",
    "an extreme case: move right on an open interval. No point can move for all times, and no time suits all points",
    "金線是固定的時間 1/2，右半邊的點都已經走出去了。時間取得再小，靠近右端的點還是不行",
    "gold: the fixed time 1/2, by which the right half is gone. However small the time, points near the right end fail"),
   grid=(("x", "I ₍ x ₎"), tab([(frac(x), iv(-x, 1 - x)) for x in (Q(1, 10), Q(1, 4), Q(1, 2), Q(9, 10))])), w=2.2)

 def _b5(self):
  at = self._graph(0, 1, -0.1, 1.1); f = [self._axis(at, 0, 1), self._curve([at(0, -0.08), at(0, 1.08)], DIM, sw=1.6)]
  for p, c in zip(PIC[1:4], (DIM, ACCENT_B, WARN)): f.append(self._plot(at, lambda t, p=p: ev([float(q) for q in p], t), 0, 1, c, 2.2))
  f += [self._plot(at, lambda t: 1 / (1 + t), 0, 1, ACCENT_A, 3.2), self._top("v ( t )   =   1 / ( 1 + t )", ACCENT_A, w=2.0)]
  return self._page(f, [("X ₍ α ₎ ( v )   =   − v ²", INK), ("v ( 0 )   =   1", INK), ("| t |   <   ε", WARN)],
   ("一次一次逼近，走向 2 / 3", "each pass comes closer to 2 / 3"),
   ("命題 5.1：每個光滑的向量場都有一個流。第一步，換到座標卡上，向量場就是一條微分方程",
    "Proposition 5.1: every smooth vector field has a flow. First step: in a chart, the field is a differential equation",
    "第六章的存在定理給出一小段時間的解，而且對起點光滑。右表是逐次逼近，數字是我們算的",
    "the existence theorem of chapter 6 gives a smooth solution for a short time; the table shows successive approximations"),
   grid=(("n", "v ₍ n ₎ ( 1 / 2 )", "v ₍ n ₎  −  2 / 3"), tab([(str(k), ms(v, ".5f"), ms(v - Q(2, 3), ".5f")) for k, v in enumerate(VAL)], True)), w=1.7)

 def _b6(self):
  w = self._fig(-1.2, -1.2, 1.2, 1.2); f = [self._arc(w, 0, 2 * PI, DIM, 1.8), self._arc(w, 0, PI - 0.12, ACCENT_A, 5.0), self._arc(w, 0.12, 1.5 * PI, ACCENT_B, 2.6, r=0.80)]
  for k in range(4): f.append(self._dot(self._pt(w, math.cos(k * PI / 2), math.sin(k * PI / 2)), INK if k % 2 else WARN, 0.06))
  return self._page(f, [("u   =   tan ( θ / 2 )", ACCENT_A), ("v   =   1 / u", ACCENT_B), ("u ′   =   ( 1 + u ² ) / 2", ACCENT_A), ("v ′   =   − ( 1 + v ² ) / 2", ACCENT_B)],
   ("一張卡斷了，另一張接手", "one chart gives out, the other goes on"),
   ("把卡上的解搬回流形，就是一條曲線，它每一刻的速度等於那裡的向量場，這叫積分曲線，(5.6)",
    "carry the solution back to the manifold: a curve whose velocity is always the field there, an integral curve, (5.6)",
    "圓上等速旋轉，在第一張卡上到 π 就爆掉，在第二張卡上卻平安通過 0。兩段是不是同一條曲線？",
    "steady rotation blows up at π in the first chart but passes calmly through 0 in the second. Is it one curve?"),
   grid=(("t", "u ( t )", "v ( t )"), [((a, b, c), WARN if "—" in (b, c) else ACCENT_B) for a, b, c in (("0", "0", "—"), ("π / 2", "1", "1"), ("π", "—", "0"), ("3 π / 2", "− 1", "− 1"))]))

 def _b7(self):
  at = self._graph(-1.3, 1.6, -1.4, 3.2); f = [self._curve([at(0, -1.3), at(0, 3.1)], DIM, sw=1.6), self._plot(at, lambda t: 0.0, -1.3, 1.6, ACCENT_B, 3.2), self._plot(at, lambda t: t ** 3, -1.1, 1.45, WARN, 3.0), self._dot(at(0, 0), INK, 0.065)]
  for t in (Q(1, 2), Q(1), Q(2)): assert 3 * t ** 2 == 3 * (t ** 3) ** Q(2, 3) or abs(3 * float(t) ** 2 - 3 * float(t ** 3) ** (2 / 3)) < 1e-9
  return self._page(f, [("X ( y )   =   3  ∛ ( y ² )", WARN), ("ψ ₁ ( t )   =   0", ACCENT_B), ("ψ ₂ ( t )   =   t ³", WARN)],
   ("速度都對，曲線卻是兩條", "both speeds are right, yet two curves"),
   ("引理 5.1：兩條積分曲線只要在一個時刻相同，就永遠相同。所以剛才兩張卡上的，是同一條",
    "Lemma 5.1: integral curves that agree at one time agree at all times. So the two charts did show one curve",
    "它用到向量場光滑。左圖這個場在 0 不光滑，從同一點出發，就分成了兩條。例子是我們補的",
    "this uses smoothness: the field on the left is not smooth at 0, and two curves leave the same point (our example)"),
   grid=(("t", "ψ ₂ ( t )", "ψ ₂ ′ ( t )", "X ( ψ ₂ ( t ) )"), tab([(frac(t), frac(t ** 3), frac(3 * t * t), frac(3 * t * t)) for t in (Q(0), Q(1, 2), Q(1), Q(2))])))

 def _b8(self):
  x, y = FIG[0], FIG[1]; f = []
  for s, c in ((1, ACCENT_A), (-1, ACCENT_B)):
   f += [self._curve([[x - 1.5, y + 0.05 * s, 0], [x - 0.25, y + 0.05 * s, 0], [x, y + 0.42 * s, 0], [x + 0.25, y + 0.05 * s, 0]], c, sw=2.6)] + self._arrow((x + 0.25, y + 0.05 * s), (x + 1.5, y + 0.05 * s), c, 2.6, 0.10)
   f += [self._dot([x, y + 0.42 * s, 0], c, 0.075), self._sym(y + 0.70 * s, "0 ₁" if s > 0 else "0 ₂", c, 17, x=x, w=0.5)]
  return self._page(f, [("X   =   1", INK), ("ψ ₁ ( 0 )   =   0 ₁", ACCENT_A), ("ψ ₂ ( 0 )   =   0 ₂", ACCENT_B)],
   ("只在時間 0 不同", "they differ only at time 0"),
   ("證明看第一次分開的時刻 t₊。如果那一刻還相同，方程的唯一性讓它們繼續相同，矛盾",
    "the proof looks at the first time t₊ of parting. If they still agree there, uniqueness keeps them together",
    "如果那一刻不同，兩點可以分開，更早就不同了，也矛盾。兩個原點的直線分不開，引理就不成立",
    "if they differ there, the points can be separated, so they differed earlier. With two origins this step, and the lemma, fail"),
   grid=(("t", "ψ ₁ ( t )", "ψ ₂ ( t )"), [(r, WARN if r[0] == "0" else ACCENT_B) for r in (("− 1", "− 1", "− 1"), ("− 1 / 2", "− 1 / 2", "− 1 / 2"), ("0", "0 ₁", "0 ₂"), ("1 / 2", "1 / 2", "1 / 2"))]))

 def _b9(self):
  at = self._graph(-0.1, 1.15, -18, 1.5); f = [self._axis(at, -0.1, 1.15), self._dash(at(1, -18), at(1, 1.5), WARN, 14, 2.0), self._plot(at, lambda t: -1 / (1 - t), 0, 0.944, ACCENT_A)]
  for t, y in ((Q(0), Q(-1)), *[(s, x) for _, _, s, x in CH[:4]]): f.append(self._dot(at(t, y), ACCENT_B, 0.06))
  return self._page(f, [("y   =   φ ₍ x ₎ ( s )", INK), ("I ₍ x ₎   =   I ₍ x ₎ ⁻   ∪   I ₍ x ₎ ⁺", ACCENT_B), ("x   =   − 1", ACCENT_A)],
   ("步數無窮多，時間到不了 1", "endless steps, never reaching time 1"),
   ("走到終點，換那一點的卡再解一次，就能往後接。能接多遠就接多遠，得到最長的時間區間",
    "at the end point take a chart there, solve again and join on. Going as far as possible gives the longest interval",
    "回到 y ′ = − y ² 的例子：每次走剩下時間的一半，要走無窮多步，加起來還是不超過 1",
    "back to y ′ = − y ²: each step uses half the time that is left; infinitely many steps still add up to no more than 1"),
   grid=(("i", "t ₍ i ₎", "s ₍ i ₎", "x ₍ i ₎"), tab([(str(i), frac(d), frac(s), frac(x)) for i, d, s, x in CH])))

 def _b10(self):
  at = self._graph(0, 0.8, -4.6, 0); f = [self._axis(at, 0, 0.8), self._curve([at(0, -4.5), at(0, 0)], DIM, sw=1.6)]
  for c in (-0.80, -0.87, -0.94, -1.06, -1.0): f.append(self._plot(at, lambda t, c=c: c / (1 + c * t), 0, 0.72, ACCENT_A if c == -1.0 else ACCENT_B, 3.2 if c == -1.0 else 1.8))
  yes, no = (lambda a, b: ((a, b, "✓"), ACCENT_B)), (lambda a, b: ((a, b, "✗"), WARN))
  return self._page(f, [("U   =   ∪  { x } × I ₍ x ₎", ACCENT_B), ("t   =   t ₁ + ⋯ + t ₍ k ₎", INK)],
   ("最後一欄：是不是所有時間都能走", "last column: defined for all times"),
   ("起點動一點點，每一小段的終點也只動一點點，所以 U 是開集；整段是光滑映射一段一段合成，也光滑",
    "move the start slightly and each short piece ends slightly off, so U is open; and a composite of smooth maps is smooth",
    "於是向量場與流互相決定，單參數群只是走得了所有時間的流。下一集，沿著流來微分",
    "so fields and flows determine each other; one-parameter groups are the flows that run for all time. Next: derivatives along a flow"),
   grid=(("X", "M", "U   =   M × ℝ"), [yes("w", "V"), yes("A v", "V"), yes("d / d θ", "S ¹"), no("( 1 , 0 )", "ℝ ²  −  C"), no("( 1 , − y ² )", "ℝ ²")]), w=1.6)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE111ZH, AdvCalcE111EN = make(AdvCalcE111Base, "111", prefix="AdvCalcE")

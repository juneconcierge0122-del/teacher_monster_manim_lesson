"""advcalc E129 -- chapter 11, section 3 (book pp. 438 middle - 441).

The operator d: what it should satisfy, Theorem 3.1, the local formula (3.3),
d d = 0, and that d commutes with pullback and with D_X, (3.1) - (3.6).

Ours: all forms, maps, flows and numbers. Exercises 3.1 - 3.4 are not solved.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX, der
from manim_lessons.lessons.advcalc.forms import const, gens, line, sign
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
(x, y), (dx, dy) = gens(2)
(X, Y, Z), (DX, DY, DZ) = gens(3)

# ── beat 0 ──────────────────────────────────────────────────────────
F0 = [X * Y, X * X * Y, X + Y * Z]

# ── beat 1: the two ways of writing the product rule, with z dx and z dy ──
A1, B1 = Z * DX, Z * DY; L1, M1, N1 = (A1 * B1).d(), A1.d() * B1, A1 * B1.d(); assert L1 == M1 - N1 and not (M1 + N1).t

# ── beat 2: f = x^2 + y round a triangle ────────────────────────────
F2 = X * X + Y; TR = [(0, 0), (2, 0), (1, 2)]; G2 = lambda p: F2.at((*p, 0)); D2 = [G2(b) - G2(a) for a, b in zip(TR, TR[1:] + TR[:1])]; assert sum(D2) == 0
f2 = x * x + y
for a, b, v in zip(TR, TR[1:] + TR[:1], D2):
 assert abs(line(f2.d(), lambda t: tuple(p + t * (q - p) for p, q in zip(a, b)), lambda t: tuple(q - p for p, q in zip(a, b)), 0, 1) - v) < 1e-9

# ── beats 4, 7 ──────────────────────────────────────────────────────
F4 = [X * DY, Y * DX, X * Y * DZ, X * X * Y * DY * DZ]
F7 = [X * Y * DZ, X * X * Y * DX, X * Z * DY]; assert all(not w.d().d().t and w.d().t for w in F7)

# ── beat 5: mixed partials ──────────────────────────────────────────
F5 = [x * x * y, x * x * x * y * y, x * y + y * y * y]
def mixed(f):
 a, b = f.d(), None; fx, fy = ({(): a.t.get((i,), {})} for i in (0, 1)); mk = lambda t: type(f)(2, t)
 return mk({(): mk(fx).d().t.get((1,), {})}), mk({(): mk(fy).d().t.get((0,), {})})
R5 = [(f.show(), mixed(f)[0].show(), mixed(f)[1].show()) for f in F5]; assert all(b == c for _, b, c in R5)

# ── beat 6: moving d b past p factors ───────────────────────────────
R6 = [(p, sign((p,) + tuple(range(p)))) for p in (1, 2, 3, 4)]; assert all(s == (-1) ** p for p, s in R6)

# ── beat 8: phi( u , v ) = ( u^2 , u v ) ────────────────────────────
PH = [x * x, x * y]; F8 = [x * dy, y * dx, x * y * dx]; R8 = [(w.show(), w.pull(PH).show("uv"), w.pull(PH).d().show("uv"), w.d().pull(PH).show("uv")) for w in F8]; assert all(w.pull(PH).d() == w.d().pull(PH) for w in F8)

# ── beat 9: X = ( x , 2 y ). Each monomial form is scaled by s^k, s = e^t ──
def LX_(w):
 r = None
 for i, p in w.t.items():
  for m, c in p.items():
   k = m[0] + 2 * m[1] + sum((1, 2)[j] for j in i); t = type(w)(2, {i: {m: c * k}}); r = t if r is None else r + t
 return r
F9 = [x * dy, y * dx, x * x * dy, y * y * dx]; assert all(LX_(w).d() == LX_(w.d()) for w in F9)


class AdvCalcE129Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 129

 MODE_LABEL = {
  0: {"zh": "d 把次數加一", "en": "d raises the degree by one"},
  1: {"zh": "(3.1)：帶正負號的乘積法則", "en": "(3.1): a product rule with a sign"},
  2: {"zh": "繞一圈，什麼都不剩", "en": "once round, nothing is left"},
  3: {"zh": "定理 3.1：只有一個 d", "en": "Theorem 3.1: there is exactly one d"},
  4: {"zh": "(3.3)：只微分係數", "en": "(3.3): differentiate the coefficients"},
  5: {"zh": "檢查一：偏導數可以交換", "en": "check one: mixed partials agree"},
  6: {"zh": "檢查二：正負號從哪裡來", "en": "check two: where the sign comes from"},
  7: {"zh": "(3.4)：做兩次就是零", "en": "(3.4): twice gives zero"},
  8: {"zh": "(3.5)：d 和拉回可以交換", "en": "(3.5): d commutes with pullback"},
  9: {"zh": "(3.6)：也和 Lie 導數交換", "en": "(3.6): and with the Lie derivative"},
  10: {"zh": "一個 d，三種樣子", "en": "one d, three faces"},
 }

 def _chain(self, zero=False):
  xs = [FIG[0] - 1.30 + 0.87 * k for k in range(4)]; f = []
  for k, a in enumerate(xs): f += [self._sbox(a, 0.05, "Λ " + "⁰¹²³"[k], ACCENT_B if k else INK, 0.56, 0.46)]
  for a, b in zip(xs, xs[1:]): f += self._arrow((a + 0.31, 0.05), (b - 0.31, 0.05), ACCENT_A) + [self._sym(0.44, "d", ACCENT_A, 15, x=(a + b) / 2, w=0.3)]
  if zero:
   for a, b in zip(xs, xs[2:]): y, lx = (-0.40, a + 0.35) if a == xs[0] else (-0.68, b - 0.35); f += [self._curve([[a, -0.22, 0], [a, y, 0], [b, y, 0], [b, -0.22, 0]], WARN, sw=2.2), self._sym(y - 0.15, "0", WARN, 14, x=lx, w=0.3)]
  return f

 def _b0(self):
  return self._page(self._chain(), [("Λ ⁰   :   f", INK), ("Λ ¹   :   d f", ACCENT_B), ("Λ ²   :   ?", WARN)],
   ("最左邊那個 d，我們早就會了", "the first d we already know"),
   ("函數是零次形式，它的 d 是一次形式。能不能讓 d 繼續走下去，把 k 次形式變成 k + 1 次？",
    "a function is a form of degree 0, and its d has degree 1. Can d go on, turning a form of degree k into one of degree k + 1?",
    "我們希望它是線性的，乘積法則也還在。光是這樣還不夠決定它，等一下要再加一個條件，那才是核心",
    "it should be linear and keep some product rule. That alone does not pin it down: we will add one more condition, the heart of the matter"),
   grid=(("f", "d f"), tab([(f.show(), f.d().show()) for f in F0])), w=2.6)

 def _b1(self):
  f = [self._sbox(FIG[0] - 0.95, 0.55, "ω ₁", ACCENT_A, 0.8), self._sbox(FIG[0] + 0.95, 0.55, "ω ₂", ACCENT_B, 0.8), self._sbox(FIG[0], -0.45, "d", INK, 0.7)]
  f += self._arrow((FIG[0] - 0.40, -0.20), (FIG[0] - 0.85, 0.29), ACCENT_A) + self._arrow((FIG[0] + 0.40, -0.20), (FIG[0] + 0.85, 0.29), WARN) + [self._sym(-0.10, "+", ACCENT_A, 16, x=FIG[0] - 0.95, w=0.3), self._sym(-0.10, "( − 1 ) ᵖ", WARN, 15, x=FIG[0] + 1.20, w=0.8)]
  return self._page(f, [("ω ₁   =   z d x", ACCENT_A), ("ω ₂   =   z d y", ACCENT_B), ("p   =   1", WARN)],
   ("相減才對，相加會得到 0", "subtract: adding would give 0"),
   ("乘積法則要帶一個正負號：d 要走到第二個形式，得先越過第一個。越過 p 次的形式，就多出 ( − 1 ) ᵖ",
    "the product rule carries a sign. To reach the second form, d has to pass the first, and passing degree p costs ( − 1 ) ᵖ",
    "右表直接算給你看：z d x 乘 z d y 是 z ² d x ∧ d y，它的 d 是 2 z，只有相減才對得上",
    "the table checks it: z d x times z d y is z ² d x ∧ d y, whose d has coefficient 2 z. Only the difference matches"),
   rows=[("d ( ω ₁ ∧ ω ₂ )   =   " + L1.show(), INK), ("d ω ₁ ∧ ω ₂   =   " + M1.show(), ACCENT_A), ("ω ₁ ∧ d ω ₂   =   " + N1.show(), WARN)])

 def _b2(self):
  w = self._fig(-0.3, -0.25, 2.3, 2.25); f = []
  for a, b, c in zip(TR, TR[1:] + TR[:1], (ACCENT_A, ACCENT_B, WARN)):
   f += [self._seg(w, a, b, c, 3)] + self._vec(w, tuple(0.45 * p + 0.55 * q for p, q in zip(a, b)), tuple(0.05 * (q - p) for p, q in zip(a, b)), c, 3)
  f += [self._dot(self._pt(w, *p), INK, 0.06) for p in TR]
  return self._page(f, [("f   =   x ² + y", INK), ("∫ ₍ C ₎  d f   =   f ( b ) − f ( a )", DIM)],
   ("三段加起來，剛好是零", "the three sides add up to zero"),
   ("我們希望：邊界上的積分，等於裡面 d 的積分。拿 d f 試試看，繞三角形一圈，每個頂點加一次、減一次，總和是零",
    "we would like the integral round the boundary to equal that of d inside. Try d f round a triangle: each vertex is added once and subtracted once",
    "三角形可以任意小，所以 d ( d f ) 應該要是零。這就是第三個條件，是從微積分基本定理來的",
    "the triangle can be as small as we like, so d ( d f ) should be zero. That is the third condition, and it comes from the fundamental theorem"),
   grid=(("a", "b", "f ( b ) − f ( a )"), [((f"( {a[0]} , {a[1]} )", f"( {b[0]} , {b[1]} )", frac(v)), c) for a, b, v, c in zip(TR, TR[1:] + TR[:1], D2, (ACCENT_A, ACCENT_B, WARN))] + [(("Σ", "", "0"), INK)]))

 def _b3(self):
  return self._page(self._chain(True), [("d   :   Λ ᵏ → Λ ᵏ ⁺ ¹", INK), ("d d   =   0", WARN)],
   ("三個條件，答案只有一個", "three conditions, a single answer"),
   ("定理 3.1：符合這些條件的 d 存在，而且只有一個。它對函數就是原來的 d，線性，帶正負號的乘積法則，再加上 d ( d f ) = 0",
    "Theorem 3.1: a d with these properties exists, and only one. On functions it is the old d; it is linear, has the signed rule, and d ( d f ) = 0",
    "定理裡只對函數要求 d ( d f ) = 0。對所有次數都做兩次得到零，是後面推出來的",
    "the theorem asks for d ( d f ) = 0 on functions only. That applying d twice gives zero in every degree will follow later"),
   rows=[("d ( ω ₁ + ω ₂ )   =   d ω ₁ + d ω ₂", ACCENT_B), ("d ( ω ₁ ∧ ω ₂ )   =   d ω ₁ ∧ ω ₂  +  ( − 1 ) ᵖ ω ₁ ∧ d ω ₂", ACCENT_A), ("d ( d f )   =   0", WARN)])

 def _b4(self):
  at = self._graph(-2, 2, -0.15, 1.15); h = lambda t: math.exp(-1 / t) if t > 0 else 0; s = lambda t: h(t) / (h(t) + h(1 - t)); g = lambda t: s((1.5 - abs(t)) / 0.8)
  f = [self._axis(at, -2, 2), self._plot(at, g, -2, 2, ACCENT_A, 2.8), self._curve([at(-0.7, 0), at(0.7, 0)], ACCENT_B, sw=4)]
  return self._page(f, [("φ", ACCENT_A), ("W   :   φ   =   1 , d φ   =   0", ACCENT_B)],
   ("把每個係數換成它的 d", "replace each coefficient by its d"),
   ("為什麼只有一個？乘上左圖這種函數，可以看出 d 只管附近的樣子，所以能在一張卡裡算。基本形式的 d 都是零，只剩下微分係數",
    "why only one? Multiplying by such a function shows that d is local, so we may work in one chart. The basic forms have d = 0: only coefficients count",
    "所以公式是被迫的：把係數 a 換成 d a，再乘上原來的基本形式。右表就照這個算",
    "so the formula is forced on us: replace the coefficient a by d a and multiply by the same basic form. The table does just that"),
   grid=(("ω", "d ω"), tab([(w.show(), w.d().show()) for w in F4])), w=2.6)

 def _b5(self):
  w = self._fig(-0.45, -0.35, 1.45, 1.35); f = [self._poly(w, [(0, 0), (1, 0), (1, 1), (0, 1)], DIM, 2)] + self._vec(w, (0, 0), (1, 0), ACCENT_A, 3) + self._vec(w, (0, 0), (0, 1), ACCENT_B, 3)
  for p, s in (((0, 0), "+"), ((1, 0), "−"), ((1, 1), "+"), ((0, 1), "−")):
   q = self._pt(w, *p); f.append(self._sym(q[1] + (0.14 if p[1] else -0.14), s, INK if s == "+" else WARN, 16, x=q[0] + (0.16 if p[0] else -0.16), w=0.3))
  return self._page(f, [("x", ACCENT_A), ("y", ACCENT_B), ("∂ ² f / ∂ x ∂ y", INK)],
   ("兩欄相同，所以相減是零", "the two columns agree and cancel"),
   ("用公式定義 d，再回頭檢查條件。算 d ( d f )，每一對座標出現兩次，順序相反，所以是兩個混合偏導數相減",
    "now define d by the formula and check the conditions. In d ( d f ) each pair of coordinates appears twice, in opposite order: a difference",
    "混合偏導數跟順序無關，所以相減是零。左圖：先往右再往上，跟先往上再往右，用的是同樣四個角的值",
    "mixed partials do not depend on the order, so it vanishes. Right then up, or up then right, both use the same values at the four corners"),
   grid=(("f", "∂ ₍ y ₎ ( ∂ ₍ x ₎ f )", "∂ ₍ x ₎ ( ∂ ₍ y ₎ f )"), tab(R5)), w=1.65)

 def _b6(self):
  f = []; x0 = FIG[0] - 1.2
  for r, k in enumerate(range(4)):
   y = 0.62 - 0.36 * r; L = ["d x ¹", "d x ²", "d x ³"]; L.insert(k, "d b")
   f += [self._sbox(x0 + 0.8 * j, y, s, WARN if s == "d b" else ACCENT_B, 0.7, 0.29, 13) for j, s in enumerate(L)]
  return self._page(f, [("1", DIM), ("− 1", DIM), ("1", DIM), ("− 1", DIM)],
   ("每越過一個，就變一次號", "one change of sign for each step"),
   ("再檢查乘積法則。兩個係數 a b 的微分分成兩項：d a 已經在最前面；d b 卻要往右移，越過 p 個 d x，才到自己的位置",
    "then the product rule. Differentiating a b gives two terms: d a is already in front, while d b must move right past p factors d x to its place",
    "每越過一個就變號，所以剛好是 ( − 1 ) ᵖ。兩個條件都通過，所以這樣定義的 d 真的存在，定理證完",
    "each step changes the sign, which makes ( − 1 ) ᵖ. Both conditions hold, so the d defined by the formula exists, and the theorem is proved"),
   grid=(("p", "( − 1 ) ᵖ"), [((str(p), frac(s)), ACCENT_B if s > 0 else WARN) for p, s in R6]))

 def _b7(self):
  return self._page(self._chain(True), [("d d   =   0", WARN)],
   ("中間不是零，再做一次就是零", "not zero once, but zero twice"),
   ("現在對任何次數，d 做兩次都是零。因為每一項都是 d a 乘上基本形式，這些因子的 d 全都是零",
    "now d applied twice is zero in every degree: each term is d a times a basic form, and every one of those factors has d equal to zero",
    "不同的卡算出來也一樣，因為在重疊的地方，兩邊的 d 都符合定理的條件，而符合條件的只有一個",
    "different charts give the same d as well: on an overlap both satisfy the conditions of the theorem, and only one operator does"),
   grid=(("ω", "d ω", "d ( d ω )"), tab([(w.show(), w.d().show(), w.d().d().show()) for w in F7])), xs=(1.35, 3.60, 5.70), w=(1.5, 2.7, 1.2))

 def _b8(self):
  a, b = self._two(((-0.1, -0.1), (1.35, 1.1)), ((-0.1, -0.1), (1.9, 1.4)), 1.35); F = lambda s, t: (s * s, s * t); U = [0.5, 0.7, 0.9, 1.1, 1.3]; T = [0, 0.25, 0.5, 0.75, 1]
  f = []
  for w, g, c in ((a, lambda s, t: (s, t), ACCENT_B), (b, F, ACCENT_A)):
   f += [self._path(w, [g(s, j / 20) for j in range(21)], c, 1.9) for s in U] + [self._path(w, [g(0.5 + 0.8 * j / 20, t) for j in range(21)], c, 1.9) for t in T]
  f += self._tags("( u , v )", ACCENT_B, "( x , y )", ACCENT_A)
  return self._page(f, [("φ   =   ( u ² , u v )", INK), ("φ * d x   =   2 u d u", DIM), ("φ * d y   =   v d u + u d v", DIM)],
   ("先拉回再微分，或先微分再拉回", "pull back first, or differentiate first"),
   ("d 和拉回可以交換順序。對函數這就是連鎖律；對其他形式，係數和每個 d x 各自拉回，一項一項對得上",
    "d and pullback may be exchanged. For functions this is the chain rule; for other forms the coefficient and each d x are pulled back in turn",
    "這一點很重要：d 不靠座標，也不靠映射是不是一對一。右表最後兩欄完全相同",
    "this matters: d does not depend on coordinates, nor does the map have to be one to one. The last two columns of the table are identical"),
   grid=(("ω", "d ( φ * ω )", "φ * ( d ω )"), tab([(r[0], r[2], r[3]) for r in R8])), xs=(1.15, 3.00, 5.10), w=(0.9, 1.8, 1.8))

 def _b9(self):
  w = self._fig(-0.1, -0.1, 2.7, 2.2); f = self._cross(w, 0, 2.7, 0, 2.2) + self._field(w, lambda p: (p[0], 2 * p[1]), [(a, b) for a in (0.5, 1.1, 1.7) for b in (0, 0.4, 0.9, 1.4)], ACCENT_A, 0.28, 2.4, 0.08)
  return self._page(f, [("X   =   ( x , 2 y )", ACCENT_A), ("D ₍ X ₎ d x   =   d x", DIM), ("D ₍ X ₎ d y   =   2 d y", DIM)],
   ("最後兩欄相同", "the last two columns agree"),
   ("Lie 導數就是沿著流動拉回，再對時間微分。d 和每一個拉回都能交換，所以和 Lie 導數也能交換",
    "the Lie derivative pulls back along the flow and differentiates in time. Since d commutes with every pullback, it commutes with this one as well",
    "例子裡流動把 x 放大 e ᵗ 倍，y 放大 e ² ᵗ 倍，每個單項的形式只是乘上一個倍數，很容易驗算",
    "here the flow multiplies x by e ᵗ and y by e ² ᵗ, so each of these forms is only multiplied by a number, which is easy to check"),
   grid=(("ω", "d ( D ₍ X ₎ ω )", "D ₍ X ₎ ( d ω )"), tab([(w.show(), LX_(w).d().show(), LX_(w.d()).show()) for w in F9])), xs=(1.15, 3.00, 5.10), w=(0.9, 1.8, 1.8))

 def _b10(self):
  return self._page(self._chain(), [("1 → 3", ACCENT_B), ("3 → 3", ACCENT_B), ("3 → 1", ACCENT_B)],
   ("三維空間裡，係數的個數", "how many coefficients, in space"),
   ("整理一下：只微分係數，再乘上基本形式。做兩次是零，跟拉回交換。在三維空間，它就是熟悉的梯度、旋度、散度",
    "to sum up: differentiate the coefficients and keep the basic forms. Twice gives zero, and d commutes with pullback. In space it is grad, curl, div",
    "一開始希望的事還沒做：邊界上的積分，等於裡面 d 的積分。這就是下一集的 Stokes 定理",
    "one wish from the beginning is still open: that the integral over the boundary equals that of d inside. This is Stokes' theorem, next time"),
   rows=[("d f   =   ∂ f / ∂ x  d x  +  ∂ f / ∂ y  d y  +  ∂ f / ∂ z  d z", ACCENT_B), ("d ( P d x + Q d y )   =   ( ∂ Q / ∂ x − ∂ P / ∂ y ) d x ∧ d y  +  …", ACCENT_B), ("d ( R d x ∧ d y )   =   ∂ R / ∂ z  d x ∧ d y ∧ d z", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE129ZH, AdvCalcE129EN = make(AdvCalcE129Base, "129", prefix="AdvCalcE")

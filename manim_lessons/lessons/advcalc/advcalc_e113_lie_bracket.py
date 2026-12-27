"""advcalc E113 -- chapter 9, section 6, second part (book pp. 387 bottom - 390 middle).

The limit (6.8) in general, formula (6.10), the Lie bracket and its antisymmetry
(6.11), Examples 1 to 3 with (6.12), brackets acting on functions (6.13),
linearity, naturality (6.14) and Jacobi's identity (6.15), (6.16).

Ours: the pair X = (y, 0), Y = (0, x) used throughout, the loop of four short
flows in beat 4, the product rule in beat 8, all numbers. On p. 389 the second
line of the derivation of (6.13) prints a minus sign that should be a plus.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX, FieldArt, along, bracket, jac, lie, scale, sub
from manim_lessons.lessons.advcalc.panel import FIG, frac, inv2, mat, mul, tab, vec
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

V = lambda *a: tuple(Q(x) for x in a)
X = lambda p: (p[1], Q(0))
Y = lambda p: (Q(0), p[0])
FX = lambda t: (lambda p: (p[0] + t * p[1], p[1]))
FY = lambda t: (lambda p: (p[0], p[1] + t * p[0]))
E1 = lambda p: (Q(1), Q(0))
pull = lambda m, F: (lambda p: mat(inv2(jac(m, p)), F(m(p))))
P = V(2, 1)
PTS = (V(1, 0), V(0, 1), V(2, 1), V(-1, 2))
dec = lambda p: "( " + " , ".join(f"{float(c):g}".replace("-", "−") for c in p) + " )"
BR = bracket(X, Y)
assert all(BR(p) == (-p[0], p[1]) for p in PTS)

# ── beats 0, 1: the quotient (6.8) at (2, 1), and the same times A_t ─
TS = (Q(1), Q(1, 2), Q(1, 10), Q(1, 100))
LIM = []
for t in TS:
 v = pull(FX(t), Y)(P); q = scale(1 / t, sub(v, Y(P))); aq = mat(((1, t), (0, 1)), q)
 assert jac(FX(t), P) == ((1, t), (0, 1)) and q == (-2 - t, 1) and aq == BR(P) == (-2, 1)
 LIM.append((t, v, q, aq))

# ── beat 2: the two parts of (6.10) at (2, 1) ───────────────────────
TWO = [(a, b, along(G, P, F(P)), along(F, P, G(P))) for a, b, F, G in (("( 1 , 0 )", "( 0 , x )", E1, Y), ("( 0 , x )", "( 1 , 0 )", Y, E1), ("( y , 0 )", "( 0 , x )", X, Y))]
assert [sub(c, d) for *_, c, d in TWO] == [(0, 1), (0, -1), (-2, 1)]

# ── beat 4: X, Y, back along X, back along Y ────────────────────────
def loop(t, p=P):
 out = [p]
 for F in (FX(t), FY(t), FX(-t), FY(-t)): out.append(F(out[-1]))
 return out


GAP = [(t, sub(loop(t)[-1], P), scale(1 / t ** 2, sub(loop(t)[-1], P))) for t in TS]
assert GAP[0][2] == (-3, 4) and max(abs(a - b) for a, b in zip(GAP[3][2], BR(P))) < Q(3, 100)

# ── beat 5: a linear field against a constant one ───────────────────
A0 = ((0, 1), (-1, 0))
EX2 = []
for w in (V(1, 0), V(0, 1), V(1, 1), V(3, -2)):
 b = bracket(lambda p: mat(A0, p), lambda p, w=w: w); assert b(P) == b(V(5, 7)) == scale(-1, mat(A0, w))
 EX2.append((w, mat(A0, w), b(P)))

# ── beat 6: two linear fields ───────────────────────────────────────
A, B = ((0, 1), (0, 0)), ((0, 0), (1, 0))
BA, AB = mul(B, A), mul(A, B)
assert BA == ((0, 0), (0, 1)) and AB == ((1, 0), (0, 0)) and all(sub(mat(BA, p), mat(AB, p)) == BR(p) for p in PTS)

# ── beat 7: (6.13) at (2, 1) ────────────────────────────────────────
FUN = [(s, lie(X, lie(Y, f))(P), lie(Y, lie(X, f))(P), lie(BR, f)(P)) for s, f in (("x", lambda p: p[0]), ("y", lambda p: p[1]), ("x y", lambda p: p[0] * p[1]), ("x ²", lambda p: p[0] ** 2), ("x ² y", lambda p: p[0] ** 2 * p[1]))]
assert all(a - b == c for _, a, b, c in FUN)

# ── beat 8: [X, f Y] for f = x ──────────────────────────────────────
fY = lambda p: scale(p[0], Y(p))
LEI = [(p, scale(p[0], BR(p)), scale(lie(X, lambda q: q[0])(p), Y(p)), bracket(X, fY)(p)) for p in (V(1, 1), V(2, 1), V(1, 2), V(-1, 1))]
assert all(tuple(x + y for x, y in zip(a, b)) == c for _, a, b, c in LEI)

# ── beat 9: (6.14) under (x, y + x^2) ───────────────────────────────
psi = lambda p: (p[0], p[1] + p[0] ** 2)
NAT = [(p, pull(psi, BR)(p), bracket(pull(psi, X), pull(psi, Y))(p)) for p in (V(1, 0), V(0, 1), V(1, 1), V(-1, 2))]
assert all(a == b == (-p[0], p[1] + 3 * p[0] ** 2) for p, a, b in NAT)

# ── beat 10: Jacobi for three fields ────────────────────────────────
Z = lambda p: (Q(1), p[0] * p[1])
JP = V(1, 2)
JAC = [("[ X , [ Y , Z ] ]", bracket(X, bracket(Y, Z))(JP)), ("[ Y , [ Z , X ] ]", bracket(Y, bracket(Z, X))(JP)), ("[ Z , [ X , Y ] ]", bracket(Z, BR)(JP))]
assert tuple(map(sum, zip(*[v for _, v in JAC]))) == (0, 0)
assert abs(JAC[0][1][0] * JAC[1][1][1] - JAC[0][1][1] * JAC[1][1][0]) > 0, JAC


class AdvCalcE113Base(FieldArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 113

 MODE_LABEL = {
  0: {"zh": "(6.8)、(6.9)：兩種原因一起來", "en": "(6.8), (6.9): both causes at once"},
  1: {"zh": "極限怎麼算：先乘上 A", "en": "finding the limit: multiply by A first"},
  2: {"zh": "(6.10)：場的變化，減掉流的扭曲", "en": "(6.10): change of field minus distortion"},
  3: {"zh": "(6.11)：Lie 括號", "en": "(6.11): the Lie bracket"},
  4: {"zh": "繞一小圈，差多少", "en": "round a small loop: the gap"},
  5: {"zh": "例 1、例 2：常數場與線性場", "en": "Examples 1, 2: constant and linear fields"},
  6: {"zh": "例 3：兩個線性的場", "en": "Example 3: two linear fields"},
  7: {"zh": "(6.13)：括號怎麼作用在函數上", "en": "(6.13): the bracket acting on functions"},
  8: {"zh": "對兩邊都線性，但只限常數", "en": "linear in both, for constants only"},
  9: {"zh": "(6.14)：拉回來再括，或括完再拉回", "en": "(6.14): brackets and pullbacks"},
  10: {"zh": "(6.16)：Jacobi 恆等式", "en": "(6.16): Jacobi's identity"},
 }

 def _mx(self, x, y, m, col, d=0.17):
  """A 2 by 2 matrix in square brackets, centred at (x, y)."""
  out = [self._curve([[x + s * (2 * d - 0.08), y + 1.9 * d, 0], [x + s * 2 * d, y + 1.9 * d, 0], [x + s * 2 * d, y - 1.9 * d, 0], [x + s * (2 * d - 0.08), y - 1.9 * d, 0]], col, sw=2.0) for s in (-1, 1)]
  return out + [self._sym(y + (0.5 - i) * 1.9 * d, frac(m[i][j]).replace(" ", ""), col, 15, x=x + (j - 0.5) * 2 * d, w=0.3) for i in (0, 1) for j in (0, 1)]

 def _b0(self):
  w = self._fig(-2.6, -2.1, 2.9, 2.4, h=1.72); g = [(x, y) for x in (-2, -1, 0, 1, 2) for y in (-1.4, 0, 1.4)]
  f = self._field(w, Y, g, ACCENT_B, 0.38) + self._field(w, X, [(x + 0.12, y) for x, y in g if y], DIM, 0.36) + [self._dot(self._pt(w, 2, 1), WARN, 0.06)] + self._vec(w, (2, 1), (-0.9, 0.45), WARN, 3.2)
  return self._page(f, [("X   =   ( y , 0 )", DIM), ("Y   =   ( 0 , x )", ACCENT_B), ("p   =   ( 2 , 1 )", WARN)],
   ("差除以 t，走向 ( − 2 , 1 )", "difference over t tends to ( − 2 , 1 )"),
   ("上一集的兩種原因：場自己在變，流會扭曲。這一對場兩種都有，所以拉回來的量，兩個分量都在動",
    "last time there were two causes: the field varies, the flow distorts. This pair has both, and both components move",
    "要算的是 A 的反矩陣乘上 z，再對時間微分：z 是流過去看到的 Y，A 是流的導數",
    "we must differentiate the inverse of A times z, where z is Y seen after flowing, and A the derivative of the flow"),
   grid=(("t", "φ ₍ t ₎ * [ Y ]", "( φ ₍ t ₎ * [ Y ] − Y ) / t"), tab([(frac(t), dec(a), dec(b)) for t, a, b, _ in LIM])), w=1.9)

 def _b1(self):
  x = FIG[0]; f = [self._sbox(x, 0.52, "z ₍ t ₎   =   ( 0 , 2 + t )", ACCENT_B, w=3.0, h=0.42), self._sbox(x, -0.02, "A ₍ t ₎   =   ( 1 , t ;  0 , 1 )", ACCENT_A, w=3.0, h=0.42), self._sbox(x, -0.56, "( 0 , 1 )  −  ( 2 , 0 )", WARN, w=3.0, h=0.42)]
  return self._page(f, [("A ₀   =   1", ACCENT_A), ("q ₍ t ₎", INK), ("=   ( A ₍ t ₎ ⁻ ¹ z ₍ t ₎ − z ₀ ) / t", INK)],
   ("乘上 A 之後，不用微分反矩陣", "after multiplying by A, no inverse is left"),
   ("反矩陣很難直接微分。書上的手法是：A 在時間零是單位矩陣，所以先乘上 A，極限不變",
    "differentiating an inverse directly is awkward. The trick: A is the identity at time zero, so multiplying by A keeps the limit",
    "乘完只剩下 z 的變化，減掉 A 的變化。右欄在這個例子裡，連取極限都省了",
    "what remains is the change of z minus the change of A; in this example the last column does not even need a limit"),
   grid=(("t", "q ₍ t ₎", "A ₍ t ₎ q ₍ t ₎"), tab([(frac(t), dec(b), dec(c)) for t, _, b, c in LIM])), w=1.9)

 def _b2(self):
  w = self._fig(-2.6, -0.5, 1.4, 1.7); f = [self._seg(w, (-2.6, 0), (1.4, 0), DIM, 1.5), self._seg(w, (0, -0.5), (0, 1.7), DIM, 1.5)]
  f += self._vec(w, (0, 0), (0, 1), ACCENT_B, 3.0) + self._vec(w, (0, 1), (-2, 0), WARN, 3.0) + self._vec(w, (0, 0), (-2, 1), ACCENT_A, 3.2) + [self._top("p   =   ( 2 , 1 )", INK, w=1.2)]
  return self._page(f, [("d Y ( X )   =   ( 0 , 1 )", ACCENT_B), ("−  d X ( Y )   =   ( − 2 , 0 )", WARN), ("D ₍ X ₎ Y   =   ( − 2 , 1 )", ACCENT_A)],
   ("前兩列是圖 9.15，第三列兩種都有", "rows 1, 2: Figure 9.15; row 3 has both"),
   ("在任何座標卡上都一樣：Y 沿著 X 的方向導數，減掉 X 沿著 Y 的方向導數，這是 (6.10)",
    "the same holds in every chart: the derivative of Y in the direction X, minus that of X in the direction Y, (6.10)",
    "第一項是場自己的變化，第二項來自流的扭曲。流已經不見了，式子裡只剩下兩個場",
    "the first term is the change of the field, the second the distortion by the flow; the flow is gone, only the fields remain"),
   grid=(("X", "Y", "d Y ( X )", "d X ( Y )", "D ₍ X ₎ Y"), [((a, b, vec(c), vec(d), vec(sub(c, d))), ACCENT_A if a == "( y , 0 )" else ACCENT_B) for a, b, c, d in TWO]), xs=(1.25, 2.35, 3.50, 4.60, 5.70), w=1.0)

 def _b3(self):
  a, b = self._two(((-2.0, -2.0), (2.0, 2.0)), ((-2.0, -2.0), (2.0, 2.0))); g = [(x, y) for x in (-1.2, 0, 1.2) for y in (-1.2, 0, 1.2)]
  f = self._field(a, BR, g, ACCENT_A, 0.5) + self._field(b, lambda p: scale(-1, BR(p)), g, WARN, 0.5) + self._tags("[ X , Y ]", ACCENT_A, "[ Y , X ]", WARN)
  return self._page(f, [("[ X , Y ]   =   ( − x , y )", ACCENT_A), ("[ Y , X ]   =   ( x , − y )", WARN), ("[ X , X ]   =   0", INK)],
   ("每一點都剛好相反", "opposite at every point"),
   ("式子裡把兩個場對調，剛好多一個負號。所以上一集的負號不是巧合，任何兩個場都這樣",
    "swap the two fields in the formula and only the sign changes. So last time was no coincidence: it holds for any two",
    "為了看出這個反對稱，書上改用新的記號，叫作 X 和 Y 的 Lie 括號",
    "to make this antisymmetry visible the book introduces a new notation, called the Lie bracket of X and Y"),
   grid=(("p", "[ X , Y ]", "[ Y , X ]"), tab([(vec(p), vec(BR(p)), vec(bracket(Y, X)(p))) for p in PTS])), w=1.6)

 def _b4(self):
  t = Q(1, 2); L = [tuple(map(float, p)) for p in loop(t)]; w = self._fig(1.0, 0.8, 3.0, 2.5); f = []
  for k, c in enumerate((ACCENT_A, ACCENT_B, ACCENT_A, ACCENT_B)): f += self._arrow(self._pt(w, *L[k]), self._pt(w, *L[k + 1]), c, 2.8, 0.10)
  f += self._arrow(self._pt(w, *L[0]), self._pt(w, *L[4]), WARN, 3.0, 0.10) + [self._dot(self._pt(w, *L[0]), INK, 0.06), self._top("t   =   1 / 2", INK, w=1.0)]
  return self._page(f, [("X ,  Y ,  − X ,  − Y", INK), ("p   =   ( 2 , 1 )", INK), ("[ X , Y ] ( p )   =   ( − 2 , 1 )", WARN)],
   ("缺口除以 t ²，走向括號", "gap over t ² tends to the bracket"),
   ("括號有個直觀的意思：沿 X 走 t，沿 Y 走 t，再沿 X 倒退，再沿 Y 倒退，不一定回到原點",
    "the bracket has a picture: go along X for time t, then Y, then back along X, then back along Y; you may not return",
    "差的那一小段（紅色），大約是 t 平方乘上括號。書上沒有畫這張圖，是我們補的",
    "the small gap, in red, is about t squared times the bracket. This picture is not in the book; we added it"),
   grid=(("t", "p ₄ − p", "( p ₄ − p ) / t ²"), tab([(frac(t), dec(a), dec(b)) for t, a, b in GAP[:3]])), xs=(1.45, 3.05, 5.00), w=2.1)

 def _b5(self):
  a, b = self._two(((-0.3, -0.3), (2.7, 2.7)), ((-1.7, -1.7), (1.7, 1.7))); f = []
  for p, v, c in (((0, 0), (1.6, 0.4), ACCENT_A), ((1.6, 0.4), (0.6, 1.7), ACCENT_B), ((0.6, 1.7), (1.6, 0.4), ACCENT_A), ((0, 0), (0.6, 1.7), ACCENT_B)): f += self._vec(a, p, v, c, 2.8, 0.09)
  g = [(x, y) for x in (-1.1, 0, 1.1) for y in (-1.1, 0, 1.1)]; f += self._field(b, lambda p: (p[1], -p[0]), g, ACCENT_A, 0.42) + self._field(b, lambda p: (0.6, 0), g, ACCENT_B, 1.0) + self._tags("w ₁ ,  w ₂", INK, "A v ,  w", INK)
  return self._page(f, [("[ w ₁ , w ₂ ]   =   0", INK), ("[ A v , w ]   =   − A w", ACCENT_A), ("A   =   ( 0 , 1 ;  − 1 , 0 )", INK)],
   ("括號是常數場 − A w", "the bracket is the constant field − A w"),
   ("例 1：兩個常數場的括號是零，先走哪一邊都一樣，平行四邊形會閉合",
    "Example 1: two constant fields have bracket zero; the order does not matter, and the parallelogram closes",
    "例 2：X 是線性的，Y 是常數。Y 不會變，只剩第二項，所以是負的 A w，跟在哪一點無關",
    "Example 2: X linear, Y constant. Y does not vary, so only the second term is left: minus A w, at every point"),
   grid=(("w", "A w", "[ X , Y ]"), tab([tuple(map(vec, r)) for r in EX2])), w=1.6)

 def _b6(self):
  x, f = FIG[0], []
  for dx, y, m, c, s in ((-1.05, 0.50, A, ACCENT_A, "A"), (0.75, 0.50, B, ACCENT_B, "B"), (-1.05, -0.45, BA, INK, "B A"), (0.75, -0.45, AB, INK, "A B")):
   f += self._mx(x + dx + 0.22, y, m, c, 0.15) + [self._sym(y, s, c, 16, x=x + dx - 0.42, w=0.5)]
  return self._page(f, [("X   =   A v   =   ( y , 0 )", ACCENT_A), ("Y   =   B v   =   ( 0 , x )", ACCENT_B), ("[ X , Y ]   =   ( B A − A B ) v", WARN)],
   ("相減就是 ( − x , y )", "the difference is ( − x , y )"),
   ("例 3：兩個場都是線性的，括號也是線性的，它的矩陣是 BA 減 AB。我們的例子正好是這一種",
    "Example 3: both fields are linear, and so is the bracket, with matrix B A minus A B. Our running pair is of this kind",
    "矩陣乘法不能交換，在這裡變成看得見的東西。要注意順序：不是 AB 減 BA",
    "that matrices do not commute becomes something visible here. Mind the order: it is not A B minus B A"),
   grid=(("v", "B A v", "A B v", "[ X , Y ]"), tab([(vec(p), vec(mat(BA, p)), vec(mat(AB, p)), vec(BR(p))) for p in PTS])))

 def _b7(self):
  x = FIG[0]; f = [self._sbox(x - 1.2, 0.0, "f", INK, w=0.55), self._sbox(x, 0.55, "D ₍ Y ₎ f", ACCENT_B, w=0.8), self._sbox(x, -0.55, "D ₍ X ₎ f", ACCENT_A, w=0.8), self._sbox(x + 1.2, 0.55, "D ₍ X ₎ D ₍ Y ₎ f", ACCENT_A, w=0.98), self._sbox(x + 1.2, -0.55, "D ₍ Y ₎ D ₍ X ₎ f", ACCENT_B, w=0.98)]
  for s, a, b in ((1, ACCENT_B, ACCENT_A), (-1, ACCENT_A, ACCENT_B)): f += self._arrow((x - 0.88, 0.12 * s), (x - 0.45, 0.42 * s), a) + self._arrow((x + 0.43, 0.55 * s), (x + 0.69, 0.55 * s), b, g=0.08)
  return self._page(f, [("X   =   ( y , 0 )", ACCENT_A), ("Y   =   ( 0 , x )", ACCENT_B), ("p   =   ( 2 , 1 )", INK)],
   ("第二欄 − 第三欄 = 第四欄", "second − third = fourth"),
   ("對函數先沿 Y 微分再沿 X 微分，和倒過來做，會差一點。差的部分，正是沿著括號微分",
    "differentiate a function along Y and then X, or in the other order: the difference is the derivative along the bracket",
    "兩邊的二階導數互相抵銷，只剩一階。書上推導的中間一行，有一個負號應該是正號",
    "the second derivatives cancel and only first ones remain. In the book's derivation one minus sign should be a plus"),
   grid=(("f", "D ₍ X ₎ D ₍ Y ₎ f", "D ₍ Y ₎ D ₍ X ₎ f", "D ₍ [X,Y] ₎ f"), tab([(s, frac(a), frac(b), frac(c)) for s, a, b, c in FUN])))

 def _b8(self):
  p, a, b, c = LEI[1]
  w = self._fig(-4.6, -0.5, 0.8, 4.4); f = [self._seg(w, (-4.6, 0), (0.8, 0), DIM, 1.5), self._seg(w, (0, -0.5), (0, 4.4), DIM, 1.5)] + self._vec(w, (0, 0), a, ACCENT_B, 2.8) + self._vec(w, a, b, WARN, 2.8) + self._vec(w, (0, 0), c, ACCENT_A, 3.0) + [self._top("p   =   ( 2 , 1 )", INK, w=1.2)]
  return self._page(f, [("f   =   x", INK), ("f [ X , Y ]", ACCENT_B), ("( D ₍ X ₎ f )  Y", WARN), ("[ X , f Y ]", ACCENT_A)],
   ("乘上函數，會多出一項", "multiplying by a function adds a term"),
   ("括號對 Y 是線性的，因為它是微分；再由反對稱，對 X 也是線性的。但係數只能是常數",
    "the bracket is linear in Y, being a derivative, and by antisymmetry in X as well, but only for constant coefficients",
    "係數換成函數 f，就要多一項 f 的導數，跟乘積的微分一樣。這條規則是我們補的",
    "if the coefficient is a function f, its derivative adds one more term, as in the product rule (this rule is our addition)"),
   grid=(("p", "f [ X , Y ]", "( D ₍ X ₎ f ) Y", "[ X , f Y ]"), tab([(vec(p), vec(a), vec(b), vec(c)) for p, a, b, c in LEI])))

 def _b9(self):
  a, b = self._two(((-1.7, -1.9), (1.7, 2.6)), ((-1.7, -1.9), (1.7, 2.6))); f = []
  g = [(x, y) for x in (-1, 0, 1) for y in (-0.6, 0.7, 1.7)]; inv = lambda p: (p[0], p[1] - p[0] ** 2)
  xs = [-1.4 + 2.8 * k / 40 for k in range(41)]
  for y in (-0.6, 0.7, 1.7): f += [self._path(a, [(x, y - x * x) for x in xs if y - x * x > -1.9], DIM, 1.5), self._seg(b, (-1.4, y), (1.4, y), DIM, 1.5)]
  f += self._field(b, BR, g, ACCENT_B, 0.36) + self._field(a, lambda p: (-p[0], p[1] + 3 * p[0] ** 2), [inv(p) for p in g], ACCENT_A, 0.36) + self._tags("ψ * [ X , Y ]", ACCENT_A, "[ X , Y ]", ACCENT_B)
  return self._page(f, [("ψ ( x , y )   =   ( x , y + x ² )", INK), ("ψ * [ X , Y ]", ACCENT_A), ("=   ( − x , y + 3 x ² )", ACCENT_A)],
   ("兩種順序，結果相同", "either order gives the same"),
   ("微分同胚把整個結構搬過去：兩個場先拉回來再取括號，跟先取括號再拉回來，完全相同",
    "a diffeomorphism carries the whole structure: pull both fields back and take the bracket, or bracket first and pull back",
    "證明很短：把定義裡的流也一起拉回來，就是上一集 (6.6) 的那個流。所以括號不靠座標",
    "the proof is short: pull back the flow in the definition too, which is the flow of (6.6). So the bracket needs no coordinates"),
   grid=(("p", "ψ * [ X , Y ]", "[ ψ * X , ψ * Y ]"), tab([(vec(p), vec(a), vec(b)) for p, a, b in NAT])), w=1.7)

 def _b10(self):
  v = [tuple(map(float, u)) for _, u in JAC]; q = [(0.0, 0.0)]
  for u in v: q.append((q[-1][0] + u[0], q[-1][1] + u[1]))
  xs, ys = [p[0] for p in q], [p[1] for p in q]; w = self._fig(min(xs) - 0.2, min(ys) - 0.2, max(xs) + 0.2, max(ys) + 0.2, h=1.6); f = []
  for k, c in enumerate((ACCENT_A, ACCENT_B, WARN)): f += self._arrow(self._pt(w, *q[k]), self._pt(w, *q[k + 1]), c, 3.0, 0.12)
  return self._page(f, [("X   =   ( y , 0 )", INK), ("Y   =   ( 0 , x )", INK), ("Z   =   ( 1 , x y )", INK)],
   ("三個向量首尾相接，剛好閉合", "head to tail, the three close up"),
   ("沿著 X 微分一個括號，等於先微分前面、再微分後面，像乘積的規則，這是 (6.15)",
    "differentiating a bracket along X differentiates each entry in turn, as in the product rule: this is (6.15)",
    "用反對稱改寫，就是三個一組、加起來是零。下一集，把向量場換成它的對偶：線性微分形式",
    "rewritten by antisymmetry, three terms add up to zero. Next, the dual of vector fields: linear differential forms"),
   grid=(("", "p   =   ( 1 , 2 )"), [((s, vec(u)), c) for (s, u), c in zip(JAC, (ACCENT_A, ACCENT_B, WARN))] + [(("Σ", "( 0 , 0 )"), INK)]), w=2.3)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE113ZH, AdvCalcE113EN = make(AdvCalcE113Base, "113", prefix="AdvCalcE")

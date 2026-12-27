"""advcalc E115 -- chapter 9, section 8 (book pp. 393 middle - 396).

Coordinate functions (8.1), (8.2), the fields d/dx^i (8.3)-(8.6), the forms dx^i
(8.7)-(8.10), df (8.11), the transition law (8.12), the short notation, and maps
in coordinates (8.13)-(8.15). Exercises 8.1-8.7 are not touched.

Ours: the second chart (u, v) = (x, y - x^2), the surface (s, t, s t), all numbers.
"""
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX, along, jac, lie, scale
from manim_lessons.lessons.advcalc.panel import FIG, frac, mat, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

V = lambda *a: tuple(Q(x) for x in a)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
tr = lambda m: tuple(zip(*m))
grad = lambda f: (lambda p: (along(f, p, (1, 0)), along(f, p, (0, 1))))

# ── the two charts of the episode, alpha = (x, y) and beta = (u, v) ──
B = lambda p: (p[0], p[1] - p[0] ** 2)
Bi = lambda q: (q[0], q[1] + q[0] ** 2)
PTS = [V(0, 1), V(1, 2), V(2, 1), V(-1, 3)]
assert all(Bi(B(p)) == p for p in PTS) and jac(B, V(1, 2)) == ((1, 0), (-2, 1))

# ── beat 1: one function, two expressions ───────────────────────────
FUN = [("x", lambda p: p[0], "u", lambda q: q[0]), ("y", lambda p: p[1], "v + u ²", lambda q: q[1] + q[0] ** 2),
       ("y − x ²", lambda p: p[1] - p[0] ** 2, "v", lambda q: q[1]), ("x y", lambda p: p[0] * p[1], "u v + u ³", lambda q: q[0] * q[1] + q[0] ** 3)]
assert all(f(p) == g(B(p)) for _, f, _, g in FUN for p in PTS)

# ── beat 2: d/du in the alpha chart is (1, 2x) ──────────────────────
DU, DV = lambda p: (Q(1), 2 * p[0]), lambda p: (Q(0), Q(1))
assert all(along(Bi, B(p), (1, 0)) == DU(p) and along(Bi, B(p), (0, 1)) == DV(p) for p in PTS)

# ── beats 3, 4: X = (-y, x) and D_X f ───────────────────────────────
X = lambda p: (-p[1], p[0])
XB = lambda p: mat(jac(B, p), X(p))
assert all(XB(p) == (-p[1], p[0] + 2 * p[0] * p[1]) and add(scale(XB(p)[0], DU(p)), scale(XB(p)[1], DV(p))) == X(p) for p in PTS)
xy, xyb = FUN[3][1], FUN[3][3]
OPR = []
for p in PTS:
 a = tuple(m * n for m, n in zip(X(p), grad(xy)(p))); b = tuple(m * n for m, n in zip(XB(p), grad(xyb)(B(p))))
 assert sum(a) == sum(b) == lie(X, xy)(p) == p[0] ** 2 - p[1] ** 2; OPR.append((p, a, b, sum(a)))

# ── beat 5: every field against every form at (1, 2) ────────────────
P = V(1, 2)
FLD = [("∂ / ∂ x", V(1, 0)), ("∂ / ∂ y", V(0, 1)), ("∂ / ∂ u", DU(P)), ("∂ / ∂ v", DV(P))]
FRM = [V(1, 0), V(0, 1), V(1, 0), V(-2, 1)]
PAIR = [(s, [dot(a, l) for l in FRM]) for s, a in FLD]
assert [r for _, r in PAIR] == [[1, 0, 1, -2], [0, 1, 0, 1], [1, 2, 1, 0], [0, 1, 0, 1]]

# ── beat 6: df against the true change, f = x y at (1, 2) ───────────
STEP = []
for h in (V(Q(1, 10), 0), V(0, Q(1, 10)), V(Q(1, 10), Q(1, 10)), V(Q(1, 100), Q(1, 100))):
 d, e = dot(grad(xy)(P), h), xy(add(P, h)) - xy(P); assert e - d == h[0] * h[1]; STEP.append((h, e, d))

# ── beat 7: (8.12), coefficients of forms at (1, 2), u = v = 1 ──────
J = jac(B, P); LAW = [(s, b, mat(tr(J), b)) for s, b in (("d u", V(1, 0)), ("d v", V(0, 1)), ("d u + d v", V(1, 1)), ("2 d u + d v", V(2, 1)))]
assert B(P) == (1, 1) and [a for *_, a in LAW] == [(1, 0), (-2, 1), (-1, 1), (0, 1)]

# ── beats 9, 10: the surface (s, t, s t) ────────────────────────────
S3 = lambda p: (p[0], p[1], p[0] * p[1])
P9 = V(2, 1); J9 = tr((along(S3, P9, (1, 0)), along(S3, P9, (0, 1)))); assert J9 == ((1, 0), (0, 1), (1, 2))
PUL = [(a, b, w(S3(P9)), mat(tr(J9), w(S3(P9)))) for a, b, w in (("d z", "t d s + s d t", lambda y: V(0, 0, 1)), ("x d y", "s d t", lambda y: (0, y[0], 0)), ("z d x", "s t d s", lambda y: (y[2], 0, 0)), ("x d x + y d y", "s d s + t d t", lambda y: (y[0], y[1], 0)))]
assert [c for *_, c in PUL] == [(1, 2), (0, 2), (2, 0), (2, 1)]
PUSH = [(p, along(S3, p, (1, 0)), along(S3, p, (0, 1))) for p in (V(0, 0), V(1, 0), V(1, 1), V(2, 1))]
assert all(a == (1, 0, p[1]) and b == (0, 1, p[0]) for p, a, b in PUSH)


class AdvCalcE115Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 115

 MODE_LABEL = {
  0: {"zh": "(8.1)：座標本身就是函數", "en": "(8.1): coordinates are functions"},
  1: {"zh": "(8.2)：同一個函數，兩種寫法", "en": "(8.2): one function, two expressions"},
  2: {"zh": "(8.3)：座標給出的向量場", "en": "(8.3): the fields that coordinates give"},
  3: {"zh": "(8.4)、(8.5)：任何場都是它們的組合", "en": "(8.4), (8.5): every field is a combination"},
  4: {"zh": "(8.6)：向量場是微分算子", "en": "(8.6): a field as a differential operator"},
  5: {"zh": "(8.7)、(8.8)：對偶的一組", "en": "(8.7), (8.8): the dual family"},
  6: {"zh": "(8.9) 到 (8.11)：形式與 df", "en": "(8.9) to (8.11): forms and d f"},
  7: {"zh": "(8.12)：代進去，就換好了", "en": "(8.12): substitute, and it is done"},
  8: {"zh": "把下標藏起來", "en": "hiding the subscripts"},
  9: {"zh": "(8.13)、(8.14)：拉回就是代入", "en": "(8.13), (8.14): pulling back is substituting"},
  10: {"zh": "(8.15)：切映射送出什麼", "en": "(8.15): what the tangent map sends"},
 }

 def _par(self, w, cs, x0, x1, y0, y1, col, sw=1.6, sg=1):
  """The curves y = c + sg x^2 clipped to the box."""
  out = []
  for c in cs:
   for lo, hi in ((x0, 0), (0, x1)):
    q = [(x, c + sg * x * x) for x in [lo + (hi - lo) * k / 60 for k in range(61)] if y0 <= c + sg * x * x <= y1]
    if len(q) > 1: out.append(self._path(w, q, col, sw))
  return out

 def _b0(self):
  bx = ((-1.6, -0.6), (1.9, 2.6)); a, b = self._two(bx, bx); f = []
  for x in (-1.5, -1, -0.5, 0, 0.5, 1, 1.5):
   f += [self._seg(w, (x, -0.6), (x, 2.6), DIM, 1.3) for w in (a, b)]
  f += [self._seg(a, (-1.6, y), (1.9, y), ACCENT_B, 1.5) for y in (-0.5, 0, 0.5, 1, 1.5, 2, 2.5)] + self._par(b, (-2, -1, 0, 1, 2), -1.6, 1.9, -0.6, 2.6, ACCENT_A, 1.7)
  f += [self._dot(self._pt(a, 1, 2), WARN, 0.065), self._dot(self._pt(b, 1, 2), WARN, 0.065)] + self._tags("( x , y )", ACCENT_B, "( u , v )", ACCENT_A)
  return self._page(f, [("u   =   x", ACCENT_A), ("v   =   y  −  x ²", ACCENT_A), ("α ( p )   =   ( 1 , 2 )", WARN), ("β ( p )   =   ( 1 , 1 )", WARN)],
   ("同一點，兩組座標", "the same point, two sets of coordinates"),
   ("從這裡起，流形都是有限維的。座標卡把一點送到一串數，第 i 個數隨著點改變，所以它是一個函數",
    "from here on manifolds are finite dimensional. A chart sends a point to a list of numbers; the i-th one is a function of the point",
    "這一集全程用同樣兩張卡：普通的 x、y，以及把拋物線拉直的 u、v。第二張卡是我們取的",
    "the whole episode uses these two charts: the usual x, y, and u, v, which straighten parabolas (our choice)"),
   grid=(("α ( p )   =   ( x , y )", "β ( p )   =   ( u , v )"), [((vec(p), vec(B(p))), WARN if p == P else ACCENT_B) for p in PTS]), w=2.2)

 def _b1(self):
  a, b = self._two(((-1.5, -0.6), (1.5, 2.4)), ((-1.5, -1.5), (1.5, 1.5))); f = [self._seg(a, (-1.5, c), (1.5, c), ACCENT_A, 1.9) for c in (-0.5, 0, 0.5, 1, 1.5, 2)]
  f += self._par(b, (-0.5, 0, 0.5, 1, 1.5), -1.5, 1.5, -1.5, 1.5, ACCENT_A, 1.9, -1) + self._cross(a, -1.5, 1.5, -0.6, 2.4) + self._cross(b, -1.5, 1.5, -1.5, 1.5)
  f += self._tags("( x , y )", ACCENT_B, "( u , v )", ACCENT_B)
  return self._page(f, [("f   =   y", INK), ("f ₍ α ₎   =   y", ACCENT_A), ("f ₍ β ₎   =   v + u ²", ACCENT_A)],
   ("值一樣，式子不一樣", "the same values, different formulas"),
   ("有了座標，函數就能寫成式子。式子跟著卡變，函數沒有變：每一點的值都一樣",
    "with coordinates a function becomes a formula. The formula depends on the chart, the function does not: its values agree",
    "左圖是 y 的等高線，在第一張卡上是水平線，在第二張卡上是拋物線。右表每一列都是同一個函數",
    "the level curves of y are level lines in the first chart and parabolas in the second; each row is a single function"),
   grid=(("f", "f ₍ α ₎", "f ₍ β ₎", "f ( p )"), tab([(s, s, t, frac(g(P))) for s, g, t, _ in FUN])))

 def _b2(self):
  bx = ((-1.6, -0.7), (2.0, 2.9)); a, b = self._two(bx, bx); g = [(x, y) for x in (-1, 0, 1) for y in (0, 1)]
  f = self._par(b, (-1, 0, 1, 2), -1.6, 2.0, -0.7, 2.9, DIM, 1.2) + [self._seg(a, (-1.6, y), (2.0, y), DIM, 1.2) for y in (0, 1, 2)]
  f += self._field(a, lambda p: (1, 0), g, ACCENT_B, 0.62) + self._field(b, lambda p: (1, 2 * p[0]), [(x, x * x + c) for x in (-1, 0, 1) for c in (0, 1)], ACCENT_A, 0.40)
  f += self._tags("∂ / ∂ x", ACCENT_B, "∂ / ∂ u", ACCENT_A)
  return self._page(f, [("u   =   x", INK), ("∂ / ∂ u   ≠   ∂ / ∂ x", WARN), ("∂ / ∂ v   =   ∂ / ∂ y", INK)],
   ("都寫成 ( x , y ) 的分量", "all in components of ( x , y )"),
   ("每張卡給出 n 個向量場：只讓第 i 個座標增加，其他座標不動。在自己的卡上，它就是常數的單位向量",
    "a chart gives n vector fields: let the i-th coordinate grow and hold the others still. In its own chart it is a constant unit vector",
    "小心：u 和 x 是同一個函數，兩個場卻不同。不動的是 v 還是 y，走的方向就不一樣",
    "beware: u and x are the same function, yet the two fields differ. It matters whether v or y is being held still"),
   grid=(("p", "∂ / ∂ x", "∂ / ∂ u", "∂ / ∂ v"), tab([(vec(p), "( 1 , 0 )", vec(DU(p)), vec(DV(p))) for p in PTS])))

 def _b3(self):
  p = (0.0, 0.0)
  a = self._win([((-2.3, -0.5), (0.5, 1.6))], LX, FIG[1], 1.45, 1.45); b = self._win([((-2.3, -4.3), (0.6, 1.3))], RX, FIG[1], 1.45, 1.55)
  f = self._vec(a, p, (-2, 0), ACCENT_B, 2.4, 0.09) + self._vec(a, (-2, 0), (0, 1), ACCENT_B, 2.4, 0.09) + self._vec(a, p, (-2, 1), WARN, 3.0)
  f += self._vec(b, p, (-2, -4), ACCENT_A, 2.4, 0.09) + self._vec(b, (-2, -4), (0, 5), ACCENT_A, 2.4, 0.09) + self._vec(b, p, (-2, 1), WARN, 3.0) + self._tags("α", ACCENT_B, "β", ACCENT_A, w=0.5)
  return self._page(f, [("X   =   − y  ∂ / ∂ x", ACCENT_B), ("+  x  ∂ / ∂ y", ACCENT_B), ("X   =   − y  ∂ / ∂ u", ACCENT_A), ("+  ( x + 2 x y )  ∂ / ∂ v", ACCENT_A)],
   ("同一個向量，兩種拆法", "one vector, taken apart in two ways"),
   ("n 個場在每一點都是切空間的基底，所以任何向量場都是它們的組合，係數是函數",
    "at each point the n fields are a basis of the tangent space, so any vector field is a combination of them with functions as coefficients",
    "紅色是同一個切向量。左邊沿著 x、y 的方向拆，右邊沿著 u、v 的方向拆，係數就不同",
    "red is one tangent vector, split on the left along the x and y directions and on the right along u and v, with other coefficients"),
   grid=(("p", "( X ¹ , X ² ) ₍ α ₎", "( X ¹ , X ² ) ₍ β ₎"), [((vec(p), vec(X(p)), vec(XB(p))), WARN if p == P else ACCENT_B) for p in PTS]), w=1.7)

 def _b4(self):
  x = FIG[0]; f = [self._sbox(x, 0.62, "X", INK, w=0.7, h=0.42), self._sbox(x - 0.85, -0.10, "− y ,  x", ACCENT_B, w=1.45, h=0.42), self._sbox(x + 0.85, -0.10, "− y ,  x + 2 x y", ACCENT_A, w=1.45, h=0.42), self._sbox(x, -0.72, "D ₍ X ₎ f", WARN, w=1.0, h=0.42)]
  f += self._arrow((x - 0.38, 0.55), (x - 0.85, 0.14), ACCENT_B) + self._arrow((x + 0.38, 0.55), (x + 0.85, 0.14), ACCENT_A) + self._arrow((x - 0.85, -0.34), (x - 0.54, -0.62), ACCENT_B) + self._arrow((x + 0.85, -0.34), (x + 0.54, -0.62), ACCENT_A)
  return self._page(f, [("f   =   x y   =   u v + u ³", INK), ("X   =   ( − y , x )", INK), ("D ₍ X ₎ f   =   x ² − y ²", WARN)],
   ("各項不同，加起來相同", "the terms differ, the sums agree"),
   ("這個寫法讓向量場變成一個算子：係數乘上偏導數，加起來，就是 f 沿著 X 的 Lie 導數",
    "written this way a field is an operator: coefficients times partial derivatives, added up, give the Lie derivative of f along X",
    "中間兩欄是兩張卡上各自的兩項。兩張卡的係數不同，偏導數也不同，總和卻一定相同",
    "the middle columns hold the two terms in each chart. Coefficients and partial derivatives both differ, yet the sums must agree"),
   grid=(("p", "α", "β", "D ₍ X ₎ f"), tab([(vec(p), "  ,  ".join(map(frac, a)), "  ,  ".join(map(frac, b)), frac(c)) for p, a, b, c in OPR])))

 def _b5(self):
  bx = ((-0.2, 0.4), (3.0, 4.6)); w = self._win([bx], FIG[0], FIG[1], 3.2, 1.75); f = []
  for u in (0, 1, 2): f.append(self._seg(w, (u, 0.4), (u, 4.6), DIM, 1.5))
  for c in (0, 1, 2, 3):
   q = [(x, c + x * x) for x in [-0.2 + 2.5 * k / 60 for k in range(61)] if 0.4 <= c + x * x <= 4.6]; f.append(self._path(w, q, ACCENT_B, 1.5))
  f += self._vec(w, (1, 2), (1, 2), ACCENT_A, 3.0) + self._vec(w, (1, 2), (0, 1), WARN, 3.0) + [self._dot(self._pt(w, 1, 2), INK, 0.06)]
  return self._page(f, [("∂ / ∂ u   =   ( 1 , 2 )", ACCENT_A), ("∂ / ∂ v   =   ( 0 , 1 )", WARN), ("d u   =   d x", ACCENT_B), ("d v   =   d y  −  2 x d x", ACCENT_B)],
   ("左上與右下：對角線是 1，其他是 0", "upper left and lower right: 1 on the diagonal, 0 off it"),
   ("座標是函數，所以可以微分，得到 n 個形式。它們和同一張卡的 n 個場剛好對偶",
    "coordinates are functions, so they have differentials, n forms that are exactly dual to the n fields of the same chart",
    "混用兩張卡就不對偶了。這裡 du 等於 dx，但 ∂/∂u 不等於 ∂/∂x：形式只看自己的座標，場要看整組",
    "mix the charts and duality fails. Here d u equals d x, but ∂ / ∂ u is not ∂ / ∂ x: a form needs one coordinate, a field needs them all"),
   grid=(("p = ( 1 , 2 )", "d x", "d y", "d u", "d v"), [((s, *map(frac, r)), ACCENT_B if k < 2 else ACCENT_A) for k, (s, r) in enumerate(PAIR)]), xs=(1.55, 2.80, 3.70, 4.60, 5.50), w=1.3)

 def _b6(self):
  bx = ((0.75, 1.6), (2.25, 3.0)); w = self._fig(*bx[0], *bx[1]); f = []
  for c in (1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5):
   q = [(x, c / x) for x in [0.4 + 2.2 * k / 160 for k in range(161)] if 0.4 <= x <= 2.6 and 1.6 <= c / x <= 3.0]
   if len(q) > 1: f.append(self._path(w, q, DIM if c != 2 else ACCENT_B, 1.3 if c != 2 else 2.2))
  f += self._vec(w, (1, 2), (0.6, 0), ACCENT_A, 3.0) + self._vec(w, (1.6, 2), (0, 0.6), WARN, 3.0) + [self._dot(self._pt(w, 1, 2), INK, 0.06)]
  return self._page(f, [("f   =   x y", ACCENT_B), ("p   =   ( 1 , 2 )", INK), ("d f   =   2 d x  +  d y", INK)],
   ("差多少？剛好是 h k", "off by exactly h k"),
   ("任何形式都是 dx 們的組合。如果是 df，係數就是偏導數：先走 x 方向，再走 y 方向，兩份加起來",
    "every form is a combination of the d x's. For d f the coefficients are the partial derivatives: a step in x plus a step in y",
    "書上 (8.11) 第一項分母的上標印成 i，應該是 1；(8.11′) 最後一項印成 j，應該是 n",
    "in the book, the first denominator of (8.11) prints the index i where 1 is meant, and the last term of (8.11′) prints j for n"),
   grid=(("( h , k )", "Δ f", "d f   =   2 h + k"), tab([("( " + " , ".join(f"{float(c):g}" for c in h) + " )", f"{float(e):g}", f"{float(d):g}") for h, e, d in STEP])), w=1.9)

 def _b7(self):
  x = FIG[0]; f = [self._sbox(x, 0.62, "a  d u  +  b  d v", ACCENT_A, w=2.3, h=0.44), self._sbox(x, -0.02, "a  d x  +  b ( d y − 2 x d x )", INK, w=2.9, h=0.44), self._sbox(x, -0.66, "( a − 2 x b )  d x  +  b  d y", ACCENT_B, w=2.9, h=0.44)]
  f += self._arrow((x, 0.38), (x, 0.23), DIM, 2.2, 0.08) + self._arrow((x, -0.26), (x, -0.41), DIM, 2.2, 0.08)
  return self._page(f, [("d u   =   d x", ACCENT_A), ("d v   =   − 2 x d x  +  d y", ACCENT_A), ("J   =   ( 1 , 0 ;  − 2 x , 1 )", INK)],
   ("第三欄 = J 的轉置 × 第二欄", "third = transpose of J × second"),
   ("把 (8.11) 用在新座標上，就得到 (8.12)。要換卡，把 du、dv 代掉再整理，不必記公式",
    "apply (8.11) to the new coordinates and you have (8.12). To change charts, replace d u and d v and collect; no formula to remember",
    "收集係數，剛好是 Jacobi 矩陣的轉置，也就是上一集的 (7.4)。右表在 ( x , y ) = ( 1 , 2 )",
    "collecting terms produces the transpose of the Jacobian matrix, which is (7.4) of the last episode. The table is at ( 1 , 2 )"),
   grid=(("ω", "( a , b ) ₍ β ₎", "( a , b ) ₍ α ₎"), tab([(s, vec(b), vec(a)) for s, b, a in LAW])), w=1.7)

 def _b8(self):
  x = FIG[0]; f = [self._ring(x - 0.42, 0.12, 0.62, ACCENT_B), self._ring(x + 0.42, 0.12, 0.62, ACCENT_A), self._sym(0.12, "U", ACCENT_B, 17, x=x - 0.72, w=0.4), self._sym(0.12, "W", ACCENT_A, 17, x=x + 0.72, w=0.4)]
  f += self._arrow((x - 0.95, -0.40), (x - 1.25, -0.68), ACCENT_B) + self._arrow((x + 0.95, -0.40), (x + 1.25, -0.68), ACCENT_A) + [self._sym(-0.52, "α", ACCENT_B, 16, x=x - 1.36, w=0.3), self._sym(-0.52, "β", ACCENT_A, 16, x=x + 1.36, w=0.3)]
  return self._page(f, [("X   =   Σ  X ᶦ  ∂ / ∂ x ᶦ", ACCENT_B), ("ω   =   Σ  a ₍ i ₎  d x ᶦ", ACCENT_A), ("d y ᶦ   =", INK), ("Σ  ( ∂ y ᶦ / ∂ x ʲ )  d x ʲ", INK)],
   ("字母換了，就知道換了卡", "a new letter means a new chart"),
   ("卡的名字掛在每個下標上太擠，所以書上約定：第一張卡用 x，第二張用 y，第三張用 z",
    "a chart's name on every subscript is clutter, so the book agrees: x for the first chart, y for the second, z for the third",
    "場的係數，編號寫在上面；形式的係數，編號寫在下面。看位置就知道換卡時往哪個方向乘",
    "coefficients of fields carry the index above, those of forms below, and the position tells which way they change"),
   grid=(("", "α", "β"), [(("x ₍ α ₎ ᶦ ,  x ₍ β ₎ ᶦ", "x ᶦ", "y ᶦ"), INK), (("X ₍ α ₎ ᶦ ,  X ₍ β ₎ ᶦ", "X ᶦ", "Y ᶦ"), ACCENT_B), (("a ₍ iα ₎ ,  a ₍ iβ ₎", "a ₍ i ₎", "b ₍ i ₎"), ACCENT_A)]), xs=(2.0, 3.9, 5.3), w=1.8)

 def _b9(self):
  f = self._saddle(ACCENT_B)
  return self._page(f, [("ψ ( s , t )   =   ( s , t , s t )", ACCENT_B), ("ψ * ω   =   Σ  a ₍ i ₎  d y ᶦ", INK)],
   ("最後一欄在 ( s , t ) = ( 2 , 1 )", "last column at ( s , t ) = ( 2 , 1 )"),
   ("映射在座標裡就是 n 個 m 變數的函數。函數拉回來是代入，形式拉回來也是代入，再把微分展開",
    "in coordinates a map is n functions of m variables. A function is pulled back by substituting, and so is a form, then expand",
    "例子把平面送到空間裡的一張曲面。dz 變成 d ( s t )，照乘積的規則展開就好",
    "our example sends the plane onto a surface in space: d z turns into d ( s t ), and the product rule does the rest"),
   grid=(("ω", "ψ * ω", "( ψ * ω ) ( 2 , 1 )"), tab([(a, b, vec(c)) for a, b, _, c in PUL])), w=1.75)

 def _b10(self):
  f = self._saddle(ACCENT_B, (((0.7, 0, 0.28), ACCENT_A), ((0, 0.7, 0.28), WARN)))
  return self._page(f, [("ψ ₍ * ₎ ( ∂ / ∂ s )", ACCENT_A), ("=   ∂ / ∂ x  +  t  ∂ / ∂ z", ACCENT_A), ("ψ ₍ * ₎ ( ∂ / ∂ t )", WARN), ("=   ∂ / ∂ y  +  s  ∂ / ∂ z", WARN)],
   ("Jacobi 矩陣的兩個直行", "the two columns of the Jacobian matrix"),
   ("切映射把座標場送到對面，係數是 Jacobi 矩陣的一個直行。這樣，前面幾節都能直接計算了",
    "the tangent map sends a coordinate field to a combination read off a column of the Jacobian matrix. Now everything can be computed",
    "左圖是曲面上的兩個切向量。它們有多長、夾角多大？還沒有定義，下一集加上這件東西",
    "two tangent vectors of the surface. How long are they, and at what angle? Nothing defines that yet; the next episode does"),
   grid=(("( s , t )", "ψ ₍ * ₎ ( ∂ / ∂ s )", "ψ ₍ * ₎ ( ∂ / ∂ t )"), tab([(vec(p), vec(a), vec(b)) for p, a, b in PUSH])), w=1.7)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE115ZH, AdvCalcE115EN = make(AdvCalcE115Base, "115", prefix="AdvCalcE")

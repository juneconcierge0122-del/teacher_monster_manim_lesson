"""advcalc E123 -- chapter 10, section 5 (book pp. 416 middle - 419 middle).

Pullback of a density, (5.1) - (5.3), and its derivative along a flow,
Proposition 5.2, which the book then calls the divergence.

Ours: the map ( x ^ 2 , x y ), the flow ( e^t x , e^(t/2) y ), every density,
chart and number. On page 416 the formula (5.2) lacks the index beta on its
last rho; beat 2 says so.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, det2, frac, mat, ms, mul, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
def m2(m): return "( " + " ;  ".join(" , ".join(frac(v).replace(" ", "") for v in r) for r in m) + " )"
def integ(f, a, b, n=400):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))

# ── beats 0 - 3: F ( x , y ) = ( x ^ 2 , x y ) on x > 0, rho = w1 |dw1 dw2| ──
F = lambda x, y: (x * x, x * y)
J = lambda x, y: ((2 * x, 0), (y, x))
PTS = [(Q(1), Q(1)), (Q(1), Q(0)), (Q(2), Q(1)), (Q(3, 2), Q(1))]
PB = [(p, J(*p), abs(det2(J(*p))), F(*p)[0]) for p in PTS]
assert all(d == 2 * x * x and d * r == 2 * x ** 4 for (x, y), _, d, r in PB)
def ev(A, p=(Q(1), Q(1))):
 """(5.1) for the columns of A at p, straight from the definition."""
 return F(*p)[0] * abs(det2(mul(J(*p), A)))
AS = [((1, 0), (0, 1)), ((1, 1), (0, 1)), ((2, 0), (1, 1)), ((0, 1), (1, 0)), ((1, 2), (2, 1))]
AV = [(A, abs(det2(A)), ev(A)) for A in AS]; assert all(v == d * ev(AS[0]) for _, d, v in AV) and ev(AS[0]) == 2
# integrals over A = [1,2] x [0,1] and over its image { 1 < w1 < 4 , 0 < w2 < sqrt w1 }
INT = [("1", lambda a, b: 1, Q(14, 3)), ("w ₁", lambda a, b: a, Q(62, 5)), ("w ₂", lambda a, b: b, Q(15, 4))]
for _, r, v in INT:
 up = integ(lambda x: integ(lambda y: r(*F(x, y)) * 2 * x * x, 0, 1, 20), 1, 2)
 dn = integ(lambda a: integ(lambda b: r(a, b), 0, math.sqrt(a), 20), 1, 4)
 assert abs(up - v) < 1e-7 and abs(dn - v) < 1e-7

# ── beats 4 - 6, 9: flow ( e^t x , e^(t/2) y ), rho = 1 + y ^ 2 ─────
def pull(t, x, y): return (1 + math.exp(t) * y * y) * math.exp(1.5 * t)
def deriv(f, h=1e-4): return (f(-2 * h) - 8 * f(-h) + 8 * f(h) - f(2 * h)) / (12 * h)
DIV = lambda x, y: y * y + Q(3, 2) * (1 + y * y)
YS = [Q(0), Q(1), Q(2), Q(3)]
assert all(abs(deriv(lambda t: pull(t, 1, float(y))) - float(DIV(1, y))) < 1e-8 for y in YS)
MASS = lambda t: math.exp(1.5 * t) + math.exp(2.5 * t) / 3     # over the moved box
assert all(abs(MASS(t) - integ(lambda y: integ(lambda x: 1 + y * y, math.exp(t), 2 * math.exp(t), 20), 0, math.exp(t / 2))) < 1e-9 for t in (0, 0.1, 0.5))
assert abs(deriv(MASS) - 7 / 3) < 1e-8 and abs(integ(lambda y: float(DIV(1, Q(y))), 0, 1, 20) - 7 / 3) < 1e-9

# ── beat 5: ( det ( I + t B ) - 1 ) / t = tr B + t det B ────────────
BS = [((1, 0), (0, 2)), ((1, 5), (3, 2)), ((0, -1), (1, 0)), ((1, 4), (2, -1))]
DT = lambda B, t: (det2(((1 + t * B[0][0], t * B[0][1]), (t * B[1][0], 1 + t * B[1][1]))) - 1) / t
assert all(DT(B, t) == B[0][0] + B[1][1] + t * det2(B) for B in BS for t in (Q(1, 10), Q(1, 1000)))


class AdvCalcE123Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 123

 MODE_LABEL = {
  0: {"zh": "(5.1)：把密度拉回來", "en": "(5.1): pulling a density back"},
  1: {"zh": "拉回來的還是密度", "en": "the pullback is a density"},
  2: {"zh": "(5.2)：在座標卡上怎麼算", "en": "(5.2): computing it in charts"},
  3: {"zh": "命題 5.1：積分不變", "en": "Proposition 5.1: the same integral"},
  4: {"zh": "跟著流動拉回", "en": "pulling back along a flow"},
  5: {"zh": "行列式的導數是跡", "en": "the derivative of det is the trace"},
  6: {"zh": "命題 5.2：密度的 Lie 導數", "en": "Proposition 5.2: the Lie derivative"},
  7: {"zh": "它又叫散度", "en": "also called the divergence"},
  8: {"zh": "每張卡算的是同一個密度", "en": "one density in every chart"},
  9: {"zh": "移動的區域", "en": "a moving region"},
  10: {"zh": "多出來的都在邊上", "en": "the change sits at the edge"},
 }

 def _maps(self, cell=None):
  """The box [1,2] x [0,1] and its image, with matching grid lines."""
  w, v = self._two(((0, 0), (2.2, 2.2)), ((0, 0), (4.4, 2.4))); f = self._cross(w, 0, 2.2, 0, 2.2) + self._cross(v, 0, 4.4, 0, 2.4)
  for k in range(5):
   s = k / 4; f += [self._path(w, [(1 + s, 0), (1 + s, 1)], ACCENT_B, 1.8), self._path(w, [(1, s), (2, s)], ACCENT_B, 1.8)]
   f += [self._path(v, [F(1 + s, j / 20) for j in range(21)], ACCENT_A, 1.8), self._path(v, [F(1 + j / 20, s) for j in range(21)], ACCENT_A, 1.8)]
  return w, v, f

 def _b0(self):
  w, v = self._two(((0, 0), (2.4, 2.4)), ((0, 0), (3.6, 3.2))); p = (1, 1); q = F(*p)
  f = self._cross(w, 0, 2.4, 0, 2.4) + self._cross(v, 0, 3.6, 0, 3.2) + self._vec(w, p, (1, 0), ACCENT_B, 3) + self._vec(w, p, (0, 1), WARN, 3) + self._vec(v, q, (2, 1), ACCENT_B, 3) + self._vec(v, q, (0, 1), WARN, 3)
  f += [self._path(w, [(2, 1), (2, 2), (1, 2)], DIM, 1.6), self._path(v, [(3, 2), (3, 3), (1, 2)], DIM, 1.6)] + self._tags("M ₁", INK, "M ₂", INK)
  return self._page(f, [("φ ( x , y )   =   ( x ² , x y )", INK), ("φ ₍ * ₎ ξ ₁   =   ( 2 , 1 )", ACCENT_B), ("φ ₍ * ₎ ξ ₂   =   ( 0 , 1 )", WARN)],
   ("用送過去的向量來算", "evaluate on the vectors sent across"),
   ("密度在一點吃 n 個切向量，吐出一個數。有一個微分同胚，就能把右邊的密度拉回左邊：先把向量送過去，再交給它",
    "a density takes in n tangent vectors and returns a number. A diffeomorphism pulls it back: send the vectors across, then evaluate",
    "右表取 ρ = w₁ 乘上普通的面積。最後一欄是兩個座標向量送過去之後算出來的數。映射和密度都是我們取的",
    "the table takes ρ to be w₁ times ordinary area. The last column is its value on the two coordinate vectors sent across (our example)"),
   grid=(("( x , y )", "φ ₍ * ₎", "w ₁", "φ * ρ"), tab([(vec(p), m2(j), frac(r), frac(r * d)) for p, j, d, r in PB])), xs=(1.25, 2.95, 4.40, 5.55))

 def _b1(self):
  w = self._fig(-0.3, -0.3, 3.3, 3.3); A = AS[4]; a, b = (1, 2), (2, 1)
  f = self._cross(w, -0.3, 3.3, -0.3, 3.3) + [self._path(w, [(1, 0), (1, 1), (0, 1)], DIM, 1.8)] + self._vec(w, (0, 0), (1, 0), DIM, 2.4) + self._vec(w, (0, 0), (0, 1), DIM, 2.4)
  f += self._vec(w, (0, 0), a, ACCENT_A, 3) + self._vec(w, (0, 0), b, ACCENT_B, 3) + [self._path(w, [a, (3, 3), b], INK, 1.8)]
  return self._page(f, [("A ξ ₁   =   ( 1 , 2 )", ACCENT_A), ("A ξ ₂   =   ( 2 , 1 )", ACCENT_B), ("| det A |   =   3", INK)],
   ("最後一欄是中間那欄的 2 倍", "the last column is twice the middle one"),
   ("它真的是密度嗎？把向量先用 A 變換，再送過去，等於先送過去，再用一個相似的矩陣變換",
    "is it a density? Transforming the vectors by A and then sending them is the same as sending them and then applying a similar matrix",
    "相似的矩陣行列式相同，所以數值剛好乘上 det A 的絕對值，這就是密度的條件。右表是前一拍的例子，在點 (1, 1)",
    "similar matrices have equal determinants, so the value is multiplied by | det A |, as a density requires. Same example, at ( 1 , 1 )"),
   grid=(("A", "| det A |", "φ * ρ ( A ξ )"), tab([(m2(A), str(d), frac(v)) for A, d, v in AV])))

 def _b2(self):
  w, v, f = self._maps()
  return self._page(f + self._tags("α ( U )", ACCENT_B, "β ( W )", ACCENT_A), [("w ₁   =   x ²", INK), ("w ₂   =   x y", INK), ("det J   =   2 x ²", ACCENT_A)],
   ("x = 2 的地方，格子放大 8 倍", "at x = 2 the cells grow 8 times"),
   ("在座標卡上，拉回就是兩步：把 φ 代進去，再乘上 Jacobi 行列式的絕對值。左圖的小格子，送過去大小就變了",
    "in charts the pullback has two steps: substitute φ, then multiply by the absolute Jacobian determinant. Equal cells change size",
    "書上 416 頁的 (5.2)，最後那個 ρ 少印了下標 β。另外，拉回保持加法和乘法，支集就是原來支集的原像",
    "in (5.2) on page 416 the last ρ has lost its index β. Pullback respects sums and products, and the support is the preimage of the support"),
   grid=(("( x , y )", "φ", "| det J |", "( φ * ρ ) ₍ α ₎"), tab([(vec(p), vec(F(*p)), frac(d), frac(r * d)) for p, _, d, r in PB])))

 def _b3(self):
  w, v, f = self._maps()
  return self._page(f + self._tags("φ * ρ", ACCENT_B, "ρ", ACCENT_A), [("1  ≤  x  ≤  2", ACCENT_B), ("0  ≤  y  ≤  1", ACCENT_B), ("( φ * ρ ) ₍ α ₎   =   2 x ² ρ ₍ β ₎", INK)],
   ("兩邊分開積分，結果一樣", "integrated separately, they agree"),
   ("多出來的行列式，正是變數變換需要的那一個。所以拉回之後積分，跟原來積分一樣。這是命題 5.1",
    "the extra determinant is the one that change of variables needs. So integrating the pullback gives the integral we had: Proposition 5.1",
    "支集大的時候，先用單位分割切開，每一塊都在一張卡裡，再加起來。右表在左右兩塊區域上各自積分",
    "a large support is first cut by a partition of unity, so that each piece lies in one chart. The table integrates over both regions"),
   grid=(("ρ ₍ β ₎", "∫  φ * ρ", "∫  ρ"), tab([(s, frac(r), frac(r)) for s, _, r in INT])))

 def _b4(self):
  w = self._fig(0, 0, 3.6, 2.0); f = self._cross(w, 0, 3.6, 0, 2.0)
  for t, c in ((0, ACCENT_B), (0.25, INK), (0.5, ACCENT_A)):
   a, b = math.exp(t), math.exp(t / 2); f.append(self._path(w, [(a, 0), (2 * a, 0), (2 * a, b), (a, b), (a, 0)], c, 2.6))
  f += [self._path(w, [(x * math.exp(s / 20), y * math.exp(s / 40)) for s in range(11)], DIM, 1.4) for x, y in ((1, 1), (2, 1))]
  return self._page(f, [("φ ₍ t ₎   =   ( s x , √ s  y )", INK), ("s   =   e ᵗ", DIM), ("X   =   ( x , y / 2 )", ACCENT_A), ("ρ   =   1  +  y ²", ACCENT_B)],
   ("行列式從 1 出發，所以是正的", "det starts at 1, so it stays positive"),
   ("現在讓映射動起來。向量場 X 的流動，每一個時刻都給一個拉回的密度，我們要問它在時刻 0 變得多快",
    "now let the map move. At every time the flow of a vector field X pulls the density back. How fast does this change at time 0?",
    "時刻 0 什麼都沒動，行列式是 1。所以時間很短的時候行列式一定是正的，絕對值可以拿掉，才能放心微分",
    "at time 0 nothing has moved, and the determinant is 1. For short times it is positive, so the absolute value can go and we may differentiate"),
   grid=(("t", "ρ ( φ ₍ t ₎ )", "det", "φ ₍ t ₎ * ρ"), tab([(ms(t, ".2f"), ms(1 + math.exp(t)), ms(math.exp(1.5 * t)), ms(pull(t, 1, 1))) for t in (-0.1, 0, 0.1, 0.5)])))

 def _b5(self):
  w = self._fig(-0.35, -0.1, 1.6, 1.6); B = BS[1]; t = 0.06; a = (1 + t * B[0][0], t * B[1][0]); b = (t * B[0][1], 1 + t * B[1][1])
  f = self._cross(w, -0.35, 1.6, -0.1, 1.6) + [self._path(w, [(1, 0), (1, 1), (0, 1)], ACCENT_B, 2.0), self._path(w, [a, (a[0] + b[0], a[1] + b[1]), b], INK, 2.0)]
  f += self._vec(w, (0, 0), a, ACCENT_A, 3) + self._vec(w, (0, 0), b, WARN, 3)
  return self._page(f, [("A ( t )   =   I  +  t B", INK), ("B   =   ( 1 , 5 ;  3 , 2 )", ACCENT_A), ("det A   =   1 + 3 t − 13 t ²", DIM)],
   ("t 越小，越接近對角線的和", "as t shrinks, only the diagonal is left"),
   ("行列式怎麼微分？從單位矩陣出發，展開之後，除了對角線那一項，每一項至少有兩個很小的數相乘",
    "how do we differentiate a determinant? Starting from the identity, every term but the diagonal one contains two small factors",
    "所以一階的變化只看對角線，答案就是對角線的和，叫作跡。左圖是 t = 0.06：旁邊歪一點，對面積的影響是二階的",
    "so to first order only the diagonal counts, and the answer is its sum, the trace. The picture has t = 0.06: tilting is a second order effect"),
   grid=(("B", "t = 1 / 10", "t = 1 / 1000", "b ₁ ₁ + b ₂ ₂"), tab([(m2(B), ms(DT(B, Q(1, 10)), ".3f"), ms(DT(B, Q(1, 1000)), ".3f"), frac(B[0][0] + B[1][1])) for B in BS])), xs=(1.35, 2.80, 4.15, 5.55))

 def _b6(self):
  w = self._fig(-0.1, -0.1, 3.6, 2.9); pts = [(x, y) for x in (0, 0.8, 1.6, 2.4) for y in (0, 0.8, 1.6)]
  f = self._cross(w, -0.1, 3.6, -0.1, 2.9) + self._field(w, lambda p: (p[0], p[1] / 2), pts, ACCENT_A, k=0.42, sw=2.4)
  return self._page(f, [("X   =   ( x , y / 2 )", ACCENT_A), ("ρ   =   1  +  y ²", ACCENT_B), ("1  +  1 / 2   =   3 / 2", INK)],
   ("兩項相加，就是 Lie 導數", "the two terms add up to the Lie derivative"),
   ("兩件事合起來：點在移動，所以 ρ 的值在變；格子在放大，所以多出 X 的偏導數。乘積法則把它們併成一項",
    "two effects combine: the point moves, so the value of ρ changes; cells stretch, which brings in the derivatives of X",
    "這就是命題 5.2：密度的 Lie 導數，等於 ρ 乘 X 的每個分量各自微分再相加。右表跟前面直接對時間微分的結果相符",
    "this is Proposition 5.2: differentiate each component of ρ X and add. The table agrees with differentiating in time directly"),
   grid=(("y", "Σ X ᶦ ∂ ρ / ∂ x ᶦ", "ρ Σ ∂ X ᶦ / ∂ x ᶦ", "D ₍ X ₎ ρ"), tab([(frac(y), frac(y * y), frac(Q(3, 2) * (1 + y * y)), frac(DIV(1, y))) for y in YS])), xs=(1.15, 2.55, 4.25, 5.70), w=1.7)

 def _b7(self):
  w, v = self._two(((-1.7, -1.7), (1.7, 1.7)), ((-1.7, -1.7), (1.7, 1.7))); P = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)]
  f = self._field(w, lambda p: p, P, ACCENT_A, k=0.5) + self._field(v, lambda p: (-p[1], p[0]), P, ACCENT_B, k=0.5) + self._tags("( x , y )", ACCENT_A, "( − y , x )", ACCENT_B)
  rows = [(("( x , y )", "1", "2"), ACCENT_A), (("( − y , x )", "1", "0"), ACCENT_B), (("( x , − y )", "1", "0"), ACCENT_B), (("( x ² , 0 )", "1", "2 x"), ACCENT_A), (("( x , y )", "x ² + y ²", "4 ( x ² + y ² )"), ACCENT_A)]
  return self._page(f, [("D ₍ X ₎ ρ   =   div ⟨ X , ρ ⟩", INK), ("> 0", ACCENT_A), ("= 0", ACCENT_B)],
   ("最後一列：換了密度，散度也變了", "last row: another density, another divergence"),
   ("這個 Lie 導數又叫散度，記作 div。正的地方，流動讓東西散開；等於零的地方，流動只是轉動，或一邊拉長一邊壓扁",
    "this Lie derivative is also called the divergence, div. Where it is positive the flow spreads things out; rotation gives zero",
    "散度要有向量場，也要有密度，只有向量場是不夠的。第一列和最後一列向量場相同，密度不同，答案就不同",
    "a divergence needs both a vector field and a density. The first and the last row share the field, yet the answers differ"),
   grid=(("X", "ρ", "div"), rows), w=1.9)

 def _b8(self):
  w = self._fig(-2.4, -1.3, 2.4, 1.3); f = [self._arc(w, 0, 2 * PI, DIM, 1.4, r=r) for r in (0.4, 0.8, 1.2)] + [self._seg(w, (0.15 * math.cos(a), 0.15 * math.sin(a)), (1.25 * math.cos(a), 1.25 * math.sin(a)), DIM, 1.2) for a in [PI / 4 * k for k in range(8)]]
  f += [x for k in range(8) for x in self._vec(w, (0.8 * math.cos(PI / 4 * k + PI / 8), 0.8 * math.sin(PI / 4 * k + PI / 8)), (0.35 * math.cos(PI / 4 * k + PI / 8), 0.35 * math.sin(PI / 4 * k + PI / 8)), ACCENT_A, 2.6, 0.08)]
  return self._page(f, [("X   =   x ∂ / ∂ x  +  y ∂ / ∂ y", ACCENT_A), ("ρ   =   | d x d y |", INK), ("s   =   log r", DIM)],
   ("最後一欄永遠是 ρ 的 2 倍", "the last column is always twice ρ"),
   ("公式裡都是座標，答案會不會跟座標有關？不會，因為它本來就用流動定義，跟座標無關，每張卡算的都是它",
    "the formula is full of coordinates. Does the answer depend on them? No: it was defined by the flow, and each chart computes that",
    "用同一個向量場試三張卡。密度和分量每張卡都不同，套同一條公式，得到的都是原來密度的 2 倍",
    "try one field in three charts. Density and components look different in each, but the same formula always returns twice the density"),
   grid=(("", "ρ ₍ α ₎", "X ₍ α ₎", "div"), tab([("( x , y )", "1", "( x , y )", "2"), ("( r , θ )", "r", "( r , 0 )", "2 r"), ("( s , θ )", "e ² ˢ", "( 1 , 0 )", "2 e ² ˢ")])))

 def _b9(self):
  w = self._fig(0, 0, 2.6, 1.3); f = self._cross(w, 0, 2.6, 0, 1.3); t = 0.2; a, b = math.exp(t), math.exp(t / 2)
  f += [self._path(w, [(1, 0), (2, 0), (2, 1), (1, 1), (1, 0)], ACCENT_B, 2.8), self._path(w, [(a, 0), (2 * a, 0), (2 * a, b), (a, b), (a, 0)], ACCENT_A, 2.8)]
  return self._page(f, [("A   =   [ 1 , 2 ] × [ 0 , 1 ]", ACCENT_B), ("φ ₍ t ₎ ( A )", ACCENT_A), ("∫ ₍ A ₎  div   =   7 / 3", INK)],
   ("最後一欄趨近 7 / 3 = 2.3333", "the last column tends to 7 / 3 = 2.3333"),
   ("換一個看法：不動密度，讓區域跟著流動跑。區域裡的總量變多快？就是把散度在原來的區域上積分",
    "now keep the density and let the region move with the flow. The rate at which its total grows is the integral of the divergence",
    "因為在移動過的區域上積分，就是把密度拉回來，在原來的區域上積分。右表分別算出總量和平均的變化",
    "the reason: integrating over the moved region is integrating the pullback over the old one. The table shows totals and average rates"),
   grid=(("t", "∫ ₍ φₜ(A) ₎  ρ", "( ∫ ₍ φₜ(A) ₎ ρ − ∫ ₍ A ₎ ρ ) / t"), tab([(str(t), ms(MASS(t), ".6f"), "" if not t else ms((MASS(t) - MASS(0)) / t)) for t in (0, 0.1, 0.01, 0.001)])), w=2.1)

 def _b10(self):
  w = self._fig(-1.3, -1.1, 1.75, 1.1); R = lambda a: 0.85 + 0.12 * math.cos(3 * a); B = lambda o: [(o + R(2 * PI * k / 90) * math.cos(2 * PI * k / 90), R(2 * PI * k / 90) * math.sin(2 * PI * k / 90)) for k in range(91)]
  f = [self._path(w, B(0), ACCENT_B, 2.8), self._path(w, B(0.28), ACCENT_A, 2.8)] + [x for y in (-0.35, 0, 0.35) for x in self._vec(w, (-0.1, y), (0.34, 0), DIM, 2)]
  return self._page(f, [("A", ACCENT_B), ("φ ₍ t ₎ ( A )", ACCENT_A)],
   ("函數和密度，差一項", "functions and densities differ by a term"),
   ("整理一下：函數的 Lie 導數只有一項，密度多了一項，因為格子的大小也在變。右表是同一個式子，兩種身分",
    "to sum up: for a function the Lie derivative has one term. A density has one more, since cells change size too. One formula, two roles",
    "再看左圖：移動之後，中間大部分沒有換過，多出來和少掉的都在邊上。所以散度的積分應該能只用邊界算，這是下一集",
    "in the picture most of the region stays covered: gains and losses sit at the edge. So the edge alone should decide the integral: next time"),
   grid=(("y", "D ₍ X ₎ f", "D ₍ X ₎ ρ"), tab([(frac(y), frac(y * y), frac(DIV(1, y))) for y in YS])))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE123ZH, AdvCalcE123EN = make(AdvCalcE123Base, "123", prefix="AdvCalcE")

"""advcalc E124 -- chapter 10, section 6, first part (book pp. 419 middle - 421).

Domains with regular boundary, the density rho_X on the boundary, (6.1) and
(6.2), and the statement of the divergence theorem, (6.3) and (6.4).

Ours: the disc and all its charts, the list of sets, every field and number. On
page 421 the last column of the matrix has a 0 where X^(n-1) belongs; beat 7
says so. The theorem is stated for rho in P, but div needs rho differentiable;
beat 9 says so.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, det2, frac, ms, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def integ(f, a, b, n=2000):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))
def disc(f): return integ(lambda r: r * integ(lambda a: f(r * math.cos(a), r * math.sin(a)), 0, 2 * PI, 96), 0, 1, 96)
def sgn(v, e=1e-12): return 0 if abs(v) < e else (1 if v > 0 else -1)
def sg(v): return {1: "1", 0: "0", -1: "− 1"}[v]

# ── beat 0: the unit disc moved by ( t , 0 ), density 2 + x ─────────
def crescents(t):
 """Gained and lost mass, slice by slice in y = sin a."""
 P = lambda a, b: 2 * (b - a) + (b * b - a * a) / 2
 def g(a):
  s = math.cos(a); return s * (P(s, s + t) if 2 * s > t else P(t - s, t + s))
 def l(a):
  s = math.cos(a); return s * (P(-s, -s + t) if 2 * s > t else P(-s, s))
 return integ(g, -PI / 2, PI / 2, 40000), integ(l, -PI / 2, PI / 2, 40000)
CR = [(t, *crescents(t)) for t in (0.5, 0.1, 0.01)]; assert all(abs(g - l - PI * t) < 1e-6 for t, g, l in CR)
assert abs(CR[-1][1] / 0.01 - 4 - PI / 2) < 0.02 and abs(CR[-1][2] / 0.01 - 4 + PI / 2) < 0.02

# ── beats 2, 4: charts ( theta , 1 - r ) and ( y , 1 - r^2 ) ─────────
P2 = [(Q(3, 5), Q(4, 5)), (Q(3, 10), Q(2, 5)), (Q(6, 5), Q(8, 5)), (Q(0), Q(1, 2))]
RAD = [Q(1), Q(1, 2), Q(2), Q(1, 2)]; assert all(x * x + y * y == r * r for (x, y), r in zip(P2, RAD))
SW = lambda a, v: ((1 - v) * math.sin(a), 1 - (1 - v) ** 2)
SWP = [(0.5, 0.0), (1.0, 0.0), (0.5, 0.2), (0.5, -0.2)]; assert all(SW(a, 0)[1] == 0 for a, _ in SWP)

# ── beats 5, 6: p = ( 3/5 , 4/5 ) on the circle ─────────────────────
PP = (Q(3, 5), Q(4, 5)); TT = (Q(-4, 5), Q(3, 5)); assert dot(PP, PP) == 1 and dot(PP, TT) == 0
XI = [(-1, 0), (1, 0), (-4, 3), (0, -1), (3, 4)]; XN = [-dot(PP, x) for x in XI]; assert XN == [Q(3, 5), Q(-3, 5), 0, Q(4, 5), -5]
XS = [(1, 0), (0, 1), (3, 4), (-4, 3), (-3, -4)]; RX_ = [abs(det2((TT, x))) for x in XS]; assert RX_ == [abs(dot(PP, x)) for x in XS]

# ── beat 7: a 3 x 3 matrix with columns e1, e2, X ───────────────────
def det3(m): return sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3]) for i in range(3))
X3 = [(2, 5, 3), (0, 0, 3), (7, -1, -2), (4, 4, 0)]; D3 = [abs(det3(((1, 0, x[0]), (0, 1, x[1]), (0, 0, x[2])))) for x in X3]; assert D3 == [abs(x[2]) for x in X3]

# ── beat 9: both sides of (6.3) on the unit disc ────────────────────
TH = [("( x , y )", "1", lambda x, y: 2, lambda c, s: (c, s), lambda c, s: 1, "2 π", 2 * PI),
      ("( − y , x )", "1", lambda x, y: 0, lambda c, s: (-s, c), lambda c, s: 1, "0", 0),
      ("( 1 , 0 )", "2 + x", lambda x, y: 1, lambda c, s: (1, 0), lambda c, s: 2 + c, "π", PI),
      ("( x ³ , 0 )", "1", lambda x, y: 3 * x * x, lambda c, s: (c ** 3, 0), lambda c, s: 1, "3 π / 4", 3 * PI / 4)]
for _, _, d, X, r, _, v in TH:
 bd = lambda a: (lambda c, s: sgn(dot(X(c, s), (c, s))) * abs(det2(((-s, c), X(c, s)))) * r(c, s))(math.cos(a), math.sin(a))
 assert abs(disc(d) - v) < 1e-6 and abs(integ(bd, 0, 2 * PI) - v) < 1e-6

# ── beat 10: dimension one on [1,2] ─────────────────────────────────
ONE = [("x", "1", Q(1), Q(2)), ("x ²", "2 x", Q(1), Q(4)), ("1 / x", "− 1 / x ²", Q(1), Q(1, 2)), ("x ² − 3 x", "2 x − 3", Q(-2), Q(-2))]
for (_, _, a, b), d in zip(ONE, (lambda x: 1, lambda x: 2 * x, lambda x: -1 / x ** 2, lambda x: 2 * x - 3)): assert abs(integ(d, 1, 2) - float(b - a)) < 1e-9


class AdvCalcE124Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 124

 MODE_LABEL = {
  0: {"zh": "變化都在邊上", "en": "the change sits at the edge"},
  1: {"zh": "定義：邊界規則的區域", "en": "a domain with regular boundary"},
  2: {"zh": "把邊界拉直", "en": "straighten the boundary"},
  3: {"zh": "哪些集合算，哪些不算", "en": "which sets qualify"},
  4: {"zh": "邊界自己也是流形", "en": "the boundary is a manifold"},
  5: {"zh": "往裡、往外、沿著邊", "en": "inward, outward, along"},
  6: {"zh": "(6.1)：邊界上的密度", "en": "(6.1): a density on the boundary"},
  7: {"zh": "(6.2)：只看最後一個分量", "en": "(6.2): only the last component counts"},
  8: {"zh": "出去算正，進來算負", "en": "out is plus, in is minus"},
  9: {"zh": "定理 6.1：散度定理", "en": "Theorem 6.1: the divergence theorem"},
  10: {"zh": "一維的時候，你早就會了", "en": "in dimension one you know it"},
 }

 def _circ(self, w, col, sw=2.8, c=(0, 0), r=1.0):
  return self._arc(w, 0, 2 * PI, col, sw, r=r, c=c)

 def _b0(self):
  w = self._fig(-1.1, -1.05, 1.6, 1.05); f = [self._circ(w, ACCENT_B), self._circ(w, ACCENT_A, c=(0.3, 0))]
  f += [x for y in (-0.6, 0, 0.6) for x in self._vec(w, (-0.1, y), (0.3, 0), DIM, 2)]
  return self._page(f, [("X   =   ( 1 , 0 )", INK), ("ρ   =   2  +  x", INK), ("∫ ₍ D ₎  div   =   π", ACCENT_A)],
   ("最後一欄跟散度的積分一樣", "the last column is the integral of div"),
   ("區域跟著流動移一點，中間沒有變，只有右邊多了一個月牙，左邊少了一個月牙。所以變化率應該能在邊界上算出來",
    "move a region a little with the flow. The middle stays; a crescent is gained on the right and one is lost on the left",
    "右表是月牙裡的總量除以 t。多的減掉少的，每一列都是 π。要寫成定理，先得說清楚什麼樣的邊界可以積分",
    "the table divides the mass in each crescent by t. The difference is always π. For a theorem, we first need boundaries we can integrate over"),
   grid=(("t", "+", "−", "( + )  −  ( − )"), tab([(str(t), ms(g / t), ms(l / t), ms((g - l) / t)) for t, g, l in CR])), xs=(1.35, 2.65, 3.95, 5.40))

 def _b1(self):
  w = self._fig(-1.5, -1.2, 2.1, 1.2); f = [self._circ(w, INK, 2.8, r=1.0)]
  f += [self._circ(w, DIM, 2.4, c=(1.75, 0.5), r=0.3), self._circ(w, ACCENT_B, 2.4, c=(-0.25, -0.1), r=0.35), self._circ(w, ACCENT_A, 2.4, c=(0.72, -0.69), r=0.3)]
  return self._page(f, [("D", INK), ("i )", DIM), ("ii )", ACCENT_B), ("iii )", ACCENT_A)],
   ("真正的條件只在第三種", "only the third kind is a real condition"),
   ("每一點附近都要有一張卡，屬於三種之一：完全在外面、完全在裡面，或是剛好被一條直線切開，D 佔上半邊",
    "near every point there must be a chart of one of three kinds: outside D, inside D, or cut by a flat wall with D on the upper side",
    "不在邊界上的點，前兩種一定做得到，所以沒有限制。限制的是邊界上的點：那裡只能用第三種",
    "away from the boundary the first two are always possible. The condition bites at boundary points, where only the third can work"),
   grid=(("", "", ""), [(("i )", "U ∩ D   =   ∅", "x  ∉  cl ( D )"), DIM), (("ii )", "U   ⊂   D", "x  ∈  int D"), ACCENT_B), (("iii )", "v ⁿ   ≥   0", "x  ∈  ∂ D"), ACCENT_A)]), w=1.8)

 def _b2(self):
  w, v = self._two(((-1.3, -1.3), (1.3, 1.3)), ((-0.1, -0.75), (1.7, 0.95))); f = [self._circ(w, INK, 2.2)]
  E = lambda a, t: ((1 - t) * math.cos(a), (1 - t) * math.sin(a))
  for t, c in ((-0.25, DIM), (0, WARN), (0.25, ACCENT_B), (0.5, ACCENT_B)):
   sw = 3.4 if t == 0 else 2; f += [self._path(w, [E(0.2 + 1.2 * k / 30, t) for k in range(31)], c, sw), self._path(v, [(0.2, t), (1.4, t)], c, sw)]
  for a in (0.2, 0.6, 1.0, 1.4): f += [self._path(w, [E(a, -0.25), E(a, 0)], DIM, 1.4), self._path(w, [E(a, 0), E(a, 0.5)], ACCENT_B, 1.4), self._path(v, [(a, -0.25), (a, 0)], DIM, 1.4), self._path(v, [(a, 0), (a, 0.5)], ACCENT_B, 1.4)]
  pos = lambda q: WARN if q == 0 else (ACCENT_B if q > 0 else DIM)
  return self._page(f + self._tags("D", INK, "α ( U )", INK), [("α   =   ( θ , 1 − r )", INK), ("v ²   >   0", ACCENT_B), ("v ²   =   0", WARN), ("v ²   <   0", DIM)],
   ("正的在裡面，零在邊上，負的在外面", "plus inside, zero on the edge, minus outside"),
   ("拿單位圓盤來看。第一個座標是角度，第二個座標取 1 減掉半徑，彎的邊界就被拉成一條直線",
    "take the unit disc. Use the angle as first coordinate and 1 minus the radius as second: the curved edge becomes a straight line",
    "左邊的扇形格子，在卡上變成右邊的方格。紅色是邊界，青色在圓盤裡，灰色在圓盤外",
    "the curved grid on the left becomes the square grid on the right. Red is the boundary, teal lies in the disc, grey outside it"),
   grid=(("( x , y )", "r", "v ²"), [((vec(p), frac(r), frac(1 - r)), pos(1 - r)) for p, r in zip(P2, RAD)]), w=2.0)

 def _b3(self):
  w, v = self._two(((-1.2, -1.2), (1.2, 1.2)), ((-1.2, -1.2), (1.2, 1.2))); f = [self._circ(w, ACCENT_B, 3), self._circ(w, ACCENT_B, 3, r=0.5), self._path(v, [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)], WARN, 3)]
  f += [self._ring(*self._pt(v, x, y)[:2], 0.07, WARN) for x in (-1, 1) for y in (-1, 1)]
  return self._page(f + self._tags("✓", ACCENT_B, "✗", WARN), [("r   ≤   1", ACCENT_B), ("1 / 2   ≤   r   ≤   1", ACCENT_B), ("| x | , | y |   ≤   1", WARN)],
   ("✗ 各有各的原因", "each ✗ has its own reason"),
   ("圓盤、圓環、上半平面都可以。去掉邊的圓盤不行，因為第三種卡要求邊界上的點也屬於 D。單獨一個點也不行",
    "the disc, the ring and the half plane qualify. A disc without its edge does not: the third kind needs the edge to belong to D",
    "正方形也不行，問題出在四個角：沒有一張卡能把直角拉成直線。這很可惜，所以第 7 節會把定義放寬",
    "the square fails too, at its corners: no chart straightens a right angle. That is a pity, so section 7 will widen the definition"),
   grid=(("D", "∂ D", ""), [(("r  ≤  1", "r  =  1", "✓"), ACCENT_B), (("1 / 2  ≤  r  ≤  1", "r  =  1 / 2 , 1", "✓"), ACCENT_B), (("y  ≥  0", "y  =  0", "✓"), ACCENT_B), (("r  <  1", "r  =  1", "✗"), WARN), (("{ 0 }", "{ 0 }", "✗"), WARN)]), xs=(1.70, 3.85, 5.45), w=1.9)

 def _b4(self):
  w = self._fig(-1.9, -1.15, 1.9, 1.15); f = [self._circ(w, DIM, 1.6)] + [self._arc(w, -2.4, 2.4, ACCENT_A, 3.2, r=1.05), self._arc(w, 0.8, 2 * PI - 0.8, ACCENT_B, 3.2, r=0.94)]
  return self._page(f, [("( θ , 1 − r )", ACCENT_A), ("( y , 1 − r ² )", ACCENT_B), ("dim ∂ D   =   n − 1", INK)],
   ("v = 0 的時候，新的 v 也是 0", "when v = 0 the new v is 0 as well"),
   ("第三種卡限制在邊界上，最後一個座標是零，剩下的 n − 1 個就是邊界的座標。這些卡合起來，是邊界的圖冊",
    "restrict charts of the third kind to the boundary: the last coordinate is zero, and the others serve as coordinates there",
    "為什麼換卡還是光滑？邊界送到邊界，所以零還是零，其他分量只是把零代進光滑的函數。右表是右半圓附近的兩張卡",
    "are the changes smooth? Zero goes to zero, and the rest are smooth functions with zero put in. Two charts near the right half are shown"),
   grid=(("( θ , v )", "y", "1 − r ²"), [((f"( {a} , {ms(v, '.1f')} )", ms(SW(a, v)[0]), ms(SW(a, v)[1])), WARN if v == 0 else (ACCENT_B if v > 0 else DIM)) for a, v in SWP]))

 def _b5(self):
  w = self._fig(-1.1, -0.35, 1.9, 1.75); p = tuple(map(float, PP)); f = [self._arc(w, -0.35, PI + 0.35, INK, 2.4), self._seg(w, (p[0] + 1.1 * 0.8, p[1] - 1.1 * 0.6), (p[0] - 1.1 * 0.8, p[1] + 1.1 * 0.6), DIM, 1.4)]
  for x, c in (((-0.75, 0), ACCENT_B), ((0.75, 0), WARN), ((-0.64, 0.48), ACCENT_A)): f += self._vec(w, p, x, c, 3)
  f.append(self._dot(self._pt(w, *p), INK, 0.05)); col = lambda v: ACCENT_A if v == 0 else (ACCENT_B if v > 0 else WARN)
  return self._page(f, [("x   =   ( 3 / 5 , 4 / 5 )", INK), ("ξ ²   >   0", ACCENT_B), ("ξ ²   <   0", WARN), ("ξ ²   =   0", ACCENT_A)],
   ("看最後一個分量的正負", "read the sign of the last component"),
   ("在邊界上的一點，切向量可以往裡指、往外指，或沿著邊。往裡指，就是順著它走的曲線，一開始一定走進 D",
    "at a boundary point a tangent vector may point in, point out, or run along. Inward means: any curve leaving along it starts into D",
    "在第三種卡裡，只要看最後一個分量：正的往裡，負的往外，零就是切著邊界。這個分類換卡也不會變",
    "in a chart of the third kind just read the last component: plus is inward, minus is outward, zero is tangent. Any such chart agrees"),
   grid=(("ξ", "ξ ²"), [((vec(x), frac(v)), col(v)) for x, v in zip(XI, XN)]), w=2.2)

 def _b6(self):
  w = self._fig(-1.1, -0.35, 2.1, 1.95); p = tuple(map(float, PP)); t = (-0.8, 0.6); X = (0.95, 0.45)
  q = lambda *v: (p[0] + sum(a[0] for a in v), p[1] + sum(a[1] for a in v)); f = [self._arc(w, -0.35, PI + 0.35, INK, 2.4)] + self._vec(w, p, t, ACCENT_B, 3) + self._vec(w, p, X, ACCENT_A, 3) + [self._path(w, [q(t), q(t, X), q(X)], DIM, 1.8), self._dot(self._pt(w, *p), INK, 0.05)]
  return self._page(f, [("ξ   =   ( − 4 / 5 , 3 / 5 )", ACCENT_B), ("X", ACCENT_A), ("ρ   =   | d x d y |", INK)],
   ("沿著邊的 X，得到 0", "X along the boundary gives 0"),
   ("邊界少了一維，只能吃 n − 1 個向量。把 X 放在最後一個空位，原來的密度就變成邊界上的密度",
    "the boundary has one dimension less, so a density there takes n − 1 vectors. Put X in the last slot of ρ, and we get one",
    "左圖是平面的情形：切向量 ξ 和 X 圍出的面積。這就是單位時間裡，流過這一小段邊界的量，不分進出",
    "in the plane it is the area spanned by ξ and X: the amount that crosses this piece of boundary per unit time, in or out"),
   grid=(("X", "ρ ₍ X ₎ ( ξ )"), tab([(vec(x), frac(v)) for x, v in zip(XS, RX_)])), w=2.2)

 def _b7(self):
  w = self._fig(-0.2, -0.25, 3.1, 1.6); f = [self._seg(w, (-0.2, 0), (3.1, 0), DIM, 1.6), self._seg(w, (-0.2, 1.2), (3.1, 1.2), DIM, 1.2)]
  f += [self._path(w, [(1, 0), (1, 1.2), (0, 1.2), (0, 0)], DIM, 1.8), self._path(w, [(1, 0), (2.8, 1.2), (1.8, 1.2)], INK, 2.2)] + self._vec(w, (0, 0), (1, 0), ACCENT_B, 3) + self._vec(w, (0, 0), (1.8, 1.2), ACCENT_A, 3)
  return self._page(f, [("∂ / ∂ x ¹", ACCENT_B), ("X", ACCENT_A), ("| det A |   =   | X ⁿ |", INK)],
   ("前面的分量怎麼變都沒關係", "the other components do not matter"),
   ("在第三種卡裡怎麼算？只有離開邊界的那個分量有用。左圖兩個平行四邊形底一樣、高一樣，面積就一樣",
    "how do we compute it in a chart? Only the component off the boundary counts: same base and same height give the same area",
    "矩陣的最後一行就是 X，行列式剛好剩下最後一個分量。書上 421 頁這個矩陣，倒數第二列最後的 0 應該是 X 的分量",
    "the last column of the matrix is X, and only its last entry survives. On page 421 the 0 above it should be a component of X too"),
   grid=(("X ¹", "X ²", "X ³", "| det A |"), tab([(*map(frac, x), str(d)) for x, d in zip(X3, D3)])))

 def _b8(self):
  w = self._fig(-1.75, -1.15, 1.75, 1.15); f = [self._arc(w, -PI / 2, PI / 2, ACCENT_A, 3.4), self._arc(w, PI / 2, 3 * PI / 2, WARN, 3.4)]
  f += [x for k in range(12) for x in self._vec(w, (math.cos(PI / 6 * k), math.sin(PI / 6 * k)), (0.42, 0), DIM, 2, 0.08)] + [self._dot(self._pt(w, 0, y), ACCENT_B, 0.07) for y in (-1, 1)]
  R = [("0", 1.0), ("π / 3", 0.5), ("π / 2", 0.0), ("2 π / 3", -0.5), ("π", -1.0)]
  return self._page(f, [("X   =   ( 1 , 0 )", DIM), ("ε ₍ X ₎   =   1", ACCENT_A), ("ε ₍ X ₎   =   0", ACCENT_B), ("ε ₍ X ₎   =   − 1", WARN)],
   ("乘上正負號，就是 cos θ", "with the sign it is cos θ"),
   ("密度用的是絕對值，分不出進出，所以另外乘一個正負號：X 往外是正的，往裡是負的，沿著邊是零",
    "the density uses an absolute value and cannot tell in from out. So multiply by a sign: plus for out, minus for in, zero along the edge",
    "左圖是往右吹的風：右半邊出去，左半邊進來，最上和最下剛好沿著邊。一圈加起來是零，因為它沒有散開",
    "here a wind blows to the right: it leaves on the right, enters on the left, and runs along at top and bottom. In total: zero"),
   grid=(("θ", "ρ ₍ X ₎", "ε ₍ X ₎", "ε ₍ X ₎ ρ ₍ X ₎"), [((a, ms(abs(c), ".1f"), sg(sgn(c)), ms(c, ".1f")), (WARN, ACCENT_B, ACCENT_A)[sgn(c) + 1]) for a, c in R]))

 def _b9(self):
  w = self._fig(-2.0, -1.3, 2.0, 1.3); f = [self._circ(w, INK, 2.8, r=0.85)] + [x for k in range(8) for x in self._vec(w, (0.85 * math.cos(PI / 4 * k), 0.85 * math.sin(PI / 4 * k)), (0.4 * math.cos(PI / 4 * k), 0.4 * math.sin(PI / 4 * k)), ACCENT_A, 2.8)]
  f += self._field(w, lambda p: p, [(x, y) for x in (-0.4, 0, 0.4) for y in (-0.4, 0, 0.4)], ACCENT_B, k=0.4, sw=2)
  return self._page(f, [("D  :   r   ≤   1", INK), ("∫ ₍ D ₎", ACCENT_B), ("∫ ₍ ∂D ₎", ACCENT_A)],
   ("裡面和邊上，各自積分，結果相同", "inside and edge, computed separately"),
   ("散度定理：裡面散開的總量，等於穿過邊界淨流出的量。只要知道邊界上的情形，就知道裡面的總和",
    "the divergence theorem: the total spreading inside equals the net flow out through the boundary. The edge knows the whole sum",
    "定理對支集緊緻的 ρ 陳述；這裡 D 是緊緻的，只看 D 附近就夠。書上寫 ρ 屬於 P，但要談散度，ρ 還得是可微的",
    "it is stated for ρ of compact support; for a compact D only ρ near D matters. The book asks for ρ in P, but div needs ρ differentiable too"),
   grid=(("X", "ρ", "∫ ₍ D ₎  div", "∫ ₍ ∂D ₎  ε ₍ X ₎ ρ ₍ X ₎"), tab([(a, r, s, s) for a, r, *_, s, _ in TH])), xs=(1.35, 2.60, 3.85, 5.35))

 def _b10(self):
  at = self._graph(0.5, 2.5, -0.4, 4.6); f = [self._axis(at, 0.5, 2.5), self._plot(at, lambda x: x * x, 0.7, 2.13, ACCENT_A, 2.6), self._curve([at(1, 0), at(2, 0)], ACCENT_B, sw=4)]
  f += [self._curve([at(a, 0), at(a, a * a)], DIM, sw=1.6) for a in (1, 2)] + [self._dot(at(a, 0), c, 0.07) for a, c in ((1, WARN), (2, ACCENT_A))]
  return self._page(f, [("D   =   [ 1 , 2 ]", ACCENT_B), ("x  =  2   :   + f ( 2 )", ACCENT_A), ("x  =  1   :   − f ( 1 )", WARN)],
   ("就是微積分基本定理", "the fundamental theorem of calculus"),
   ("一維的時候，D 是一段區間，邊界是兩個端點。右端往外是正的，左端往外是負的，定理就是微積分基本定理",
    "in dimension one D is an interval and its boundary is two points, one counted plus and one minus: the fundamental theorem of calculus",
    "所以散度定理是它在高維的樣子。下一集證明：切成小塊，每一塊剛好就靠這個一維的定理",
    "so the divergence theorem is its version in higher dimensions. Next, the proof: cut into pieces, and use this one dimensional fact on each"),
   grid=(("f", "f ′", "∫ ₍ [1,2] ₎  f ′", "f ( 2 ) − f ( 1 )"), tab([(s, d, frac(b - a), frac(b) + "  −  " + (f"( {frac(a)} )" if a < 0 else frac(a))) for s, d, a, b in ONE])), xs=(1.30, 2.60, 4.00, 5.45))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE124ZH, AdvCalcE124EN = make(AdvCalcE124Base, "124", prefix="AdvCalcE")

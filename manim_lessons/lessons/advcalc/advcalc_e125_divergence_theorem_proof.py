"""advcalc E125 -- chapter 10, section 6, second part (book pp. 422 - 424 middle).

The proof of Theorem 6.1 in three cases, and its form for a Riemann metric,
(6.5) and (6.6).

Ours: the hill functions, the three pieces on the disc, the point on the sphere,
the ellipse, the ring and every number. On page 422 the iterated integral still
lists dx^i after x^i has been integrated; beat 2 says so.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt, iso
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def integ(f, a, b, n=400):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))

# ── beats 1, 2: a hill with compact support, and its slices ─────────
H = lambda x: (1 - x * x) ** 2 if abs(x) < 1 else 0 * x
DH = lambda x: -4 * x * (1 - x * x) if abs(x) < 1 else 0 * x
B1 = [Q(-1, 2), Q(0), Q(1, 2), Q(1)]; assert all(abs(integ(DH, -1, float(b)) - float(H(b))) < 1e-9 for b in B1)
B2 = [Q(0), Q(1, 2), Q(3, 4)]; assert all(abs(integ(DH, -1, 0) * float(H(y)) - float(H(y))) < 1e-9 and abs(integ(DH, 0, 1) + 1) < 1e-9 for y in B2)

# ── beats 3, 4: the hill pushed up by 1/4, cut at v2 = 0 ────────────
G = lambda x, y: H(x) * H(y - Q(1, 4)); G2 = lambda x, y: H(x) * DH(y - 0.25)
B4 = [Q(0), Q(1, 4), Q(1, 2), Q(3, 4)]; assert all(abs(integ(lambda y: float(G2(float(x), y)), 0, 1.25) + float(G(x, Q(0)))) < 1e-8 for x in B4)
assert all(G(x, y) == 0 for x in (Q(-1), Q(1)) for y in B4) and all(G(x, Q(5, 4)) == 0 for x in B4)

# ── beat 6: three pieces g1 + g2 + g3 = 1 on the disc, X = ( 1 , 0 ) ─
GS = [("( 1 + x ) ² / 4", lambda x: (1 + x) ** 2 / 4, lambda x: (1 + x) / 2, "π / 2", PI / 2), ("( 1 − x ² ) / 2", lambda x: (1 - x * x) / 2, lambda x: -x, "0", 0), ("( 1 − x ) ² / 4", lambda x: (1 - x) ** 2 / 4, lambda x: -(1 - x) / 2, "− π / 2", -PI / 2)]
for _, g, d, _, v in GS:
 assert abs(integ(lambda a: 2 * math.cos(a) ** 2 * d(math.sin(a)), -PI / 2, PI / 2) - v) < 1e-7 and abs(integ(lambda a: g(math.cos(a)) * math.cos(a), 0, 2 * PI) - v) < 1e-7
assert all(abs(sum(g(x) for _, g, *_ in GS) - 1) < 1e-12 for x in (-0.7, 0.1, 0.9))

# ── beats 7, 8: n = ( 0 , 4/5 , 3/5 ) on the unit sphere ────────────
NN = (Q(0), Q(4, 5), Q(3, 5)); A_, B_ = (1, 0, 0), (0, -3, 4); assert dot(NN, NN) == 1 and dot(NN, A_) == dot(NN, B_) == 0
def dS(a, b):
 s = dot(cross(a, b), cross(a, b)); r = math.isqrt(s); assert r * r == s; return r
def dV(a, b, c): return abs(dot(cross(a, b), c))
TP = [(A_, B_), ((2, 0, 0), B_), (A_, (1, -3, 4)), (B_, (0, 6, -8))]; assert all(dS(a, b) == dV(a, b, NN) for a, b in TP) and [dS(*t) for t in TP] == [5, 10, 5, 0]
X8 = [(0, 1, 0), (1, 0, 0), (0, 0, 1), (2, -5, 0)]; assert all(dV(A_, B_, x) == abs(dot(x, NN)) * 5 for x in X8)

# ── beat 9: (6.6) with f = 1 on an ellipse and a ring ───────────────
EL_ = integ(lambda a: 0.5 * (2 * math.cos(a) * math.cos(a) + math.sin(a) * 2 * math.sin(a)), 0, 2 * PI); assert abs(EL_ - 2 * PI) < 1e-9
EX = [("x ² / 4 + y ²  ≤  1", "( x , y ) / 2", "2 π", "2 π"), ("1  ≤  r  ≤  2", "( x , y )", "6 π", "8 π  −  2 π"), ("1  ≤  r  ≤  2", "( x , y ) / r ²", "0", "2 π  −  2 π"), ("1  ≤  r  ≤  2", "( − y , x )", "0", "0  +  0")]


class AdvCalcE125Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 125

 MODE_LABEL = {
  0: {"zh": "先切成小塊", "en": "first cut into pieces"},
  1: {"zh": "情況一、二：沒碰到邊界", "en": "cases I and II: off the boundary"},
  2: {"zh": "高維也一樣：一條線一條線算", "en": "higher up: line by line"},
  3: {"zh": "情況三：碰到邊界", "en": "case III: at the boundary"},
  4: {"zh": "最後一個方向留下一項", "en": "the last direction leaves a term"},
  5: {"zh": "剩下的就是邊界積分", "en": "what is left is the boundary integral"},
  6: {"zh": "加起來，證完", "en": "add up, and it is proved"},
  7: {"zh": "有度量，就有法向量", "en": "a metric gives a normal vector"},
  8: {"zh": "(6.5)：只看法向的分量", "en": "(6.5): only the normal part counts"},
  9: {"zh": "(6.6)：常見的樣子", "en": "(6.6): the familiar form"},
  10: {"zh": "裡面的總和，邊上就知道", "en": "the edge knows the total"},
 }

 def _circ(self, w, col, sw=2.8, c=(0, 0), r=1.0):
  return self._arc(w, 0, 2 * PI, col, sw, r=r, c=c)

 def _b0(self):
  w = self._fig(-1.5, -1.15, 2.1, 1.15); f = [self._circ(w, INK, 2.8)]
  f += [self._circ(w, DIM, 3, c=(1.7, 0.55), r=0.28), self._circ(w, ACCENT_B, 3, c=(-0.3, 0), r=0.36), self._circ(w, ACCENT_A, 3, c=(0.75, -0.66), r=0.3)]
  return self._page(f, [("1", DIM), ("2", ACCENT_B), ("3", ACCENT_A)],
   ("三種位置，分開檢查", "three positions, checked one by one"),
   ("定理的兩邊對 ρ 都是線性的。所以用單位分割把 ρ 切開，只要每一塊都對，加起來就對",
    "both sides of the theorem are linear in ρ. So cut ρ with a partition of unity: if it holds for each piece, it holds for the sum",
    "每一塊的支集都在一張卡裡，卡只有三種，所以只剩三種情況：在外面、在裡面、跨在邊界上。第三種才有東西留下來",
    "each piece lives in one chart, and charts come in three kinds: outside, inside, or across the boundary. Only the last leaves anything"),
   grid=(("", "supp ρ", "∫ ₍ D ₎  div", "∫ ₍ ∂D ₎"), [(("1", "U ∩ D  =  ∅", "0", "0"), DIM), (("2", "U  ⊂  D", "0", "0"), ACCENT_B), (("3", "U ∩ ∂D  ≠  ∅", "?", "?"), ACCENT_A)]), xs=(1.15, 2.65, 4.25, 5.55), w=1.7)

 def _b1(self):
  at = self._graph(-1.3, 1.3, -1.7, 1.7); f = [self._axis(at, -1.3, 1.3), self._plot(at, H, -1.3, 1.3, ACCENT_B, 2.8), self._plot(at, DH, -1.3, 1.3, WARN, 2.4)]
  return self._page(f, [("h   =   ( 1 − x ² ) ²", ACCENT_B), ("h ′", WARN), ("| x |   ≥   1   :   h = 0", DIM)],
   ("走完全程，又回到 0", "after the whole trip, back to 0"),
   ("完全在外面，兩邊都是零。完全在裡面，邊界上是零，所以要證明裡面的積分也是零",
    "a piece outside gives zero on both sides. For a piece inside, the boundary gives zero, so the inner integral must vanish too",
    "先看一維：導數積分，等於終點減起點，而函數在兩頭都已經是零。右表一路積過去，先升後降，最後剛好抵銷",
    "in dimension one: integrating a derivative gives end minus start, and the function is zero at both. It rises, falls, and cancels"),
   grid=(("b", "∫ ₍ [−1,b] ₎  h ′"), tab([(frac(b), ms(float(H(b)))) for b in B1])), w=2.2)

 def _b2(self):
  w = self._fig(-1.5, -1.3, 1.5, 1.3); f = [self._path(w, [(-1.25, -1.25), (1.25, -1.25), (1.25, 1.25), (-1.25, 1.25), (-1.25, -1.25)], DIM, 1.8)]
  for c in (0.1, 0.4, 0.75):                    # level lines of H(x) H(y)
   q = []
   for k in range(81):
    a = 2 * PI * k / 80; lo, hi = 0.0, 1.45
    for _ in range(40):
     m = (lo + hi) / 2; lo, hi = (m, hi) if H(m * math.cos(a)) * H(m * math.sin(a)) > c else (lo, m)
    q.append((lo * math.cos(a), lo * math.sin(a)))
   f.append(self._path(w, q, ACCENT_B, 1.8))
  f += [self._seg(w, (-1.25, y), (1.25, y), c, 2.2) for y, c in ((0, WARN), (0.5, ACCENT_A), (0.75, INK))]
  return self._page(f, [("y   =   0", WARN), ("y   =   1 / 2", ACCENT_A), ("y   =   3 / 4", INK), ("[ − R , R ] ⁿ", DIM)],
   ("每條線上，升的和降的一樣多", "on each line, rise equals fall"),
   ("高維的時候，補零變成一個大方塊，再用逐次積分：要對哪個座標微分，就先對那個座標積分，每條線都得到零",
    "in higher dimensions extend by zero to a big box and integrate one variable at a time, starting with the one being differentiated",
    "書上 422 頁的式子，對這個座標積分完之後，後面還留著它的 d，那是多印的。這樣每一項都是零，情況二證完",
    "on page 422 the formula still lists the d of that variable after it is integrated out, which is a slip. Every term is zero: case II is done"),
   grid=(("y", "x  <  0", "x  >  0", "Σ"), tab([(frac(y), ms(float(H(y))), ms(-float(H(y))), "0") for y in B2])))

 def _half(self, sw=2.2):
  w = self._fig(-1.7, -1.0, 1.7, 1.45); f = [self._seg(w, (-1.7, 0), (1.7, 0), WARN, 3.2), self._path(w, [(-1.3, 0), (-1.3, 1.35), (1.3, 1.35), (1.3, 0)], DIM, 1.8)]
  q = [(0.95 * math.cos(2 * PI * k / 80), 0.25 + 0.9 * math.sin(2 * PI * k / 80)) for k in range(81)]; run = []; side = None
  for p in q + [None]:
   s = None if p is None else p[1] >= 0
   if run and s != side: f += [self._path(w, run, ACCENT_B if side else DIM, sw)] if len(run) > 1 else []; run = []
   if p is not None: run.append(p); side = s
  return w, f

 def _b3(self):
  w, f = self._half(2.8)
  rows = [(("v ¹  =  1", "0", "0", "0"), ACCENT_B), (("v ¹  =  − 1", "0", "0", "0"), ACCENT_B), (("v ²  =  R", "0", "0", "0"), ACCENT_B), (("v ²  =  0", *[ms(float(G(x, Q(0)))) for x in (Q(0), Q(1, 4), Q(1, 2))]), WARN)]
  return self._page(f, [("supp ρ", ACCENT_B), ("v ⁿ   =   0", WARN), ("g   =   X ⁿ ρ ₍ α ₎", INK)],
   ("四條邊，只有底邊不是 0", "of four sides, only the bottom is not 0"),
   ("跨在邊界上的時候，D 在卡上佔上半邊，所以方塊只取上半，底邊剛好貼著邊界",
    "across the boundary, D fills the upper half of the chart. So we use only the upper half of the box, whose bottom lies on the boundary",
    "沿著邊界的方向，兩頭還是零，所以跟剛才一樣，積分是零。只有最後一個方向不同：它從底邊出發，那裡不是零",
    "along the boundary both ends are still zero, so those terms vanish as before. Only the last direction starts where g is not zero"),
   grid=(("g", "0", "1 / 4", "1 / 2"), rows))

 def _b4(self):
  at = self._graph(-0.9, 1.5, -0.2, 1.1); g = lambda y: H(y - 0.25)
  f = [self._axis(at, -0.9, 1.5), self._plot(at, g, -0.9, 0, DIM, 1.8, 40), self._plot(at, g, 0, 1.5, ACCENT_B, 2.8), self._curve([at(0, 0), at(0, g(0))], WARN, sw=3.2), self._dot(at(0, g(0)), WARN, 0.06), self._dot(at(1.25, 0), ACCENT_B, 0.06)]
  return self._page(f, [("g ( 0 , v ² )", ACCENT_B), ("g ( 0 , 0 )   =   0.8789", WARN), ("v ²   ≥   0", INK)],
   ("積分等於底邊的值，加上負號", "the value at the bottom, with a minus"),
   ("沿著最後一個方向積分：終點是零，起點是邊界上的值。終點減起點，就是負的邊界值",
    "integrate along the last direction: the end is zero, the start is the value on the boundary. End minus start is minus that value",
    "每一條直線都這樣，再沿著邊界積起來，情況三的左邊就剩下一個邊界上的積分。右表是四條直線",
    "this happens on every vertical line. Integrating over the lines leaves one integral over the boundary. Four lines are listed"),
   grid=(("v ¹", "g ( v ¹ , 0 )", "∫ ₍ [0,R] ₎  ∂ g / ∂ v ²"), tab([(frac(x), ms(float(G(x, Q(0)))), ms(-float(G(x, Q(0))))) for x in B4])), w=2.0)

 def _b5(self):
  w = self._fig(-1.7, -0.9, 1.7, 0.95); f = [self._seg(w, (-1.7, 0), (1.7, 0), INK, 3)]
  for x, v, c in ((-1.1, 0.7, WARN), (0.5, -0.7, ACCENT_A)): f += self._vec(w, (x, 0), (0.25, v), c, 3)
  f += self._vec(w, (-0.45, 0.0), (0.6, 0), ACCENT_B, 3.4) + [self._sym(self._pt(w, 0, 0.72)[1], "D", INK, 16, x=self._pt(w, 1.25, 0)[0], w=0.4)]
  sg = lambda v: "1" if v < 0 else ("0" if v == 0 else "− 1"); col = lambda v: ACCENT_A if v < 0 else (ACCENT_B if v == 0 else WARN)
  return self._page(f, [("X ⁿ   >   0", WARN), ("X ⁿ   =   0", ACCENT_B), ("X ⁿ   <   0", ACCENT_A)],
   ("第二欄和最後一欄相同", "column two equals the last column"),
   ("剩下的是負的 X 最後一個分量乘 ρ。上一集算過，邊界密度是那個分量的絕對值乘 ρ，正負號往外是正的",
    "what is left is minus the last component of X, times ρ. The boundary density has its absolute value, and the sign is plus for outward",
    "D 在上面，往外就是往下，分量是負的，再加負號剛好變成正的。所以兩邊完全相同，情況三證完",
    "D lies above, so outward is downward: a negative component, and the minus sign makes it positive. Both sides agree, which ends case III"),
   grid=(("X ⁿ", "− X ⁿ", "ε ₍ X ₎", "ε ₍ X ₎ | X ⁿ |"), [((frac(v), frac(-v), sg(v), frac(-v)), col(v)) for v in (2, Q(1, 2), 0, Q(-1, 2), -3)]))

 def _b6(self):
  at = self._graph(-1, 1, 0, 1.08); f = [self._axis(at, -1, 1), self._axis(at, -1, 1, 1)] + [self._plot(at, g, -1, 1, c, 2.6) for (_, g, *_), c in zip(GS, (ACCENT_A, ACCENT_B, WARN))]
  return self._page(f, [("D  :   r   ≤   1", INK), ("X   =   ( 1 , 0 )", INK), ("g ₁ + g ₂ + g ₃   =   1", DIM)],
   ("每一列兩邊相等，總和也相等", "equal row by row, so equal in total"),
   ("每一塊兩邊都相等，加起來也相等，定理證完。有限塊就夠，因為 ρ 的支集緊緻",
    "each piece satisfies the equation, so the sum does, and the theorem is proved. Finitely many pieces suffice: the support is compact",
    "右表把圓盤上的 1 切成三塊，各自算兩邊。單獨一塊不是零，加起來是零。這三塊只是示範相加，不是照三種卡切的",
    "the table splits 1 on the disc into three pieces. They only illustrate the adding up; they are not cut to fit the three kinds of chart"),
   grid=(("g ₍ j ₎", "∫ ₍ D ₎  div", "∫ ₍ ∂D ₎"), [((s, v, v), c) for (s, _, _, v, _), c in zip(GS, (ACCENT_A, ACCENT_B, WARN))] + [(("1", "0", "0"), INK)]), w=2.0)

 def _tan(self, extra=()):
  w = self._win([((-1.05, -1.05), (1.75, 1.05))], FIG[0], FIG[1], 3.1, 1.72); p = tuple(map(float, NN)); f = self._ball(w)
  q = lambda s, t: tuple(p[i] + s * A_[i] * 0.55 + t * B_[i] / 5 * 0.55 for i in range(3))
  f += [self._space(w, [q(-1, -1), q(1, -1), q(1, 1), q(-1, 1), q(-1, -1)], ACCENT_B, 2.2)] + self._vec3(w, p, [0.75 * c for c in p], ACCENT_A, 3.2)
  for v, c in extra: f += self._vec3(w, p, v, c, 3.0)
  return f + [self._dot(self._pt(w, *iso(p)), INK, 0.05)]

 def _b7(self):
  return self._page(self._tan(), [("n   =   ( 0 , 4 / 5 , 3 / 5 )", ACCENT_A), ("T ₍ x ₎ ( ∂ D )", ACCENT_B), ("‖ n ‖   =   1", INK)],
   ("兩欄相同，因為 n 垂直而且長度是 1", "equal, since n is perpendicular of length 1"),
   ("有了 Riemann 度量，可以量體積 d V；邊界借用同一個度量，就有自己的面積 d S。再取一個垂直邊界、往外的單位向量 n",
    "a Riemann metric gives a volume d V, and the boundary borrows it for an area d S. Take n, the outward unit vector normal to the boundary",
    "底面積乘上高 1，體積的數值就等於底面積。所以 d S 就是把 n 放進 d V 的最後一格。例子是單位球面上的一點",
    "a base times height 1 has a volume equal to the base. So d S is d V with n in the last slot. The example is a point of the unit sphere"),
   grid=(("ξ ₁", "ξ ₂", "d S", "d V ( ξ ₁ , ξ ₂ , n )"), tab([(vec(a), vec(b), str(dS(a, b)), frac(dV(a, b, NN))) for a, b in TP])), xs=(1.45, 2.95, 4.10, 5.40))

 def _b8(self):
  x = (0.35, 0.95, 0.10)
  return self._page(self._tan([(x, WARN)]), [("n", ACCENT_A), ("X", WARN), ("X   =   ( X , n ) n  +  m", INK)],
   ("體積 = 底 × 高", "volume is base times height"),
   ("把 n 換成任意的 X，體積就是底面積乘上高，高是 X 在 n 方向的分量。沿著邊界的那一部分 m 沒有貢獻",
    "put any X in place of n: the volume is the base times the height, the component of X along n. The part m along the boundary adds nothing",
    "所以邊界密度就是內積的絕對值乘 d S，而內積的正負號正好就是往外或往裡。兩個合起來，絕對值就消失了",
    "so the boundary density is the absolute product times d S. The sign of the product says out or in, and together the absolute value goes"),
   grid=(("X", "( X , n )", "| ( X , n ) | d S", "d V ₍ X ₎"), tab([(vec(v), frac(dot(v, NN)), frac(abs(dot(v, NN)) * 5), frac(dV(A_, B_, v))) for v in X8])), xs=(1.40, 2.65, 4.10, 5.50))

 def _b9(self):
  w = self._fig(-3.1, -2.6, 3.1, 2.6); f = [self._circ(w, ACCENT_A, 2.8, r=2), self._circ(w, WARN, 2.8, r=1)]
  for k in range(8):
   c, s = math.cos(PI / 4 * k), math.sin(PI / 4 * k); f += self._vec(w, (2 * c, 2 * s), (0.6 * c, 0.6 * s), ACCENT_A, 2.4, 0.08) + self._vec(w, (c, s), (-0.6 * c, -0.6 * s), WARN, 2.4, 0.08)
  return self._page(f, [("ρ   =   f d V", INK), ("r   =   2   :   n", ACCENT_A), ("r   =   1   :   n", WARN)],
   ("圓環的內圈，往外是指向圓心", "on the inner rim, outward means inward"),
   ("現在得到最常見的樣子：散度的積分，等於 X 在往外法向量上的分量，沿著邊界積分",
    "now we have the familiar form: the integral of the divergence is the integral over the boundary of X along the outward normal",
    "左圖是圓環，離開 D 的方向在外圈朝外，在內圈朝圓心，所以內圈的貢獻常常要減掉。右表都取 f = 1",
    "for a ring, leaving D means outward on the big circle and toward the centre on the small one. In the table f = 1 throughout"),
   grid=(("D", "X", "∫ ₍ D ₎  div", "∫ ₍ ∂D ₎  ( X , n ) d S"), tab(EX)), xs=(1.25, 2.90, 4.10, 5.45), w=1.45)

 def _b10(self):
  w = self._fig(-1.1, -1.1, 3.5, 1.1); f = [self._circ(w, ACCENT_B, 3), self._path(w, [(1.5, -0.9), (3.3, -0.9), (3.3, 0.9), (1.5, 0.9), (1.5, -0.9)], WARN, 3)] + [self._ring(*self._pt(w, x, y)[:2], 0.08, WARN) for x in (1.5, 3.3) for y in (-0.9, 0.9)]
  return self._page(f, [("∂ D", ACCENT_B), ("?", WARN)],
   ("四步就證完了", "the proof in four steps"),
   ("整理一下：切開、補零、逐次積分，最後每條線都用微積分基本定理。高維的定理，靠的還是一維的定理",
    "to sum up: cut, extend by zero, integrate one variable at a time, and use the fundamental theorem of calculus on every line",
    "可是正方形有角，現在的定理還不能用，連長方體都不行。下一集處理有稜有角的區域，這一章就結束了",
    "but a square has corners, and the theorem does not cover it yet, nor any box. Next we admit edges and corners, which ends the chapter"),
   rows=[("ρ   =   Σ  g ₍ j ₎ ρ", INK), ("U ∩ D   =   ∅      :      0   =   0", DIM), ("U   ⊂   D      :      0   =   0", ACCENT_B), ("v ⁿ   ≥   0      :      − ∫  X ⁿ ρ ₍ α ₎   =   ∫  ε ₍ X ₎ ρ ₍ X ₎", ACCENT_A)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE125ZH, AdvCalcE125EN = make(AdvCalcE125Base, "125", prefix="AdvCalcE")

"""advcalc E127 -- chapter 11, opening and section 1 (book pp. 429 - 433 top).

Exterior differential forms: definition, change of chart, wedge product,
pullback, and computing in coordinates, (1.1) - (1.14).

Ours: every curve, map, form and number. The degree is called k here, where the
book uses q. Slips named on screen: page 430 prints the associative law with
omega_2 twice; page 431 promises the formula for D_X in section 3, it is in
section 6; the last entry of the matrix in (1.10) has y for x in the denominator.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX
from manim_lessons.lessons.advcalc.forms import gens, integ, line
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab, vec
from manim_lessons.lessons.advcalc.space import SADDLE, SpaceArt, iso
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
(x, y, z), (dx, dy, dz) = gens(3)
(u, v), (du, dv) = gens(2)

# ── beat 0: w = y dx + 2 x dy along C(t) = ( t , t^2 ), four clocks ──
W0 = v * du + 2 * u * dv
CL = [("s", lambda s: s, lambda s: 1, 1), ("s ²", lambda s: s * s, lambda s: 2 * s, 1), ("( s + s ² ) / 2", lambda s: (s + s * s) / 2, lambda s: 0.5 + s, 1), ("1 − s", lambda s: 1 - s, lambda s: -1, -1)]
for _, t, dt, sg in CL:
 assert abs(line(W0, lambda s: (t(s), t(s) ** 2), lambda s: (dt(s), 2 * t(s) * dt(s)), 0, 1) - sg * 5 / 3) < 1e-9

# ── beat 1: w = x dx ^ dy at ( 2 , 1 ) ──────────────────────────────
W1 = u * du * dv; V1 = [((1, 0), (0, 1)), ((0, 1), (1, 0)), ((2, 1), (1, 3)), ((1, 3), (2, 1)), ((1, 2), (1, 2))]
R1 = [(a, b, W1.on((2, 1), a, b)) for a, b in V1]; assert [r[2] for r in R1] == [2, -2, 10, -10, 0]

# ── beat 2: dx ^ dy in polar coordinates, at theta = 0 and pi / 2 ───
R2 = [("( 1 , 0 )", (1, 0), (0, 1)), ("( 2 , 0 )", (1, 0), (0, 2)), ("( 2 , π / 2 )", (0, 1), (-2, 0)), ("( 1 / 2 , π / 2 )", (0, 1), (Q(-1, 2), 0))]
R2 = [(p, a, b, (du * dv).on((0, 0), a, b)) for p, a, b in R2]; assert [r[3] for r in R2] == [1, 2, 2, Q(1, 2)]

# ── beat 3: the sign ( -1 )^( p k ) ─────────────────────────────────
PR = [(1, 1, dx, dy), (1, 2, dx, dy * dz), (2, 1, dx * dy, dz), (1, 1, dx, dx)]
assert all((b * a) == ((-1) ** (p * k)) * (a * b) for p, k, a, b in PR)

# ── beat 4: phi( x , y ) = ( x , x y ) turns cells over for x < 0 ───
PH = [u, u * v]; P4 = (du * dv).pull(PH); assert P4 == u * du * dv

# ── beat 5: pulled back to the circle; exact in cos and sin ─────────
assert all(abs(-math.sin(t) * -math.sin(t) + math.cos(t) * math.cos(t) - 1) < 1e-12 for t in (0.3, 2, 5))

# ── beat 6: X = ( x , 2 y ), flow ( e^t x , e^2t y ), w = dx ^ dy ───
R6 = [(s, math.exp(3 * t), (math.exp(3 * t) - 1) / t) for s, t in (("1 / 10", 0.1), ("1 / 100", 0.01), ("1 / 1000", 0.001))]

# ── beat 8: y1 = u + v^2 , y2 = u v ─────────────────────────────────
Y1, Y2 = u + v * v, u * v; P8 = Y1.d() * Y2.d(); assert P8 == (u - 2 * v * v) * du * dv

# ── beat 9: the surface ( u , v , u v ) ─────────────────────────────
S9 = [u, v, u * v]; R9 = [(w.show(), w.pull(S9).show("uv"), frac(w.pull(S9).at((Q(1, 2), Q(1, 2)), (0, 1)))) for w in (dx * dy, dx * dz, dy * dz, z * dx * dy)]
assert [r[2] for r in R9] == ["1", "1 / 2", "− 1 / 2", "1 / 4"]


class AdvCalcE127Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 127

 MODE_LABEL = {
  0: {"zh": "沿著曲線積分，不管走多快", "en": "along a curve, at any speed"},
  1: {"zh": "定義：k 次外微分形式", "en": "an exterior form of degree k"},
  2: {"zh": "(1.1)：換一張卡", "en": "(1.1): another chart"},
  3: {"zh": "外積：交換要看次數", "en": "the wedge product and its sign"},
  4: {"zh": "(1.4)：把形式拉回來", "en": "(1.4): pulling a form back"},
  5: {"zh": "(1.5)、(1.6)：拉回很聽話", "en": "(1.5), (1.6): pullback behaves well"},
  6: {"zh": "沿著流動微分", "en": "differentiating along a flow"},
  7: {"zh": "(1.7)：用座標寫出來", "en": "(1.7): writing it in coordinates"},
  8: {"zh": "(1.9)：代進去，再整理", "en": "(1.9): substitute and collect"},
  9: {"zh": "(1.13)：拉回到曲面上", "en": "(1.13): back to a surface"},
  10: {"zh": "跟密度差在哪裡", "en": "how it differs from a density"},
 }

 def _b0(self):
  w = self._fig(-0.35, -0.15, 1.35, 1.2); C = lambda t: (t, t * t)
  f = [self._path(w, [C(k / 40) for k in range(41)], ACCENT_B, 3)] + [self._dot(self._pt(w, *C(k / 5)), INK, 0.045) for k in range(6)]
  for t in (0.4, 0.8): f += self._vec(w, C(t), (0.28, 0.56 * t), ACCENT_A, 3)
  return self._page(f, [("C ( t )   =   ( t , t ² )", ACCENT_B), ("C ′", ACCENT_A), ("ω   =   y d x  +  2 x d y", INK)],
   ("快慢沒關係，只有方向有關係", "speed does not matter, direction does"),
   ("第九章的線性微分形式，可以沿著曲線積分：每一刻把速度交給它，再對時間積分。換一個時鐘，只要不倒著走，答案不變",
    "a linear form can be integrated along a curve: feed it the velocity and integrate in time. Another clock gives the same, unless it runs back",
    "右表是同一條曲線、四種走法。最後一種倒著走，差一個負號。這一章要找能在 k 維曲面上這樣積分的東西",
    "the table walks one curve in four ways. The last runs backward and flips the sign. This chapter does the same for surfaces of dimension k"),
   grid=(("t ( s )", "∫  ⟨ B ′ , ω ⟩ d s"), [((a, "5 / 3" if sg > 0 else "− 5 / 3"), ACCENT_B if sg > 0 else WARN) for a, _, _, sg in CL]))

 def _b1(self):
  w = self._fig(-0.4, -0.3, 3.6, 4.3); a, b = (2, 1), (1, 3)
  f = [self._path(w, [(2, 1), (3, 4), (1, 3)], DIM, 1.8)] + self._vec(w, (0, 0), a, ACCENT_A, 3.2) + self._vec(w, (0, 0), b, ACCENT_B, 3.2)
  return self._page(f, [("ω   =   x d x ∧ d y", INK), ("ξ ₁   =   ( 2 , 1 )", ACCENT_A), ("ξ ₂   =   ( 1 , 3 )", ACCENT_B)],
   ("交換兩個向量，就變號", "swap the two vectors, flip the sign"),
   ("k 次外微分形式：在每一點，給 k 個切向量，吐出一個數。對每個向量都是線性的，交換其中兩個就變號",
    "a form of degree k: at every point it takes k tangent vectors to a number. It is linear in each, and swapping two changes the sign",
    "右表在點 ( 2 , 1 )：有正負號的面積，再乘上 x = 2。k = 1 就是第九章的線性微分形式。書上的次數記作 q，這裡寫 k",
    "the table is at ( 2 , 1 ): signed area times x = 2. For k = 1 we are back to linear forms. The book writes q for the degree; we write k"),
   grid=(("ξ ₁", "ξ ₂", "ω ( ξ ₁ , ξ ₂ )"), [((vec(a), vec(b), frac(c)), ACCENT_B if c > 0 else (WARN if c < 0 else DIM)) for a, b, c in R1]))

 def _b2(self):
  a, b = self._two(((0, 0), (2.6, 2.6)), ((0, 0), (2.6, 2.6)), 1.35); f = self._cross(a, 0, 2.6, 0, 2.6) + self._cross(b, 0, 2.6, 0, 2.6)
  f += [self._poly(a, [(1, 0.5), (2, 0.5), (2, 1.1), (1, 1.1)], ACCENT_B, 2.8)]; P = lambda r, t: (r * math.cos(t), r * math.sin(t)); N = 20
  f += [self._path(b, [P(1 + k / N, 0.5) for k in range(N + 1)] + [P(2, 0.5 + 0.6 * k / N) for k in range(N + 1)] + [P(2 - k / N, 1.1) for k in range(N + 1)] + [P(1, 1.1 - 0.6 * k / N) for k in range(N + 1)], ACCENT_A, 2.8)]
  f += self._tags("( r , θ )", ACCENT_B, "( x , y )", ACCENT_A)
  return self._page(f, [("ω   =   d x ∧ d y", ACCENT_A), ("x   =   r cos θ", INK), ("y   =   r sin θ", INK), ("ω   =   r d r ∧ d θ", ACCENT_B)],
   ("最後一欄永遠是 r", "the last column is always r"),
   ("同一個形式，在兩張卡上寫法不同。換算的規則只有一句：先用 Jacobi 矩陣把向量送過去，再交給那邊的形式",
    "one form looks different in two charts. There is a single rule: send the vectors across by the Jacobian matrix, then evaluate there",
    "右表把 ( r , θ ) 卡的兩個座標向量送過去再算。換卡是光滑的，所以說形式光滑，用哪張卡檢查都一樣",
    "the table sends across the two coordinate vectors of ( r , θ ). Changes of chart are smooth, so any chart can be used to check smoothness"),
   grid=(("( r , θ )", "J e ₁", "J e ₂", "ω"), tab([(p, vec(a), vec(b), frac(c)) for p, a, b, c in R2])), w=1.35)

 def _b3(self):
  a, b = self._two(((-1.25, -1.25), (1.25, 1.25)), ((-1.25, -1.25), (1.25, 1.25)), 1.35); f = []
  for w, c, s in ((a, ACCENT_B, 1), (b, WARN, -1)):
   f += [self._poly(w, [(-1, -1), (1, -1), (1, 1), (-1, 1)], DIM, 1.8), self._arc(w, -s * 0.6, s * 4.2, c, 3, r=0.55)]
   e = s * 4.2; p = (0.55 * math.cos(e), 0.55 * math.sin(e)); d = (-s * math.sin(e) * 0.12, s * math.cos(e) * 0.12); f += self._vec(w, p, d, c, 3, 0.10)
  f += self._tags("d x ∧ d y", ACCENT_B, "d y ∧ d x", WARN)
  return self._page(f, [("d y ∧ d x   =   − d x ∧ d y", INK), ("d x ∧ d x   =   0", DIM)],
   ("只有兩個次數都是奇數才變號", "the sign flips only if both are odd"),
   ("兩個形式可以相乘，一點一點地乘，次數相加。交換順序時，要看兩個次數的乘積是奇數還是偶數",
    "two forms multiply point by point, and their degrees add. On exchanging them, the sign depends on whether the product of degrees is odd",
    "函數是零次形式，相乘就是普通的乘法。結合律也成立；書上 430 頁那一行把第三個形式印成了第二個",
    "functions are forms of degree zero, with the ordinary product. The associative law holds too; page 430 prints the third form as the second"),
   grid=(("p , k", "ω ₁", "ω ₂", "ω ₂ ∧ ω ₁"), [((f"{p} , {k}", a.show(), b.show(), "0" if not (a * b).t else ("ω ₁ ∧ ω ₂" if b * a == a * b else "− ω ₁ ∧ ω ₂")), WARN if p * k % 2 else ACCENT_B) for p, k, a, b in PR]))

 def _b4(self):
  a, b = self._two(((-1.7, -0.3), (1.7, 1.3)), ((-1.7, -1.6), (1.7, 1.6)), 1.3); f = self._cross(a, -1.7, 1.7, -0.2, 1.3) + self._cross(b, -1.7, 1.7, -1.5, 1.5)
  F = lambda p: (p[0], p[0] * p[1])
  for s, c in ((1, ACCENT_B), (-1, WARN)):
   q = [(0.6 * s, 0.2), (1.4 * s, 0.2), (1.4 * s, 1), (0.6 * s, 1)]; f += [self._poly(a, q, DIM, 1.6), self._poly(b, [F(p) for p in q], DIM, 1.6)]
   o = (q[0][0] if s > 0 else q[1][0], 0.2); f += self._vec(a, o, (0.8, 0), ACCENT_A, 3) + self._vec(a, o, (0, 0.8), c, 3) + self._vec(b, F(o), (0.8, 0.16), ACCENT_A, 3) + self._vec(b, F(o), (0, 0.8 * o[0]), c, 3)
  f += self._tags("M ₁", INK, "M ₂", INK)
  return self._page(f, [("φ ( x , y )   =   ( x , x y )", INK), ("ω   =   d x ∧ d y", ACCENT_A), ("φ * ω   =   x d x ∧ d y", ACCENT_B)],
   ("形式記得有沒有翻面", "a form remembers being turned over"),
   ("有一個可微映射，就能把右邊的形式拉回左邊：先把切向量送過去，再交給右邊的形式。k = 0 就是拉回函數",
    "any differentiable map pulls a form back: send the tangent vectors across, then evaluate. For k = 0 this is pulling back a function",
    "跟密度的做法一樣，只是沒有絕對值。x 是負的時候，映射把格子翻過來，形式得到負號，密度卻看不出來",
    "densities work the same way, with an absolute value. Where x is negative the map turns cells over: the form sees it, the density does not"),
   grid=(("x", "φ * ω", "| d x d y |"), [((str(t).replace("-", "− "), frac(P4.at((t, 0), (0, 1))), str(abs(t))), ACCENT_B if t > 0 else (DIM if t == 0 else WARN)) for t in (2, 1, 0, -1, -2)]))

 def _b5(self):
  w = self._fig(-1.5, -1.3, 1.5, 1.3); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2.8)]
  for k in range(6): t = PI / 3 * k; f += self._vec(w, (math.cos(t), math.sin(t)), (-0.5 * math.sin(t), 0.5 * math.cos(t)), ACCENT_A, 2.6, 0.09)
  return self._page(f, [("φ ( t )   =   ( cos t , sin t )", ACCENT_B), ("φ * d x   =   d ( cos t )", INK), ("φ * d y   =   d ( sin t )", INK)],
   ("二次形式拉回曲線，一定是 0", "a 2-form pulled back to a curve is 0"),
   ("拉回保持加法，也保持外積。所以只要會拉回座標函數的 d，其他的都能一步一步算出來",
    "pullback respects sums and wedge products. So it is enough to pull back the d of each coordinate, and the rest follows step by step",
    "這裡的映射不必是一對一，兩邊的維度也可以不同。曲線只有一個方向，放不下兩個不同的向量，所以最後一列是零",
    "the map need not be one to one, and dimensions may differ. A curve has one direction only, with no room for two vectors: the last row is 0"),
   grid=(("ω", "φ * ω"), [(("d x", "− sin t d t"), ACCENT_B), (("d y", "cos t d t"), ACCENT_B), (("− y d x  +  x d y", "( sin ² t + cos ² t ) d t   =   d t"), ACCENT_A), (("d x ∧ d y", "0"), WARN)]), xs=(1.75, 4.55), w=(1.9, 3.1))

 def _b6(self):
  w = self._fig(-0.15, -0.15, 2.6, 2.3); f = self._cross(w, 0, 2.6, 0, 2.3)
  for t, c, s in ((0, INK, 2.6), (0.2, ACCENT_B, 2.4), (0.4, ACCENT_A, 2.8)):
   p, q = math.exp(t), math.exp(2 * t); f.append(self._poly(w, [(0.6 * p, 0.35 * q), (1.5 * p, 0.35 * q), (1.5 * p, 0.95 * q), (0.6 * p, 0.95 * q)], c, s))
  return self._page(f, [("X   =   ( x , 2 y )", INK), ("ω   =   d x ∧ d y", INK), ("φ ₍ t ₎ * ω   =   e ³ ᵗ ω", ACCENT_A), ("D ₍ X ₎ ω   =   3 ω", ACCENT_B)],
   ("最後一欄趨近 3", "the last column tends to 3"),
   ("跟函數、密度一樣，讓形式沿著向量場的流動拉回，再對時間微分，就得到它的 Lie 導數",
    "as for functions and densities, pull the form back along the flow of a vector field and differentiate in time: its Lie derivative",
    "左圖的方塊被流動放大，面積是 e ³ ᵗ 倍。書上說好用的公式在第 3 節，其實是在第 6 節",
    "the flow enlarges the box, whose area grows by the factor e ³ ᵗ. The book promises a handy formula in section 3; it comes in section 6"),
   grid=(("t", "e ³ ᵗ", "( e ³ ᵗ − 1 ) / t"), tab([(a, ms(b), ms(c)) for a, b, c in R6])))

 def _b7(self):
  E = [(0, 0, 0), (1.35, 0, 0), (0, 1.35, 0), (0, 0, 1.35)]; w = self._win([[iso(p) for p in E] + [iso((1, 1, 0)), iso((1, 0, 1)), iso((0, 1, 1))]], FIG[0], FIG[1], 2.8, 1.72)
  f = [self._space(w, [(0, 0, 0), a, tuple(p + q for p, q in zip(a, b)), b, (0, 0, 0)], c, 3) for a, b, c in (((1, 0, 0), (0, 1, 0), ACCENT_B), ((1, 0, 0), (0, 0, 1), ACCENT_A), ((0, 1, 0), (0, 0, 1), WARN))]
  f += [self._space(w, [E[0], e], INK, 1.6) for e in E[1:]]
  return self._page(f, [("d x ∧ d y", ACCENT_B), ("d x ∧ d z", ACCENT_A), ("d y ∧ d z", WARN)],
   ("從 n 個座標裡選 k 個", "choose k of the n coordinates"),
   ("在一張卡裡，每個 k 次形式都能唯一寫成這些基本形式的組合。指標從小排到大，係數是函數",
    "in a chart every form of degree k is a unique combination of these basic ones, with increasing indices and functions as coefficients",
    "形式光滑，就是所有係數都光滑。右表是基本形式的個數；次數超過維度，就只剩零",
    "the form is smooth exactly when all its coefficients are. The table counts the basic forms; beyond the dimension only zero is left"),
   grid=(("n", "k = 1", "k = 2", "k = 3", "k = 4"), tab([(str(n), *[str(math.comb(n, k)) for k in range(1, 5)]) for n in (1, 2, 3, 4)])), xs=(1.45, 2.55, 3.55, 4.55, 5.55), w=1.0)

 def _b8(self):
  a, b = self._two(((-0.1, -0.1), (1.1, 1.1)), ((-0.1, -0.1), (2.1, 1.1)), 1.35); F = lambda s, t: (s + t * t, s * t); K = [k / 4 for k in range(5)]
  f = [self._path(w, [g(k, j / 20) if h else g(j / 20, k) for j in range(21)], c, 1.9) for w, g, c in ((a, lambda s, t: (s, t), ACCENT_B), (b, F, ACCENT_A)) for k in K for h in (0, 1)]
  f += self._tags("( u , v )", ACCENT_B, "( y ¹ , y ² )", ACCENT_A)
  return self._page(f, [("y ¹   =   u + v ²", INK), ("y ²   =   u v", INK), ("d u ∧ d u   =   0", DIM)],
   ("不必背行列式，乘開就好", "no determinant to learn: multiply out"),
   ("換座標只要兩件事：把每個 d y 換成 d x 的組合，再照外積的規則乘開。相同的相乘是零，交換就變號",
    "changing coordinates takes two things: replace each d y by a combination of the d x, and multiply out by the rules of the wedge",
    "整理出來的係數就是 Jacobi 行列式，也就是 (1.10)。書上這條式子矩陣的最後一格，分母的 y 應該是 x",
    "the coefficients that come out are Jacobian determinants, (1.10). In the last entry of its matrix the book has y for x in the denominator"),
   rows=[("d y ¹   =   d u  +  2 v d v", ACCENT_B), ("d y ²   =   v d u  +  u d v", ACCENT_B), ("d y ¹ ∧ d y ²   =   u d u ∧ d v  +  2 v ² d v ∧ d u", INK), ("=   ( u − 2 v ² ) d u ∧ d v", ACCENT_A)])

 def _b9(self):
  S = lambda a, b: (a, b, a * b); k5 = [-1, -0.5, 0, 0.5, 1]; w = self._win([[iso(S(a, b), SADDLE) for a in (-1, 1) for b in (-1, 1)]], FIG[0], FIG[1], 3.0, 1.70)
  f = self._mesh(w, S, k5, k5, ACCENT_B, 1.5, view=SADDLE) + self._vec3(w, S(0.5, 0.5), (0.7, 0, 0.35), ACCENT_A, 3.4, view=SADDLE) + self._vec3(w, S(0.5, 0.5), (0, 0.7, 0.35), WARN, 3.4, view=SADDLE)
  return self._page(f, [("φ   =   ( u , v , u v )", ACCENT_B), ("φ * d z   =   v d u + u d v", INK), ("∂ φ / ∂ u", ACCENT_A), ("∂ φ / ∂ v", WARN)],
   ("最後一欄在 ( 1/2 , 1/2 )", "last column at ( 1/2 , 1/2 )"),
   ("拉回用的是同一套算法：把曲面的參數式代進去，乘開，整理。空間裡的二次形式，就變成參數平面上的二次形式",
    "pullback is computed the same way: put in the parametrisation, multiply out, collect. A 2-form in space becomes one in the parameter plane",
    "每個二次形式看的是曲面在某個座標平面上的影子，有正負號。下一集就用這個，在曲面上積分",
    "each basic 2-form sees the signed shadow of the surface on one coordinate plane. Next time we use this to integrate over surfaces"),
   grid=(("ω", "φ * ω", ""), tab(R9)), w=1.55)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.55, "ω", ACCENT_B, 1.1, 0.44), self._sbox(LX - 0.1, -0.35, "| det |", DIM, 1.3, 0.44), self._sbox(RX + 0.1, -0.35, "det", ACCENT_A, 1.3, 0.44)]
  f += self._arrow((FIG[0] - 0.3, 0.33), (LX, -0.11), DIM) + self._arrow((FIG[0] + 0.3, 0.33), (RX, -0.11), ACCENT_A)
  return self._page(f, [("ρ", DIM), ("ω", ACCENT_A)],
   ("少了絕對值，就多了方向", "drop the absolute value, gain direction"),
   ("整理一下：密度用絕對值，只有最高次，要用微分同胚才能拉回。形式保留正負號，各種次數都有，任何可微映射都能拉回",
    "to sum up: a density has an absolute value, top degree only, and needs a diffeomorphism. A form keeps the sign, in all degrees, for any map",
    "代價是：最高次的形式在兩張卡上可能差一個負號，還不能直接積分。下一集先把方向選好",
    "the price: in two charts a form of top degree may differ by a sign, so it cannot be integrated yet. Next we first choose an orientation"),
   grid=(("", "J", "k", "φ"), [(("ρ", "| det J |", "n", "M ₁ ≅ M ₂"), DIM), (("ω", "det J", "0 , 1 , … , n", "M ₁ → M ₂"), ACCENT_A)]))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE127ZH, AdvCalcE127EN = make(AdvCalcE127Base, "127", prefix="AdvCalcE")

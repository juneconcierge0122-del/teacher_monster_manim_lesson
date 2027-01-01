"""advcalc E131 -- chapter 11, section 5 (book pp. 449 - 451).

Stokes' theorem for mapped domains, homotopic curves, closed 1-forms on simply
connected manifolds, and what a hole does.

Ours: every surface, curve, form and number, the explicit potential of a closed
2-form in space (the book only says that one exists), and the table of H^k,
whose entries are standard values quoted without proof.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX
from manim_lessons.lessons.advcalc.forms import const, gens, integ, line
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab
from manim_lessons.lessons.advcalc.space import SpaceArt, iso
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
(x, y), (dx, dy) = gens(2)
(X, Y, Z), (DX, DY, DZ) = gens(3)
seg = lambda w, a, b: line(w, lambda t: tuple(p + t * (q - p) for p, q in zip(a, b)), lambda t: tuple(q - p for p, q in zip(a, b)), 0, 1)
ED = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))]
unit = lambda w: sum(c / (m[0] + 1) / (m[1] + 1) for m, c in w.t.get((0, 1), {}).items())   # over the unit square, exact

# ── beat 0: forms on the surface ( u , v , u v ) ────────────────────
S0 = [x, y, x * y]; R0 = []
for w in (Z * DX, X * DZ, Y * DX):
 a, b = unit(w.d().pull(S0)), sum(seg(w.pull(S0), p, q) for p, q in ED); assert abs(float(a) - b) < 1e-9; R0.append((w.show(), w.d().pull(S0).show("uv"), frac(a), frac(a)))

# ── beats 1, 2: from C0 = ( t , t^2 ) to C1 = ( t , 2 t - t^2 ) ─────
H = lambda t, s: (t, (1 - s) * t * t + s * (2 * t - t * t))
C0, C1 = (lambda t: (t, t * t), lambda t: (1, 2 * t)), (lambda t: (t, 2 * t - t * t), lambda t: (1, 2 - 2 * t))
R1 = [(s, H(Q(0), s), H(Q(1, 2), s), H(Q(1), s)) for s in (Q(0), Q(1, 4), Q(1, 2), Q(1))]; assert all(r[1] == (0, 0) and r[3] == (1, 1) for r in R1)
W2, N2 = 2 * x * y * dx + x * x * dy, y * dx; assert W2.d() == const(2, 0) and N2.d().t
for w, a, b in ((W2, 1, 1), (N2, 1 / 3, 2 / 3)): assert abs(line(w, *C0, 0, 1) - a) < 1e-9 and abs(line(w, *C1, 0, 1) - b) < 1e-9
HP = [x, (1 - y) * x * x + y * (2 * x - x * x)]; assert unit(N2.d().pull(HP)) == Q(1, 3) - Q(2, 3) and W2.d().pull(HP) == const(2, 0)   # the whole square

# ── beat 4: the angle form on the plane without the origin ──────────
ang = lambda c, dc, a, b: integ(lambda t: (c(t)[0] * dc(t)[1] - c(t)[1] * dc(t)[0]) / (c(t)[0] ** 2 + c(t)[1] ** 2), a, b)
circ = lambda r, m=0, s=1: (lambda t: (m + r * math.cos(t), s * r * math.sin(t)), lambda t: (-r * math.sin(t), s * r * math.cos(t)))
for (c, e), v in (((circ(1)), PI), ((circ(1, 0, -1)), -PI)): assert abs(ang(c, e, 0, PI) - v) < 1e-9
for (c, e), v in ((circ(2), 2 * PI), (circ(1, 3), 0)): assert abs(ang(c, e, 0, 2 * PI) - v) < 1e-7

# ── beats 5, 6: w = 2 x y dx + ( x^2 + 1 ) dy, f = x^2 y + y ────────
W5, F5 = 2 * x * y * dx + (x * x + 1) * dy, x * x * y + y; assert W5.d() == const(2, 0) and F5.d() == W5
P5 = [(1, 1), (2, 1), (1, 2), (-1, 3)]; R5 = []
for p in P5:
 a, b = (p[0], 0), (0, p[1]); v = F5.at(p); u = [seg(W5, (0, 0), a) + seg(W5, a, p), seg(W5, (0, 0), b) + seg(W5, b, p)]; assert all(abs(k - v) < 1e-8 for k in u); R5.append((p, v))
R6 = [(h, (F5.at((1 + h, 1)) - F5.at((1, 1))) / h, (F5.at((1, 1 + h)) - F5.at((1, 1))) / h) for h in (Q(1, 2), Q(1, 10), Q(1, 100), Q(1, 1000))]; assert all(a == 2 + h and b == 2 for h, a, b in R6) and W5.at((1, 1), (0,)) == 2 == W5.at((1, 1), (1,))

# ── beat 7: closed means exact on R^n ───────────────────────────────
R7 = [(y * dx + x * dy, x * y, "x y"), (Y * Z * DX + X * Z * DY + X * Y * DZ, X * Y * Z, "x y z"), (x * dy - y * dx, None, "—"), (Z * DX, None, "—")]
assert all((w.d() == const(w.n, 0)) == (f is not None) and (f is None or f.d() == w) for w, f, _ in R7)

# ── beat 8: for coefficients of degree m, w = E _| W / ( m + 2 ), E = ( x , y , z ) ──
OM = [2 * DX * DY, 3 * X * DY * DZ + 3 * Y * DX * DZ, 3 * Z * DX * DZ]; R8 = []
for o in OM:
 deg = {sum(m) for p in o.t.values() for m in p}; assert len(deg) == 1 and o.d() == const(3, 0)
 w = const(3, Q(1, deg.pop() + 2)) * o.inner([X, Y, Z]); assert w.d() == o; R8.append((o, w))


class AdvCalcE131Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 131

 MODE_LABEL = {
  0: {"zh": "定理 5.1：曲面上的 Stokes", "en": "Theorem 5.1: Stokes on a surface"},
  1: {"zh": "把一條曲線變成另一條", "en": "deforming one curve into another"},
  2: {"zh": "命題 5.1：積分不變", "en": "Proposition 5.1: the integral stays"},
  3: {"zh": "單連通", "en": "simply connected"},
  4: {"zh": "有洞就不行", "en": "a hole spoils it"},
  5: {"zh": "命題 5.2：用積分造函數", "en": "Proposition 5.2: a function from integrals"},
  6: {"zh": "它的微分就是 ω", "en": "its differential is ω"},
  7: {"zh": "在 ℝ ⁿ 上，一樣的事", "en": "on ℝ ⁿ the two agree"},
  8: {"zh": "次數更高也可以", "en": "higher degrees too"},
  9: {"zh": "數一數有幾個洞", "en": "counting holes"},
  10: {"zh": "沒有洞，就有函數", "en": "no holes, so a function"},
 }

 def _b0(self):
  S = lambda a, b: (a, b, a * b); K = [0, 0.25, 0.5, 0.75, 1]; V = (math.radians(-62), math.radians(26)); w = self._win([[iso(S(a, b), V) for a in (0, 1) for b in (0, 1)]], FIG[0], FIG[1], 3.0, 1.55)
  f = [self._space(w, [S(a, k / 20) for k in range(21)], ACCENT_B, 1.4, V) for a in K[1:4]] + [self._space(w, [S(k / 20, a) for k in range(21)], ACCENT_B, 1.4, V) for a in K[1:4]]
  for a, b in ED:
   g = lambda t: S(*(p + t * (q - p) for p, q in zip(a, b))); m, e = iso(g(0.5), V), iso(g(0.6), V)
   f += [self._space(w, [g(0), g(1)], ACCENT_A, 3, V)] + self._vec(w, m, (e[0] - m[0], e[1] - m[1]), ACCENT_A, 3, 0.13)
  return self._page(f, [("φ   =   ( u , v , u v )", ACCENT_B), ("∂ D", ACCENT_A)],
   ("裡面和邊界，分開算", "inside and boundary, computed apart"),
   ("把區域 D 用可微映射 φ 送進另一個流形，Stokes 定理照樣成立：先拉回，再用上一集的定理",
    "map a domain D into another manifold by a differentiable φ, and Stokes' theorem still holds: pull back, then apply the last episode",
    "理由只有一行：d 和拉回可以交換。φ 不必是一對一，像的維度也可以塌掉，這一點等一下會用到",
    "the reason is one line: d commutes with pullback. φ need not be one to one, and its image may collapse, which we use in a moment"),
   grid=(("ω", "φ * d ω", "∫ ₍ D ₎", "∫ ₍ ∂D ₎"), tab(R0)), w=(1.0, 1.6, 1.0, 1.0))

 def _b1(self):
  a, b = self._two(((0, 0), (1, 1)), ((-0.06, -0.06), (1.06, 1.06)), 1.35); K = [0, 0.25, 0.5, 0.75, 1]; col = lambda s: ACCENT_A if s == 0 else WARN if s == 1 else DIM
  f = [self._seg(a, (0, s), (1, s), col(s), 3 if s in (0, 1) else 1.6) for s in K] + [self._seg(a, (s, 0), (s, 1), ACCENT_B, 2) for s in (0, 1)]
  f += [self._path(b, [H(k / 40, s) for k in range(41)], col(s), 3 if s in (0, 1) else 1.6) for s in K] + [self._dot(self._pt(b, s, s), ACCENT_B, 0.07) for s in (0, 1)]
  f += self._tags("( t , s )", INK, "φ ( t , s )", INK)
  return self._page(f, [("C ₀   =   ( t , t ² )", ACCENT_A), ("C ₁   =   ( t , 2 t − t ² )", WARN), ("p , q", ACCENT_B)],
   ("頭尾兩欄不動，只有中間在動", "the ends stay, the middle moves"),
   ("兩條曲線起點、終點相同。如果能用一個可微映射，把一條慢慢變成另一條，就說它們同倫",
    "two curves share their end points. If a differentiable map deforms one into the other, the curves are called homotopic",
    "左圖的正方形，下邊變成一條，上邊變成另一條；左右兩邊各縮成一個點",
    "the bottom of the square goes to one curve and the top to the other, while the left and right sides each shrink to a point"),
   grid=(("s", "φ ( 0 , s )", "φ ( 1/2 , s )", "φ ( 1 , s )"), tab([(frac(s), *["( " + " , ".join(frac(c).replace(" ", "") for c in p) + " )" for p in r]) for s, *r in R1])))

 def _b2(self):
  w = self._fig(-0.3, -0.25, 1.3, 1.25); f = []
  for (a, b), c in zip(ED, (ACCENT_A, ACCENT_B, WARN, ACCENT_B)): f += [self._seg(w, a, b, c, 3.2)] + self._vec(w, tuple(0.5 * (p + q) for p, q in zip(a, b)), tuple(0.06 * (q - p) for p, q in zip(a, b)), c, 3.2, 0.13)
  return self._page(f, [("ω   =   " + W2.show(), ACCENT_B), ("η   =   y d x", DIM)],
   ("總和等於裡面 φ * d ω 的積分", "the sum is the integral of φ * d ω inside"),
   ("如果 d ω = 0，裡面的積分是零，所以繞正方形一圈也是零。左右兩邊是點，沒有貢獻，剩下上下兩邊相等",
    "if d ω = 0 the inside gives zero, so once round the square gives zero. Left and right are points and give nothing: top and bottom agree",
    "右表的 η 就不行，因為 d η 不是零。書上 (5.2) 印成 C ₁ 和 C ₂，應該是 C ₀ 和 C ₁",
    "η in the table fails, because d η is not zero. In (5.2) the book prints C ₁ and C ₂ where C ₀ and C ₁ are meant"),
   grid=(("", "ω", "η"), [(("s  =  0", "1", "1 / 3"), ACCENT_A), (("t  =  1", "0", "0"), ACCENT_B), (("s  =  1", "− 1", "− 2 / 3"), WARN), (("t  =  0", "0", "0"), ACCENT_B), (("Σ", "0", "− 1 / 3"), INK)]))

 def _b3(self):
  a, b = self._two(((-1.1, -1.1), (1.1, 1.1)), ((-1.1, -1.1), (1.1, 1.1)), 1.35); f = []
  for s in (-0.9, -0.45, 0, 0.45, 0.9): f.append(self._path(a, [(-1 + k / 20, s * math.sin(PI * k / 40)) for k in range(41)], ACCENT_A if s == 0.9 else WARN if s == -0.9 else DIM, 3 if abs(s) == 0.9 else 1.6))
  f += [self._arc(b, 0, PI, ACCENT_A, 3, r=0.95), self._arc(b, PI, 2 * PI, WARN, 3, r=0.95), self._arc(b, 0, 2 * PI, DIM, 2, r=0.4)]
  f += [self._dot(self._pt(w, s, 0), INK, 0.06) for w, r in ((a, 1), (b, 0.95)) for s in (-r, r)] + self._tags("ℝ ²", INK, "ℝ ² − { 0 }", INK)
  return self._page(f, [("C ₀", ACCENT_A), ("C ₁", WARN)],
   ("中間有洞，就推不過去", "a hole in the middle blocks the way"),
   ("任兩點都能連起來，叫連通；而且連接同樣兩點的曲線全都同倫，就叫單連通",
    "connected: any two points can be joined. Simply connected: any two curves joining the same two points are homotopic as well",
    "在 ℝ ⁿ 裡，兩條曲線用直線連起來就好。書上這一行的 s 和 1 − s 寫反了。圓周不是單連通",
    "in ℝ ⁿ join the two curves by straight segments. In that line the book has s and 1 − s swapped. The circle is not simply connected"),
   rows=[("φ ( t , s )   =   ( 1 − s ) C ₀ ( t ) + s C ₁ ( t )", INK), ("ℝ ⁿ   :   C ₀   ≃   C ₁", ACCENT_B), ("S ¹   :   C ₀   ≄   C ₁", WARN), ("ℝ ² − { 0 }   :   C ₀   ≄   C ₁", WARN)])

 def _b4(self):
  w = self._fig(-2.2, -1.75, 4.2, 1.75); f = [self._arc(w, 0, PI, ACCENT_A, 3), self._arc(w, PI, 2 * PI, WARN, 3), self._arc(w, 0, 2 * PI, ACCENT_B, 2.2, r=1.7), self._arc(w, 0, 2 * PI, DIM, 2.2, r=0.9, c=(3.1, 0)), self._dot(self._pt(w, 0, 0), INK, 0.06)]
  f += self._vec(w, (0.1, 1), (-0.15, 0), ACCENT_A, 3, 0.13) + self._vec(w, (-0.1, -1), (-0.15, 0), WARN, 3, 0.13) + self._vec(w, (0.1, 1.7), (-0.15, 0), ACCENT_B, 2.4, 0.13) + self._vec(w, (3.2, 0.9), (-0.15, 0), DIM, 2.4, 0.13)
  return self._page(f, [("ω   =   ( x d y − y d x ) / r ²", INK), ("r ²   =   x ² + y ²", DIM), ("d ω   =   0", ACCENT_B)],
   ("繞過洞一圈，多出 2 π", "once round the hole costs 2 π"),
   ("這個形式量的是角度。它的 d 處處是零，可是從右走到左，走上面得到 π，走下面得到 − π",
    "this form measures the angle. Its d is zero everywhere, yet going from right to left gives π above and − π below",
    "原點不在定義域裡，那就是洞。沒有圍住原點的圓，積分還是零。上一拍的單連通條件不能省",
    "the origin is not in the domain: that is the hole. A circle not enclosing it still gives zero. Simple connectedness cannot be dropped"),
   grid=(("C", "∫ ₍ C ₎  ω"), [(("r  =  1 ,   y  ≥  0", "π"), ACCENT_A), (("r  =  1 ,   y  ≤  0", "− π"), WARN), (("r  =  2", "2 π"), ACCENT_B), (("( x − 3 ) ²  +  y ²  =  1", "0"), DIM)]), w=2.3)

 def _b5(self):
  w = self._fig(-0.3, -0.3, 2.4, 1.5); q = (2, 1); f = [self._path(w, [(0, 0), (2, 0), q], ACCENT_A, 2.8), self._path(w, [(0, 0), (0, 1), q], WARN, 2.8), self._path(w, [(t / 20, (t / 40) ** 2) for t in range(41)], DIM, 2)]
  f += [self._dot(self._pt(w, 0, 0), INK, 0.07), self._dot(self._pt(w, *q), ACCENT_B, 0.07)]
  return self._page(f, [("ω = 2 x y d x + ( x ² + 1 ) d y", INK), ("→ ↑", ACCENT_A), ("↑ →", WARN), ("f   =   x ² y + y", ACCENT_B)],
   ("兩條路，同一個值", "two routes, one value"),
   ("流形連通又單連通，而且 d ω = 0：固定一個起點 O，把從 O 走到 x 的積分當作 f ( x )",
    "on a connected, simply connected manifold with d ω = 0, fix a starting point O and let f ( x ) be the integral from O to x",
    "命題 5.1 保證，走哪條路都一樣，所以 f 有意義。右表先橫後直、先直後橫，結果相同",
    "by Proposition 5.1 the route does not matter, so f makes sense. The table goes across then up, and up then across, with equal results"),
   grid=(("( x , y )", "→ ↑", "↑ →", "f"), tab([("( " + " , ".join(frac(c).replace(" ", "") for c in p) + " )", frac(v), frac(v), frac(v)) for p, v in R5])))

 def _b6(self):
  w = self._fig(-0.3, -0.5, 2.2, 1.3); f = [self._path(w, [(0, 0), (0.5, -0.15), (0.9, 0.25), (1.2, 0.8)], DIM, 2.4), self._seg(w, (1.2, 0.8), (1.9, 0.8), ACCENT_A, 3.4), self._dot(self._pt(w, 0, 0), INK, 0.07), self._dot(self._pt(w, 1.2, 0.8), ACCENT_B, 0.07), self._dot(self._pt(w, 1.9, 0.8), WARN, 0.07)]
  return self._page(f, [("O", INK), ("( x , y )", ACCENT_B), ("( x + h , y )", WARN), ("h", ACCENT_A)],
   ("h 趨近零，就是 ω 的係數", "as h tends to 0: the coefficients of ω"),
   ("把終點往旁邊移一點點，f 的變化就是那一小段的積分。除以 h 取極限，得到 ω 的係數",
    "move the end point a little: f changes by the integral over that short piece. Divide by h and let it tend to zero: a coefficient of ω",
    "所以 f 可微，而且 d f = ω。右表在 ( 1 , 1 )，兩個係數都是 2。書上這裡有個多餘的上標 h ¹",
    "so f is differentiable and d f = ω. The table is at ( 1 , 1 ), where both coefficients are 2. The book has a stray index, h ¹, here"),
   grid=(("h", "Δ ₍ x ₎ f / h", "Δ ₍ y ₎ f / h"), tab([(frac(h), ms(a, ".3f"), ms(b, ".3f")) for h, a, b in R6])))

 def _b7(self):
  f = [self._sbox(FIG[0] - 1.0, 0.4, "d ω = 0", ACCENT_B, 1.2), self._sbox(FIG[0] + 1.0, 0.4, "ω = d f", ACCENT_A, 1.2)] + self._arrow((FIG[0] - 0.34, 0.5), (FIG[0] + 0.34, 0.5), INK) + self._arrow((FIG[0] + 0.34, 0.3), (FIG[0] - 0.34, 0.3), DIM)
  f += [self._sym(0.76, "ℝ ⁿ", INK, 15, x=FIG[0], w=0.6), self._sym(0.04, "d d  =  0", DIM, 14, x=FIG[0], w=0.9)]
  return self._page(f, [("→   ℝ ⁿ", INK), ("←   M", DIM)],
   ("d ω 不是零，就找不到 f", "if d ω is not zero there is no f"),
   ("在 ℝ ⁿ 上，d ω = 0 的一次形式，剛好就是函數的 d。要檢查有沒有 f，微分一次就知道",
    "on ℝ ⁿ the 1-forms with d ω = 0 are exactly the differentials of functions. To test for an f, differentiate once",
    "反方向在哪裡都對，因為 d 做兩次是零；正方向要靠單連通",
    "the converse holds on any manifold, since d applied twice is zero. The forward direction needs simple connectedness"),
   grid=(("ω", "d ω", "f"), [((w.show(), w.d().show(), s), ACCENT_B if g is not None else WARN) for w, g, s in R7]), xs=(1.95, 4.20, 5.70), w=(2.5, 1.7, 0.8))

 def _b8(self):
  w = self._fig(-1.35, -1.1, 1.35, 1.1); f = [self._arc(w, 0, 2 * PI, c, s, r=r) for r, c, s in ((1, ACCENT_B, 2.8), (0.66, DIM, 1.6), (0.33, DIM, 1.6))] + [self._dot(self._pt(w, 0, 0), INK, 0.06)]
  for k in range(8): t = PI * (k + 0.5) / 4; c, s = math.cos(t), math.sin(t); f += self._vec(w, (0.97 * c, 0.97 * s), (-0.5 * c, -0.5 * s), ACCENT_A, 2.2, 0.09)
  return self._page(f, [("E   =   ( x , y , z )", ACCENT_A), ("ω   =   E ⌟ Ω / ( m + 2 )", INK), ("d ω   =   Ω", ACCENT_B)],
   ("三個例子都驗算過 d ω = Ω", "in all three rows d ω = Ω is checked"),
   ("在 ℝ ⁿ 上，任何次數都一樣：d Ω = 0，就有 ω 使 Ω = d ω。書上只說可以證明",
    "on ℝ ⁿ this holds in every degree: if d Ω = 0 then Ω = d ω for some ω. The book only says that it can be proved",
    "二次形式可以直接寫出答案：把空間縮向原點，係數是 m 次齊次多項式時，就是側邊的公式",
    "for 2-forms we can write one down: shrink space to the origin. For coefficients homogeneous of degree m it is the formula at the side"),
   grid=(("Ω", "ω"), tab([(a.show(), b.show()) for a, b in R8])), xs=(2.05, 4.75), w=(2.2, 2.7))

 def _b9(self):
  a, b = self._two(((-1.1, -1.1), (1.1, 1.1)), ((-1.75, -1.25), (1.75, 1.25)), 1.25); f = [self._arc(a, 0, 2 * PI, ACCENT_A, 3)]
  T = lambda u, v: ((1.05 + 0.5 * math.cos(v)) * math.cos(u), (1.05 + 0.5 * math.cos(v)) * math.sin(u), 0.5 * math.sin(v)); V = (math.radians(35), math.radians(50))
  f += [self._space(b, [T(2 * PI * k / 60, v) for k in range(61)], ACCENT_B, 1.3, V) for v in (0, PI / 2, PI, 3 * PI / 2)] + [self._space(b, [T(u, 2 * PI * k / 40) for k in range(41)], ACCENT_B, 1.1, V) for u in (PI * j / 6 for j in range(12))]
  f += self._tags("S ¹", ACCENT_A, "T ²", ACCENT_B)
  return self._page(f, [("Ω   =   d ω   ⇒   d Ω   =   0", INK), ("∫ ₍ S¹ ₎  d θ   =   2 π", ACCENT_A), ("∫ ₍ S¹ ₎  d f   =   0", DIM)],
   ("每格是 H ᵏ 的維數", "each entry is the dimension of H ᵏ"),
   ("一般的流形上，d Ω = 0 的形式比 d ω 多。兩者相除，得到 H ᵏ，大致在數 k 維的洞有幾個",
    "on a general manifold more forms have d Ω = 0 than are of the form d ω. The quotient is H ᵏ: roughly, it counts holes of dimension k",
    "圓周上的角度形式，記號寫成 d θ，卻不是任何函數的 d。右表是標準的結果，這裡不證明",
    "the angle form on the circle is written d θ, yet it is not the d of a function. The table lists standard results, not proved here"),
   grid=(("M", "H ⁰", "H ¹", "H ²"), tab([("ℝ ²", "1", "0", "0"), ("S ¹", "1", "1", "0"), ("S ²", "1", "0", "1"), ("T ²", "1", "2", "1")])))

 def _b10(self):
  f = []
  for k, (s, c) in enumerate((("d ω = 0", ACCENT_B), ("C ₀ ≃ C ₁", INK), ("ω = d f", ACCENT_A))): f.append(self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 1.5, 0.42))
  f += self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("∂", INK), ("≃", INK), ("∫", DIM)],
   ("三句話，都來自 Stokes 定理", "three statements, all from Stokes"),
   ("整理一下：d ω = 0，曲線怎麼變形，積分都不變。沒有洞的時候，積分只看終點，就造出函數 f",
    "to sum up: if d ω = 0, deforming a curve does not change the integral. Without holes only the end point matters, which gives f",
    "有洞的地方，差多少就由洞決定。下一集回到 Lie 導數，找一條好算的公式",
    "where there are holes, they decide the difference. Next we return to the Lie derivative and look for a formula that is easy to use"),
   rows=[("d ω   =   0      ⇒      ∫ ₍ C₀ ₎  ω   =   ∫ ₍ C₁ ₎  ω", ACCENT_B), ("ℝ ⁿ   :      d ω   =   0      ⇔      ω   =   d f", ACCENT_A), ("ℝ ² − { 0 }   :      ∫ ₍ r=1 ₎  ω   =   2 π", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE131ZH, AdvCalcE131EN = make(AdvCalcE131Base, "131", prefix="AdvCalcE")

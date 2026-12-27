"""advcalc E121 -- chapter 10, section 4, first part (book pp. 411 middle - 412).

(4.1), its meaning as a volume, the proof that it is a density, Euclidean sets,
immersions into a hyperplane.

Ours: every chart and number, the half plane, the reading for curves. On page
412 the middle matrix prints a y where an x belongs; beat 3 says so. The
exercises on pages 414 - 416 are not solved here.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, det2, frac, ms, mul, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt, iso
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def gram(a, b): return ((dot(a, a), dot(a, b)), (dot(a, b), dot(b, b)))
def m2(m): return "( " + " ;  ".join(" , ".join(frac(v).replace(" ", "") for v in r) for r in m) + " )"
def T(m): return tuple(zip(*m))
def integ(f, a, b, n=2000):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))

# ── beat 1: the Gram determinant is the squared area ────────────────
PAIR = [((2, 0), (1, 2)), ((2, 1), (1, 2)), ((1, 2), (2, 4)), ((1, 0, 1), (0, 1, 1))]
GR = [(a, b, gram(a, b)) for a, b in PAIR]
assert [det2(g) for *_, g in GR] == [16, 9, 0, 3] and all(det2(g) == det2((a, b)) ** 2 for a, b, g in GR[:3])

# ── beats 2, 3: columns of J are the new basis vectors ───────────────
JS = [((2, 0), (1, 1)), ((1, 0), (2, 1)), ((0, 1), (1, 0)), ((1, 2), (3, 4))]
H1 = [(J, mul(T(J), J), abs(det2(J))) for J in JS]; assert all(det2(h) == d * d for _, h, d in H1)
G0 = ((2, 1), (1, 3)); H2 = [(J, mul(T(J), mul(G0, J))) for J in JS]
assert det2(G0) == 5 and all(det2(h) == 5 * det2(J) ** 2 for J, h in H2)

# ── beat 4: small polar cells ───────────────────────────────────────
CELL = [(r, Q(r, 100), ((r + Q(1, 10)) ** 2 - r * r) / 20) for r in (1, 2, 5)]; assert all(t - s == Q(1, 2000) for _, s, t in CELL)

# ── beat 5: the quarter disc of radius 3 in four charts ─────────────
QUA = [("( x , y )", "1", 9 * PI / 4), ("( r , θ )", "r", 3 * PI / 2), ("( 2 x , y )", "1 / 2", 9 * PI / 2), ("( x , y − x ² )", "1", 9 * PI / 4)]
assert abs(integ(lambda r: r, 0, 3) * PI / 2 - 9 * PI / 4) < 1e-9 and abs(9 * PI / 2 / 2 - 9 * PI / 4) < 1e-12

# ── beats 6, 7: a = (1,0,1), b = (0,1,1), turned into the plane ─────
A3, B3 = (1, 0, 1), (0, 1, 1); A2, B2 = (math.sqrt(2), 0.0), (1 / math.sqrt(2), math.sqrt(1.5))
assert all(abs(p - q) < 1e-12 for r, s in zip(gram(A3, B3), gram(A2, B2)) for p, q in zip(r, s)) and abs(det2((A2, B2)) - math.sqrt(3)) < 1e-12

# ── beat 8: the half plane, density 1 / y² ──────────────────────────
HP = [("1", "2", 1, 2), ("1", "10", 1, 10), ("1", "100", 1, 100), ("1 / 10", "1", Q(1, 10), 1)]
assert all(abs(integ(lambda y: 1 / y ** 2, float(a), b, 20000) - float(1 / Q(a) - Q(1, b))) < 1e-6 for *_, a, b in HP)

# ── beat 9: the curve of E117 in two parameters ─────────────────────
assert abs(integ(lambda t: 1 + t * t, 0, 1) - 4 / 3) < 1e-9 and abs(integ(lambda t: 2 * t * (1 + t ** 4), 0, 1) - 4 / 3) < 1e-9 and abs(integ(lambda t: 1 + (1 - t) ** 2, 0, 1) - 4 / 3) < 1e-9


class AdvCalcE121Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 121

 MODE_LABEL = {
  0: {"zh": "(4.1)：度量帶來的密度", "en": "(4.1): the density of a metric"},
  1: {"zh": "它量的是平行多面體的體積", "en": "it measures a parallelepiped"},
  2: {"zh": "換一張卡，基底跟著換", "en": "a new chart, a new basis"},
  3: {"zh": "矩陣左右各乘一次", "en": "a matrix on either side"},
  4: {"zh": "所以它真的是密度", "en": "so it really is a density"},
  5: {"zh": "在普通空間裡，就是普通的體積", "en": "in ordinary space, ordinary volume"},
  6: {"zh": "斜放的平面", "en": "a tilted plane"},
  7: {"zh": "轉一轉，就躺平了", "en": "turn it until it lies flat"},
  8: {"zh": "度量不同，面積就不同", "en": "another metric, another area"},
  9: {"zh": "一維的時候，就是長度", "en": "in one dimension it is length"},
  10: {"zh": "有度量，就有體積", "en": "a metric gives a volume"},
 }

 def _tile(self, w, a, b, col, sw=2.8, o=(0, 0)):
  p = lambda s, t: (o[0] + s * a[0] + t * b[0], o[1] + s * a[1] + t * b[1])
  return self._path(w, [p(0, 0), p(1, 0), p(1, 1), p(0, 1), p(0, 0)], col, sw)

 def _polar(self, w, R, n, m, col=DIM):
  return [self._arc(w, 0, PI / 2, col, 1.4, r=R * k / n, n=40) for k in range(1, n + 1)] + [self._seg(w, (0, 0), (R * math.cos(PI / 2 * k / m), R * math.sin(PI / 2 * k / m)), col, 1.4) for k in range(m + 1)]

 def _b0(self):
  w = self._fig(0, 0, 3, 3); f = self._polar(w, 3, 3, 6)
  for r, c in ((0, ACCENT_B), (1, ACCENT_A), (2, WARN)):
   a, b = PI / 6, PI / 4; f += [self._arc(w, a, b, c, 3.2, r=q, n=12) for q in (r, r + 1) if q] + [self._seg(w, (r * math.cos(t), r * math.sin(t)), ((r + 1) * math.cos(t), (r + 1) * math.sin(t)), c, 3.2) for t in (a, b)]
  return self._page(f, [("g   =   d r ²  +  r ² d θ ²", INK), ("det  g   =   r ²", INK), ("σ   =   r", ACCENT_A)],
   ("極座標：越外面的格子越大", "polar coordinates: outer cells are larger"),
   ("上一集說密度可以積分。流形有 Riemann 度量的時候，就有一個天生的密度：係數矩陣的行列式，開平方",
    "densities can be integrated. A Riemann metric supplies one of its own: take the determinant of its coefficients, and the square root",
    "度量是正定的，行列式本來就是正的。例子是平面的極座標：同樣大小的座標格子，越外面，真正的面積越大",
    "the metric is positive definite, so the determinant is positive. In polar coordinates equal coordinate cells cover more area far out"),
   grid=(("r", "( g ₍ i j ₎ )", "det", "σ"), tab([(frac(r), f"( 1 , 0 ;  0 , {frac(r * r).replace(' ', '')} )", frac(r * r), frac(r)) for r in (Q(1, 2), Q(1), Q(2), Q(3))])))

 def _b1(self):
  w = self._fig(-0.2, -0.2, 3.3, 3.2); a, b = PAIR[1]; f = self._cross(w, -0.2, 3.3, -0.2, 3.2) + [self._tile(w, a, b, INK, 1.8)] + self._vec(w, (0, 0), a, ACCENT_A, 3.0) + self._vec(w, (0, 0), b, ACCENT_B, 3.0)
  return self._page(f, [("ξ   =   ( 2 , 1 )", ACCENT_A), ("η   =   ( 1 , 2 )", ACCENT_B), ("2 · 2  −  1 · 1   =   3", INK)],
   ("最後一欄就是平行四邊形的面積", "the last column is the area"),
   ("行列式開平方是什麼？把兩兩的內積排成一張表，行列式就是面積的平方，更高維就是體積的平方",
    "what is this root? Arrange the scalar products of the vectors in a table: its determinant is the area squared, or the volume squared",
    "所以 σ 就是座標向量圍出的平行多面體有多大。第三列兩個向量平行，面積是零；第四列在空間裡，一樣能算",
    "so σ is the size of the parallelepiped on the coordinate vectors. Row three: parallel vectors, no area. Row four works in space too"),
   grid=(("ξ", "η", "( g ₍ i j ₎ )", "√ det"), tab([(vec(a), vec(b), m2(g), {16: "4", 9: "3", 0: "0", 3: "√ 3"}[det2(g)]) for a, b, g in GR])))

 def _b2(self):
  w = self._fig(-0.2, -0.2, 4.4, 4.2); f = [self._seg(w, (x, 0), (x, 4), DIM, 1.0) for x in range(5)] + [self._seg(w, (0, y), (4, y), DIM, 1.0) for y in range(5)]
  f += [self._tile(w, (1, 0), (0, 1), ACCENT_B, 3.2), self._tile(w, (2, 1), (0, 1), INK, 1.8, (1, 1))] + self._vec(w, (1, 1), (2, 1), ACCENT_A, 3.2) + self._vec(w, (1, 1), (0, 1), WARN, 3.2)
  return self._page(f, [("x   =   2 u ,   y   =   u + v", INK), ("∂ / ∂ u   =   ( 2 , 1 )", ACCENT_A), ("∂ / ∂ v   =   ( 0 , 1 )", WARN)],
   ("det H 剛好是 | det J | 的平方", "det H is the square of | det J |"),
   ("要確認它是密度，就看換卡時怎麼變。新的座標向量是舊的組合，係數是 Jacobi 矩陣的一個直行",
    "is it a density? See how it changes. New coordinate vectors combine the old ones, with a column of the Jacobian matrix as coefficients",
    "右表用普通的平面，J 是換卡的矩陣，H 是新向量兩兩的內積。左圖是第一列：新的格子面積是 2",
    "the table is for the ordinary plane: J is the change of chart, H the products of the new vectors. Row one is drawn: the cell has area 2"),
   grid=(("J", "H", "det H", "| det J |"), tab([(m2(J), m2(h), str(det2(h)), str(d)) for J, h, d in H1])), xs=(1.60, 3.35, 4.70, 5.65))

 def _b3(self):
  x = FIG[0]; f = [self._sbox(x - 1.05, 0.25, "J ᵀ", ACCENT_A, w=0.8, h=0.6), self._sbox(x, 0.25, "G", ACCENT_B, w=0.8, h=0.6), self._sbox(x + 1.05, 0.25, "J", ACCENT_A, w=0.8, h=0.6), self._sym(-0.42, "det  J   ·   det  G   ·   det  J", INK, 16, x=x, w=2.9)]
  return self._page(f, [("G   =   ( 2 , 1 ;  1 , 3 )", ACCENT_B), ("det  G   =   5", ACCENT_B), ("det H   =   5 ( det J ) ²", ACCENT_A)],
   ("最後兩欄完全相同", "the last two columns agree"),
   ("一般的度量也一樣：內積對兩邊都是線性的，所以新的矩陣是舊的左右各乘一次 Jacobi 矩陣，左邊是轉置",
    "any metric behaves alike. The product is linear on both sides, so the new matrix is the old one with a Jacobian matrix on each side",
    "行列式於是多出 J 的行列式平方。書上 412 頁這條矩陣式，中間那個矩陣的 x 有一個印成了 y",
    "its determinant gains the square of det J. In this matrix equation on page 412 the book prints a y for an x in the middle matrix"),
   grid=(("J", "H", "det H", "5 ( det J ) ²"), tab([(m2(J), m2(h), str(det2(h)), str(5 * det2(J) ** 2)) for J, h in H2])), xs=(1.35, 3.10, 4.35, 5.50))

 def _b4(self):
  w = self._fig(0, 0, 3, 3); f = self._polar(w, 3, 3, 6) + [self._tile(w, (1, 0), (0, 2), WARN, 2.0, (2, 0))] + self._vec(w, (2, 0), (1, 0), ACCENT_A, 3.2) + self._vec(w, (2, 0), (0, 2), ACCENT_B, 3.2)
  return self._page(f, [("∂ / ∂ r   =   ( 1 , 0 )", ACCENT_A), ("∂ / ∂ θ   =   ( 0 , 2 )", ACCENT_B), ("r = 2   :   σ = 2", WARN), ("Δ r   =   Δ θ   =   1 / 10", INK)],
   ("跟真正的面積只差一點點", "close to the true area"),
   ("開平方，就只多出行列式的絕對值，正是密度換卡的規則。所以 (4.1) 在每張卡上算，合起來是同一個密度",
    "taking the root leaves the absolute determinant: exactly the rule for densities. So (4.1), computed in every chart, is one density",
    "用極座標檢查：密度乘上格子的邊長，跟真正的面積幾乎一樣，差的 0.0005 來自格子不是無限小",
    "check it in polar coordinates: density times the sides nearly equals the true area. The gap, 0.0005, is there because cells are finite"),
   grid=(("r", "σ Δ r Δ θ", "μ"), tab([(str(r), ms(float(s)), ms(float(t))) for r, s, t in CELL])))

 def _b5(self):
  w, v = self._two(((0, 0), (3, 3)), ((0, 0), (3, 3))); f = self._polar(w, 3, 3, 6, ACCENT_B) + [self._path(v, [(0, 0), (3, 0), (3, PI / 2), (0, PI / 2), (0, 0)], ACCENT_A, 2.4)] + [self._seg(v, (k, 0), (k, PI / 2), DIM, 1.2) for k in (1, 2)] + [self._seg(v, (0, PI / 12 * k), (3, PI / 12 * k), DIM, 1.2) for k in range(1, 6)]
  f += self._tags("( x , y )", ACCENT_B, "( r , θ )", ACCENT_A)
  return self._page(f, [("g   =   d x ²  +  d y ²", INK), ("σ ₍ x,y ₎   ≡   1", ACCENT_B), ("∫ ₍ A ₎  σ   =   μ ( A )", ACCENT_A)],
   ("卡上的大小不同，積分都相同", "sizes in the charts differ, integrals agree"),
   ("普通空間用直角座標，密度處處是 1，積分就是第八章的體積。換別的卡，積出來還是同一個數",
    "in ordinary space with rectangular coordinates the density is 1, and the integral is the volume of chapter 8, whatever the chart",
    "右表是半徑 3 的四分之一圓盤，用四張卡：第三欄是它在卡上看起來多大，第四欄乘上密度再積分",
    "a quarter disc of radius 3 in four charts: column three is how large it looks there, column four the integral with the density"),
   grid=(("", "σ", "μ", "∫  σ"), tab([(c, s, ms(m), ms(9 * PI / 4)) for c, s, m in QUA])))

 def _b6(self):
  P = lambda s, t: tuple(s * a + t * b for a, b in zip(A3, B3)); pts = [iso(P(s, t)) for s in (-0.4, 1.4) for t in (-0.4, 1.4)] + [iso(p) for p in ((2, 0, 0), (0, 2, 0), (0, 0, 2))]
  w = self._win([pts], FIG[0], FIG[1], 3.0, 1.72); f = [self._space(w, [(0, 0, 0), p], DIM, 1.4) for p in ((2, 0, 0), (0, 2, 0), (0, 0, 2))] + self._mesh(w, P, (-0.4, 0.2, 0.8, 1.4), (-0.4, 0.2, 0.8, 1.4), DIM, 1.0, n=2)
  f += [self._space(w, [P(0, 0), P(1, 0), P(1, 1), P(0, 1), P(0, 0)], INK, 2.2)] + self._vec3(w, (0, 0, 0), A3, ACCENT_A, 3.2) + self._vec3(w, (0, 0, 0), B3, ACCENT_B, 3.2)
  return self._page(f, [("φ ( s , t )   =   s a  +  t b", INK), ("a   =   ( 1 , 0 , 1 )", ACCENT_A), ("b   =   ( 0 , 1 , 1 )", ACCENT_B)],
   ("每一塊都放大 1.7321 倍", "every piece grows by 1.7321"),
   ("把一張平面斜放進空間，借用空間的內積。密度是常數，積分應該就是那塊斜面真正的面積",
    "place a plane at a slant in space and borrow the product of space. The density is constant, and should yield the true area of the piece",
    "這裡 a 和 b 圍出的平行四邊形，面積是根號 3，所以平面上任何一塊，送過去都放大同樣的倍數",
    "here a and b span a parallelogram of area root 3, so each piece of the plane grows by the same factor when it is sent across"),
   grid=(("A", "μ ( A )", "∫ ₍ A ₎  σ"), tab([("0 ≤ s , t ≤ 1", "1", ms(math.sqrt(3))), ("s , t ≥ 0 ,  s + t ≤ 1", "1 / 2", ms(math.sqrt(3) / 2)), ("s ² + t ² ≤ 1", "π", ms(PI * math.sqrt(3)))])), w=1.9)

 def _b7(self):
  w = self._fig(-0.2, -0.2, 2.4, 1.5); f = self._cross(w, -0.2, 2.4, -0.2, 1.5) + [self._tile(w, A2, B2, INK, 2.2)] + self._vec(w, (0, 0), A2, ACCENT_A, 3.2) + self._vec(w, (0, 0), B2, ACCENT_B, 3.2)
  return self._page(f, [("a ′   =   ( 1.414 , 0 )", ACCENT_A), ("b ′   =   ( 0.707 , 1.225 )", ACCENT_B), ("det   =   √ 3", INK)],
   ("內積沒變，所以密度也沒變", "same products, so the same density"),
   ("為什麼就是真正的面積？把空間轉一轉，斜面就躺平成普通的平面。旋轉不改變內積，所以密度和面積都不變",
    "why is it the true area? Rotate space until the plane lies flat. A rotation keeps scalar products, so density and area stay the same",
    "躺平以後，可以直接用平面的座標，密度變成 1，跟前面的普通平面一樣。書上對任何維度的平面都這樣證明",
    "once flat, use the coordinates of the plane itself: the density is 1, as for the ordinary plane. The book argues so in any dimension"),
   grid=(("", "( a , a )", "( a , b )", "( b , b )"), tab([("a , b", "2", "1", "2"), ("a ′ , b ′", "2", "1", "2")])))

 def _b8(self):
  at = self._graph(-0.2, 1.4, 0, 4.2); f = [self._axis(at, -0.2, 1.4)]
  ys = [1.0]
  while ys[-1] < 4.2: ys.append(1 / (1 / ys[-1] - 0.125) if 1 / ys[-1] > 0.13 else 9)
  f += [self._curve([at(0, y), at(1, y)], ACCENT_B, sw=1.8) for y in ys if y <= 4.2] + [self._curve([at(x, 0.5), at(x, 4.2)], ACCENT_A, sw=2.4) for x in (0, 1)] + [self._curve([at(0, y), at(1, y)], WARN, sw=1.8) for y in (1 / 2, 1 / 1.875, 1 / 1.75, 1 / 1.625, 1 / 1.5, 1 / 1.375, 1 / 1.25, 1 / 1.125)]
  inf = [(("1", "∞", "1"), WARN)]
  return self._page(f, [("g   =   ( d x ² + d y ² ) / y ²", INK), ("σ   =   1 / y ²", ACCENT_A), ("0   ≤   x   ≤   1", DIM)],
   ("無限高的帶子，面積只有 1", "an endless strip of area only 1"),
   ("度量不同，面積就不同。上半平面取這個度量，越高的地方長度縮得越小，面積縮得更快",
    "another metric gives another area. On the upper half plane take this one: lengths shrink with height, and areas shrink faster",
    "左圖每兩條橫線之間的面積都一樣大，越往上間隔越寬。整條帶子從 1 到無限高，面積加起來只有 1。例子是我們取的",
    "between neighbouring lines the area is always the same, and the gaps widen upward. From height 1 to infinity it totals 1 (our example)"),
   grid=(("y  ≥", "y  ≤", "∫  σ"), tab([(a, b, frac(1 / Q(p) - Q(1, q))) for a, b, p, q in HP]) + inf))

 def _b9(self):
  C = lambda t: (t - t ** 3 / 3, t * t); w = self._fig(-0.1, -0.05, 1.3, 1.45); f = [self._path(w, [C(k / 60) for k in range(61)], ACCENT_B, 3.0)]
  for t in (0.0, 0.5, 1.0): f += self._vec(w, C(t), (0.4 * (1 - t * t), 0.8 * t), ACCENT_A, 2.8) + [self._dot(self._pt(w, *C(t)), INK, 0.05)]
  return self._page(f, [("C ( t )   =   ( t − t ³ / 3 , t ² )", ACCENT_B), ("g ₁ ₁   =   ( C ′ , C ′ )", INK), ("σ   =   ‖ C ′ ‖", ACCENT_A)],
   ("三張卡，長度都是 4 / 3", "three charts, all of length 4 / 3"),
   ("一維的時候，矩陣只有一格，開平方就是速率，積分就是上一章的曲線長度。所以長度和面積是同一件事",
    "in dimension one the matrix has one entry, its root is the speed, and the integral is the length of last chapter: the same notion",
    "右表用 E117 那條曲線，換一個時鐘就是換一張卡。密度換卡時乘絕對值，所以倒著走，長度還是正的",
    "the table uses the curve of episode 117. Another clock is another chart, and thanks to the absolute value, walking back counts the same"),
   grid=(("", "σ", "∫ ₍ [0,1] ₎  σ"), tab([("t", "1  +  t ²", "4 / 3"), ("t  =  τ ²", "2 τ ( 1 + τ ⁴ )", "4 / 3"), ("t  =  1 − τ", "1 + ( 1 − τ ) ²", "4 / 3")])), w=1.8)

 def _b10(self):
  x = FIG[0]; f = [self._sbox(x, 0.66, "( g ₍ i j ₎ )", ACCENT_B, w=1.5), self._sbox(x, -0.02, "√ det", INK, w=1.5), self._sbox(x, -0.70, "∫  σ", ACCENT_A, w=1.5)]
  f += self._arrow((x, 0.42), (x, 0.24), DIM, 2.2, 0.08) + self._arrow((x, -0.26), (x, -0.44), DIM, 2.2, 0.08)
  return self._page(f, [("k   =   1   :   ‖ C ′ ‖", ACCENT_B), ("k   =   2   :   ?", WARN)],
   ("度量決定密度", "the metric decides the density"),
   ("整理一下：有度量，就有密度；有密度，就能積分。普通空間得到體積，斜的平面得到面積，曲線得到長度",
    "to sum up: a metric gives a density, and a density can be integrated. We recover volume, area on tilted planes, and length of curves",
    "還沒回答的是彎的曲面。這樣積出來的數，憑什麼叫作它的面積？下一集用許多小平板去逼近它",
    "curved surfaces are still open. Why should this number be called their area? Next we approximate them by many small flat plates"),
   grid=(("", "g", "σ"), tab([("( r , θ )", "d r ² + r ² d θ ²", "r"), ("S ²", "d θ ² + sin ² θ d φ ²", "sin θ"), ("y  >  0", "( d x ² + d y ² ) / y ²", "1 / y ²"), ("C", "‖ C ′ ‖ ² d t ²", "‖ C ′ ‖")])), w=2.0)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE121ZH, AdvCalcE121EN = make(AdvCalcE121Base, "121", prefix="AdvCalcE")

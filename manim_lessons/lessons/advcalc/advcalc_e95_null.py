"""advcalc E95 -- chapter 8, sections 7 and 8 (book pp. 333-336).

Section 6 reduced "is A contented" to "does the boundary have content zero".
Section 7 supplies the sets of content zero: cover by balls, push the cover
through a Lipschitz map, and conclude that a differentiable image of something
of lower dimension is null. Section 8 uses the same fact on linear maps and
ends at mu(LA) = |det L| mu(A).

Two examples are ours. The Hilbert curve shows why continuity would not do in
place of a Lipschitz condition. The map L is assembled from rational rotations
(3-4-5 and 5-12-13) and a diagonal, so the factorisation L = P O,
P = O1 D O1^-1 of the proof is exact and every step can be drawn and measured.
"""
import math
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import fr, mu, runs
from manim_lessons.lessons.advcalc.panel import (FIG, PanelArt, SQ, det2, inv2, mat, ms, mul,
                                                 poly_area, poly_cells, rot)
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# ── beat 1: balls against cubes ─────────────────────────────────────
# circumscribed cube over inscribed cube, side ratio sqrt n: the factor n^(n/2)
RATIO = [(n, n ** (n / 2), 2 ** n * n ** (n / 2), 3 ** n * n ** (n / 2)) for n in (1, 2, 3, 4)]
assert abs(RATIO[1][1] - 2) < 1e-12 and abs(RATIO[3][1] - 16) < 1e-12

# ── beat 2: a segment under m equal balls ───────────────────────────
SEG = (Q(1), Q(2, 3))
LEN2 = SEG[0] ** 2 + SEG[1] ** 2
BALLS = []
for m in (4, 16, 64, 256):
 rad2 = LEN2 / (4 * m * m)                  # radius squared: half of length / m
 BALLS.append((m, m * math.pi * float(rad2)))
assert all(abs(b[1] / a[1] - 0.25) < 1e-12 for a, b in zip(BALLS, BALLS[1:]))
M_DRAW = 9


# ── beat 3: a Lipschitz map ─────────────────────────────────────────
def phi(x, y):
 """J = [[1, y], [-x, 1]] = I + a matrix of norm max(|x|, |y|), so on the unit
 square its norm is at most 2: a Lipschitz constant with no sampling in it."""
 return (x + y * y / 2, y - x * x / 2)


K = 2


def jnorm(x, y):
 """Euclidean operator norm of J(x, y), from the larger eigenvalue of J^T J."""
 tr, dt = 2 + x * x + y * y, (1 + x * y) ** 2
 return math.sqrt((tr + math.sqrt(tr * tr - 4 * dt)) / 2)


# J is affine in (x, y) and a norm is convex, so the sup over the square is
# attained at a corner: this is the exact sup and not a sampled one.
SUPJ = max(jnorm(x, y) for x in (0, 1) for y in (0, 1))
assert abs(SUPJ - (1 + math.sqrt(5)) / 2) < 1e-12 and SUPJ < K

# ── beats 4 and 5: a parabola against a Hilbert curve ───────────────
def parabola_cells(r):
 """Cells met by y = x^2 over [0, 1): in column i the height runs over
 [i^2, (i+1)^2) / N^2, so the rows are found by integer division."""
 n = 2 ** r
 return {(i, j) for i in range(n) for j in range(i * i // n, ((i + 1) ** 2 - 1) // n + 1)}


def hilbert(k):
 """The cells of the 2^k grid in the order the k-th Hilbert curve visits them."""
 if k == 0:
  return [(0, 0)]
 h, n = hilbert(k - 1), 2 ** (k - 1)
 return ([(y, x) for x, y in h] + [(x, y + n) for x, y in h]
         + [(x + n, y + n) for x, y in h] + [(2 * n - 1 - y, n - 1 - x) for x, y in h])


CURVE = []
for r in (2, 3, 4, 5, 6):
 h = hilbert(r)
 assert len(set(h)) == len(h) == 4 ** r, "every cell, once each"
 assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(h, h[1:]))
 CURVE.append((r, Q(len(parabola_cells(r)), 4 ** r), Q(len(h), 4 ** r)))
assert all(b[1] < a[1] for a, b in zip(CURVE, CURVE[1:])) and CURVE[-1][1] < Q(1, 30)
assert all(c[2] == 1 for c in CURVE)

# ── beat 6: the region between y = x^2 and y = x ────────────────────
def region(r):
 n = 2 ** r
 ins = {(i, j) for i in range(n) for j in range(n) if j * n >= (i + 1) ** 2 and j + 1 <= i}
 out = {(i, j) for i in range(n) for j in range(n) if (j + 1) * n > i * i and j < i + 1}
 return ins, out


REG = []
for r in (3, 5, 7, 9):
 a, b = region(r)
 assert a <= b
 REG.append((r, Q(len(a), 4 ** r), Q(len(b), 4 ** r)))
 assert REG[-1][1] < Q(1, 6) < REG[-1][2]
assert REG[-1][2] - REG[-1][1] < Q(1, 100)
RD = 4
_ri, _ro = region(RD)
R_IN, R_BD = runs(_ri, RD), runs(_ro - _ri, RD)
assert mu(R_IN) == Q(len(_ri), 4 ** RD) and mu(R_BD) == Q(len(_ro - _ri), 4 ** RD)

# ── beats 7 to 10: a linear map with an exact factorisation ─────────
O = rot(Q(3, 5), Q(4, 5))
O1 = rot(Q(12, 13), Q(5, 13))
D = ((Q(2), Q(0)), (Q(0), Q(3, 4)))
P = mul(mul(O1, D), inv2(O1))
L = mul(P, O)
assert P[0][1] == P[1][0] and P[0][0] > 0 and det2(P) > 0, "P is self-adjoint and positive"
assert det2(L) == det2(P) == det2(D) == Q(3, 2)
LSQ = tuple(mat(L, p) for p in SQ)
assert poly_area(LSQ) == Q(3, 2)
# the images of the unit square after each factor, applied right to left
STAGES = [("□ ₀ ¹", SQ, None)]
for name, f in (("O", O), ("O ₁ ⁻ ¹", inv2(O1)), ("D", D), ("O ₁", O1)):
 STAGES.append((name, tuple(mat(f, p) for p in STAGES[-1][1]), abs(det2(f))))
assert STAGES[-1][1] == LSQ, "the four factors compose to L"
assert [poly_area(s[1]) for s in STAGES] == [1, 1, 1, Q(3, 2), Q(3, 2)]

S = ((Q(1), Q(2)), (Q(1, 2), Q(1)))         # singular: the square collapses
assert det2(S) == 0
SSQ = tuple(mat(S, p) for p in SQ)
assert poly_area(SSQ) == 0

V = (Q(3, 2), Q(1, 2))
LV = mat(L, V)
assert all(mat(L, (p[0] + V[0], p[1] + V[1])) == tuple(a + b for a, b in zip(mat(L, p), LV))
           for p in SQ), "T_Lv L = L T_v at the corners, hence everywhere"

LROWS = []
for r in (1, 3, 5, 7):
 a, b = poly_cells(LSQ, r)
 LROWS.append((r, Q(len(a), 4 ** r), Q(len(b), 4 ** r)))
 assert LROWS[-1][1] <= Q(3, 2) <= LROWS[-1][2]
assert LROWS[-1][2] - LROWS[-1][1] < Q(1, 15)
_li, _lo = poly_cells(LSQ, 3)
L_IN, L_BD = runs(_li, 3), runs(_lo - _li, 3)
assert mu(L_IN) == Q(len(_li), 64) and mu(L_BD) == Q(len(_lo - _li), 64)


def bbox(*polys):
 xs = [p[0] for q in polys for p in q]; ys = [p[1] for q in polys for p in q]
 return min(xs), min(ys), max(xs), max(ys)


class AdvCalcE95Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 95

 MODE_LABEL = {
  0: {"zh": "判準有了，缺的是會用的工具", "en": "a criterion in hand, and no way yet to apply it"},
  1: {"zh": "( 7.1 ) 到 ( 7.3 )：球與立方體互相夾住", "en": "(7.1) to (7.3): balls and cubes trap each other"},
  2: {"zh": "引理 7.1：容量零可以用球來驗", "en": "Lemma 7.1: content zero can be tested with balls"},
  3: {"zh": "命題 7.1：Lipschitz 映射保住容量零", "en": "Proposition 7.1: Lipschitz maps keep content zero"},
  4: {"zh": "命題 7.2 與 7.3：低維的可微像容量為零", "en": "Propositions 7.2 and 7.3: smooth images of lower dimension"},
  5: {"zh": "只有連續不夠：填滿正方形的曲線", "en": "continuity is not enough: a curve that fills the square"},
  6: {"zh": "命題 7.4：畫得出來的都有容量", "en": "Proposition 7.4: whatever one can draw is contented"},
  7: {"zh": "命題 8.1 與 8.2：線性映射保住有容量", "en": "Propositions 8.1 and 8.2: linear maps keep contented sets"},
  8: {"zh": "定理 8.1 的開頭：只差一個常數", "en": "Theorem 8.1 begins: only a constant is missing"},
  9: {"zh": "把常數拆開：旋轉不算，只剩伸縮", "en": "taking the constant apart: only the stretch counts"},
  10: {"zh": "定理 8.1：行列式就是大小的倍率", "en": "Theorem 8.1: the determinant is the scale factor of size"},
 }

 def _b0(self):
  w = self._fig(0, 0, 1, 1)
  g = VGroup(self._draw(w, R_BD, WARN, sw=0.8, fill=0.30), self._draw(w, R_IN, ACCENT_B, sw=0.8, fill=0.26))
  g.add(self._path(w, [(k / 60, (k / 60) ** 2) for k in range(61)], ACCENT_A), self._seg(w, (0, 0), (1, 1), ACCENT_A, 2.6))
  g.add(self._top("∂ A", WARN, w=1.0))
  g.add(self._side([("A", ACCENT_B), ("∂ A", WARN), ("μ̄ ( ∂ A )   →   0  ?", WARN)], y0=0.45))
  g.add(self._table((("6.1        A  ∈  𝔇 con        ⇔        μ̄ ( ∂ A )   =   0", ACCENT_A),
                     ("μ̄ ( ∂ A )   =   ?", WARN),
                     ("§ 7        φ        ⇒        μ̄ ( φ ( Z ) )   =   0", ACCENT_B),
                     ("§ 8        μ ( L A )   =   | det  L |  μ ( A )", ACCENT_C)), y0=0.80, dy=0.38))
  g.add(self._cap("紅色那一圈壓得到零，A 才算有容量", "A is contented once the red ring can be squeezed to nothing"))
  return g.add(self._foot(
   "上一節把「有沒有容量」換成「邊界的容量是不是零」，可是邊界的容量還得一個一個去夾",
   "the last section traded contentedness for a null boundary, but each boundary still had to be squeezed by hand",
   "這一節要一次處理一大類邊界：所有由可微映射畫出來的曲線與曲面",
   "this one deals with a whole family of boundaries at once: every curve or surface traced by a differentiable map"))

 def _b1(self):
  w = self._fig(-1.42, -1.0, 1.42, 1.0)
  c = self._pt(w, 0, 0); s = w[2]; h = 1 / math.sqrt(2)
  g = VGroup(self._mbox(w, ((-1, -1), (1, 1)), WARN, sw=2.4),
             self._mbox(w, ((-h, -h), (h, h)), ACCENT_B, sw=2.4, fill=0.18),
             self._ring(c[0], c[1], s, ACCENT_A, sw=2.8), self._dot(c, INK))
  g.add(self._top("□   ⊂   B   ⊂   □ ′", ACCENT_A))
  g.add(self._side([("□ ′        2 r", WARN), ("B        r", ACCENT_A), ("□        2 r / √ n", ACCENT_B),
                    ("μ ( □ ′ ) / μ ( □ )   =   ( √ n ) ⁿ", INK)], y0=0.60, dy=0.38))
  g.add(self._grid(("n", "( √ n ) ⁿ", "2 ⁿ ( √ n ) ⁿ", "3 ⁿ ( √ n ) ⁿ"),
                   [((str(n), ms(a, ".3f"), ms(b, ".2f"), ms(c3, ".2f")), ACCENT_A if n == 2 else ACCENT_B)
                    for n, a, b, c3 in RATIO], (1.50, 2.80, 4.20, 5.60), y0=0.90, dy=0.34))
  g.add(self._cap("倍率只跟維數有關，跟球的大小無關", "the factor depends on the dimension, never on the size of the ball"))
  return g.add(self._foot(
   "一顆球外面套得上立方體、裡面塞得下立方體，兩個立方體的大小只差一個固定倍率",
   "a ball fits inside one cube and around another, and the two cubes differ in size by a fixed factor",
   "書上寫的是比較鬆的常數，後兩欄；夠用就好，因為要的只是「小就一起小」",
   "the book settles for the looser constants of the last two columns; all that matters is that small goes with small"))

 def _b2(self):
  ln = math.sqrt(float(LEN2)); rad = ln / (2 * M_DRAW)
  w = self._fig(-0.06, -0.06, 1.06, 0.73)
  g = VGroup(self._seg(w, (0, 0), SEG, ACCENT_A, 3.0))
  for k in range(M_DRAW):
   t = (2 * k + 1) / (2 * M_DRAW)
   p = self._pt(w, t * float(SEG[0]), t * float(SEG[1]))
   g.add(self._ring(p[0], p[1], rad * w[2], ACCENT_B, sw=2.0, n=36))
  g.add(self._top(f"A   ⊂   ∪  B ᵢ        m   =   {M_DRAW}", ACCENT_A))
  g.add(self._side([(f"| A | ²   =   {fr(LEN2)}", ACCENT_A), ("r   =   | A | / 2 m", ACCENT_B),
                    ("Σ  μ̄ ( B ᵢ )   =   π | A | ² / 4 m", INK)], y0=0.55, dy=0.40))
  g.add(self._grid(("m", "Σ  μ̄ ( B ᵢ )"), [((str(m), ms(v, ".5f")), ACCENT_A if m == 256 else ACCENT_B) for m, v in BALLS],
                   (2.40, 4.50), y0=0.90, dy=0.34, w=2.2))
  g.add(self._cap("球數變成四倍，總和就剩四分之一", "four times as many balls, a quarter of the total"))
  return g.add(self._foot(
   "容量零原本是用矩形的鋪砌來說的；引理說換成有限多顆球也一樣，總和要多小有多小",
   "content zero was defined with pavings by rectangles; the lemma says finitely many balls of small total do as well",
   "兩個方向都靠上一拍的固定倍率：球放大成立方體，或立方體放大成球",
   "both directions use the fixed factor of the last beat, trading balls for cubes and cubes for balls"))

 def _b3(self):
  rad = 0.10
  cs = [(0.12 + 0.19 * k, 0.15 + 0.17 * k) for k in range(5)]
  w1 = self._fig(0, 0, 1.0, 1.0, cx=-5.45, w=1.45, h=1.45)
  w2 = (-3.62, FIG[1], w1[2] * 0.72, (0.74, 0.40))
  g = VGroup(self._path(w1, cs, ACCENT_A, 2.4), self._path(w2, [phi(*tuple(a + (b - a) * t / 40 for a, b in zip(cs[0], cs[-1]))) for t in range(41)], ACCENT_A, 2.4))
  for c in cs:
   p = self._pt(w1, *c); g.add(self._ring(p[0], p[1], rad * w1[2], ACCENT_B, sw=2.0, n=36))
   q = self._pt(w2, *phi(*c)); g.add(self._ring(q[0], q[1], K * rad * w2[2], DIM, sw=1.4, n=36))
   g.add(self._path(w2, [phi(c[0] + rad * math.cos(t * math.pi / 24), c[1] + rad * math.sin(t * math.pi / 24)) for t in range(49)], ACCENT_B, 2.0))
  g.add(self._top("A", ACCENT_A, x=-5.45, w=0.6), self._top("φ ( A )", ACCENT_A, x=-3.62, w=1.0))
  g.add(self._side([(f"K   =   {K}", ACCENT_C), ("B  ( x , r )", ACCENT_B), (f"B  ( φ ( x ) , {K} r )", DIM)], y0=0.50, dy=0.40))
  g.add(self._table((("φ ( x , y )   =   ( x  +  y ² / 2 ,  y  −  x ² / 2 )", INK),
                     ("‖ φ ( p )  −  φ ( q ) ‖   ≤   K  ‖ p  −  q ‖", ACCENT_C),
                     (f"sup  ‖ J ‖   =   {SUPJ:.3f}   <   {K}   =   K", ACCENT_B),
                     ("φ ( B ( x , r ) )   ⊂   B ( φ ( x ) , K r )", ACCENT_A),
                     ("Σ  μ̄ ( B ᵢ )   <   ε / K ⁿ        ⇒        Σ  μ̄ ( φ ( B ᵢ ) )   <   ε", ACCENT_A)), y0=0.95, dy=0.36))
  g.add(self._cap("灰色是保證裝得下的圈，青色是真正的像", "grey: the ball guaranteed to be big enough; teal: the true image"))
  return g.add(self._foot(
   "Lipschitz 條件說距離最多放大 K 倍，所以一顆球的像一定落在半徑放大 K 倍的球裡",
   "a Lipschitz condition stretches distances by at most K, so the image of a ball lies in a ball K times as wide",
   "於是一整組蓋子搬過去，總大小最多變成 K 的 n 次方倍，原本要多小有多小，搬過去還是",
   "carry a whole cover across and its total grows by at most K to the n, so arbitrarily small stays arbitrarily small"))

 def _b4(self):
  r = 4
  cells = runs(parabola_cells(r), r)
  assert mu(cells) == CURVE[2][1]
  w = self._fig(0, 0, 1, 1)
  g = VGroup(self._draw(w, cells, ACCENT_B, sw=1.0, fill=0.22),
             self._path(w, [(k / 60, (k / 60) ** 2) for k in range(61)], ACCENT_A, 3.0))
  g.add(self._top("ψ ( t )   =   ( t , t ² )", ACCENT_A))
  g.add(self._side([(f"2 ⁻ ʳ   =   1 / {2 ** r}", DIM), (f"□        {len(parabola_cells(r))}", ACCENT_B),
                    (f"Σ  μ ( □ )   =   {fr(CURVE[2][1])}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("{ x ⁿ   =   0 }  ∩  A   ⊂   [ − r , r ) ⁿ ⁻ ¹  ×  [ 0 , ε )", ACCENT_B),
                     ("μ   =   ( 2 r ) ⁿ ⁻ ¹  ε   →   0", ACCENT_B),
                     ("φ ( x ¹ , … , x ⁿ )   =   ψ ( x ¹ , … , x ⁿ ⁻ ¹ )", ACCENT_C),
                     ("ψ ( B )   =   φ ( B  ×  { 0 } )", ACCENT_C),
                     ("7.3        ⇒        μ ( ψ ( B ) )   =   0", ACCENT_A)), y0=0.95, dy=0.36))
  g.add(self._cap("曲線蓋得住，而且蓋子越細總和越小", "the curve can be covered, and finer covers weigh less"))
  return g.add(self._foot(
   "n 維空間裡一片 n 減 1 維的平板，容量是零，因為厚度可以取任意小；再用可微映射把它彎成曲面",
   "a flat slab of one dimension less has content zero, being as thin as one likes; a smooth map then bends it",
   "連續可微的映射在緊集上就是 Lipschitz，所以命題 7.1 直接適用；第一節要的第五條到這裡補上了",
   "a continuously differentiable map is Lipschitz on compact sets, so 7.1 applies, and requirement (v) of section 1 is recovered"))

 def _b5(self):
  k = 4; n = 2 ** k
  w1 = self._fig(0, 0, 1, 1, cx=-5.45, w=1.55, h=1.55)
  w2 = self._fig(0, 0, 1, 1, cx=-3.65, w=1.55, h=1.55)
  g = VGroup(self._mbox(w1, ((0, 0), (1, 1)), DIM, sw=1.2), self._mbox(w2, ((0, 0), (1, 1)), DIM, sw=1.2))
  g.add(self._path(w1, [(t / 60, (t / 60) ** 2) for t in range(61)], ACCENT_B, 3.0))
  g.add(self._path(w2, [((i + 0.5) / n, (j + 0.5) / n) for i, j in hilbert(k)], WARN, 1.8))
  g.add(self._top("( t , t ² )", ACCENT_B, x=-5.45, w=1.5), self._top("Hilbert", WARN, x=-3.65, w=1.5))
  g.add(self._side([("‖ Δ ψ ‖   ≤   K  | Δ t |", ACCENT_B), ("‖ Δ h ‖   ≤   C  √ | Δ t |", WARN)], y0=0.35, dy=0.50))
  g.add(self._grid(("r", "( t , t ² )", "Hilbert"), [((str(r), ms(a, ".4f"), ms(b, ".4f")), ACCENT_A if r == 6 else ACCENT_B) for r, a, b in CURVE],
                   (1.90, 3.50, 5.10), y0=0.95, dy=0.30, w=1.5))
  g.add(self._cap("一欄往零走，另一欄永遠是一", "one column goes to zero, the other stays at one"))
  return g.add(self._foot(
   "這個例子書上沒有：Hilbert 曲線每一層都走過所有格子，取極限得到一條填滿正方形的連續曲線",
   "not in the book: each Hilbert stage visits every cell, and the limit is a continuous curve filling the whole square",
   "線段在平面裡容量是零，連續的像卻有容量一，所以命題裡的 Lipschitz 或可微不能只換成連續",
   "a segment has content zero in the plane, its continuous image has content one, so mere continuity cannot replace the hypothesis"))

 def _b6(self):
  w = self._fig(0, 0, 1, 1)
  g = VGroup(self._draw(w, R_BD, WARN, sw=0.8, fill=0.20), self._draw(w, R_IN, ACCENT_B, sw=0.8, fill=0.34))
  g.add(self._path(w, [(k / 60, (k / 60) ** 2) for k in range(61)], ACCENT_A, 2.8), self._seg(w, (0, 0), (1, 1), ACCENT_C, 2.8))
  g.add(self._top("∂ A   =   ψ ₁  ∪  ψ ₂", ACCENT_A))
  g.add(self._side([("ψ ₁   =   ( t , t ² )", ACCENT_A), ("ψ ₂   =   ( t , t )", ACCENT_C), ("μ ( A )   =   1 / 6", INK)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "μ *", "μ̄", "Δ"), [((str(r), ms(a, ".5f"), ms(b, ".5f"), ms(b - a, ".5f")), ACCENT_A if r == 9 else ACCENT_B) for r, a, b in REG],
                   (1.50, 2.90, 4.30, 5.70), y0=0.90, dy=0.34))
  g.add(self._cap("六分之一一直夾在中間，差往零走", "one sixth stays trapped while the gap goes to zero"))
  return g.add(self._foot(
   "只要邊界被有限多段可微的像蓋住，邊界容量就是零，集合就有容量；不必真的去算那個容量",
   "if finitely many differentiable images cover the boundary, it is null and the set is contented, with nothing computed",
   "書上的說法是：我們畫得出來的集合全都有容量",
   "in the book's phrase, every set we can draw is contented"))

 def _b7(self):
  A = tuple(LSQ); bb = bbox(SQ, A, SSQ)
  xs = (-5.75, -4.35, -2.75)
  sc = 0.62
  def win(p, cx):
   b = bbox(p); return (cx, FIG[1], sc, (float(b[0] + b[2]) / 2, float(b[1] + b[3]) / 2))
  g = VGroup(self._poly(win(SQ, xs[0]), SQ, ACCENT_A, 3.0), self._poly(win(A, xs[1]), A, ACCENT_B, 3.0))
  ws = win(SSQ, xs[2]); g.add(self._seg(ws, SSQ[0], SSQ[2], WARN, 4.0))
  g.add(self._top("A", ACCENT_A, x=xs[0], w=0.6), self._top("L A", ACCENT_B, x=xs[1], w=0.8), self._top("S A", WARN, x=xs[2], w=0.8))
  g.add(self._sym(0.35, "det  L   =   " + fr(det2(L)), ACCENT_B, FS14, x=-0.90, w=1.6), self._sym(-0.10, "det  S   =   0", WARN, FS14, x=-0.90, w=1.6))
  g.add(self._table((("∂ φ ( A )   =   φ ( ∂ A )", ACCENT_A), ("μ̄ ( ∂ A )   =   0        ⇒        μ̄ ( φ ( ∂ A ) )   =   0", ACCENT_A),
                     ("8.2        det  L   ≠   0        ⇒        L A   ∈   𝔇 con", ACCENT_B),
                     (f"S   =   [ [ {fr(S[0][0])} , {fr(S[0][1])} ] , [ {fr(S[1][0])} , {fr(S[1][1])} ] ]", WARN),
                     ("det  S   =   0        ⇒        μ ( S A )   =   0", WARN)), y0=0.95, dy=0.36))
  g.add(self._cap("可逆的把邊界送到邊界，奇異的把整塊壓扁", "invertible maps send boundary to boundary; singular ones flatten"))
  return g.add(self._foot(
   "一對一、Lipschitz、反函數又連續的映射，會把邊界剛好送成邊界，所以有容量的集合送過去還是有容量",
   "a one-to-one Lipschitz map with continuous inverse carries boundary onto boundary, so contented sets stay contented",
   "線性映射如果奇異，整個空間被壓進低一維的子空間，像的容量就是零，也仍然算有容量",
   "a singular linear map squashes the whole space into a lower subspace, so the image is null, and still contented"))

 def _b8(self):
  T = tuple((p[0] + V[0], p[1] + V[1]) for p in SQ); LT = tuple(mat(L, p) for p in T)
  sc = 0.46
  def win(ps, cx):
   b = bbox(*ps); return (cx, FIG[1], sc, (float(b[0] + b[2]) / 2, float(b[1] + b[3]) / 2))
  a, b = win((SQ, T), -5.55), win((LSQ, LT), -3.70)
  g = VGroup(self._poly(a, SQ, ACCENT_A), self._poly(a, T, ACCENT_C), self._poly(b, LSQ, ACCENT_A), self._poly(b, LT, ACCENT_C))
  g.add(self._top("A  ,  T ᵥ A", ACCENT_A, x=-5.55, w=1.4), self._top("L A  ,  L T ᵥ A", ACCENT_A, x=-3.70, w=1.6))
  g.add(self._side([(f"v   =   ( {fr(V[0])} , {fr(V[1])} )", ACCENT_C), (f"L v   =   ( {ms(LV[0], '.3f')} , {ms(LV[1], '.3f')} )", ACCENT_C),
                    (f"μ ( L A )   =   {fr(poly_area(LSQ))}", INK), (f"μ ( L T ᵥ A )   =   {fr(poly_area(LT))}", INK)], y0=0.65, dy=0.38))
  g.add(self._table((("μ ′ ( A )   =   μ ( L A )", ACCENT_A), ("μ 1  ,  μ 2", DIM), ("L  T ᵥ   =   T ₍ L v ₎  L", ACCENT_C),
                     ("μ ′ ( T ᵥ A )   =   μ ( L A )   =   μ ′ ( A )", ACCENT_C), ("⇒        μ ′   =   k ( L )  μ", ACCENT_A)), y0=0.95, dy=0.36))
  g.add(self._cap("先移再變形，等於先變形再移", "translate then distort equals distort then translate"))
  return g.add(self._foot(
   "把「先用 L 變形再量」當成一種新的量法，它非負、可加、平移不變，前三條公理全部滿足",
   "treat distorting by L and then measuring as a new measure: nonnegative, additive, translation invariant",
   "唯一性立刻說它跟原來的容量只差一個常數，所以整件事變成：這個常數是多少",
   "uniqueness then says it differs from content by one constant, and the only question left is which"))

 def _b9(self):
  xs = (-5.85, -4.65, -3.35, -1.95, -0.45); sc = 0.50
  g = VGroup()
  for (nm, p, k), cx in zip(STAGES, xs):
   b = bbox(p); win = (cx, 0.20, sc, (float(b[0] + b[2]) / 2, float(b[1] + b[3]) / 2))
   col = ACCENT_A if nm == "□ ₀ ¹" else (WARN if nm == "D" else ACCENT_B)
   g.add(self._poly(win, p, col, 2.8), self._top(nm, col, x=cx, w=0.9),
         self._sym(-0.80, fr(poly_area(p)), col, FS14, x=cx, w=0.8))
  g.add(self._table((("L   =   P  O        P   =   O ₁  D  O ₁ ⁻ ¹", INK), ("k ( L ₁ L ₂ )   =   k ( L ₁ )  k ( L ₂ )", ACCENT_A),
                     ("O  B   =   B        ⇒        k ( O )   =   1", ACCENT_B), (f"D   =   diag ( {fr(D[0][0])} , {fr(D[1][1])} )", WARN),
                     (f"k ( D )   =   {fr(D[0][0])}  ×  {fr(D[1][1])}   =   {fr(det2(D))}", WARN)), y0=0.95, dy=0.36))
  g.add(self._cap("四步裡只有一步改變大小", "of the four steps only one changes the size"))
  return g.add(self._foot(
   "旋轉把單位球送回自己，球的容量不是零，所以旋轉的常數只能是一；常數又跟著合成相乘",
   "a rotation carries the unit ball to itself and the ball has positive content, so its constant is one; constants multiply",
   "任何可逆的 L 都是旋轉配上沿互相垂直方向的伸縮，畫面上從左到右就是那四步，下面是面積",
   "every invertible L is rotations around a stretch along perpendicular axes: the four steps, with areas beneath"))

 def _b10(self):
  b = bbox(LSQ); w = self._fig(*[float(x) for x in b])
  g = VGroup(self._draw(w, L_BD, WARN, sw=0.8, fill=0.18), self._draw(w, L_IN, ACCENT_B, sw=0.8, fill=0.30), self._poly(w, LSQ, ACCENT_A, 3.0))
  g.add(self._top("L  □ ₀ ¹", ACCENT_A, w=1.2))
  g.add(self._side([(f"det  L   =   {fr(det2(L))}", ACCENT_A), ("μ ( □ ₀ ¹ )   =   1", DIM), (f"μ ( L □ ₀ ¹ )   =   {fr(Q(3, 2))}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "μ *", "μ̄", "Δ"), [((str(r), ms(a, ".4f"), ms(c, ".4f"), ms(c - a, ".4f")), ACCENT_A if r == 7 else ACCENT_B) for r, a, c in LROWS],
                   (1.50, 2.90, 4.30, 5.70), y0=0.90, dy=0.34))
  g.add(self._cap("數格子的人不知道行列式，答案還是二分之三", "counting cells knows nothing of determinants and still finds 3/2"))
  return g.add(self._foot(
   "行列式的絕對值就是大小的倍率，對每一個有容量的集合都一樣，不管形狀",
   "the absolute value of the determinant is the scale factor of size, the same for every contented set of any shape",
   "到這裡容量存在、唯一、也知道線性變形怎麼影響它，但還不會算：下一節開始講積分",
   "content now exists, is unique, and transforms as it should, but it still cannot be computed: integration comes next"))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


FS14 = 14
AdvCalcE95ZH, AdvCalcE95EN = make(AdvCalcE95Base, "95", prefix="AdvCalcE")

"""advcalc E98 -- chapter 8, section 11, first part (book pp. 342-343).

The change of variables theorem, up to the one-sided Lemma 11.1. The linear
case is section 8 again. For a curved map the book bounds the image of a cube
by a larger cube, which is far too generous on its own; composing with the
inverse of the derivative first makes the bound tight as the cubes shrink.

The running map is phi(x, y) = (x + y^2/2, y + x^2/4) on the unit square:
polynomial, one to one there, with det J = 1 - xy/2, so that the integral of
the determinant is exactly 7/8. J is affine, and a norm of an affine function
is convex, so every sup over a cube below is a maximum over its four corners
and is exact. The area of the image is also found from its boundary alone.
"""
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import area, fr
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt, SQ, det2, inv2, mat, ms, mul, poly_area
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC


def phi(p):
 x, y = p
 return (x + y * y / 2, y + x * x / 4)


def J(p):
 x, y = p
 return ((Q(1), y), (x / 2, Q(1)))


# One to one on the unit square: phi(p) = phi(q) gives dx = -dy (y+y')/2 and
# dy = -dx (x+x')/4, so |dx| <= |dx| (y+y')(x+x')/8 <= |dx|/2 and dx = 0.
IDET = 1 - Q(1, 2) * Q(1, 2) * Q(1, 2)      # integral of 1 - xy/2
assert IDET == Q(7, 8)


def norm(m):
 """The operator norm for the uniform norm: the largest absolute row sum."""
 return max(sum(abs(v) for v in row) for row in m)


def ring(p, s, n):
 """n points a side around the square of side s with lower left corner p."""
 x, y = p; t = [s * Q(k, n) for k in range(n)]
 return ([(x + a, y) for a in t] + [(x + s, y + a) for a in t]
         + [(x + s - a, y + s) for a in t] + [(x, y + s - a) for a in t])


def img_area(p, s, n=64):
 return poly_area([phi(q) for q in ring(p, s, n)])


# Around the boundary phi is quadratic in the parameter, so the inscribed
# polygon's area has error of order 1/n^2: extrapolate, and compare with 7/8.
A64, A128 = img_area((Q(0), Q(0)), Q(1)), img_area((Q(0), Q(0)), Q(1), 128)
AIMG = (4 * A128 - A64) / 3
assert AIMG == IDET, "the boundary alone gives the same 7/8, and exactly"
assert abs(A128 - IDET) < Q(1, 10000)

# ── beat 1: the determinant as a local ratio ────────────────────────
P1 = (Q(3, 4), Q(1, 2))
D1 = det2(J(P1))
LOC = []
for k in (2, 4, 6, 8):
 s = Q(1, 2 ** k)
 a = (4 * img_area(P1, s, 16) - img_area(P1, s, 8)) / 3
 assert a == s * s * (1 - (P1[0] + s / 2) * (P1[1] + s / 2) / 2)
 LOC.append((k, a / s ** 2))
assert D1 == Q(13, 16) and abs(LOC[-1][1] - D1) < Q(1, 300)

# ── beats 2, 3: the linear case ─────────────────────────────────────
L = ((Q(3, 2), Q(1, 2)), (Q(1, 4), Q(1)))
DL = det2(L)
BA = ((Q(0), Q(0)), (Q(3, 2), Q(1)))
PRE = tuple(mat(inv2(L), p) for p in ((Q(0), Q(0)), (Q(3, 2), Q(0)), (Q(3, 2), Q(1)), (Q(0), Q(1))))
assert DL == Q(11, 8) and poly_area(PRE) * DL == area(BA)
BB = ((Q(3, 2), Q(0)), (Q(5, 2), Q(1)))
PREB = tuple(mat(inv2(L), p) for p in ((Q(3, 2), Q(0)), (Q(5, 2), Q(0)), (Q(5, 2), Q(1)), (Q(3, 2), Q(1))))
C1, C2 = Q(2), Q(3)
LEFT_ = C1 * area(BA) + C2 * area(BB)
RIGHT_ = (C1 * poly_area(PRE) + C2 * poly_area(PREB)) * DL
assert LEFT_ == RIGHT_ == 6

# ── beat 4: the uniform norm ────────────────────────────────────────
M4 = J((Q(1, 2), Q(1, 2)))
K4 = norm(M4)
BALL = ((Q(-1), Q(-1)), (Q(1), Q(-1)), (Q(1), Q(1)), (Q(-1), Q(1)))
IM4 = tuple(mat(M4, p) for p in BALL)
assert max(abs(c) for p in IM4 for c in p) == K4 == Q(3, 2), "and the bound is attained"


def corners(p, s):
 return [(p[0] + a, p[1] + b) for a in (0, s) for b in (0, s)]


# ── beats 5, 6: the crude bound, and why it is not enough ───────────
PC = (Q(1, 2), Q(1, 2))
CR = []
for k in (2, 4, 6, 8):
 r = Q(1, 2 ** k)
 p = (PC[0] - r, PC[1] - r)
 K = max(norm(J(q)) for q in corners(p, 2 * r))
 true = 1 - PC[0] * PC[1] / 2               # average of det over a centred cube
 im = [phi(q) for q in ring(p, 2 * r, 32)]
 c = phi(PC)
 assert all(max(abs(q[0] - c[0]), abs(q[1] - c[1])) <= K * r for q in im)
 L0i = inv2(J(PC))
 KL = max(norm(mul(L0i, J(q))) for q in corners(p, 2 * r))
 CR.append((k, K ** 2, det2(J(PC)) * KL ** 2, true, KL))
 assert true <= CR[-1][2] <= CR[-1][1]
assert CR[-1][1] > Q(9, 4) > 2 * IDET and CR[-1][2] - Q(7, 8) < Q(1, 50)
R5 = Q(1, 4)
K5 = max(norm(J(q)) for q in corners((PC[0] - R5, PC[1] - R5), 2 * R5))
assert K5 == Q(7, 4) and K5 ** 2 == CR[0][1]

# ── beats 8, 9: the whole square, cell by cell ──────────────────────
TOT = []
for n in (2, 4, 8, 16, 32):
 s = Q(1, n); up = low = Q(0); worst = Q(0)
 for i in range(n):
  for j in range(n):
   p = (Q(i, n), Q(j, n)); Li = inv2(J(p)); d = det2(J(p))
   k = max(norm(mul(Li, J(q))) for q in corners(p, s))
   worst = max(worst, k); up += d * k * k * s * s; low += d * s * s
 TOT.append((n, worst, up, low))
 assert up >= IDET
assert all(b[2] < a[2] and b[1] < a[1] for a, b in zip(TOT, TOT[1:]))
assert TOT[-1][2] - IDET < Q(1, 10)


class AdvCalcE98Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 98

 MODE_LABEL = {
  0: {"zh": "定理 11.1：變數變換公式", "en": "Theorem 11.1: the change of variables formula"},
  1: {"zh": "行列式是一點附近的面積倍率", "en": "the determinant is the area factor near a point"},
  2: {"zh": "線性的情形：就是定理 8.1", "en": "the linear case is Theorem 8.1"},
  3: {"zh": "從一塊到鋪砌函數，再到所有函數", "en": "from one block to paved functions to all of them"},
  4: {"zh": "換一個範數，讓球就是立方體", "en": "a change of norm, so that balls are cubes"},
  5: {"zh": "( 11.2 )：立方體的像關在大立方體裡", "en": "(11.2): the image of a cube sits in a larger cube"},
  6: {"zh": "這個上界縮小也沒用", "en": "shrinking the cube does not save this bound"},
  7: {"zh": "( 11.4 )：先把導數抵銷掉", "en": "(11.4): undo the derivative first"},
  8: {"zh": "均勻連續：同一個 δ 管所有的方塊", "en": "uniform continuity: one δ for every cube"},
  9: {"zh": "引理 11.1：加起來", "en": "Lemma 11.1: adding it up"},
  10: {"zh": "只有一半：不等式，還不是等式", "en": "only half the way: an inequality, not yet equality"},
 }

 def _mesh(self, w, f, n, color, sw=1.6, p=(0, 0), s=1):
  g = VGroup()
  for k in range(n + 1):
   c = s * k / n
   g.add(self._path(w, [f((p[0] + c, p[1] + s * t / 24)) for t in range(25)], color, sw),
         self._path(w, [f((p[0] + s * t / 24, p[1] + c)) for t in range(25)], color, sw))
  return g

 def _two(self, n=6, hot=None):
  a = self._fig(0, 0, 1.5, 1.25, cx=-5.40, w=1.75, h=1.6); b = self._fig(0, 0, 1.5, 1.25, cx=-3.55, w=1.75, h=1.6)
  g = VGroup(self._mesh(a, lambda p: p, n, DIM, 1.2), self._mesh(b, phi, n, ACCENT_B, 1.2))
  g.add(self._poly(a, SQ, ACCENT_A, 2.8), self._path(b, [phi(q) for q in ring((Q(0), Q(0)), Q(1), 20)] + [phi((0, 0))], ACCENT_A, 2.8))
  return g, a, b

 def _b0(self):
  g, a, b = self._two()
  g.add(self._top("U", ACCENT_A, x=-5.40, w=0.5), self._top("V   =   φ ( U )", ACCENT_A, x=-3.55, w=1.6))
  g.add(self._side([("x + y ² / 2", INK), ("y + x ² / 4", INK), ("det  J   =   1 − x y / 2", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._table((("∫ ₍ V ₎  f   =   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |", ACCENT_A), ("φ   :   U   →   V            1 : 1", ACCENT_B), ("φ   ∈   C ¹            φ ⁻ ¹   ∈   C ¹", ACCENT_B), ("supp  f   ⊂   V", DIM), ("f   =   1        ⇒        μ ( V )   =   ∫ ₍ U ₎  | det  J |", ACCENT_C)), y0=0.95, dy=0.37))
  g.add(self._cap("同樣大的格子，送過去之後大小不一", "equal cells on the left, unequal ones on the right"))
  return g.add(self._foot(
   "在右邊的區域上積分，可以搬回左邊來算，代價是每一點乘上那裡的面積倍率",
   "an integral over the region on the right can be computed on the left, at the price of a local area factor",
   "整節只證這一條定理；這一集做到其中一半，用的就是畫面上這個彎曲的映射",
   "the whole section proves this one theorem; this episode covers the first half, with the curved map shown here"))

 def _b1(self):
  s = Q(1, 4)
  a = self._fig(0, 0, 1.5, 1.25, cx=-5.40, w=1.75, h=1.6); b = self._fig(0, 0, 1.5, 1.25, cx=-3.55, w=1.75, h=1.6)
  g = VGroup(self._poly(a, SQ, DIM, 1.6), self._path(b, [phi(q) for q in ring((Q(0), Q(0)), Q(1), 20)] + [phi((0, 0))], DIM, 1.6))
  g.add(self._mbox(a, (P1, (P1[0] + s, P1[1] + s)), ACCENT_A, 2.8, 0.3))
  im = [phi(q) for q in ring(P1, s, 8)]
  g.add(self._poly(b, im, ACCENT_A, 2.8))
  g.add(self._top("□", ACCENT_A, x=-5.40, w=0.5), self._top("φ ( □ )", ACCENT_A, x=-3.55, w=1.0))
  g.add(self._side([("p   =   ( 3/4 , 1/2 )", INK), ("□   =   p  +  [ 0 , s ) ²", ACCENT_A), (f"det  J ( p )   =   {fr(D1)}", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._grid(("s", "μ ( φ ( □ ) )  /  μ ( □ )"), [((f"1 / {2 ** k}", ms(v, ".5f")), ACCENT_A if k == 8 else ACCENT_B) for k, v in LOC] + [(("det  J ( p )", ms(D1, ".5f")), ACCENT_C)], (2.20, 4.50), y0=0.95, dy=0.31, w=2.4))
  g.add(self._cap("比值往十六分之十三走", "the ratio heads for thirteen sixteenths"))
  return g.add(self._foot(
   "導數是一點附近最好的線性近似，而線性映射的倍率就是行列式；方塊越小，比值越接近它",
   "the derivative is the best linear approximation near a point and a linear map scales area by its determinant",
   "這是定理為什麼該對的理由，不是證明：要控制的是所有方塊加起來的誤差",
   "this is why the theorem ought to hold, not a proof: what needs control is the error summed over all the cubes"))

 def _b2(self):
  a = self._fig(-0.35, -0.4, 1.3, 1.0, cx=-5.40, w=1.75, h=1.5); b = self._fig(-0.1, -0.1, 1.6, 1.1, cx=-3.55, w=1.8, h=1.5)
  g = VGroup(self._poly(a, PRE, ACCENT_B, 3.0), self._mbox(b, BA, ACCENT_A, 3.0, 0.18))
  g.add(self._top("φ ⁻ ¹ ( A )", ACCENT_B, x=-5.40, w=1.2), self._top("A", ACCENT_A, x=-3.55, w=0.5))
  g.add(self._side([(f"det  φ   =   {fr(DL)}", ACCENT_C), (f"μ ( φ ⁻ ¹ A )   =   {fr(poly_area(PRE))}", ACCENT_B), (f"μ ( A )   =   {fr(area(BA))}", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("φ   =   L        ⇒        J   =   L", DIM), ("e ₍ A ₎  ∘  φ   =   e ₍ φ ⁻ ¹ A ₎", ACCENT_B), ("∫  e ₍ A ₎   =   μ ( A )", ACCENT_A), ("∫  ( e ₍ A ₎ ∘ φ )  | det  φ |   =   | det  φ |  μ ( φ ⁻ ¹ A )", ACCENT_B),
                     (f"{fr(DL)}   ×   {fr(poly_area(PRE))}   =   {fr(area(BA))}", ACCENT_C)), y0=0.95, dy=0.37))
  g.add(self._cap("左邊小一點，乘上倍率剛好補回來", "smaller on the left, and the factor makes up for it"))
  return g.add(self._foot(
   "映射是線性的時候，導數處處是它自己；對特徵函數，公式就是第八節的定理換一種寫法",
   "for a linear map the derivative is the map itself, and on characteristic functions the formula is section 8 again",
   "一點的像在 A 裡，等於那一點在 A 的反像裡，所以合成之後還是特徵函數",
   "a point lands in A exactly when it lies in the preimage of A, so the composite is a characteristic function again"))

 def _b3(self):
  a = self._fig(-0.65, -0.65, 1.9, 1.05, cx=-5.50, w=1.9, h=1.5); b = self._fig(-0.1, -0.2, 2.6, 1.2, cx=-3.50, w=1.8, h=1.5)
  g = VGroup(self._poly(a, PRE, ACCENT_B, 3.0), self._poly(a, PREB, ACCENT_C, 3.0), self._mbox(b, BA, ACCENT_B, 3.0, 0.2), self._mbox(b, BB, ACCENT_C, 3.0, 0.2))
  g.add(self._top("f  ∘  φ", INK, x=-5.50, w=1.0), self._top("f", INK, x=-3.50, w=0.5))
  g.add(self._side([("f   =   2  e ₁  +  3  e ₂", INK), ("2", ACCENT_B), ("3", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._table(((f"∫ f   =   2 × 3/2  +  3 × 1   =   {fr(LEFT_)}", ACCENT_A), (f"∫ ( f ∘ φ ) | det φ |   =   ( 2 × 12/11  +  3 × 8/11 )  ×  11/8", ACCENT_B), (f"=   {fr(RIGHT_)}", ACCENT_B),
                     ("| f  −  g |   <   ε            x   ∉   A", ACCENT_C), ("| f ∘ φ  −  g ∘ φ |   <   ε            x   ∉   φ ⁻ ¹ ( A )", ACCENT_C), ("μ ( φ ⁻ ¹ A )   <   δ  /  | det  φ |", ACCENT_C)), y0=1.00, dy=0.30))
  g.add(self._cap("逼近搬回去還是逼近，壞集合也還是小", "approximations pull back, and the bad set stays small"))
  return g.add(self._foot(
   "兩邊對函數都是線性的，所以對每一塊成立，對鋪砌函數就成立",
   "both sides are linear in the function, so what holds for each block holds for paved functions",
   "一般的有容量函數用鋪砌函數去逼，壞集合搬回去只放大一個固定倍率，取極限就完成線性的情形",
   "a contented function is approximated by paved ones, the bad set grows by a fixed factor, and the linear case is done"))

 def _b4(self):
  w = self._fig(-1.6, -1.6, 1.6, 1.6, h=1.75)
  g = VGroup(self._poly(w, [tuple(K4 * c for c in p) for p in BALL], WARN, 2.2), self._poly(w, BALL, ACCENT_A, 3.0), self._poly(w, IM4, ACCENT_B, 3.0), self._dot(self._pt(w, 0, 0), INK))
  g.add(self._top("‖ x ‖   =   max  | x ᶦ |", ACCENT_A, w=2.0))
  g.add(self._side([("B   =   [ − 1 , 1 ] ²", ACCENT_A), ("M  B", ACCENT_B), ("‖ M ‖  B", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("‖ x ‖   ≤   r        ⇔        x   ∈   [ − r , r ] ⁿ", ACCENT_A), ("M   =   [ [ 1 , 1/2 ] , [ 1/4 , 1 ] ]", ACCENT_B), ("1  +  1/2   =   3/2            1/4  +  1   =   5/4", DIM), ("‖ M ‖   =   max   Σ  | m ᵢ ⱼ |   =   3/2", WARN), ("M  B   ⊂   ‖ M ‖  B", ACCENT_A)), y0=0.95, dy=0.37))
  g.add(self._cap("矩陣的範數就是最大的那一列絕對值和", "the norm of a matrix is its largest absolute row sum"))
  return g.add(self._foot(
   "量長度改用座標絕對值的最大者，這樣一顆球剛好就是一個立方體，跟鋪砌配合得上",
   "measure length by the largest coordinate, and a ball is exactly a cube, which fits a paving",
   "映射把青色那塊送出去，一定落在紅色方框裡；方框的倍率就是矩陣的範數",
   "the teal image of the ball always fits the red cube, whose scale is the norm of the matrix"))

 def _b5(self):
  c = phi(PC); p = (PC[0] - R5, PC[1] - R5); im = [phi(q) for q in ring(p, 2 * R5, 12)]
  a = self._fig(-0.05, -0.05, 1.05, 1.05, cx=-5.60, w=1.5, h=1.5)
  kr = K5 * R5
  b = (-3.60, FIG[1], a[2], (float(c[0]), float(c[1])))
  g = VGroup(self._poly(a, SQ, DIM, 1.2), self._mbox(a, (p, (p[0] + 2 * R5, p[1] + 2 * R5)), ACCENT_A, 3.0, 0.2), self._dot(self._pt(a, *PC), INK))
  g.add(self._mbox(b, ((c[0] - kr, c[1] - kr), (c[0] + kr, c[1] + kr)), WARN, 2.4), self._poly(b, im, ACCENT_B, 3.0), self._dot(self._pt(b, *c), INK))
  g.add(self._top("□        r   =   1/4", ACCENT_A, x=-5.60, w=1.2), self._top("ψ ( □ )", ACCENT_B, x=-3.60, w=0.9))
  g.add(self._side([("K   =   sup  ‖ J ‖   =   7/4", WARN), ("ψ ( □ )", ACCENT_B), ("ψ ( p )  +  [ − K r , K r ] ²", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("‖ ψ ( y )  −  ψ ( p ) ‖   ≤   K  ‖ y  −  p ‖", ACCENT_A), ("μ ( ψ ( □ ) )   ≤   K ⁿ  μ ( □ )", ACCENT_A), (f"K ²   =   {fr(K5 ** 2)}   =   {ms(K5 ** 2)}", WARN), (f"μ ( ψ ( □ ) )  /  μ ( □ )   =   {fr(CR[0][3])}   =   {ms(CR[0][3])}", ACCENT_B)), y0=0.88, dy=0.42))
  g.add(self._cap("關得住，可是紅框大了三倍半", "it is contained, by a cube three and a half times too big"))
  return g.add(self._foot(
   "均值定理說：從中心走到方塊裡任何一點，像最多移動 K 倍遠，K 是導數範數的上確界",
   "the mean value theorem: moving from the centre to any point of the cube moves the image at most K times as far",
   "於是像被關在一個大立方體裡，大小就有了上界；但這個上界跟真正的大小差很多",
   "so the image is trapped in a larger cube and its size is bounded, though far from sharply"))

 def _b6(self):
  g = VGroup(); xs = (-5.75, -4.45, -3.15)
  for (k, K2, _, true, _), cx in zip(CR, xs):
   sc = 0.95 / math_sqrt(CR[0][1])
   r = Q(1, 2 ** k); p = (PC[0] - r, PC[1] - r); c = phi(PC)
   w = (cx, FIG[1], sc / (2 * float(r)), (float(c[0]), float(c[1])))
   K = max(norm(J(q)) for q in corners(p, 2 * r))
   g.add(self._mbox(w, ((c[0] - K * r, c[1] - K * r), (c[0] + K * r, c[1] + K * r)), WARN, 2.4), self._poly(w, [phi(q) for q in ring(p, 2 * r, 10)], ACCENT_B, 3.0))
   g.add(self._top(f"r   =   1/{2 ** k}", INK, x=cx, w=1.0))
  g.add(self._side([("K ²", WARN), ("μ ( ψ □ ) / μ ( □ )", ACCENT_B)], y0=0.35, dy=0.45))
  g.add(self._grid(("r", "K ²", "μ ( ψ ( □ ) ) / μ ( □ )"), [((f"1 / {2 ** k}", ms(a, ".4f"), ms(t, ".4f")), ACCENT_A if k == 8 else ACCENT_B) for k, a, _, t, _ in CR] + [(("→ 0", "9 / 4", "7 / 8"), WARN)], (1.60, 3.05, 4.95), y0=0.95, dy=0.31, w=2.0))
  g.add(self._cap("一欄停在四分之九，另一欄是八分之七", "one column stops at nine quarters, the other is seven eighths"))
  return g.add(self._foot(
   "把方塊縮小，每一張圖都放大到一樣大來看：像越來越像平行四邊形，紅框卻不會貼上去",
   "shrink the cube and rescale each picture: the image turns into a parallelogram, but the red cube never closes in",
   "範數看到的是最大的伸縮，行列式看到的是整體的倍率，兩個本來就不是同一個數",
   "the norm sees the largest stretch, the determinant the overall factor, and those are different numbers"))

 def _b7(self):
  Li = inv2(J(PC)); r = R5; p = (PC[0] - r, PC[1] - r); c = mat(Li, phi(PC)); KL = CR[0][4]
  w = (FIG[0], FIG[1], 1.62 / float(2 * KL * r), (float(c[0]), float(c[1])))
  g = VGroup(self._mbox(w, ((c[0] - KL * r, c[1] - KL * r), (c[0] + KL * r, c[1] + KL * r)), WARN, 2.4))
  g.add(self._mbox(w, ((c[0] - r, c[1] - r), (c[0] + r, c[1] + r)), DIM, 1.4), self._poly(w, [mat(Li, phi(q)) for q in ring(p, 2 * r, 12)], ACCENT_B, 3.0))
  g.add(self._top("L ⁻ ¹ φ ( □ )", ACCENT_B, w=1.5))
  g.add(self._side([("L   =   J ( p )", ACCENT_C), ("L ⁻ ¹ J ( p )   =   1", ACCENT_C), ("r   =   1/4", DIM)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "μ ( φ ( □ ) )   ≤   | det  L |  ( sup  ‖ L ⁻ ¹ J ‖ ) ⁿ  μ ( □ )", ACCENT_A, 15, x=3.55, w=5.0))
  g.add(self._grid(("r", "K ²", "| det L |  ( sup ‖ L ⁻ ¹ J ‖ ) ²", "7 / 8"), [((f"1 / {2 ** k}", ms(a, ".4f"), ms(b, ".4f"), ms(t, ".4f")), ACCENT_A if k == 8 else ACCENT_B) for k, a, b, t, _ in CR], (1.45, 2.50, 4.20, 5.75), y0=0.62, dy=0.30, w=2.1))
  g.add(self._cap("多乘一個 L 的反矩陣，上界就貼住了", "one extra inverse and the bound closes in"))
  return g.add(self._foot(
   "先套上 L 的反矩陣，把線性的部分抵銷掉，剩下的映射幾乎不動，範數就幾乎是一",
   "apply the inverse of L first and the linear part cancels: what remains barely moves anything, so its norm is nearly one",
   "抵銷掉的倍率由第八節補回來，就是 L 的行列式；對任何可逆的 L 都成立，這裡取中心的導數",
   "section 8 pays back the factor removed, the determinant of L; any invertible L is allowed, and here it is the derivative at the centre"))

 def _b8(self):
  g, a, b = self._two(8)
  g.add(self._top("‖ x  −  y ‖   <   δ", ACCENT_A, x=-5.40, w=1.6), self._top("J ( x ) ⁻ ¹  J ( y )", ACCENT_B, x=-3.55, w=1.6))
  g.add(self._side([("x   =   x ᵢ", INK), ("y   ∈   □ ᵢ", INK), ("δ   =   1 / N", DIM)], y0=0.50, dy=0.40))
  g.add(self._grid(("N", "max  ‖ J ( x ) ⁻ ¹ J ( y ) ‖", "ε"), [((str(n), ms(k, ".5f"), ms(k - 1, ".5f")), ACCENT_A if n == 32 else ACCENT_B) for n, k, _, _ in TOT], (1.60, 3.45, 5.40), y0=0.95, dy=0.31, w=2.0))
  g.add(self._cap("最壞的那一格，也一起往一走", "even the worst cell goes to one"))
  return g.add(self._foot(
   "要把所有方塊加起來，就需要一個 δ 同時管住每一塊；導數在緊集上均勻連續，剛好給出這件事",
   "adding over all cubes needs one delta that serves every cube, which is what uniform continuity on a compact set gives",
   "右表是每一層裡最壞的那一格，每個上確界都在角點取到，所以是精確值不是取樣",
   "the table lists the worst cell of each grid; every supremum is attained at a corner, so these are exact, not sampled"))

 def _b9(self):
  g, a, b = self._two(8)
  g.add(self._top("Σ  □ ᵢ", ACCENT_A, x=-5.40, w=0.8), self._top("Σ  φ ( □ ᵢ )", ACCENT_B, x=-3.55, w=1.2))
  g.add(self._side([("μ ( φ ( A ) )   =   7 / 8", ACCENT_A), ("∫ | det  J |   =   7 / 8", ACCENT_C), ("K ᵢ   =   sup  ‖ J ( x ᵢ ) ⁻ ¹ J ‖", WARN)], y0=0.50, dy=0.40))
  g.add(self._grid(("N", "Σ | det J | K ᵢ ²  μ ( □ ᵢ )", "Σ | det J |  μ ( □ ᵢ )"), [((str(n), ms(u, ".5f"), ms(l, ".5f")), ACCENT_A if n == 32 else ACCENT_B) for n, _, u, l in TOT], (1.30, 3.05, 5.35), y0=0.95, dy=0.31, w=1.90))
  g.add(self._cap("兩欄都往 0.875 走，左欄一直在上面", "both head for 0.875, the first always from above"))
  return g.add(self._foot(
   "每一塊的像都有上界，加起來就是整個像的上界；右邊的和正是行列式的積分的 Riemann 和",
   "bound each image and add: the total bounds the whole image, and the other sum is a Riemann sum for the determinant",
   "多出來的倍率往一走，於是像的大小不超過行列式的積分，這就是引理",
   "the extra factor tends to one, so the size of the image is at most the integral of the determinant: that is the lemma"))

 def _b10(self):
  g, a, b = self._two(4)
  g.add(self._top("A", ACCENT_A, x=-5.40, w=0.5), self._top("φ ( A )", ACCENT_A, x=-3.55, w=1.0))
  g.add(self._side([("φ        ≤", ACCENT_B), ("φ ⁻ ¹        ≥", ACCENT_C), ("=        ?", WARN)], y0=0.50, dy=0.40))
  g.add(self._table((("μ ( φ ( A ) )   ≤   ∫ ₍ A ₎  | det  J |", ACCENT_A), ("∂ φ ( A )        →        μ ( φ ( A ) )   =   7 / 8", ACCENT_B), ("∫ ₀ ¹ ∫ ₀ ¹  ( 1 − x y / 2 )   =   7 / 8", ACCENT_C), ("φ        →        φ ⁻ ¹", WARN), ("∫ ₍ V ₎  f   =   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |", ACCENT_A)), y0=0.95, dy=0.37))
  g.add(self._cap("例子裡兩邊相等，但引理只給了一邊", "equal in the example, though the lemma gives one side"))
  return g.add(self._foot(
   "這裡兩個八分之七是分開算的：一個只用像的邊界，一個積行列式；它們相等，引理卻只說不超過",
   "the two values of seven eighths are computed separately, one from the boundary alone, and the lemma only says at most",
   "下一集把同一個不等式用在反映射上，得到反方向，兩邊夾起來就是定理",
   "the next episode applies the same inequality to the inverse map, gets the other direction, and closes the theorem"))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


def math_sqrt(q): return float(q) ** 0.5


AdvCalcE98ZH, AdvCalcE98EN = make(AdvCalcE98Base, "98", prefix="AdvCalcE")

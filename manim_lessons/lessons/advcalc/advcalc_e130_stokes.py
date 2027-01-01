"""advcalc E130 -- chapter 11, section 4 (book pp. 442 bottom - 447).

Orienting the boundary, Stokes' theorem (4.2) for regular and almost regular
boundary, a limit argument, and the divergence theorem as a corollary.

Ours: every form, region and number, the check that the book's sign (-1)^n
means "outward vector first", and the cusp between y = 0 and y = x^2.
Exercises 4.1 - 4.4 (page 448) are not solved.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.forms import gens, integ, line, sign
from manim_lessons.lessons.advcalc.panel import FIG, frac, ms, tab
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
(x, y), (dx, dy) = gens(2)
(X, Y, Z), (DX, DY, DZ) = gens(3)
circ = lambda r: (lambda t: (r * math.cos(t), r * math.sin(t)), lambda t: (-r * math.sin(t), r * math.cos(t)))
around = lambda w, r=1: line(w, *circ(r), 0, 2 * PI)
disc = lambda w, a=0, b=1: integ(lambda r: r * integ(lambda t: float(w.at((r * math.cos(t), r * math.sin(t)), (0, 1))), 0, 2 * PI, 60), a, b, 40)

# ── beat 0: a change between two boundary charts, y2 = x2 ( 1 + x1^2 ) ──
CC = [x * x * x + x + y, y * (x * x + 1)]; J0 = (dx * dy).pull(CC)
R0 = [(a, CC[0].d().at((a, 0), (0,)), CC[1].d().at((a, 0), (1,)), J0.at((a, 0), (0, 1))) for a in (-1, 0, 1, 2)]; assert all(b * c == d > 0 for _, b, c, d in R0) and all(CC[1].d().at((a, 0), (0,)) == 0 for a in (-1, 2))

# ── beat 1: the basis ( - e_n , e_1 , ... , e_(n-1) ) has the sign ( -1 )^n ──
R1 = [(n, (-1) ** n, -sign((n - 1,) + tuple(range(n - 1)))) for n in (1, 2, 3, 4)]; assert all(a == b for _, a, b in R1)

# ── beat 2: x dy round the ring 1 <= r <= 2 ─────────────────────────
W2 = x * dy; assert abs(around(W2, 2) - 4 * PI) < 1e-8 and abs(around(W2) - PI) < 1e-8 and abs(disc(W2.d(), 1, 2) - 3 * PI) < 1e-8

# ── beat 3: four forms on the disc ──────────────────────────────────
F3 = [(x * dy, "π", PI), (x * x * x * dy, "3 π / 4", 3 * PI / 4), (x * dx + y * dy, "0", 0), (x * x * dy - x * y * dx, "0", 0)]
assert all(abs(around(w) - v) < 1e-7 and abs(disc(w.d()) - v) < 1e-6 for w, _, v in F3)

# ── beat 5: the signs in d ( a_i dx^1 ^ .. omitted .. ^ dx^n ), n = 3 ──
F5 = [("d y ∧ d z", X * DY * DZ), ("d x ∧ d z", Y * DX * DZ), ("d x ∧ d y", Z * DX * DY)]; R5 = [(k + 1, s, w.d().at((0, 0, 0), (0, 1, 2))) for k, (s, w) in enumerate(F5)]; assert [r[2] for r in R5] == [1, -1, 1]

# ── beat 7: x y dy - y^2 dx round the unit square ───────────────────
W7 = x * y * dy - y * y * dx; ED = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))]
seg = lambda w, a, b: line(w, lambda t: tuple(p + t * (q - p) for p, q in zip(a, b)), lambda t: tuple(q - p for p, q in zip(a, b)), 0, 1)
R7 = [seg(W7, a, b) for a, b in ED]; assert all(abs(a - b) < 1e-9 for a, b in zip(R7, (0, 0.5, 1, 0))) and W7.d() == 3 * y * dx * dy

# ── beat 8: 0 <= y <= x^2 , d <= x <= 1, with w = x dy ──────────────
def cusp(d):
 top = line(W2, lambda t: (t, t * t), lambda t: (1, 2 * t), d, 1); short = -seg(W2, (d, 0), (d, d * d))
 return integ(lambda t: t * t, d, 1), seg(W2, (1, 0), (1, 1)) - top + short, short
R8 = [(d, *cusp(d)) for d in (0.5, 0.2, 0.1, 0.01)]; assert all(abs(a - b) < 1e-9 for _, a, b, _ in R8)

# ── beat 9: X _| dx ^ dy = X1 dy - X2 dx ────────────────────────────
F9 = [("( x , y )", x * dy - y * dx, "2 π", 2 * PI), ("( − y , x )", -(y * dy) - x * dx, "0", 0), ("( x , 0 )", x * dy, "π", PI), ("( 1 , 0 )", dy, "0", 0)]
assert all(abs(around(w) - v) < 1e-8 and abs(disc(w.d()) - v) < 1e-7 for _, w, _, v in F9)


class AdvCalcE130Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 130

 MODE_LABEL = {
  0: {"zh": "(4.1)：邊界也能定向", "en": "(4.1): the boundary is oriented too"},
  1: {"zh": "選哪一個方向", "en": "which of the two orientations"},
  2: {"zh": "沿著邊走，區域在左手邊", "en": "walk with the region on your left"},
  3: {"zh": "定理 4.1：Stokes 定理", "en": "Theorem 4.1: Stokes' theorem"},
  4: {"zh": "一條定理，三個老朋友", "en": "one theorem, three old friends"},
  5: {"zh": "證明：沒碰到邊界", "en": "proof: away from the boundary"},
  6: {"zh": "證明：碰到邊界", "en": "proof: at the boundary"},
  7: {"zh": "定理 4.2：有角也可以", "en": "Theorem 4.2: corners are allowed"},
  8: {"zh": "尖點：切掉一點，再取極限", "en": "a cusp: cut, then take a limit"},
  9: {"zh": "散度定理是它的推論", "en": "the divergence theorem follows"},
  10: {"zh": "邊界上的，等於裡面的", "en": "the boundary equals the inside"},
 }

 def _ringarc(self, w, r, s, c, n=3, off=0.5):
  f = [self._arc(w, 0, 2 * PI, c, 3, r=r)]
  for k in range(n):
   t = off + 2 * PI * k / n; f += self._vec(w, (r * math.cos(t), r * math.sin(t)), (-s * 0.1 * math.sin(t), s * 0.1 * math.cos(t)), c, 3, 0.14)
  return f

 def _b0(self):
  a, b = self._two(((-1.2, -0.5), (1.2, 1.2)), ((-2.4, -0.9), (2.9, 2.3)), 1.35); F = lambda s, t: (s ** 3 + s + t, t * (1 + s * s)); K = [-1, -0.5, 0, 0.5, 1]; f = []
  for w, g, c in ((a, lambda s, t: (s, t), ACCENT_B), (b, F, ACCENT_A)):
   f += [self._path(w, [g(s, j / 20) for j in range(21)], c, 1.8) for s in K] + [self._path(w, [g(-1 + j / 10, t) for j in range(21)], WARN if t == 0 else c, 3.2 if t == 0 else 1.8) for t in (0, 0.5, 1)]
  f += self._tags("( x , v )", ACCENT_B, "( y ¹ , y ² )", ACCENT_A)
  return self._page(f, [("y ¹   =   x ³ + x + v", INK), ("y ²   =   v ( 1 + x ² )", INK), ("v   =   0", WARN)],
   ("中間兩欄相乘，就是行列式", "the middle columns multiply to det"),
   ("要在邊界上積分，邊界也要有方向。用第三種卡：D 佔上半邊，邊界是最後一個座標等於零的地方",
    "to integrate over the boundary it needs an orientation. Use charts of the third kind: D is the upper half, the boundary is where v is zero",
    "在邊界上，換卡的行列式分成兩個因子。離開邊界的那個一定是正的，所以整張卡是正的，限制在邊界上也是正的",
    "on the boundary the determinant splits into two factors. The one leaving the boundary is positive, so charts that agree on D agree on ∂D"),
   grid=(("x", "∂ y ¹ / ∂ x", "∂ y ² / ∂ v", "det J"), tab([(frac(a), frac(b), frac(c), frac(d)) for a, b, c, d in R0])), w=1.3)

 def _b1(self):
  w = self._fig(-1.6, -0.9, 1.6, 1.1); f = [self._seg(w, (-1.6, 0), (1.6, 0), WARN, 3)] + self._vec(w, (0, 0), (0, -0.75), ACCENT_A, 3.2) + self._vec(w, (0, 0), (0.9, 0), ACCENT_B, 3.2)
  f += [self._seg(w, (a, 0.12), (a + 0.28, 0.45), DIM, 1.2) for a in (-1.5, -1.1, -0.7, -0.3, 0.1, 0.5, 0.9, 1.2)] + [self._sym(self._pt(w, 0, 0.8)[1], "D", INK, 16, w=0.4, x=self._pt(w, 0, 0)[0])]
  return self._page(f, [("− e ₍ n ₎", ACCENT_A), ("e ₁ , … , e ₍ n−1 ₎", ACCENT_B), ("v ⁿ   =   0", WARN)],
   ("兩欄相同：往外的向量排第一", "they agree: the outward vector first"),
   ("書上的規定：卡是正的，限制在邊界上，n 是偶數就保留方向，n 是奇數就反過來。也就是乘上 ( − 1 ) ⁿ",
    "the book's rule: restrict a positive chart to the boundary, keep the orientation if n is even and reverse it if n is odd: the factor ( − 1 ) ⁿ",
    "這個規定看起來奇怪，其實有簡單的說法：把往外的向量放在最前面，後面接邊界的基底，合起來是正的。右表比較兩種說法",
    "it looks odd but means something simple: put the outward vector first, then the basis of the boundary, and the whole is positive"),
   grid=(("n", "( − 1 ) ⁿ", "det ( − e ₍ n ₎ , e ₁ , … )"), [((str(n), frac(a), frac(b)), ACCENT_B if a > 0 else WARN) for n, a, b in R1]), w=1.8)

 def _b2(self):
  w = self._fig(-2.6, -2.15, 2.6, 2.15); f = self._ringarc(w, 2, 1, ACCENT_A) + self._ringarc(w, 1, -1, WARN)
  return self._page(f, [("r   =   2", ACCENT_A), ("r   =   1", WARN), ("ω   =   x d y", INK)],
   ("內圈的方向相反，所以相減", "the inner circle runs the other way"),
   ("平面上，這個規定就是：沿著邊界走，區域永遠在左手邊。圓盤的邊界逆時針走；圓環的內圈要順時針走",
    "in the plane the rule says: walk along the boundary with the region on your left. A disc is circled anticlockwise, the inner rim of a ring clockwise",
    "例子：x d y 的 d 是 d x ∧ d y，所以裡面的積分是面積 3 π。邊界上外圈減內圈，也是 3 π",
    "an example: the d of x d y is d x ∧ d y, so the integral inside is the area, 3 π. On the boundary, outer minus inner also gives 3 π"),
   grid=(("", "∫  ω"), [(("r  =  2", "4 π"), ACCENT_A), (("r  =  1", "− π"), WARN), (("∂ D", "3 π"), INK), (("∫ ₍ D ₎  d ω", "3 π"), ACCENT_B)]), w=1.8)

 def _b3(self):
  w = self._fig(-1.5, -1.25, 1.5, 1.25); f = self._ringarc(w, 1, 1, ACCENT_A) + [self._seg(w, (-math.sqrt(1 - h * h) * 0.94, h), (math.sqrt(1 - h * h) * 0.94, h), ACCENT_B, 1.3) for h in (-0.8, -0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8)]
  return self._page(f, [("D  :   r   ≤   1", ACCENT_B), ("∂ D  :   r   =   1", ACCENT_A)],
   ("裡面和邊上，各自積分", "inside and boundary, separately"),
   ("Stokes 定理：ω 是 n − 1 次形式，支集緊緻，D 的邊界規則。ω 在邊界上的積分，等於 d ω 在裡面的積分",
    "Stokes' theorem: let ω have degree n − 1 and compact support, and D a regular boundary. Its integral over ∂D is that of d ω over D",
    "在邊界上積分之前，先把 ω 拉回到邊界。沒有度量，沒有法向量，也沒有另外補的正負號，全都在定向裡了",
    "before integrating, ω is pulled back to the boundary. No metric, no normal vector, no extra sign: it is all in the orientation"),
   grid=(("ω", "d ω", "∫ ₍ D ₎  d ω", "∫ ₍ ∂D ₎  ω"), tab([(w.show(), w.d().show(), s, s) for w, s, _ in F3])), xs=(1.45, 3.35, 4.70, 5.70), w=(1.9, 1.7, 1.0, 1.0))

 def _b4(self):
  w = self._fig(-1.7, -1.0, 1.7, 1.0); f = self._vec(w, (-1.6, 0), (3.2, 0), DIM, 2) + [self._seg(w, (-0.7, 0), (0.7, 0), ACCENT_B, 4)] + [self._dot(self._pt(w, a, 0), c, 0.08) for a, c in ((-0.7, WARN), (0.7, ACCENT_A))]
  f += [self._sym(self._pt(w, 0, 0.35)[1], s, c, 18, x=self._pt(w, a, 0)[0], w=0.4) for a, s, c in ((-0.7, "−", WARN), (0.7, "+", ACCENT_A))] + [self._sym(self._pt(w, 0, -0.35)[1], s, INK, 16, x=self._pt(w, a, 0)[0], w=0.4) for a, s in ((-0.7, "a"), (0, "D"), (0.7, "b"))]
  return self._page(f, [("n   =   1", INK), ("∂ D   =   { b } − { a }", ACCENT_A)],
   ("換個 n，就是不同的名字", "another n, another name"),
   ("n = 1 的時候，邊界是兩個點：右端取正號，左端取負號，定理就是微積分基本定理",
    "for n = 1 the boundary is two points, plus at the right end and minus at the left: the theorem is the fundamental theorem of calculus",
    "n = 2 在平面上通常叫 Green 定理；n = 3 在空間裡，就是通量的散度定理。書上說，它該叫多變數的微積分基本定理",
    "for n = 2 in the plane it is usually called Green's theorem, and for n = 3 in space it is the divergence theorem for flux"),
   grid=(("n", "ω", "d ω"), tab([("1", "f", "f ′ d x"), ("2", "P d x + Q d y", "( ∂ Q / ∂ x − ∂ P / ∂ y ) d x ∧ d y"), ("3", "R d x ∧ d y", "∂ R / ∂ z  d x ∧ d y ∧ d z")])), xs=(1.00, 2.25, 4.70), w=(0.5, 1.6, 2.85))

 def _b5(self):
  w = self._fig(-1.5, -1.3, 1.5, 1.3); f = [self._path(w, [(-1.25, -1.25), (1.25, -1.25), (1.25, 1.25), (-1.25, 1.25), (-1.25, -1.25)], DIM, 1.8)] + [self._arc(w, 0, 2 * PI, ACCENT_B, 2, r=r) for r in (0.3, 0.6, 0.9)] + self._vec(w, (-1.25, 0.1), (2.5, 0), ACCENT_A, 2.6) + self._vec(w, (0.1, -1.25), (0, 2.5), WARN, 2.6)
  return self._page(f, [("supp g ₍ j ₎ ω", ACCENT_B), ("x ¹", ACCENT_A), ("x ²", WARN)],
   ("正負交替，可是每一項都是零", "signs alternate, yet each term is 0"),
   ("證明跟散度定理幾乎一樣。用單位分割切開，每一塊在一張卡裡。n − 1 次形式有 n 項，每項少一個 d x",
    "the proof is nearly that of the divergence theorem. Cut by a partition of unity. A form of degree n − 1 has n terms, each missing one d x",
    "d 之後，第 i 項只剩對 x 的第 i 個分量微分。沿那個方向積分，兩頭都是零，所以整塊在裡面的時候，兩邊都是零",
    "after d, term i keeps only the derivative in its missing direction. Integrating along it, both ends are zero: inside, both sides vanish"),
   grid=(("i", "a ₍ i ₎ ∙", "( − 1 ) ᶦ ⁻ ¹"), [((str(i), s, frac(c)), ACCENT_B if c > 0 else WARN) for i, s, c in R5]))

 def _b6(self):
  w = self._fig(-1.7, -0.75, 1.7, 1.45); f = [self._path(w, [(-1.3, 0), (-1.3, 1.35), (1.3, 1.35), (1.3, 0)], DIM, 1.8), self._seg(w, (-1.7, 0), (1.7, 0), WARN, 3.2), self._arc(w, 0, PI, ACCENT_B, 2.6, r=0.95), self._arc(w, PI, 2 * PI, DIM, 1.6, r=0.7)]
  f[-1] = self._path(w, [(0.95 * math.cos(PI + PI * k / 40), 0.55 * math.sin(PI + PI * k / 40)) for k in range(41)], DIM, 1.8)
  f += self._vec(w, (0.1, 0), (0, 1.35), ACCENT_A, 2.8) + [self._dot(self._pt(w, 0.1, 0), WARN, 0.06)]
  return self._page(f, [("x ⁿ", ACCENT_A), ("x ⁿ   =   0", WARN), ("ι * d x ⁿ   =   0", INK)],
   ("兩個正負號合起來，就是規定的方向", "two signs make the chosen orientation"),
   ("碰到邊界的時候，方塊只取上半。只有最後一個方向留下東西：終點是零，起點是邊界上的值，所以多一個負號",
    "at the boundary only the upper half of the box counts. Only the last direction leaves something: zero minus the value on the boundary",
    "邊界上最後一個座標不變，所以 ω 也只剩最後一項。兩邊都是同一個積分乘 ( − 1 ) ⁿ，這就是當初要那樣選方向的理由",
    "on the boundary the last coordinate is constant, so only the last term of ω survives. Both sides carry ( − 1 ) ⁿ: that is why we chose it"),
   grid=(("n", "( − 1 ) ⁿ ⁻ ¹", "0 − a ₍ n ₎", "( − 1 ) ⁿ"), [((str(n), frac((-1) ** (n - 1)), "− 1", frac((-1) ** n)), ACCENT_B if n % 2 == 0 else WARN) for n in (1, 2, 3, 4)]))

 def _b7(self):
  w = self._fig(-0.25, -0.2, 1.25, 1.2); f = []
  for (a, b), c in zip(ED, (DIM, ACCENT_A, ACCENT_B, DIM)): f += [self._seg(w, a, b, c, 3.2)] + self._vec(w, tuple(0.5 * (p + q) for p, q in zip(a, b)), tuple(0.05 * (q - p) for p, q in zip(a, b)), c, 3.2, 0.13)
  return self._page(f, [("ω   =   x y d y  −  y ² d x", INK), ("d ω   =   " + W7.d().show(), ACCENT_B), ("∫ ₍ D ₎  d ω   =   3 / 2", ACCENT_A)],
   ("四條邊加起來是 3 / 2", "the four sides add up to 3 / 2"),
   ("定理 4.2：邊界幾乎規則也成立。跟上一章一樣，只在規則的點上積分，稜和角不管，方向還是同樣的規定",
    "Theorem 4.2: an almost regular boundary will do. As in the last chapter, integrate over the regular points only, oriented by the same rule",
    "證明只多了角落那一種情況：每一面只留下一項，正負號剛好配合。右表繞著正方形走一圈",
    "the proof has one new case, at a corner, where each face keeps a single term with the right sign. The table goes once round the square"),
   grid=(("", "∫  ω"), [((s, t), c) for s, t, c in (("y  =  0   →", "0", DIM), ("x  =  1   ↑", "1 / 2", ACCENT_A), ("y  =  1   ←", "1", ACCENT_B), ("x  =  0   ↓", "0", DIM), ("Σ", "3 / 2", INK))]), w=1.8)

 def _b8(self):
  at = self._graph(-0.05, 1.05, -0.08, 1.05); P = lambda s: at(s, s * s); d = 0.35
  f = [self._curve([P(k / 60) for k in range(61)], ACCENT_B, sw=2.8), self._curve([at(0, 0), at(1, 0)], ACCENT_B, sw=2.8), self._curve([at(1, 0), at(1, 1)], ACCENT_B, sw=2.8), self._curve([at(d, 0), P(d)], WARN, sw=3.2), self._dot(at(0, 0), ACCENT_A, 0.07)]
  f += [self._curve([at(s, 0.03), at(s, s * s - 0.03)], DIM, sw=1.3) for s in (0.45, 0.55, 0.65, 0.75, 0.85, 0.95)]
  return self._page(f, [("P", ACCENT_A), ("x   =   δ", WARN), ("y   =   x ²", ACCENT_B), ("ω   =   x d y", INK)],
   ("短邊的貢獻消失，兩邊趨近 1 / 3", "the cut fades; both tend to 1 / 3"),
   ("兩條邊在 P 點相切，形成尖點，這時沒有一種卡能用。辦法是切掉尖端一小塊，剩下的區域只有普通的角",
    "at P two sides are tangent and form a cusp, where no chart of the four kinds works. Cut off the tip: what remains has ordinary corners",
    "對剩下的區域用定理，再讓切口靠近 P。兩邊都趨近原來的值，所以原來的區域也成立",
    "apply the theorem to the rest and let the cut approach P. Both sides tend to their values on the full region, so it holds there as well"),
   grid=(("δ", "∫ ₍ D′ ₎  d ω", "∫ ₍ ∂D′ ₎  ω", "x  =  δ"), tab([(str(a), ms(b, ".5f"), ms(c, ".5f"), ms(e, ".6f")) for a, b, c, e in R8])))

 def _b9(self):
  w = self._fig(-1.75, -1.45, 1.75, 1.45); f = self._ringarc(w, 1, 1, ACCENT_B)
  for k in range(8): t = PI / 4 * k; c, s = math.cos(t), math.sin(t); f += self._vec(w, (c, s), (0.4 * c, 0.4 * s), ACCENT_A, 2.6, 0.09)
  return self._page(f, [("X", ACCENT_A), ("Ω   =   d x ∧ d y", INK), ("X ⌟ Ω   =   X ¹ d y − X ² d x", ACCENT_B)],
   ("流出去的量，也是一個形式的積分", "flux is the integral of a form, too"),
   ("把向量場 X 塞進最高次的形式 Ω，就少一次，得到 n − 1 次形式。它的 d 剛好是 X 的散度乘上 Ω",
    "put the vector field X into a slot of the top form Ω, and a form of degree n − 1 is left. Its d is the divergence of X, as a form",
    "對它用 Stokes 定理，在可定向的流形上就得到散度定理。往外是正、往裡是負，已經包含在邊界的方向裡",
    "apply Stokes' theorem to it, and on an oriented manifold we get the divergence theorem. Plus for out and minus for in come from ∂D"),
   grid=(("X", "X ⌟ Ω", "∫ ₍ D ₎  div", "∫ ₍ ∂D ₎  X ⌟ Ω"), tab([(s, w.show(), v, v) for s, w, v, _ in F9])), xs=(1.20, 2.80, 4.35, 5.60), w=1.5)

 def _b10(self):
  f = [self._sbox(FIG[0] - 0.85, 0.5, "ω", ACCENT_A, 0.9), self._sbox(FIG[0] + 0.85, 0.5, "d ω", ACCENT_B, 0.9), self._sbox(FIG[0] - 0.85, -0.5, "∂ D", ACCENT_A, 0.9), self._sbox(FIG[0] + 0.85, -0.5, "D", ACCENT_B, 0.9)]
  f += self._arrow((FIG[0] - 0.36, 0.5), (FIG[0] + 0.36, 0.5), INK) + self._arrow((FIG[0] + 0.36, -0.5), (FIG[0] - 0.36, -0.5), INK)
  f += self._arrow((FIG[0] - 0.85, 0.24), (FIG[0] - 0.85, -0.24), DIM) + self._arrow((FIG[0] + 0.85, 0.24), (FIG[0] + 0.85, -0.24), DIM)
  return self._page(f, [("d", INK), ("∂", INK), ("∫", DIM)],
   ("d 往上一次，∂ 往下一維", "d goes up, the boundary goes down"),
   ("整理一下：d 把形式的次數加一，取邊界把維度減一，放進積分裡，這兩件事是一樣的，這就是 Stokes 定理",
    "to sum up: d raises the degree by one, taking the boundary lowers the dimension by one, and under the integral sign the two are equivalent",
    "上一章的正負號要自己補，現在由定向負責。下一集用這條定理：什麼時候積分跟路徑無關，還有其他應用",
    "in the last chapter we added signs by hand; now the orientation does it. Next we put the theorem to work, starting with independence of path"),
   rows=[("n   =   1      :      f ( b ) − f ( a )   =   ∫  f ′ d x", ACCENT_B), ("n   =   2      :      ∫ ₍ ∂D ₎  P d x + Q d y   =   ∫ ₍ D ₎  …", ACCENT_B), ("n      :      ∫ ₍ ∂D ₎  ω   =   ∫ ₍ D ₎  d ω", ACCENT_A)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE130ZH, AdvCalcE130EN = make(AdvCalcE130Base, "130", prefix="AdvCalcE")

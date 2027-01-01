"""advcalc E133 -- chapter 11, appendix I (book pp. 457 middle - 459 top).

Gradient, curl, divergence and the vector product as d, the star operator and
the wedge product in oriented Euclidean space.

Ours: every function, field, surface and number, and the closing remark that
the dictionary needs n ( n - 1 ) / 2 = n, hence n = 3.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.forms import Form, const, gens, integ
from manim_lessons.lessons.advcalc.panel import FIG, frac, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt, iso, sph
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
(x, y, z), D = gens(3); (dx, dy, dz) = D; O3 = const(3, 0)
fld = lambda *c: sum((a * b for a, b in zip(c, D)), O3)                 # a field as a 1-form
comp = lambda w: [Form(3, {(): w.t.get((k,), {})}) for k in range(3)]
tup = lambda w: "( " + " , ".join(c.show() for c in comp(w)) + " )"
curl = lambda w: w.d().star()
div = lambda w: w.star().d().star()
val = lambda w, p: [float(w.at(p, (k,))) for k in range(3)]

# ── beat 1 ──────────────────────────────────────────────────────────
F1 = [x * y, x * x + y * y, x * y * z, z]; R1 = [(f.show(), tup(f.d())) for f in F1]

# ── beat 2: (I.1) ───────────────────────────────────────────────────
assert (dx * dy).star() == dz and (dx * dz).star() == -dy and (dy * dz).star() == dx and all(w.star().star() == w for w in (dx, dy, dz, dx * dz, dx * dy * dz))

# ── beat 3: the vector product ──────────────────────────────────────
P3 = [((1, 0, 0), (0, 1, 0)), ((0, 1, 0), (1, 0, 0)), ((1, 2, 0), (0, 1, 1)), ((2, 1, 1), (1, 0, 3))]; R3 = []
for a, b in P3:
 w = (fld(*a) * fld(*b)).star(); c = tuple(w.at((0, 0, 0), (k,)) for k in range(3))
 assert c == (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]) and sum(p * q for p, q in zip(a, c)) == 0 == sum(p * q for p, q in zip(b, c)); R3.append((vec(a), vec(b), vec(c)))

# ── beat 4: curl ────────────────────────────────────────────────────
F4 = [fld(-y, x, O3), fld(z, x, y), fld(x, y, z), fld(y * z, O3, O3)]; R4 = [(tup(w), tup(curl(w))) for w in F4]
assert curl(F4[0]) == 2 * dz

# ── beat 5: the area form of a plane with unit normal ( 2 , 2 , 1 ) / 3 ──
N5 = (Q(2, 3), Q(2, 3), Q(1, 3)); A, B = (1, -1, 0), (1, 1, -4); SIG, VOL = fld(*N5).star(), dx * dy * dz; R5 = []
for a, b in ((A, B), (B, A), (A, tuple(p + q for p, q in zip(A, B))), (tuple(2 * p for p in A), B)):
 u = SIG.on((0, 0, 0), a, b); assert u == VOL.on((0, 0, 0), a, b, N5); R5.append((vec(a), vec(b), frac(u)))

# ── beat 6: disc, hemisphere, circle ────────────────────────────────
def hemi(w, top=PI / 2):
 return integ(lambda t: math.sin(t) * integ(lambda p: sum(a * b for a, b in zip(val(w, sph(t, p)), sph(t, p))), 0, 2 * PI, 48), 0, top, 60)
flat = lambda w: integ(lambda r: r * integ(lambda p: val(w, (r * math.cos(p), r * math.sin(p), 0))[2], 0, 2 * PI, 48), 0, 1, 20)
loop = lambda w: integ(lambda p: sum(a * b for a, b in zip(val(w, (math.cos(p), math.sin(p), 0)), (-math.sin(p), math.cos(p), 0))), 0, 2 * PI, 96)
R6 = [(F4[0], "2 π", 2 * PI), (F4[1], "π", PI), (F4[2], "0", 0), (fld(-y * y, O3, x * y), "0", 0)]
for w, _, v in R6: assert abs(hemi(curl(w)) - v) < 1e-5 and abs(flat(curl(w)) - v) < 1e-7 and abs(loop(w) - v) < 1e-7

# ── beat 7: the unit ball ───────────────────────────────────────────
R7 = [(fld(x, y, z), "4 π", 4 * PI), (fld(x, O3, O3), "4 π / 3", 4 * PI / 3), (fld(x * x * x, O3, O3), "4 π / 5", 4 * PI / 5), (F4[1], "0", 0)]
def ball(f):
 return integ(lambda r: r * r * integ(lambda t: math.sin(t) * integ(lambda p: float(f.at(sph(t, p, r))), 0, 2 * PI, 12), 0, PI, 24), 0, 1, 12)
for w, _, v in R7: assert abs(hemi(w, PI) - v) < 1e-4 and abs(ball(div(w)) - v) < 1e-3

# ── beat 8 ──────────────────────────────────────────────────────────
F8 = [x * y, x * y * z]; G8 = [F4[3], fld(x * y, y * z, z * x)]
assert all(curl(f.d()) == O3 for f in F8) and all(div(curl(w)) == O3 for w in G8)


class AdvCalcE133Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 133

 MODE_LABEL = {
  0: {"zh": "三維空間裡的巧合", "en": "a coincidence in dimension three"},
  1: {"zh": "梯度", "en": "the gradient"},
  2: {"zh": "(I.1)：星算子", "en": "(I.1): the star operator"},
  3: {"zh": "向量積", "en": "the vector product"},
  4: {"zh": "旋度", "en": "the curl"},
  5: {"zh": "曲面的面積形式", "en": "the area form of a surface"},
  6: {"zh": "傳統的 Stokes 定理", "en": "the classical Stokes theorem"},
  7: {"zh": "散度", "en": "the divergence"},
  8: {"zh": "兩條恆等式，同一個理由", "en": "two identities, one reason"},
  9: {"zh": "為什麼只有三維", "en": "why only dimension three"},
  10: {"zh": "一張對照表", "en": "the dictionary"},
 }

 def _chain(self, marks, y0=0.0):
  xs = [FIG[0] - 1.2 + 0.8 * k for k in range(4)]; f = [self._sbox(a, y0, s, c, 0.52, 0.44, 15) for a, s, c in zip(xs, ("Λ ⁰", "Λ ¹", "Λ ²", "Λ ³"), (INK, ACCENT_B, ACCENT_A, INK))]
  for a, b, m in zip(xs, xs[1:], marks): f += self._arrow((a + 0.28, y0), (b - 0.28, y0), DIM, 2, 0.08) + [self._sym(y0 + 0.40, m, INK, 15, x=(a + b) / 2, w=0.7)]
  return f

 def _b0(self):
  return self._page(self._chain(("", "", "")), [("X   ↔   ω", ACCENT_B), ("X   ↔   * ω", ACCENT_A)],
   ("中間兩個都是三維", "the middle two both have dimension 3"),
   ("傳統的向量分析只講向量場。在有方向的歐氏三維空間裡，一次形式和二次形式都有三個係數，都能看成向量場",
    "classical vector analysis knows only vector fields. In oriented Euclidean space 1-forms and 2-forms have three coefficients each",
    "附錄一就是一本字典，把傳統的名詞翻譯成這一章的語言。書上說，後面用不到它",
    "both can be read as vector fields. Appendix I is a dictionary between the two languages; the book will have no occasion to use it"),
   grid=(("k", "dim", ""), [(("0", "1", "f"), INK), (("1", "3", "P d x + Q d y + R d z"), ACCENT_B), (("2", "3", "L d y ∧ d z − M d x ∧ d z + N d x ∧ d y"), ACCENT_A), (("3", "1", "f d x ∧ d y ∧ d z"), INK)]), xs=(1.10, 1.80, 4.20), w=(0.5, 0.6, 3.7))

 def _b1(self):
  w = self._fig(-1.5, -1.3, 1.5, 1.3); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2, r=r) for r in (0.35, 0.7, 1.05)]
  for k in range(8): t = PI / 4 * k + 0.2; f += self._vec(w, (0.7 * math.cos(t), 0.7 * math.sin(t)), (0.55 * math.cos(t), 0.55 * math.sin(t)), ACCENT_A, 2.4, 0.09)
  return self._page(f, [("f   =   x ² + y ²", ACCENT_B), ("grad f   =   ( 2 x , 2 y , 0 )", ACCENT_A)],
   ("三個偏導數，排成一個向量", "three partials, written as a vector"),
   ("有度量的時候，向量場和一次形式可以互換。把函數的 d f 看成向量場，就是它的梯度",
    "with a metric, vector fields and 1-forms can be exchanged. Read as a vector field, the differential d f of a function is its gradient",
    "d f 不需要度量，梯度需要。換成不是直角的座標，梯度的分量就不再是三個偏導數",
    "d f needs no metric, the gradient does. In coordinates that are not rectangular its components are no longer the three partials"),
   grid=(("f", "grad f"), tab(R1)), w=2.4)

 def _b2(self):
  w = self._fig(-1.45, -1.0, 1.35, 1.35); f = [self._space(w, [(0, 0, 0), (1.1, 0, 0), (1.1, 1.1, 0), (0, 1.1, 0), (0, 0, 0)], ACCENT_A, 2.6)]
  for v, c in (((1.3, 0, 0), DIM), ((0, 1.3, 0), DIM), ((0, 0, 1.25), ACCENT_B)): f += self._vec3(w, (0, 0, 0), v, c, 3.2 if c == ACCENT_B else 2)
  return self._page(f, [("d x ∧ d y", ACCENT_A), ("d z", ACCENT_B), ("* *   =   1", DIM)],
   ("中間那個多一個負號", "the middle one carries a minus"),
   ("有了方向和度量，星算子把二次形式變成一次形式：一個平面，對應到跟它垂直的方向",
    "with an orientation and a metric the star operator turns 2-forms into 1-forms: a plane goes to the direction perpendicular to it",
    "負號來自順序：d x、d z、d y 是奇排列。在三維，做兩次星算子就回到原來的形式",
    "the sign comes from the order, since d x, d z, d y is an odd permutation. In dimension three, star applied twice is the identity"),
   rows=[("* ( d x ∧ d y )   =   d z", ACCENT_B), ("* ( d x ∧ d z )   =   − d y", WARN), ("* ( d y ∧ d z )   =   d x", ACCENT_B)])

 def _b3(self):
  a, b = (1, 0.1, 0), (0.15, 1.1, 0); c = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
  w = self._fig(-1.35, -1.0, 1.35, 1.2); f = [self._space(w, [a, tuple(p + q for p, q in zip(a, b)), b], DIM, 1.6)]
  for v, k in ((a, ACCENT_A), (b, ACCENT_B), (c, WARN)): f += self._vec3(w, (0, 0, 0), v, k, 3.2, 0.13)
  return self._page(f, [("ω ₁", ACCENT_A), ("ω ₂", ACCENT_B), ("ω ₁ × ω ₂", WARN)],
   ("跟原來兩個向量都垂直", "perpendicular to both vectors"),
   ("兩個一次形式外積，得到二次形式；再用星算子變回一次形式，就是高中學過的向量積",
    "the wedge product of two 1-forms is a 2-form. Star turns it back into a 1-form, and this is the familiar vector product",
    "所以向量積會變號，是外積的規則。它沒有結合律，是因為中間多了星算子，外積本身是有的",
    "so its change of sign is the rule of the wedge. It is not associative because of the star in between; the wedge itself is"),
   grid=(("ω ₁", "ω ₂", "ω ₁ × ω ₂"), tab(R3)))

 def _b4(self):
  w = self._fig(-1.5, -1.25, 1.5, 1.25); f = [self._arc(w, 0, 2 * PI, DIM, 1.4, r=r) for r in (0.5, 1.0)]
  for r, n in ((0.5, 5), (1.0, 8)):
   for k in range(n): t = 2 * PI * k / n + 0.3; f += self._vec(w, (r * math.cos(t), r * math.sin(t)), (-0.42 * r * math.sin(t), 0.42 * r * math.cos(t)), ACCENT_A, 2.5, 0.09)
  f.append(self._dot(self._pt(w, 0, 0), ACCENT_B, 0.08))
  return self._page(f, [("ω   =   ( − y , x , 0 )", ACCENT_A), ("curl ω   =   ( 0 , 0 , 2 )", ACCENT_B)],
   ("第三列往外散開，不會轉", "the third row spreads, without turning"),
   ("一次形式取 d，得到二次形式，再用星算子變回來，就是旋度。左圖從上面看，旋度朝向你",
    "take d of a 1-form, then star the resulting 2-form: that is the curl. The picture is seen from above, and the curl points at you",
    "書上旋度的最後一個分量，減掉的應該是 P 對 y 的偏導數，印成了 R",
    "in the last component of the curl in the book the term subtracted should be the derivative of P by y; it prints R"),
   grid=(("ω", "curl ω"), tab(R4)), w=2.4)

 def _b5(self):
  w = self._fig(-1.5, -1.0, 1.5, 1.45); a, b, n = (0.95, -0.5, 0), (0.25, 0.75, -0.25), (0.35, 0.35, 0.9); f = [self._space(w, [a, tuple(p + q for p, q in zip(a, b)), b], DIM, 1.6)]
  for v, k in ((a, ACCENT_A), (b, ACCENT_B), (n, WARN)): f += self._vec3(w, (0, 0, 0), v, k, 3.2, 0.13)
  return self._page(f, [("ξ ₁", ACCENT_A), ("ξ ₂", ACCENT_B), ("n   =   ( 2 , 2 , 1 ) / 3", WARN)],
   ("交換變號，放大一倍就乘二", "swap: sign. Double: factor two"),
   ("曲面上的面積形式 Ω：吃兩個切向量，把單位法向量 n 補在最後，再交給空間的體積",
    "the area form Ω of a surface takes two tangent vectors, adds the unit normal n as a third, and hands them to the volume of space",
    "換句話說，Ω 就是 * n 限制在曲面上。右表兩種算法都做過，結果相同",
    "in other words, Ω is * n restricted to the surface. Both ways of computing were carried out for the table, and they agree"),
   grid=(("ξ ₁", "ξ ₂", "Ω ( ξ ₁ , ξ ₂ )"), tab(R5)))

 def _b6(self):
  w = self._fig(-1.15, -0.55, 1.15, 1.1); f = [self._space(w, [sph(PI / 2, 2 * PI * k / 72) for k in range(73)], WARN, 3.4)] + [self._space(w, [sph(t, 2 * PI * k / 72) for k in range(73)], ACCENT_B, 1.3) for t in (0.5, 1.05)]
  f += [self._space(w, [sph(-PI / 2 + PI * k / 40, t) for k in range(41)], ACCENT_B, 1.3) for t in (0, PI / 4, PI / 2, 3 * PI / 4)]
  return self._page(f, [("C", WARN), ("S", ACCENT_B), ("( curl ω , n )", INK)],
   ("兩個曲面，同一條邊，同一個值", "two surfaces, one rim, one value"),
   ("把這些代進 Stokes 定理：沿著曲線 C 的積分，等於旋度穿過曲面 S 的量，S 是任何以 C 為邊的曲面",
    "put into Stokes' theorem: the integral along the curve C equals the flux of the curl through any surface S whose boundary is C",
    "右表的曲線是單位圓，曲面一次用平的圓盤，一次用上半球面，三欄都各自積分過",
    "in the table C is the unit circle, and S is first the flat disc, then the upper hemisphere. All three columns were integrated separately"),
   grid=(("ω", "D", "S", "C"), tab([(tup(w), s, s, s) for w, s, _ in R6])), xs=(1.75, 3.40, 4.40, 5.40), w=(1.9, 0.8, 0.8, 0.8))

 def _b7(self):
  w = self._fig(-1.75, -1.45, 1.75, 1.45); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3)]
  for k in range(8): t = PI / 4 * k; c, s = math.cos(t), math.sin(t); f += self._vec(w, (c, s), (0.45 * c, 0.45 * s), ACCENT_A, 2.6, 0.09) + self._vec(w, (0.4 * c, 0.4 * s), (0.25 * c, 0.25 * s), DIM, 2, 0.07)
  return self._page(f, [("B   :   r   ≤   1", ACCENT_B), ("ω   =   ( x , y , z )", ACCENT_A), ("div ω   =   3", INK)],
   ("裡面和球面，各自積分", "ball and sphere, separately"),
   ("一次形式先用星算子變成二次形式，再取 d，係數就是散度。Stokes 定理這時就是散度定理",
    "star the 1-form first, then take d: the coefficient is the divergence, and Stokes' theorem becomes the divergence theorem",
    "書上寫 div ω = d * ω，得到的是三次形式；要變回函數，還要再用一次星算子",
    "the book writes div ω = d * ω, which is a 3-form. To get a function, one more star is needed"),
   grid=(("ω", "div ω", "∫ ₍ B ₎  d * ω", "∫ ₍ S ₎  ( ω , n ) Ω"), tab([(tup(w), div(w).show(), s, s) for w, s, _ in R7])), xs=(1.45, 2.75, 4.05, 5.45), w=(1.4, 0.9, 1.2, 1.4))

 def _b8(self):
  return self._page(self._chain(("grad", "curl", "div")) + self._arrow((FIG[0] - 1.2, -0.45), (FIG[0] + 0.4, -0.45), WARN, 2, 0.08) + self._arrow((FIG[0] - 0.4, -0.72), (FIG[0] + 1.2, -0.72), WARN, 2, 0.08), [("d d   =   0", WARN), ("* *   =   1", DIM)],
   ("紅色箭頭：連走兩步就是零", "red arrows: two steps give zero"),
   ("梯度的旋度是零，旋度的散度也是零。傳統的證明要展開一堆偏導數，這裡只要一句話：d 做兩次是零",
    "the curl of a gradient is zero, and so is the divergence of a curl. Instead of expanding partial derivatives: d applied twice is zero",
    "反過來，在整個 ℝ ³ 上，旋度是零的場是梯度，散度是零的場是旋度。這是上上集的結果",
    "conversely, on all of ℝ ³ a field with zero curl is a gradient, and one with zero divergence is a curl, as we saw two episodes ago"),
   rows=[("curl grad f   =   * d d f   =   0", ACCENT_B), ("div curl ω   =   * d * * d ω   =   * d d ω   =   0", ACCENT_A), ("curl ω   =   0   ⇒   ω   =   grad f", DIM), ("div ω   =   0   ⇒   ω   =   curl η", DIM)])

 def _b9(self):
  w = self._graph(1, 6, 0, 15); f = [self._axis(w, 1, 6)] + [self._curve([w(k, k) for k in range(1, 7)], ACCENT_B, sw=2.6), self._curve([w(1 + k / 10, (1 + k / 10) * (k / 10) / 2) for k in range(51)], ACCENT_A, sw=2.6)]
  f += [self._dot(w(k, k), ACCENT_B, 0.05) for k in range(1, 7)] + [self._dot(w(k, k * (k - 1) / 2), ACCENT_A, 0.05) for k in range(1, 7)] + [self._ring(*w(3, 3)[:2], 0.14, WARN)]
  return self._page(f, [("dim Λ ¹   =   n", ACCENT_B), ("dim Λ ²   =   n ( n − 1 ) / 2", ACCENT_A)],
   ("只有 n = 3 兩欄相同", "they agree only for n = 3"),
   ("二次形式能看成向量場，是因為兩邊維數剛好一樣，這只在三維發生。所以別的維度沒有這種向量積和旋度",
    "a 2-form can be read as a vector field because the dimensions happen to agree, which occurs only for n = 3: no such product elsewhere",
    "形式、外積和 d 就沒有這個限制，任何維度都能用，也不需要度量。這就是這一章的好處",
    "forms, the wedge and d have no such limit: they work in every dimension, and without a metric. That is the gain of this chapter"),
   grid=(("n", "Λ ¹", "Λ ²"), [((str(n), str(n), str(n * (n - 1) // 2)), ACCENT_A if n == 3 else ACCENT_B) for n in (2, 3, 4, 5)]))

 def _b10(self):
  return self._page(self._chain(("grad", "curl", "div")), [("d", INK), ("∧", INK), ("*", DIM)],
   ("左邊是老名字，右邊是形式", "old names left, forms right"),
   ("整理一下：梯度、旋度、散度，是同一個 d 在不同次數的樣子，中間用星算子換來換去",
    "to sum up: gradient, curl and divergence are one and the same d in different degrees, with the star operator translating between them",
    "三條積分定理，也都是 Stokes 定理。下一集是附錄二：用形式研究空間裡的曲面怎麼彎",
    "the integral theorems are all Stokes' theorem. Next comes Appendix II, where forms describe how a surface in space bends"),
   rows=[("grad f   :   d f", ACCENT_B), ("curl ω   :   * d ω", ACCENT_A), ("div ω   :   * d * ω", INK), ("ω ₁ × ω ₂   :   * ( ω ₁ ∧ ω ₂ )", DIM)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE133ZH, AdvCalcE133EN = make(AdvCalcE133Base, "133", prefix="AdvCalcE")

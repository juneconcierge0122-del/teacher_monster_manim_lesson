"""advcalc E152 -- chapter 13, section 4 (book pp. 517 - 520).

The fundamental two-form Omega = d theta: it is non-singular, turns functions
into vector fields, and gives the Poisson bracket.

Ours: every example and number; the constant field on the cylinder of beat 4
and the identity of Jacobi checked in beat 7.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, brace, dd, flow, ham, sharp, shoelace
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# beat 1: interior products with dp ^ dq , components on dq , dp
Om = lambda a, b: a[1] * b[0] - a[0] * b[1]; R1 = []
for x in ((1.0, 0.0), (0.0, 1.0), (2.0, 3.0), (-1.0, 2.0)): R1.append((V(x), V((Om(x, (1.0, 0.0)), Om(x, (0.0, 1.0)))), V((x[1], -x[0]))))
# beat 2: the field of dF at ( 1 , 2 )
R2 = []; z = (1.0, 2.0)
for s, F in (("q", lambda s: s[0]), ("p", lambda s: s[1]), ("q p", lambda s: s[0] * s[1]), ("( q ² + p ² ) / 2", lambda s: (s[0] ** 2 + s[1] ** 2) / 2)):
 X = sharp(F)(z); d = (dd(F, z, (1.0, 0.0)), dd(F, z, (0.0, 1.0))); assert max(abs(a - b) for a, b in zip(d, (X[1], -X[0]))) < 1e-6; R2.append((s, V(d), V(X)))
# beat 3: a triangle carried along for time 1
T3 = [(0.5, 0.2), (1.0, 0.2), (0.5, 0.8)]; R3 = []
for s, F in (("( p , 0 )", lambda s: (s[1], 0.0)), ("( p , − q )", lambda s: (s[1], -s[0])), ("( q , − p )", lambda s: (s[0], -s[1])), ("( q , p )", lambda s: s)):
 div = dd(F, z, (1.0, 0.0))[0] + dd(F, z, (0.0, 1.0))[1]; R3.append((s, N(shoelace(T3)), N(shoelace([flow(F, a, 1.0) for a in T3])), N(div, 0)))
# beat 5: [ X , Y ] for F = q p , G = q^2 at three points
F5, G5 = (lambda s: s[0] * s[1]), (lambda s: s[0] ** 2); X5, Y5 = sharp(F5), sharp(G5); R5 = []
for a in ((1.0, 2.0), (2.0, -1.0), (-1.0, 3.0)):
 b = tuple(x - y for x, y in zip(dd(Y5, a, X5(a), 1e-3), dd(X5, a, Y5(a), 1e-3))); c = sharp(brace(F5, G5))(a); assert max(abs(x - y) for x, y in zip(b, c)) < 1e-4, (b, c); R5.append((V(a), V(b, ".3g"), V(c, ".3g")))
# beat 6: brackets at ( 1 , 2 )
R6 = []
for s, t, F, G in (("q", "p", lambda s: s[0], lambda s: s[1]), ("p", "q", lambda s: s[1], lambda s: s[0]), ("q ²", "p", lambda s: s[0] ** 2, lambda s: s[1]), ("q p", "q", lambda s: s[0] * s[1], lambda s: s[0])):
 R6.append((s, t, N(brace(F, G)(z)), N(dd(G, z, sharp(F)(z)))))
# beat 7: Jacobi, three terms
P, Q_, S_ = (lambda s: s[0] ** 2 * s[1]), (lambda s: s[0] + s[1] ** 2), (lambda s: s[0] * s[1]); R7 = []
for a in ((1.0, 2.0), (2.0, -1.0), (0.5, 0.5)):
 t = [brace(x, brace(y, w))(a) for x, y, w in ((P, Q_, S_), (Q_, S_, P), (S_, P, Q_))]; assert abs(sum(t)) < 1e-4, t; R7.append((V(a), *[N(v, 2) for v in t], N(sum(t), 2)))
# beat 8: F = angular momentum, G = energy of the plane oscillator, and a G which does not fit
L = lambda s: s[0] * s[3] - s[1] * s[2]; G1 = lambda s: (s[2] ** 2 + s[3] ** 2 + s[0] ** 2 + s[1] ** 2) / 2; G2 = lambda s: (s[2] ** 2 + s[3] ** 2 + s[0] ** 2 + 2 * s[1] ** 2) / 2; s0 = (1.0, 0.5, 0.0, 1.0); R8 = []
for t in (0.0, 0.5, 1.0, 2.0): R8.append((f"{t:g}", N(L(flow(sharp(G1), s0, t))), N(G1(flow(sharp(L), s0, t))), N(L(flow(sharp(G2), s0, t))), N(G2(flow(sharp(L), s0, t)))))


class AdvCalcE152Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 152

 MODE_LABEL = {
  0: {"zh": "(4.1)：量面積的形式", "en": "(4.1): a form that measures area"},
  1: {"zh": "(4.3)：不會漏掉任何向量", "en": "(4.3): no vector is lost"},
  2: {"zh": "(4.12)：函數變成向量場", "en": "(4.12): a function gives a field"},
  3: {"zh": "(4.7)：什麼時候保持 Ω", "en": "(4.7): when is Ω preserved?"},
  4: {"zh": "只有局部是函數", "en": "a function only locally"},
  5: {"zh": "(4.8)：括號還是這一類", "en": "(4.8): closed under brackets"},
  6: {"zh": "(4.13)：Poisson 括號", "en": "(4.13): the Poisson bracket"},
  7: {"zh": "三項加起來是零", "en": "three terms add up to zero"},
  8: {"zh": "命題 4.1：互相守恆", "en": "Proposition 4.1: it goes both ways"},
  9: {"zh": "(4.14)：動量產生運動", "en": "(4.14): momentum generates motion"},
  10: {"zh": "只差選一個函數", "en": "all we need is a function"},
 }

 def _b0(self):
  w = self._fig(-0.3, -0.3, 2.6, 2.1); f = self._cross(w, -0.3, 2.6, -0.3, 2.1) + [self._poly(w, [(0.6, 0.5), (1.9, 0.7), (2.2, 1.7), (0.9, 1.5)], DIM, 1.5)] + self._vec(w, (0.6, 0.5), (1.3, 0.2), ACCENT_A, 3) + self._vec(w, (0.6, 0.5), (0.3, 1.0), ACCENT_B, 3)
  return self._page(f, [("ξ", ACCENT_A), ("η", ACCENT_B), ("Ω   =   d θ", INK)],
   ("每一對 q 和 p 的面積相加", "areas in each ( q , p ), added"),
   ("取 θ 的外微分，得到餘切叢上的二次形式 Ω = d θ = Σ d p ∧ d q。它量的是每一對 q、p 平面上的有向面積，再加起來",
    "the exterior derivative of θ is a two-form on the cotangent bundle, Ω = d θ = Σ d p ∧ d q. It measures signed area in each ( q , p ) plane and adds the results",
    "因為 d ² = 0，Ω 是閉的。力學的方程式，只用到 Ω 的兩個性質：閉，而且不退化",
    "since d ² = 0, Ω is closed. The equations of mechanics use just two properties of Ω: it is closed, and it is non-singular"),
   rows=[("Ω   =   Σ d p ᶦ ∧ d q ᶦ", ACCENT_A), ("d Ω   =   0", ACCENT_B)])

 def _b1(self):
  w = self._fig(-2.4, -1.9, 2.4, 1.9); f = self._cross(w, -2.4, 2.4, -1.9, 1.9) + self._vec(w, (0, 0), (1.0, 1.5), ACCENT_A, 3) + self._vec(w, (0, 0), (1.5, -1.0), ACCENT_B, 3)
  return self._page(f, [("X   =   ( A , B )", ACCENT_A), ("X ⌟ Ω   =   ( B , − A )", ACCENT_B)],
   ("只是轉了四分之一圈", "just a quarter turn"),
   ("把向量 X 放進 Ω 的第一個位置，得到一個線性形式。X 的座標是 A 和 B，結果就是 Σ ( B d q − A d p )",
    "put a vector X into the first place of Ω and get a linear form. If X has coordinates A and B, the result is Σ ( B d q − A d p )",
    "所以結果是零，X 就是零。向量場和線性形式一對一。右表中欄用 Ω 的定義算，右欄用公式",
    "so if the result is zero, X is zero: vector fields and linear forms correspond one to one. The middle column uses the definition of Ω, the right one the formula"),
   grid=(("X", "X ⌟ Ω", "( B , − A )"), tab(R1)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b2(self):
  w = self._fig(-1.9, -1.45, 1.9, 1.45); f = self._cross(w, -1.9, 1.9, -1.45, 1.45)
  for r in (0.5, 0.9, 1.3): f.append(self._arc(w, 0, 2 * PI, DIM, 1.5, r=r))
  for k in range(8): t = PI * k / 4; q, p = 0.9 * math.cos(t), 0.9 * math.sin(t); f += self._vec(w, (q, p), (-0.5 * p, 0.5 * q), ACCENT_A, 2.4, 0.08)
  return self._page(f, [("F   =   c", DIM), ("X ₍ dF ₎", ACCENT_A)],
   ("沿著等高線走", "along the level lines"),
   ("函數 F 的微分是線性形式，所以對應到一個向量場，寫成 X 下標 d F，叫作 Hamilton 向量場",
    "the differential of a function F is a linear form, so it corresponds to a vector field, X with index d F. Such fields are called Hamiltonian",
    "它跟 F 的等高線相切，不像梯度那樣垂直。右表在點 ( 1 , 2 )",
    "it is tangent to the level lines of F, not normal to them like the gradient. The table is at the point ( 1 , 2 )"),
   grid=(("F", "d F", "X ₍ dF ₎"), tab(R2)), xs=(1.70, 3.55, 5.30), w=1.6)

 def _b3(self):
  w = self._fig(-0.2, -1.15, 2.9, 2.3); f = self._cross(w, -0.2, 2.9, -1.1, 2.3) + [self._poly(w, T3, INK, 3)]
  for F, c in ((lambda s: (s[1], -s[0]), ACCENT_A), (lambda s: (s[0], -s[1]), ACCENT_B), (lambda s: s, WARN)): f.append(self._poly(w, [flow(F, a, 1.0, 60) for a in T3], c, 2.6))
  return self._page(f, [("t = 0", INK), ("( p , − q )", ACCENT_A), ("( q , − p )", ACCENT_B), ("( q , p )", WARN)],
   ("前三個的面積不變", "the first three keep the area"),
   ("X 對應的形式 ω 是閉的，恰好就是 X 的流保持 Ω。因為 Lie 導數等於 d ( X ⌟ Ω )，就是 d ω",
    "the form ω of a field X is closed exactly when the flow of X preserves Ω, because the Lie derivative equals d ( X ⌟ Ω ), which is d ω",
    "右表讓一個三角形隨著四種流走 1 秒，比較面積。最後一個向外擴張，面積變成 e ² 倍",
    "the table carries a triangle along four flows for one second and compares areas. The last one expands, and the area grows by the factor e ²"),
   grid=(("X", "t = 0", "t = 1", "div X"), tab(R3)), xs=(1.55, 3.00, 4.35, 5.60), w=1.25)

 def _b4(self):
  w = self._win([((-1.25, -0.95), (1.25, 0.95))], FIG[0], FIG[1], 3.0, 1.70); f = []
  for h in (-0.6, 0.6): f.append(self._path(w, [(math.cos(t), h + 0.28 * math.sin(t)) for t in [2 * PI * k / 80 for k in range(81)]], DIM, 1.6))
  f.append(self._path(w, [(math.cos(t), 0.28 * math.sin(t)) for t in [2 * PI * k / 80 for k in range(81)]], ACCENT_B, 2.6))
  for k in range(8): t = 2 * PI * k / 8 + 0.2; f += self._vec(w, (math.cos(t), 0.28 * math.sin(t)), (0, 0.45), ACCENT_A, 2.4, 0.08)
  return self._page(f, [("X   =   ∂ / ∂ p", ACCENT_A), ("∮ d q   =   2 π", ACCENT_B)],
   ("繞一圈，F 對不回來", "round the circle F does not fit"),
   ("閉形式在小範圍是某個函數的微分，所以保持 Ω 的向量場，局部都是 Hamilton 的。整體卻不一定",
    "a closed form is the differential of a function on small pieces, so a field that preserves Ω is Hamiltonian locally. Globally it may fail",
    "例子是圓的餘切叢，也就是圓柱。向上的常數場保持面積，對應的形式是角度 d q，繞一圈得到 2 π。例子是我們的",
    "take the cotangent bundle of the circle, a cylinder. The constant upward field preserves area, but its form is the angle form d q, which gives 2 π round the circle. The example is ours"),
   rows=[("X ⌟ Ω   =   d q", INK), ("d ( d q )   =   0", ACCENT_B), ("d q   ≠   d F", WARN)])

 def _b5(self):
  X = FIG[0]; f = [self._sbox(X - 0.85, 0.56, "F   ,   G", ACCENT_B, 1.2), self._sbox(X + 0.85, 0.56, "{ F , G }", ACCENT_B, 1.2), self._sbox(X - 0.85, -0.46, "X ₍ dF ₎ , X ₍ dG ₎", ACCENT_A, 1.4), self._sbox(X + 0.85, -0.46, "[ … , … ]", ACCENT_A, 1.2)]
  f += self._arrow((X - 0.22, 0.56), (X + 0.22, 0.56), INK) + self._arrow((X - 0.12, -0.46), (X + 0.22, -0.46), INK) + self._arrow((X - 0.85, 0.30), (X - 0.85, -0.20), DIM) + self._arrow((X + 0.85, 0.30), (X + 0.85, -0.20), DIM)
  return self._page(f, [("F = q p", ACCENT_B), ("G = q ²", ACCENT_B)],
   ("兩欄相同", "the two columns agree"),
   ("兩個 Hamilton 向量場的 Lie 括號，還是 Hamilton 向量場，對應的函數就是把 G 沿著 X 微分",
    "the Lie bracket of two Hamiltonian fields is Hamiltonian again, and its function is the derivative of G along the field of F",
    "這個函數記作 { F , G }，叫作 Poisson 括號。右表的中欄用第 9 章的定義，直接從兩個向量場算",
    "this function is written { F , G } and called the Poisson bracket. The middle column uses the definition of chapter 9, straight from the two fields"),
   grid=(("( q , p )", "[ X ₍ dF ₎ , X ₍ dG ₎ ]", "X ₍ d{F,G} ₎"), tab(R5)), xs=(1.50, 3.40, 5.30), w=(1.3, 1.9, 1.5))

 def _b6(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("{ F , G } = − { G , F }", ACCENT_A), ("{ q ᶦ , p ᶦ }   =   1", ACCENT_B), ("{ q ᶦ , q ʲ } = { p ᶦ , p ʲ } = 0", DIM)))]
  return self._page(f, [("F", ACCENT_A), ("G", ACCENT_B)],
   ("兩種算法相同", "two ways, one result"),
   ("在座標裡，括號就是一個個 2 × 2 行列式相加：F 對 q、G 對 p 的導數，減去交換過來的",
    "in coordinates the bracket is a sum of 2 × 2 determinants: derivative of F in q times that of G in p, minus the same with the roles exchanged",
    "所以交換順序就變號。右表在 ( 1 , 2 )：第三欄用公式，第四欄把 G 沿著 F 的向量場微分",
    "so exchanging them changes the sign. The table is at ( 1 , 2 ): the third column uses the formula, the fourth differentiates G along the field of F"),
   grid=(("F", "G", "{ F , G }", "X ₍ dF ₎ G"), tab(R6)), xs=(1.50, 2.75, 4.15, 5.55), w=1.2)

 def _b7(self):
  X = FIG[0]; f = [self._sbox(X, 0.60, "F", ACCENT_A, 0.6), self._sbox(X - 0.95, -0.40, "G", ACCENT_B, 0.6), self._sbox(X + 0.95, -0.40, "K", WARN, 0.6)] + self._arrow((X - 0.35, 0.38), (X - 0.82, -0.12), DIM) + self._arrow((X - 0.58, -0.40), (X + 0.58, -0.40), DIM) + self._arrow((X + 0.82, -0.12), (X + 0.35, 0.38), DIM)
  return self._page(f, [("F = q ² p", ACCENT_A), ("G = q + p ²", ACCENT_B), ("K = q p", WARN)],
   ("最後一欄永遠是零", "the last column is always 0"),
   ("因為 Poisson 括號對應 Lie 括號，它也滿足 Jacobi 恆等式：三個函數輪流放，三項加起來是零",
    "since the Poisson bracket corresponds to the Lie bracket, it satisfies Jacobi's identity too: let three functions take turns, and the three terms add up to zero",
    "所以函數和這個括號，成為一個 Lie 代數。書上沒有寫這一句，右表用數值微分驗算三個點",
    "so functions with this bracket form a Lie algebra. The book does not say this; the table checks three points with numerical derivatives"),
   grid=(("( q , p )", "{ F , { G , K } }", "{ G , { K , F } }", "{ K , { F , G } }", "Σ"), tab(R7)), xs=(1.25, 2.48, 3.68, 4.88, 5.85), w=(1.0, 1.02, 1.02, 1.02, 0.5))

 def _b8(self):
  X = FIG[0]; f = [self._sbox(X - 0.85, 0.56, "X ₍ dF ₎ G = 0", ACCENT_A, 1.4), self._sbox(X + 0.85, 0.56, "{ F , G } = 0", INK, 1.3), self._sbox(X + 0.85, -0.46, "{ G , F } = 0", INK, 1.3), self._sbox(X - 0.85, -0.46, "X ₍ dG ₎ F = 0", ACCENT_B, 1.4)]
  f += self._arrow((X - 0.12, 0.56), (X + 0.18, 0.56), DIM) + self._arrow((X + 0.85, 0.30), (X + 0.85, -0.20), DIM) + self._arrow((X + 0.18, -0.46), (X - 0.12, -0.46), DIM)
  return self._page(f, [("F = x p ₍ y ₎ − y p ₍ x ₎", INK), ("G = ( p ² + x ² + y ² ) / 2", ACCENT_A), ("K = ( p ² + x ² + 2 y ² ) / 2", ACCENT_B)],
   ("左邊一對不變，右邊一對都變", "the left pair stays, the right moves"),
   ("如果 G 沿著 F 的流不變，那麼 F 沿著 G 的流也不變，因為兩件事都是說括號等於零",
    "if G is constant along the flow of F, then F is constant along the flow of G, because both say that the bracket is zero",
    "右表真的走這些流。F 是角動量，G 對旋轉對稱，互相守恆；K 不對稱，兩邊就一起失敗。這是所有守恆律的樣板",
    "the table follows the actual flows. F is angular momentum; G is symmetric under rotation and both are conserved; K is not, and both fail. All conservation laws follow this pattern"),
   grid=(("t", "F   :   G", "G   :   F", "F   :   K", "K   :   F"), tab(R8)), xs=(1.05, 2.15, 3.35, 4.55, 5.70), w=(0.5, 1.1, 1.1, 1.1, 1.1))

 def _b9(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("Y   :   M", DIM), ("f ₍ Y ₎   :   T * ( M ) → ℝ", ACCENT_B), ("X ₍ − df ₎   =   T * ( Y )", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("f = p ₍ x ₎", ACCENT_B), ("T * ( ∂ / ∂ x )", ACCENT_A)],
   ("對稱和守恆量的橋", "a bridge to conservation laws"),
   ("上一集的 (3.8) 可以改寫：把 M 上的向量場 Y 搬到餘切叢，正好是動量函數的 Hamilton 向量場，差一個負號",
    "(3.8) of the last episode can be rewritten: lift a field Y on M to the cotangent bundle, and get the Hamiltonian field of its momentum function, up to sign",
    "例如動量 p 對應平移，角動量對應旋轉。配上命題 4.1，對稱就會變成守恆量",
    "for example momentum p corresponds to translation, and angular momentum to rotation. Together with Proposition 4.1, symmetries turn into conserved quantities"),
   rows=[("X ₍ df ₎   =   − T * ( Y )", ACCENT_A), ("p ₍ x ₎      ↔      ∂ / ∂ x", INK), ("x p ₍ y ₎ − y p ₍ x ₎      ↔      x ∂ / ∂ y − y ∂ / ∂ x", ACCENT_B)])

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("F", DIM), ("d F   =   X ⌟ Ω", ACCENT_B), ("X ₍ dF ₎", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("Ω = Σ d p ᶦ ∧ d q ᶦ", INK), ("{ F , G }", ACCENT_A)],
   ("一個函數決定一個流", "one function, one flow"),
   ("整理一下：Ω 是閉的，又不退化，所以每個函數都給出一個保持 Ω 的流。函數之間有 Poisson 括號，括號是零就互相守恆",
    "to sum up: Ω is closed and non-singular, so every function gives a flow that preserves Ω. Functions have a Poisson bracket, and if it is zero each is conserved by the other",
    "上上集說，還缺一條決定運動的規則。現在只要選一個函數就行，而力學選的就是能量",
    "two episodes ago a rule for the motion was missing. Now we only have to choose a function, and mechanics chooses the energy"),
   rows=[("D ₍ X ₎ Ω   =   0", ACCENT_B), ("[ X ₍ dF ₎ , X ₍ dG ₎ ]   =   X ₍ d{F,G} ₎", INK), ("{ F , G } = 0", ACCENT_A)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE152ZH, AdvCalcE152EN = make(AdvCalcE152Base, "152", prefix="AdvCalcE")

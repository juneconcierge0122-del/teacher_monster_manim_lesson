"""advcalc E150 -- chapter 13, introduction and sections 1 - 2 (book pp. 509 - 515).

Configuration space, states and flows; the tangent and the cotangent bundle as
manifolds; the maps induced on them, and the equation of variation.

Misprint: in (1.5) the first q on the right is x (the coordinate on M).
Ours: every example (oscillator, pendulum, polar coordinates, logistic flow).
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
V2 = lambda v: "( " + " , ".join(ms(x if abs(x) > 5e-5 else 0.0, ".4g") for x in v) + " )"
# beat 1: oscillator x'' = - x ; the same position, three velocities
osc = lambda s, t: (s[0] * math.cos(t) + s[1] * math.sin(t), -s[0] * math.sin(t) + s[1] * math.cos(t)); R1 = []
for v in (-1.0, 0.0, 1.0):
 s = (1.0, v); a, b = osc(s, 1.0), osc(osc(s, 0.4), 0.6); assert max(abs(x - y) for x, y in zip(a, b)) < 1e-12; R1.append(("1", ms(v, "g"), N(a[0]), N(b[0])))
# beats 4, 5: polar coordinates ( r , t ) at ( 1 , 1 )
P = (1.0, 1.0); rr = math.hypot(*P); J = ((P[0] / rr, P[1] / rr), (-P[1] / rr ** 2, P[0] / rr ** 2)); pol = lambda p: (math.hypot(*p), math.atan2(p[1], p[0]))
app = lambda m, v: tuple(sum(a * b for a, b in zip(r, v)) for r in m); inv = ((P[0] / rr, -P[1]), (P[1] / rr, P[0])); R4, R5 = [], []
for v in ((1.0, 0.0), (1.0, 1.0), (-1.0, 1.0), (0.0, 2.0)):
 w = app(J, v); h = 1e-5; a, b = pol((P[0] + h * v[0], P[1] + h * v[1])), pol((P[0] - h * v[0], P[1] - h * v[1])); n = tuple((x - y) / 2 / h for x, y in zip(a, b)); assert max(abs(x - y) for x, y in zip(n, w)) < 1e-8; R4.append((V2(v), V2(n), V2(w)))
VV = (1.0, 2.0); WV = app(J, VV)
for l in ((1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (-1.0, 1.0)):
 p = app(((inv[0][0], inv[1][0]), (inv[0][1], inv[1][1])), l); a, b = sum(x * y for x, y in zip(l, VV)), sum(x * y for x, y in zip(p, WV)); assert abs(a - b) < 1e-12; R5.append((V2(l), V2(p), N(a), N(b)))
# beats 8, 9: x' = x ( 1 - x ) from 0.1
fl = lambda x, t: x * math.exp(t) / (1 + x * (math.exp(t) - 1)); w = lambda t: math.exp(t) / (1 + 0.1 * (math.exp(t) - 1)) ** 2
R8 = [(f"{t}", N(fl(0.1, t)), N((fl(0.101, t) - fl(0.1, t)) / 0.001), N(w(t))) for t in (0, 1, 2, 4, 6)]
# the cotangent vector solves its own equation l' = - ( 1 - 2 x ) l , by Runge-Kutta
def cot(T, n=600):
 l, k = 1.0, T / n; g = lambda t, l: -(1 - 2 * fl(0.1, t)) * l
 for j in range(n): t = j * k; a = g(t, l); b = g(t + k / 2, l + k / 2 * a); c = g(t + k / 2, l + k / 2 * b); d = g(t + k, l + k * c); l += k / 6 * (a + 2 * b + 2 * c + d)
 return l
R9 = [(f"{t}", N(w(t)), N(cot(t)), N(w(t) * cot(t))) for t in (0, 1, 2, 4, 6)]; assert all(r[3] == "1.0000" for r in R9)
for t in (0.5, 2.0): x = fl(0.1, t); assert abs((w(t + 1e-5) - w(t - 1e-5)) / 2e-5 - (1 - 2 * x) * w(t)) < 1e-6


class AdvCalcE150Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 150

 MODE_LABEL = {
  0: {"zh": "所有可能的位置", "en": "all possible positions"},
  1: {"zh": "位置還不夠", "en": "position is not enough"},
  2: {"zh": "動量是餘切向量", "en": "momentum is a cotangent vector"},
  3: {"zh": "切叢：把切空間收在一起", "en": "the tangent bundle"},
  4: {"zh": "(1.2)：換座標", "en": "(1.2): change coordinates"},
  5: {"zh": "餘切叢：反過來變", "en": "the cotangent bundle"},
  6: {"zh": "(2.1)：映射也搬到切叢", "en": "(2.1): maps lift as well"},
  7: {"zh": "(2.8)、(2.9)：變分方程式", "en": "(2.8), (2.9): equation of variation"},
  8: {"zh": "旁邊的解怎麼分開", "en": "how nearby solutions separate"},
  9: {"zh": "(2.10)：餘切叢要用反映射", "en": "(2.10): use the inverse"},
  10: {"zh": "狀態住的地方", "en": "where the states live"},
 }

 def _b0(self):
  w = self._fig(-2.1, -1.2, 2.1, 1.2); f = [self._arc(w, 0, 2 * PI, DIM, 1.6, c=(-1, 0)), self._seg(w, (-1, 0), (-1 + math.sin(0.7), -math.cos(0.7)), ACCENT_B, 3), self._dot(self._pt(w, -1 + math.sin(0.7), -math.cos(0.7)), ACCENT_A, 0.1), self._dot(self._pt(w, -1, 0), DIM, 0.05)]
  f += [self._seg(w, (1.2, 0.95), (1.2 + 0.9 * math.sin(0.5), 0.95 - 0.9 * math.cos(0.5)), ACCENT_B, 3), self._seg(w, (1.2 + 0.9 * math.sin(0.5), 0.95 - 0.9 * math.cos(0.5)), (1.2 + 0.9 * math.sin(0.5) - 0.8 * math.sin(0.4), 0.95 - 0.9 * math.cos(0.5) - 0.8 * math.cos(0.4)), ACCENT_B, 3), self._dot(self._pt(w, 1.2 + 0.9 * math.sin(0.5), 0.95 - 0.9 * math.cos(0.5)), ACCENT_A, 0.09), self._dot(self._pt(w, 1.2 + 0.9 * math.sin(0.5) - 0.8 * math.sin(0.4), 0.95 - 0.9 * math.cos(0.5) - 0.8 * math.cos(0.4)), ACCENT_A, 0.09), self._dot(self._pt(w, 1.2, 0.95), DIM, 0.05)]
  return self._page(f, [("S ¹", ACCENT_A), ("S ¹ × S ¹", ACCENT_B)],
   ("每一種都是流形", "each of them is a manifold"),
   ("最後一章談古典力學。第一個假設：系統所有可能的位置，組成一個可微流形 M，叫作組態空間",
    "the last chapter is about classical mechanics. First assumption: all possible positions of a system form a differentiable manifold M, the configuration space",
    "左圖的單擺是圓，雙擺是兩個圓的乘積。固定一點的剛體，位置就是一個旋轉，所以是三維的",
    "the pendulum on the left gives a circle, the double pendulum a product of two circles. A rigid body with one point fixed is a rotation away from its start: dimension three"),
   grid=(("", "M", "dim M"), [(("1", "ℝ ³", "3"), ACCENT_B), (("2", "ℝ ³ × ℝ ³", "6"), ACCENT_B), (("3", "S ¹ × S ¹", "2"), ACCENT_B), (("4", "{ A : A A * = I , det A > 0 }", "3"), ACCENT_A)]), xs=(1.00, 3.15, 5.50), w=(0.4, 2.9, 0.9))

 def _b1(self):
  at = self._graph(0, 2, -1.6, 2.4); f = [self._axis(at, 0, 2)] + [self._plot(at, lambda t: osc((1.0, v), t)[0], 0, 2, c, 2.8) for v, c in ((-1.0, ACCENT_B), (0.0, DIM), (1.0, ACCENT_A))]
  return self._page(f + [self._dot(at(0, 1), WARN, 0.08)], [("x ( 0 ) = 1", WARN), ("v = 1", ACCENT_A), ("v = − 1", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("同一個位置，可以有不同的未來。所以要知道更多，也就是狀態；狀態組成另一個流形，時間讓狀態流動：φₛ ∘ φₜ = φₛ₊ₜ",
    "the same position can have different futures. We need to know more, the state. The states form another manifold, and time moves them by a flow: φₛ ∘ φₜ = φₛ₊ₜ",
    "右表是 x ″ = − x 的振子，從 1 出發，三種速度。倒數第二欄直接走 1 秒，最後一欄先走 0.4 再走 0.6",
    "the table: the oscillator x ″ = − x from 1 with three velocities. One column moves one second at once, the last first 0.4 and then 0.6"),
   grid=(("x ( 0 )", "v ( 0 )", "x ( 1 )", "0.4 + 0.6"), tab(R1)), xs=(1.45, 2.80, 4.20, 5.55), w=1.2)

 def _b2(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("v   ∈   T ₍ x ₎ ( M )", ACCENT_B), ("l   :   T ₍ x ₎ ( M ) → ℝ", INK), ("S   =   T * ( M )", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("π ( l )   =   x", DIM), ("C ( t ) = π ( φ ₍ t ₎ ( l ) )", INK)],
   ("位置加上動量", "position and momentum"),
   ("狀態是什麼？書上的說法是位置加上動量。動量像是對速度改變的抵抗：速度的函數，取一次近似，就是切空間上的線性函數",
    "what is a state? The book says: position together with momentum. Momentum resists a change of velocity: a function of velocity, to first order a linear function on the tangent space",
    "線性函數就是餘切向量。所以狀態的空間，是所有點的餘切向量收在一起。這段話只是動機，不是證明",
    "and a linear function is a cotangent vector. So the space of states collects the cotangent vectors at all points. This is a motivation, not a proof"),
   rows=[("l ∈ T * ₍ x ₎ ( M )", ACCENT_A), ("⟨ v , l ⟩   ∈   ℝ", INK), ("T * ( M )   =   ∪ T * ₍ x ₎ ( M )", ACCENT_A)])

 def _b3(self):
  w = self._win([((-1.25, -0.95), (1.25, 0.95))], FIG[0], FIG[1], 3.0, 1.70); f = []
  for z, c, s in ((-0.55, DIM, 1.4), (0.0, ACCENT_A, 3), (0.55, DIM, 1.4)): f.append(self._path(w, [(math.cos(t), z + 0.3 * math.sin(t)) for t in [2 * PI * k / 80 for k in range(81)]], c, s))
  for k in range(12): t = 2 * PI * k / 12 + 0.1; f.append(self._seg(w, (math.cos(t), -0.6 + 0.3 * math.sin(t)), (math.cos(t), 0.6 + 0.3 * math.sin(t)), ACCENT_B, 1.8))
  return self._page(f, [("S ¹", ACCENT_A), ("T ₍ x ₎ ( S ¹ )", ACCENT_B)],
   ("維數變成兩倍", "the dimension doubles"),
   ("先看切向量。把每一點的切空間全部收在一起，叫作切叢 T ( M )。一個座標卡 α 給出切叢的座標卡：點的座標，加上向量的座標",
    "tangent vectors first. Collect the tangent spaces of all points: this is the tangent bundle T ( M ). A chart α gives a chart of it: coordinates of the point, then those of the vector",
    "左圖是圓的切叢：每一點的切線轉成直立的，就成為一個圓柱。π 把向量送回它的起點",
    "on the left the tangent bundle of the circle: turn each tangent line upright and get a cylinder. The map π sends a vector back to its base point"),
   rows=[("T ( M )   =   ∪ T ₍ x ₎ ( M )", INK), ("T ( α ) ξ   =   ( α ( x ) , ξ ₍ α ₎ )", ACCENT_A), ("ξ   =   Σ q̇ ᶦ ( ξ ) ∂ / ∂ x ᶦ", ACCENT_B)])

 def _b4(self):
  w = self._fig(-0.4, -0.25, 2.6, 2.3); f = [self._arc(w, 0, PI / 2, DIM, 1.5, r=rr), self._seg(w, (0, 0), (2.1, 2.1), DIM, 1.5)] + self._vec(w, P, (1, 0), ACCENT_A, 3) + self._vec(w, P, (-1, 1), ACCENT_B, 3) + [self._dot(self._pt(w, *P), WARN, 0.075)]
  return self._page(f, [("x = ( 1 , 1 )", WARN), ("( 1 , 0 )", ACCENT_A), ("( − 1 , 1 )", ACCENT_B)],
   ("數值微分，跟 J 相同", "numerical derivative and J agree"),
   ("換座標的時候，點用原來的方式換，向量乘上 Jacobi 矩陣。這個規則可微，所以切叢是流形，而且跟選哪些座標無關",
    "under a change of coordinates the point changes as before and the vector is multiplied by the Jacobian matrix. This rule is differentiable, so the tangent bundle is a manifold, whatever charts we take",
    "右表在點 ( 1 , 1 )，從直角座標換成極座標：中欄沿著向量微分 r 和 θ，右欄直接乘矩陣",
    "the table is at ( 1 , 1 ), from Cartesian to polar coordinates: the middle column differentiates r and θ along the vector, the right one multiplies by the matrix"),
   grid=(("( ẋ , ẏ )", "( ṙ , θ̇ )", "J ( ẋ , ẏ )"), tab(R4)), xs=(1.50, 3.35, 5.30), w=1.75)

 def _b5(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("q̇   ↦   J q̇", ACCENT_B), ("p   ↦   ( J * ) ⁻ ¹ p", ACCENT_A), ("Σ p ᶦ q̇ ᶦ   =   ⟨ ξ , l ⟩", INK)))]
  return self._page(f, [("l   =   Σ p ᶦ ( l ) d x ᶦ", ACCENT_A), ("q ᶦ   =   x ᶦ ∘ π", INK)],
   ("最後兩欄不變", "the last two columns agree"),
   ("餘切叢 T * ( M ) 也一樣做：座標是 q 和 p。p 用反過來的矩陣換，所以 p 和速度的配對不變",
    "the cotangent bundle T * ( M ) is built the same way, with coordinates q and p. Here p changes by the inverse transposed matrix, so its pairing with a velocity stays the same",
    "右表在同一點，速度固定是 ( 1 , 2 )，四個餘切向量。書上 513 頁 (1.5) 把 xᶦ ∘ π 印成 qᶦ ∘ π",
    "the table is at the same point with velocity ( 1 , 2 ) and four cotangent vectors. In (1.5) on page 513 the book prints qᶦ ∘ π for xᶦ ∘ π"),
   grid=(("( p ₍ x ₎ , p ₍ y ₎ )", "( p ₍ r ₎ , p ₍ θ ₎ )", "Σ p q̇   :   x , y", "r , θ"), tab(R5)), xs=(1.45, 3.05, 4.60, 5.75), w=(1.3, 1.6, 1.4, 0.9))

 def _b6(self):
  X = FIG[0]; f = [self._sbox(X - 0.95, 0.56, "T ( M ₍ 1 ₎ )", ACCENT_B, 1.1), self._sbox(X + 0.95, 0.56, "T ( M ₍ 2 ₎ )", ACCENT_B, 1.1), self._sbox(X - 0.95, -0.46, "M ₍ 1 ₎", ACCENT_A, 1.1), self._sbox(X + 0.95, -0.46, "M ₍ 2 ₎", ACCENT_A, 1.1)]
  f += self._arrow((X - 0.36, 0.56), (X + 0.36, 0.56), INK) + self._arrow((X - 0.36, -0.46), (X + 0.36, -0.46), INK) + self._arrow((X - 0.95, 0.30), (X - 0.95, -0.20), DIM) + self._arrow((X + 0.95, 0.30), (X + 0.95, -0.20), DIM)
  f += [self._sym(0.78, "T ( φ )", INK, 15, x=X, w=0.8), self._sym(-0.25, "φ", INK, 15, x=X, w=0.5), self._sym(0.05, "π", DIM, 15, x=X - 0.78, w=0.3), self._sym(0.05, "π", DIM, 15, x=X + 0.78, w=0.3)]
  return self._page(f, [("π", DIM), ("φ", INK)],
   ("兩條路的結果相同", "both ways give the same"),
   ("可微映射 φ 帶著切向量一起走，得到切叢之間的映射 T ( φ )。先搬再投影，跟先投影再搬，結果一樣",
    "a differentiable map φ carries tangent vectors along and gives a map T ( φ ) between the bundles. Moving and then projecting equals projecting and then moving",
    "合成也保持。所以 M 上的流，自動給出切叢上的流 T ( φₜ )",
    "compositions are respected. So a flow on M automatically gives a flow T ( φₜ ) on the tangent bundle"),
   rows=[("T ( φ ) ξ   =   φ ₍ * x ₎ ( ξ )", INK), ("π ∘ T ( φ )   =   φ ∘ π", ACCENT_A), ("T ( ψ ∘ φ )   =   T ( ψ ) ∘ T ( φ )", ACCENT_B)])

 def _b7(self):
  at = self._graph(0, 6, 0, 1.15); f = [self._axis(at, 0, 6), self._plot(at, lambda t: fl(0.1, t), 0, 6, ACCENT_A, 3), self._plot(at, lambda t: fl(0.2, t), 0, 6, DIM, 2)]
  for t in (0.0, 1.4, 2.8): a, b = at(t, fl(0.1, t)), at(t, fl(0.2, t) + 1e-6); f += self._arrow((a[0], a[1]), (b[0], b[1]), ACCENT_B, 2.4, 0.07)
  return self._page(f, [("x ( t )", ACCENT_A), ("w ( t )", ACCENT_B)],
   ("第二條對 q̇ 是線性的", "the second is linear in q̇"),
   ("切叢上的流，也有自己的微分方程式。第一條就是原來的；第二條對原來的方程式再微分一次，說明小小的差距 w 怎麼變",
    "the flow on the tangent bundle has its own differential equations. The first is the old one; the second is its derivative, and says how a small displacement w changes",
    "沿著一條已知的解 x ( t )，係數只跟時間有關，所以是線性方程式 d w / d t = A ( t ) w，叫作變分方程式",
    "along a known solution x ( t ) the coefficients depend on time alone, so it is a linear equation d w / d t = A ( t ) w, called the equation of variation"),
   rows=[("d q ᶦ / d t   =   X ᶦ ( q )", INK), ("d q̇ ᶦ / d t   =   Σ ( ∂ X ᶦ / ∂ x ʲ ) q̇ ʲ", ACCENT_A), ("d w / d t   =   A ( t ) w", ACCENT_B)])

 def _b8(self):
  at = self._graph(0, 6, 0, 3.0); f = [self._axis(at, 0, 6), self._plot(at, w, 0, 6, ACCENT_B, 3), self._plot(at, lambda t: fl(0.1, t), 0, 6, ACCENT_A, 2.2)]
  return self._page(f, [("w ( t )", ACCENT_B), ("x ( t )", ACCENT_A)],
   ("後兩欄很接近", "the last two are close"),
   ("例子是 x ′ = x ( 1 − x )，從 0.1 出發。變分方程式是 w ′ = ( 1 − 2 x ) w：x 小的時候差距變大，x 超過一半就變小",
    "the example is x ′ = x ( 1 − x ) from 0.1. The equation of variation is w ′ = ( 1 − 2 x ) w: gaps grow while x is small and shrink once x passes one half",
    "右表第三欄：另一個解從 0.101 出發，兩個解的差再除以 0.001；最後一欄是 w。例子是我們加的",
    "third column: take a second solution starting at 0.101 and divide the difference by 0.001; the last column is w. The example is ours"),
   grid=(("t", "x ( t )", "δ x / 0.001", "w ( t )"), tab(R8)), xs=(1.20, 2.60, 4.15, 5.65), w=1.3)

 def _b9(self):
  X = FIG[0]; f = [self._sbox(X - 0.95, 0.10, "T * ₍ x ₎ ( M ₍ 1 ₎ )", ACCENT_B, 1.2), self._sbox(X + 0.95, 0.10, "T * ₍ φ(x) ₎ ( M ₍ 2 ₎ )", ACCENT_B, 1.2)] + self._arrow((X + 0.3, -0.04), (X - 0.3, -0.04), DIM) + self._arrow((X - 0.3, 0.24), (X + 0.3, 0.24), ACCENT_A, 2.8) + [self._sym(0.50, "( φ * ) ⁻ ¹", ACCENT_A, 15, x=X, w=1.0), self._sym(-0.30, "φ *", DIM, 15, x=X, w=0.6)]
  return self._page(f, [("φ *", DIM), ("( φ * ) ⁻ ¹", ACCENT_A)],
   ("配對永遠是 1", "the pairing stays 1"),
   ("餘切向量本來往回拉，方向相反。所以要求 φ 是可微同胚，再用它的反映射，才能往前搬：T * ( φ ) l = ( φ * ) ⁻ ¹ l",
    "cotangent vectors pull back, the wrong way. So we ask φ to be a diffeomorphism and use the inverse to move them forward: T * ( φ ) l = ( φ * ) ⁻ ¹ l",
    "右表接上一拍的例子。餘切向量的座標 l 自己滿足 l ′ = − ( 1 − 2 x ) l：一個變大，另一個就變小",
    "the table continues the example. The cotangent coordinate l solves its own equation l ′ = − ( 1 − 2 x ) l: when one grows, the other shrinks"),
   grid=(("t", "w", "l", "w l"), tab(R9)), xs=(1.20, 2.60, 4.15, 5.65), w=1.3)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("M", DIM), ("T ( M )   ,   T * ( M )", ACCENT_B), ("φ ₍ t ₎   :   T * ( M ) → T * ( M )", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("q", INK), ("p", ACCENT_A)],
   ("還缺一條決定流的規則", "the rule for the flow is missing"),
   ("整理一下：位置組成流形 M，狀態是餘切叢上的點，運動是餘切叢上的流。M 上的映射和流，都能搬到兩個叢上",
    "to sum up: positions form a manifold M, a state is a point of the cotangent bundle, and motion is a flow on it. Maps and flows on M lift to both bundles",
    "可是真正的運動，不是從 M 搬上來的流。下一集介紹餘切叢上天生就有的一個線性微分形式，從它找出規則",
    "but the real motion is not lifted from M. The next episode presents a linear differential form that every cotangent bundle carries by itself, and the rule will come from it"),
   rows=[("dim T * ( M )   =   2 dim M", INK), ("π * ( T ( X ) ₍ ξ ₎ )   =   X ₍ x ₎", ACCENT_B), ("π * ( T * ( X ) ₍ l ₎ )   =   X ₍ x ₎", ACCENT_A)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE150ZH, AdvCalcE150EN = make(AdvCalcE150Base, "150", prefix="AdvCalcE")

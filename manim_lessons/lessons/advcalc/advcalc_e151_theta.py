"""advcalc E151 -- chapter 13, section 3 (book pp. 515 - 517).

The fundamental linear form theta on the cotangent bundle, its invariance under
lifted maps, and the momentum function of a vector field.

Ours: every example and number, the loop integral of beat 4 and the maps of
beat 9 which do not preserve theta.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, dd, loop
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# beat 1: M = R , theta = p dq
R1 = []
for l, x in (((1.0, 2.0), (1.0, 0.0)), ((1.0, 2.0), (1.0, 5.0)), ((1.0, 2.0), (0.0, 1.0)), ((3.0, -1.0), (2.0, 1.0))):
 v = dd(lambda s: s[0], l, x); R1.append((V(l), V(x), N(v, 1), N(l[1] * v, 1)))
# beat 3: the plane in two charts: ( x , y , px , py ) -> ( r , t , pr , pt )
def pol(s):
 x, y, a, b = s; r = math.hypot(x, y); return (r, math.atan2(y, x), (a * x + b * y) / r, x * b - y * a)
R3 = []; Z = (1.0, 2.0, 3.0, -1.0)
for x in ((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 2.0, 0.0), (1.0, 1.0, 0.0, 5.0), (2.0, -1.0, 1.0, 1.0)):
 a = Z[2] * x[0] + Z[3] * x[1]; w = dd(pol, Z, x); p = pol(Z); b = p[2] * w[0] + p[3] * w[1]; assert abs(a - b) < 1e-6; R3.append((V(x), N(a), N(b)))
# beat 4: one turn of an oscillator, energy E : p^2 / 2 + q^2 / 2
ell = lambda A, B, n=4000: [(A * math.sin(2 * PI * k / n), B * math.cos(2 * PI * k / n)) for k in range(n)]; R4 = []
for E in (0.5, 1.0, 2.0, 4.0): a = math.sqrt(2 * E); v = loop(ell(a, a)); assert abs(v - 2 * PI * E) < 1e-4; R4.append((f"{E:g}", N(v), N(2 * PI * E)))
# beat 5: phi ( q ) = q^3 + q and its lift ( q , p ) -> ( phi , p / phi' )
ph = lambda s: (s[0] ** 3 + s[0], s[1] / (3 * s[0] ** 2 + 1)); R5 = []
for l, x in (((1.0, 2.0), (1.0, 0.0)), ((1.0, 2.0), (1.0, 5.0)), ((-0.5, 3.0), (2.0, 1.0))):
 w = dd(ph, l, x); a, b = l[1] * x[0], ph(l)[1] * w[0]; assert abs(a - b) < 1e-6; R5.append((V(l), V(x), N(a), N(b)))
# beat 7: momentum functions at ( 1 , 2 ; 3 , 4 )
R7 = []; z7 = (1.0, 2.0, 3.0, 4.0)
for s, X, f, t in (("∂ / ∂ x", lambda x, y: (1, 0), lambda x, y, a, b: a, "p ₍ x ₎"), ("x ∂ / ∂ y − y ∂ / ∂ x", lambda x, y: (-y, x), lambda x, y, a, b: x * b - y * a, "x p ₍ y ₎ − y p ₍ x ₎"), ("x ∂ / ∂ x + y ∂ / ∂ y", lambda x, y: (x, y), lambda x, y, a, b: x * a + y * b, "x p ₍ x ₎ + y p ₍ y ₎")):
 v = X(*z7[:2]); c = v[0] * z7[2] + v[1] * z7[3]; assert c == f(*z7); R7.append((s, t, N(c, 0)))
# beat 8: X = q^2 d/dq on the line; T*(X) from its flow q / ( 1 - t q ) , p ( 1 - t q )^2
lift = lambda s, t: (s[0] / (1 - t * s[0]), s[1] * (1 - t * s[0]) ** 2); R8 = []
for l in ((1.0, 2.0), (2.0, -1.0), (-1.0, 3.0)):
 A, B = dd(lambda t: lift(l, t[0]), (0.0,), (1.0,)); f = lambda s: s[0] ** 2 * s[1]; d = (dd(f, l, (1.0, 0.0)), dd(f, l, (0.0, 1.0))); m = (-B, A); assert max(abs(a - b) for a, b in zip(d, m)) < 1e-4; R8.append((V(l), V((A, B), ".3g"), V(d, ".3g"), V(m, ".3g")))
# beat 9: three maps of the ( q , p ) plane
R9 = []; c9 = ell(1.0, 1.0); l9, x9 = (1.0, 2.0), (1.0, 1.0)
for s, g in (("( q , p )", lambda s: s), ("( q , p + q )", lambda s: (s[0], s[1] + s[0])), ("( p , − q )", lambda s: (s[1], -s[0])), ("( 2 q , p )", lambda s: (2 * s[0], s[1]))):
 w = dd(g, l9, x9); R9.append((s, N(g(l9)[1] * w[0], 2), N(loop([g(c) for c in c9]))))


class AdvCalcE151Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 151

 MODE_LABEL = {
  0: {"zh": "餘切叢自己帶來的東西", "en": "what the bundle brings itself"},
  1: {"zh": "(3.1)：先投影，再配對", "en": "(3.1): project, then pair"},
  2: {"zh": "(3.3)：座標裡的樣子", "en": "(3.3): in coordinates"},
  3: {"zh": "換座標也不變", "en": "the same in any coordinates"},
  4: {"zh": "繞一圈得到面積", "en": "once round gives the area"},
  5: {"zh": "(3.4)：搬過去還是它", "en": "(3.4): carried into itself"},
  6: {"zh": "(3.5)：沿著流不變", "en": "(3.5): constant along the flow"},
  7: {"zh": "(3.6)：動量函數", "en": "(3.6): the momentum function"},
  8: {"zh": "(3.8)：從函數得到向量場", "en": "(3.8): from function to field"},
  9: {"zh": "有些變換只保住一圈", "en": "some maps keep only loops"},
  10: {"zh": "下一步：取外微分", "en": "next: the exterior derivative"},
 }

 def _b0(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("l   ∈   T * ( M )", ACCENT_A), ("l   :   T ₍ x ₎ ( M ) → ℝ", INK), ("θ ₍ l ₎   :   T ₍ l ₎ ( T * ( M ) ) → ℝ", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("x   =   π ( l )", DIM), ("θ", ACCENT_B)],
   ("不用選度量，也不用選座標", "no metric, no coordinates"),
   ("餘切叢的每一點 l，本身就是一個線性函數。所以餘切叢上，天生就有一個線性微分形式 θ，不需要任何選擇",
    "each point l of the cotangent bundle is itself a linear function. So the cotangent bundle carries a linear differential form θ by nature, without any choice",
    "切叢就沒有這樣的東西。這一集先認識 θ，下一集用它的外微分，寫出力學的方程式",
    "the tangent bundle has nothing like it. This episode introduces θ; the next one uses its exterior derivative to write the equations of mechanics"),
   rows=[("θ   ∈   ⋀ ¹ ( T * ( M ) )", ACCENT_B), ("T * ( M )   :   2 n", INK)])

 def _b1(self):
  w = self._fig(-0.3, -0.5, 3.3, 2.5); f = [self._seg(w, (-0.3, 0), (3.3, 0), DIM, 1.8), self._seg(w, (1, -0.1), (1, 2), DIM, 1.2)] + self._vec(w, (1, 1.4), (1.5, 0.8), ACCENT_A, 3) + self._vec(w, (1, 0), (1.5, 0), ACCENT_B, 3) + [self._seg(w, (2.5, 2.2), (2.5, 0), DIM, 1.2), self._dot(self._pt(w, 1, 1.4), WARN, 0.08)]
  return self._page(f, [("l", WARN), ("ξ", ACCENT_A), ("π * ξ", ACCENT_B)],
   ("直的分量沒有影響", "the vertical part does not matter"),
   ("在 l 取餘切叢的一個切向量 ξ。先用 π 投影到 M 上，再讓 l 作用，得到的數就是 ⟨ ξ , θ ⟩",
    "at l take a tangent vector ξ of the cotangent bundle. Project it to M by π, then let l act on it: the number is ⟨ ξ , θ ⟩",
    "右表 M 是一條線，餘切叢是平面，點是 ( q , p )。第一、二列只差直的分量，答案相同",
    "in the table M is a line and its cotangent bundle a plane with points ( q , p ). Rows one and two differ only in the vertical part, with the same answer"),
   grid=(("l = ( q , p )", "ξ", "π * ξ", "⟨ ξ , θ ⟩"), tab(R1)), xs=(1.45, 3.00, 4.35, 5.55), w=(1.3, 1.2, 0.9, 1.1))

 def _b2(self):
  w = self._fig(-0.2, -0.2, 3.2, 2.2); f = self._cross(w, -0.2, 3.2, -0.2, 2.2)
  for q in (0.5, 1.3, 2.1):
   for p in (0.5, 1.1, 1.7): f += self._vec(w, (q, p), (0.35 * p, 0), ACCENT_A, 2.2, 0.07)
  return self._page(f, [("q", DIM), ("p", DIM), ("p d q", ACCENT_A)],
   ("只有 d q，沒有 d p", "only d q, no d p"),
   ("代入座標向量：沿著 ∂ / ∂ q 得到 p，沿著 ∂ / ∂ p 投影之後是零。所以 θ 就是 Σ p d q",
    "insert the coordinate vectors: along ∂ / ∂ q we get p, and ∂ / ∂ p projects to zero. So θ is simply Σ p d q",
    "左圖是一維的情形，橫軸 q，直軸 p：高度越高，θ 對水平方向量出來的數就越大",
    "the picture shows dimension one, q across and p up: the higher the point, the more θ assigns to a horizontal step"),
   rows=[("⟨ ∂ / ∂ q ᶦ , θ ⟩   =   p ᶦ", INK), ("⟨ ∂ / ∂ p ᶦ , θ ⟩   =   0", DIM), ("θ   =   Σ p ᶦ d q ᶦ", ACCENT_A)])

 def _b3(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("p ₍ x ₎ d x + p ₍ y ₎ d y", ACCENT_A), ("=", DIM), ("p ₍ r ₎ d r + p ₍ θ ₎ d θ", ACCENT_B)))]
  return self._page(f, [("x , y", ACCENT_A), ("r , θ", ACCENT_B)],
   ("兩種座標，同一個數", "two charts, one number"),
   ("定義沒有用到座標，所以在任何座標裡都寫成同一個樣子。看平面：直角座標和極座標，動量也跟著換",
    "the definition uses no coordinates, so θ has the same shape in all of them. Look at the plane in Cartesian and in polar coordinates, with the momenta changed accordingly",
    "右表在點 ( 1 , 2 ; 3 , − 1 )，取四個切向量，兩邊分別計算。極座標那邊用數值微分",
    "the table is at the point ( 1 , 2 ; 3 , − 1 ) with four tangent vectors, each side computed on its own. The polar side uses numerical derivatives"),
   grid=(("ξ", "Σ p d q ( x , y )", "Σ p d q ( r , θ )"), tab(R3)), xs=(1.65, 3.55, 5.35), w=(1.7, 1.45, 1.45))

 def _b4(self):
  w = self._fig(-1.5, -1.45, 1.5, 1.45); f = self._cross(w, -1.5, 1.5, -1.45, 1.45)
  for r, c in ((0.5, DIM), (0.9, DIM), (1.3, ACCENT_A)): f.append(self._arc(w, 0, 2 * PI, c, 2.6 if c == ACCENT_A else 1.6, r=r))
  return self._page(f + self._vec(w, (-0.15, 1.3), (0.35, 0), ACCENT_A, 3), [("q", DIM), ("p", DIM), ("C", ACCENT_A)],
   ("和能量成正比", "proportional to the energy"),
   ("把 θ 沿著一條封閉曲線積分，在 ( q , p ) 平面上就是圍住的面積。例子是振子，能量是 ( p ² + q ² ) / 2",
    "integrate θ along a closed curve: in the ( q , p ) plane this is the enclosed area. The example is the oscillator with energy ( p ² + q ² ) / 2",
    "運動一圈是順時針的，∮ p d q 是正的，等於 2 π E。這個例子是我們加的",
    "the motion runs clockwise, ∮ p d q is positive and equals 2 π E. This example is ours"),
   grid=(("E", "∮ p d q", "2 π E"), tab(R4)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b5(self):
  X = FIG[0]; f = [self._sbox(X - 0.95, 0.56, "T * ( M ₍ 1 ₎ )", ACCENT_B, 1.15), self._sbox(X + 0.95, 0.56, "T * ( M ₍ 2 ₎ )", ACCENT_B, 1.15), self._sbox(X - 0.95, -0.46, "θ ₍ 1 ₎", ACCENT_A, 1.0), self._sbox(X + 0.95, -0.46, "θ ₍ 2 ₎", ACCENT_A, 1.0)]
  f += self._arrow((X - 0.33, 0.56), (X + 0.33, 0.56), INK) + self._arrow((X + 0.40, -0.46), (X - 0.40, -0.46), ACCENT_A) + [self._sym(0.97, "T * ( φ )", INK, 15, x=X, w=0.9), self._sym(-0.06, "T * ( φ ) *", ACCENT_A, 15, x=X, w=0.9)]
  return self._page(f, [("φ   :   M ₍ 1 ₎ → M ₍ 2 ₎", INK), ("θ", ACCENT_A)],
   ("最後兩欄相同", "the last two columns agree"),
   ("可微同胚 φ 搬到餘切叢以後，把第二個流形的 θ 拉回來，正好是第一個的 θ。因為向量往前、餘切向量跟著往前，配對不變",
    "lift a diffeomorphism φ to the cotangent bundles. Pulling back the θ of the second gives the θ of the first, since vector and cotangent vector move together and their pairing stays",
    "右表 φ ( q ) = q ³ + q。第三欄在搬之前算，第四欄搬過去以後才算",
    "the table takes φ ( q ) = q ³ + q. The third column is computed before the move, the fourth after it"),
   grid=(("l", "ξ", "⟨ ξ , θ ⟩", "⟨ T * ( φ ) * ξ , θ ⟩"), tab(R5)), xs=(1.45, 2.75, 3.95, 5.35), w=(1.2, 1.0, 1.1, 1.6))

 def _b6(self):
  w = self._fig(0.3, 0.1, 2.4, 1.9); f = [self._seg(w, (0.3, 0.1), (2.4, 0.1), DIM, 1.6), self._seg(w, (0.3, 0.1), (0.3, 1.9), DIM, 1.6)]
  box = [(0.5, 0.9), (0.8, 0.9), (0.8, 1.4), (0.5, 1.4)]
  for t, c in ((0.0, ACCENT_A), (0.5, ACCENT_B), (0.9, WARN)):
   g = lambda s: (s[0] * math.exp(t), s[1] * math.exp(-t)); f.append(self._poly(w, [g(s) for s in box], c, 2.8))
  return self._page(f, [("t = 0", ACCENT_A), ("t = 0.5", ACCENT_B), ("t = 0.9", WARN)],
   ("橫的拉長，直的縮短", "wider and lower"),
   ("M 上的流 φₜ，搬到餘切叢，每一個時間都保持 θ。對時間微分，就是 Lie 導數等於零",
    "a flow φₜ on M lifts to the cotangent bundle and preserves θ at every time. Differentiate in time: the Lie derivative is zero",
    "左圖是 q 乘上 eᵗ 的流，p 就乘上 e⁻ᵗ，所以 p d q 不變",
    "the picture has the flow that multiplies q by eᵗ; then p is multiplied by e⁻ᵗ, and p d q does not change"),
   rows=[("T * ( φ ₍ t ₎ ) * θ   =   θ", ACCENT_A), ("D ₍ T*(X) ₎ θ   =   0", ACCENT_B)])

 def _b7(self):
  w = self._fig(-0.9, -0.3, 3.3, 3.1); f = self._cross(w, -0.9, 3.3, -0.3, 3.1) + self._vec(w, (1, 2), (1.5, 0), ACCENT_A, 2.8) + self._vec(w, (1, 2), (-1.4, 0.7), ACCENT_B, 2.8) + self._vec(w, (1, 2), (0.5, 1.0), INK, 2.8) + [self._dot(self._pt(w, 1, 2), WARN, 0.075)]
  return self._page(f, [("∂ / ∂ x", ACCENT_A), ("x ∂ / ∂ y − y ∂ / ∂ x", ACCENT_B), ("x ∂ / ∂ x + y ∂ / ∂ y", INK)],
   ("平移、旋轉、放大", "translate, rotate, enlarge"),
   ("M 上的每個向量場 X，給出餘切叢上的一個函數：f ( l ) = ⟨ X , l ⟩，叫作 X 的動量函數",
    "every vector field X on M gives a function on the cotangent bundle, f ( l ) = ⟨ X , l ⟩, called the momentum function of X",
    "右表在 x = ( 1 , 2 )、p = ( 3 , 4 )。平移給出普通的動量，旋轉給出角動量：名字就是這樣來的",
    "the table is at x = ( 1 , 2 ), p = ( 3 , 4 ). Translation gives ordinary momentum, rotation gives angular momentum: hence the name"),
   grid=(("X", "f ₍ X ₎", "f ₍ X ₎ ( l )"), tab(R7)), xs=(1.95, 4.05, 5.55), w=(2.2, 1.7, 0.9))

 def _b8(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.5) for k, (s, c) in enumerate((("0   =   D ₍ T*(X) ₎ θ", DIM), ("d ⟨ T * ( X ) , θ ⟩ + T * ( X ) ⌟ d θ", INK), ("d f ₍ X ₎ = − T * ( X ) ⌟ d θ", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("f ₍ X ₎ = ⟨ T * ( X ) , θ ⟩", INK), ("d θ", ACCENT_A)],
   ("最後兩欄相同", "the last two columns agree"),
   ("把不變性用第 11 章的公式展開，就得到：動量函數的微分，等於搬上來的向量場跟 d θ 的內積，再加負號",
    "expand the invariance by the formula of chapter 11: the differential of the momentum function is minus the interior product of the lifted field with d θ",
    "右表 X = q ² ∂ / ∂ q，用它的流做數值微分得到 T * ( X )。最後兩欄是 d q 和 d p 的係數",
    "the table has X = q ² ∂ / ∂ q; T * ( X ) comes from its flow by numerical derivatives. The last two columns are the coefficients of d q and d p"),
   grid=(("l", "T * ( X )", "d f ₍ X ₎", "− T * ( X ) ⌟ d θ"), tab(R8)), xs=(1.35, 2.70, 4.05, 5.45), w=(1.1, 1.2, 1.2, 1.5))

 def _b9(self):
  w = self._fig(-2.2, -1.6, 2.2, 1.6); cc = [(math.cos(2 * PI * k / 60), math.sin(2 * PI * k / 60)) for k in range(60)]
  f = self._cross(w, -2.2, 2.2, -1.5, 1.5) + [self._poly(w, cc, ACCENT_A, 3), self._poly(w, [(q, p + q) for q, p in cc], ACCENT_B, 2.6), self._poly(w, [(2 * q, p) for q, p in cc], WARN, 2.2)]
  return self._page(f, [("( q , p )", ACCENT_A), ("( q , p + q )", ACCENT_B), ("( 2 q , p )", WARN)],
   ("前三個的面積都是 π", "the first three have area π"),
   ("不是每一種變換都保持 θ。右表在一個固定的點和向量上，θ 的值都變了；可是繞單位圓一圈的積分，前三個還是一樣",
    "not every map preserves θ. At a fixed point and vector its value changes, as the table shows; yet round the unit circle the first three give the same integral",
    "差別是閉形式，繞一圈就看不到。所以真正重要的是 d θ。最後一個把面積變成兩倍，就不行了。例子是我們加的",
    "the difference is a closed form, invisible round a loop. So what really matters is d θ. The last map doubles the area and fails even that. The examples are ours"),
   grid=(("( q , p ) ↦", "⟨ ξ , θ ⟩", "∮ θ"), tab(R9)), xs=(1.65, 3.55, 5.30), w=1.5)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("θ   =   Σ p ᶦ d q ᶦ", ACCENT_A), ("T * ( φ ) * θ   =   θ", INK), ("Ω   =   d θ", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("f ₍ X ₎ = ⟨ X , l ⟩", INK), ("Ω", ACCENT_B)],
   ("函數和向量場連起來了", "functions and fields are linked"),
   ("整理一下：餘切叢天生帶著 θ = Σ p d q，從 M 搬上來的映射和流都保持它。M 上的每個向量場，都有一個動量函數",
    "to sum up: the cotangent bundle carries θ = Σ p d q by nature, and lifted maps and flows preserve it. Every vector field on M has a momentum function",
    "(3.8) 把函數的微分和向量場連起來，靠的是 d θ。下一集就專門看這個二次形式",
    "(3.8) links the differential of a function with a vector field by means of d θ. The next episode is all about this two-form"),
   rows=[("⟨ ξ , θ ₍ l ₎ ⟩   =   ⟨ π * ξ , l ⟩", ACCENT_A), ("d f ₍ X ₎   =   − T * ( X ) ⌟ d θ", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE151ZH, AdvCalcE151EN = make(AdvCalcE151Base, "151", prefix="AdvCalcE")

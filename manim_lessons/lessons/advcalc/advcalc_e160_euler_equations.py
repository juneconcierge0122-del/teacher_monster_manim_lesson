"""advcalc E160 -- chapter 13, section 11 (book pp. 541 - 543).

Euler's equations: when every tangent space is identified with one vector space
V, the velocity satisfies a differential equation of its own.

Misprint: the term with the bilinear form has the wrong sign in (11.2) and
(11.5) (with (11.1) as printed); checked numerically in beat 8. Section 12 uses
the right sign again. Ours: the half plane with the fields a d/da , a d/db,
which carries beats 2 - 9, and every number.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, dd, flow, ham, track
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# M = { ( a , b ) : a > 0 } ; the vector v = ( v1 , v2 ) stands for v1 a d/da + v2 a d/db at every point
hat = lambda v: lambda x: (v[0] * x[0], v[1] * x[0]); om = lambda x, xi: (xi[0] / x[0], xi[1] / x[0])
R2 = [(V(x), V(xi), V(om(x, xi))) for x, xi in (((1.0, 0.0), (1.0, 2.0)), ((2.0, 1.0), (2.0, 4.0)), ((0.5, -1.0), (0.5, 1.0)), ((2.0, 3.0), (-1.0, 1.0)))]
# beat 3: d omega( v , w ) at different points, from the components ; second frame d/da , a d/db
def dom(form, fr, x):
 """( d form )( e1 , e2 ) for the frame fr , by differences."""
 e, f = fr(x); da = dd(lambda y: form(y, (0.0, 1.0)), x, (1.0, 0.0)); db = dd(lambda y: form(y, (1.0, 0.0)), x, (0.0, 1.0)); return tuple((p - q) * (e[0] * f[1] - e[1] * f[0]) for p, q in zip(da, db))
R3 = []
for x in ((1.0, 0.0), (2.0, 1.0), (0.5, 3.0), (4.0, -1.0)):
 a = dom(om, lambda y: ((y[0], 0.0), (0.0, y[0])), x); b = dom(lambda y, xi: (xi[0], xi[1] / y[0]), lambda y: ((1.0, 0.0), (0.0, y[0])), x); assert abs(a[0]) < 1e-9 and abs(a[1] + 1) < 1e-6; R3.append((V(x), V(a), V(b)))
# beat 4: ( 11.1' ) at ( 2 , 1 )
R4 = []
for v, w in (((1.0, 0.0), (0.0, 1.0)), ((0.0, 1.0), (1.0, 0.0)), ((1.0, 2.0), (3.0, 1.0)), ((1.0, 2.0), (2.0, 4.0))):
 x = (2.0, 1.0); p, q = dd(hat(w), x, hat(v)(x)), dd(hat(v), x, hat(w)(x)); br = tuple(s - t for s, t in zip(p, q)); c = tuple(-s for s in om(x, br)); assert abs(c[1] + v[0] * w[1] - v[1] * w[0]) < 1e-6; R4.append((V(v), V(w), V(br), V(c)))
# beat 5: one scalar product for all points ; | xi | = | v |
R5 = [(V(x), V(hat((3.0, 4.0))(x)), N(math.hypot(*hat((3.0, 4.0))(x)), 2), N(math.hypot(*om(x, hat((3.0, 4.0))(x))), 2)) for x in ((1.0, 0.0), (2.0, 1.0), (0.5, 3.0), (4.0, -1.0))]
# beats 8, 9: Hamilton's equations for H = a^2 ( pa^2 + pb^2 ) / 2 ; v = ( a pa , a pb )
FH = ham(lambda s: s[0] ** 2 * (s[2] ** 2 + s[3] ** 2) / 2); vel = lambda s: (s[0] * s[2], s[0] * s[3]); eul = lambda v: (-v[1] ** 2, v[0] * v[1]); R8 = []
for t in (0.0, 0.5, 1.0, 2.0):
 s = flow(FH, (1.0, 0.0, 0.6, 0.8), t, 400) if t else (1.0, 0.0, 0.6, 0.8); d = tuple((x - y) / 2e-3 for x, y in zip(vel(flow(FH, s, 1e-3, 2)), vel(flow(FH, s, -1e-3, 2)))); e = eul(vel(s)); assert max(abs(x - y) for x, y in zip(d, e)) < 1e-5; R8.append((f"{t:g}", V(vel(s), ".3f"), V(d, ".3f"), V(e, ".3f")))
both = lambda s: eul(s[:2]) + (s[0] * s[2], s[1] * s[2]); R9 = []
for t in (0.0, 0.5, 1.0, 2.0):
 s = flow(both, (0.0, 1.0, 1.0, 0.0), t, 400) if t else (0.0, 1.0, 1.0, 0.0); assert abs(s[0] + math.tanh(t)) < 1e-7 and abs(s[1] - 1 / math.cosh(t)) < 1e-7; R9.append((f"{t:g}", V(s[:2], ".4f"), V(s[2:], ".4f"), N(s[2] ** 2 + s[3] ** 2)))


class AdvCalcE160Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 160

 MODE_LABEL = {
  0: {"zh": "每一點用同一個 V", "en": "one space V for all points"},
  1: {"zh": "哪些流形做得到", "en": "which manifolds allow it"},
  2: {"zh": "一個例子：半平面", "en": "an example: a half plane"},
  3: {"zh": "(11.1)：第二個假設", "en": "(11.1): the second assumption"},
  4: {"zh": "(11.1′)：就是括號", "en": "(11.1′): it is the bracket"},
  5: {"zh": "第三個假設：度量也固定", "en": "the third: a constant metric"},
  6: {"zh": "(11.2)：把 θ 寫出來", "en": "(11.2): writing out θ"},
  7: {"zh": "(11.5)：Euler 方程式", "en": "(11.5): Euler's equations"},
  8: {"zh": "正負號，用真的運動檢查", "en": "the sign, checked on a motion"},
  9: {"zh": "先解速度，再解位置", "en": "velocity first, position later"},
  10: {"zh": "下一個例子是剛體", "en": "the next example: rigid bodies"},
 }

 def _half(self, lo=-1.6, hi=1.6, top=2.1):
  w = self._fig(lo, -0.1, hi, top); return w, [self._seg(w, (lo, 0), (hi, 0), DIM, 2)]

 def _b0(self):
  X = FIG[0]; f = [self._sbox(X - 0.90, 0.10, "T ( M )", ACCENT_A, 1.1), self._sbox(X + 0.90, 0.10, "M × V", ACCENT_B, 1.1)] + self._arrow((X - 0.28, 0.10), (X + 0.28, 0.10), INK) + [self._sym(0.42, "ι", INK, 18, x=X, w=0.4)]
  return self._page(f, [("ξ", ACCENT_A), ("⟨ x , v ⟩", ACCENT_B)],
   ("這樣速度才能互相比較", "now velocities can be compared"),
   ("不同的點有不同的切空間，所以速度不能直接比較。假設有一種辦法，把每個切空間都看成同一個向量空間 V",
    "different points have different tangent spaces, so velocities cannot be compared. Assume a way to identify every tangent space with one vector space V",
    "那麼運動就分成兩半：位置在 M 上走，速度在 V 裡走。這一集要找出速度自己滿足的方程式",
    "then a motion has two halves: the position moves in M and the velocity in V. This episode finds the equation that the velocity satisfies on its own"),
   rows=[("ι   :   T ( M ) → M × V", INK), ("ι ( ξ )   =   ⟨ x , v ⟩", ACCENT_A)])

 def _b1(self):
  X = FIG[0]; w = self._win([((-1, -1), (1, 1))], X - 0.80, FIG[1], 1.3, 1.3); v = self._win([((-1, -1), (1, 1))], X + 0.85, FIG[1], 1.3, 1.3); f = [self._arc(w, 0, 2 * PI, INK, 2)] + self._ball(v, lats=(90,), lons=(0, 90))
  for k in range(6): a = PI * k / 3; f += self._vec(w, (math.cos(a), math.sin(a)), (-0.5 * math.sin(a), 0.5 * math.cos(a)), ACCENT_A, 2.4, 0.08)
  return self._page(f, [("S ¹   :   ∂ / ∂ θ", ACCENT_A), ("S ²   :   ×", WARN)],
   ("球面就做不到", "the sphere does not"),
   ("V 裡的開集當然可以。圓也可以：每一點都用 ∂ / ∂ θ 當基底。好幾個圓的乘積，也就是環面，也可以",
    "open subsets of V do. So does the circle, with ∂ / ∂ θ as a basis at every point, and so does the torus, a product of circles",
    "大部分的流形不行。例如球面上，沒有一個處處不是零的連續向量場，所以連一個基底向量都選不出來。這句是我們補的",
    "most manifolds do not. On a sphere every continuous vector field has a zero, so not even one basis vector can be chosen. This remark is ours"),
   rows=[("V   ,   S ¹   ,   S ¹ × … × S ¹", ACCENT_A), ("S ²", WARN)])

 def _b2(self):
  w, f = self._half()
  for a in (0.35, 0.7, 1.3):
   for b in (-1.1, 0.0, 1.1): f += self._vec(w, (b, a), (0, 0.45 * a), ACCENT_A, 2.3, 0.07) + self._vec(w, (b, a), (0.45 * a, 0), ACCENT_B, 2.3, 0.07)
  return self._page(f, [("a ∂ / ∂ a", ACCENT_A), ("a ∂ / ∂ b", ACCENT_B)],
   ("離邊界越遠，單位越長", "longer units farther up"),
   ("這一集都用這個例子：上半平面，a 是高度。每一點的基底，是兩個長度等於 a 的箭頭。這個例子是我們加的",
    "this example carries the episode: the upper half plane, with a the height. The basis at each point is two arrows of length a. The example is ours",
    "右表把切向量翻譯成 V = ℝ ² 的向量，也就是兩個分量各除以 a。前兩列翻譯出來一樣",
    "the table translates tangent vectors into vectors of V = ℝ ², dividing both components by a. The first two rows become the same vector"),
   grid=(("x = ( a , b )", "ξ", "v = ⟨ ξ , ω ⟩"), tab(R2)), xs=(1.50, 3.40, 5.30), w=(1.4, 1.3, 1.6))

 def _b3(self):
  w, f = self._half(); cs = (ACCENT_A, ACCENT_B, INK, WARN)
  for (a, b), c in zip(((0.5, -1.0), (1.0, -0.2), (1.5, 0.6)), cs): s = 0.4 * a; f += [self._poly(w, [(b, a), (b + s, a), (b + s, a + s), (b, a + s)], c, 2.5)]
  return self._page(f, [("ω", ACCENT_A), ("d ω", ACCENT_B)],
   ("中欄每一點都相同", "the middle column is constant"),
   ("翻譯的規則是取值在 V 的線性形式 ω。取外微分，得到 V 上的雙線性形式。第二個假設：它跟點無關",
    "the translation is a linear form ω with values in V. Its exterior derivative gives a bilinear form on V. Second assumption: it does not depend on the point",
    "右表把 d ω 代入兩個基底向量。中欄是我們的 ω；右欄改用基底 ∂ / ∂ a 和 a ∂ / ∂ b，就隨著點改變了",
    "the table puts the two basis vectors into d ω. The middle column is our ω; on the right the basis is ∂ / ∂ a and a ∂ / ∂ b, and the value changes"),
   grid=(("x", "𝒜 ₍ x ₎", "∂ / ∂ a   ,   a ∂ / ∂ b"), tab(R3)), xs=(1.45, 3.30, 5.30), w=(1.3, 1.3, 1.8))

 def _b4(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("v   ↦   v ^", INK), ("[ v ^ , w ^ ]", ACCENT_B), ("𝒜 ( v , w ) = − ⟨ [ v ^ , w ^ ] , ω ⟩", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("x = ( 2 , 1 )", INK)],
   ("反對稱的", "antisymmetric"),
   ("V 的每個向量 v，在每一點都代表一個切向量，合起來是 M 上的向量場。兩個這種場的 Lie 括號，就給出 𝒜",
    "a vector v of V stands for a tangent vector at every point, so it is a vector field on M. The Lie bracket of two such fields gives 𝒜",
    "原因是這些場代入 ω 都是常數，外微分的公式只剩下括號那一項。右表用數值微分算括號",
    "the reason: these fields give constants in ω, and only the bracket term of the exterior derivative survives. Brackets in the table are numerical"),
   grid=(("v", "w", "[ v ^ , w ^ ] ( x )", "𝒜 ( v , w )"), tab(R4)), xs=(1.15, 2.40, 3.90, 5.45), w=(1.0, 1.0, 1.5, 1.2))

 def _b5(self):
  w, f = self._half()
  for a, b, c in ((0.3, -1.3, ACCENT_A), (0.6, -0.9, ACCENT_B), (1.2, 0.0, INK)): f += self._vec(w, (b, a), (0.8 * 0.8 * a, 0.6 * 0.8 * a), c, 3, 0.09) + [self._dot(self._pt(w, b, a), c, 0.05)]
  return self._page(f, [("v = ( 3 , 4 )", INK)],
   ("長度都算成 5", "each counts as length 5"),
   ("動能需要度量。第三個假設：把切向量翻譯到 V 以後，每一點都用同一個內積",
    "the kinetic energy needs a metric. Third assumption: after translation to V, the scalar product is the same at every point",
    "右表四個點，同一個 v = ( 3 , 4 )：座標裡的箭頭越高越長，度量算出來的長度都一樣",
    "the table has four points and the same v = ( 3 , 4 ). The arrows in the picture grow with the height, but in this metric all have the same length"),
   grid=(("x", "ξ", "√ ( ξ ₍ 1 ₎ ² + ξ ₍ 2 ₎ ² )", "‖ ξ ‖ = ‖ v ‖"), tab(R5)), xs=(1.20, 2.55, 4.00, 5.45), w=(1.1, 1.1, 1.5, 1.2))

 def _b6(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.4) for k, (s, c) in enumerate((("T * ( M )   =   M × V *", INK), ("⟨ X , θ ⟩   =   ⟨ X ₍ 1 ₎ , l ⟩", ACCENT_B), ("⟨ Y , X ⌟ d θ ⟩   =   − ⟨ Y , d H ⟩", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("X = X ₍ 1 ₎ + X ₍ 2 ₎", INK)],
   ("兩半各有一條方程式", "one equation for each half"),
   ("動量也住在同一個空間 V *。餘切叢上的向量場分成兩半：X₁ 移動位置，X₂ 改變動量",
    "momenta live in one space V * as well. A vector field on the cotangent bundle has two halves: X₁ moves the position, X₂ changes the momentum",
    "把 θ 寫出來取外微分，再代入 Hamilton 方程式。Y 只動動量時得到第一條，Y 只動位置時得到第二條",
    "write out θ, take its exterior derivative, and put it into Hamilton's equation. A field Y along the momenta gives the first line, along positions the second"),
   rows=[("( X ₍ 1 ₎ , · )   =   ⟨ · , l ⟩", ACCENT_B), ("⟨ · , X ₍ 2 ₎ ⟩ + ⟨ 𝒜 ( X ₍ 1 ₎ , · ) , l ⟩   =   − ⟨ · , d U ⟩", ACCENT_A)])

 def _b7(self):
  f = [self._sbox(FIG[0], 0.38, "C ′ ( t )   =   v ( t )", ACCENT_B, 2.2), self._sbox(FIG[0], -0.38, "d v / d t   =   F ( v )", ACCENT_A, 2.2)]
  return self._page(f, [("U = 0", INK)],
   ("第二條只跟 v 有關", "the second involves only v"),
   ("第一條說速度就是 v。第二條是速度的方程式：沒有位能的時候，裡面完全沒有位置。這就是 Euler 方程式",
    "the first line says that the velocity is v. The second is an equation for the velocity, and without a potential no position occurs in it. These are Euler's equations",
    "注意：書上 (11.2) 和 (11.5) 的 𝒜 那一項，正負號跟這裡相反，最後一項也應該是 ⟨ · , d U ⟩。下一拍用數字檢查",
    "note: in (11.2) and (11.5) of the book the term with 𝒜 has the opposite sign, and the last term should be ⟨ · , d U ⟩. The next beat checks with numbers"),
   rows=[("C ′ ( t )   =   v ( t )", ACCENT_B), ("( · , d v / d t )   =   − ( 𝒜 ( v , · ) , v ) − ⟨ · , d U ⟩", ACCENT_A)])

 def _b8(self):
  tr = track(FH, (1.0, 0.0, 0.6, 0.8), 2.6, 130); w, f = self._half(-0.3, 3.6, 2.0); pts = [(s[1], s[0]) for s in tr]; f.append(self._path(w, pts, ACCENT_A, 3))
  for k in (0, 25, 50, 100): s = tr[k]; v = vel(s); f += self._vec(w, pts[k], (0.5 * v[1] * s[0], 0.5 * v[0] * s[0]), ACCENT_B, 2.5, 0.08)
  return self._page(f, [("x ( t )", ACCENT_A), ("v", ACCENT_B)],
   ("最後兩欄相同", "the last two columns agree"),
   ("在半平面的例子裡，𝒜 ( e₁ , e₂ ) = − e₂，所以 Euler 方程式是 v₁ ′ = − v₂ ²、v₂ ′ = v₁ v₂",
    "for the half plane 𝒜 ( e₁ , e₂ ) = − e₂, so Euler's equations read v₁ ′ = − v₂ ² and v₂ ′ = v₁ v₂",
    "右表直接在座標裡解 Hamilton 方程式，量出 v 的變化率，再跟公式比。如果用書上的正負號，這兩欄會差一個負號",
    "the table solves Hamilton's equations in coordinates, measures the rate of change of v, and compares. With the printed sign the two columns would be opposite"),
   grid=(("t", "v", "d v / d t", "( − v ₍ 2 ₎ ² , v ₍ 1 ₎ v ₍ 2 ₎ )"), tab(R8)), xs=(0.95, 2.10, 3.70, 5.30), w=(0.4, 1.45, 1.45, 1.5))

 def _b9(self):
  w, f = self._half(-1.6, 1.6, 1.6)
  for r, c, s in ((1.0, 0.0, 3.2), (0.6, -0.75, 1.8), (0.45, 1.0, 1.8)): f.append(self._path(w, [(c + r * math.cos(PI * k / 60), r * math.sin(PI * k / 60)) for k in range(1, 60)], ACCENT_A if s > 2 else DIM, s))
  return self._page(f + [self._dot(self._pt(w, 0, 1), WARN, 0.075)], [("a ² + b ² = 1", ACCENT_A), ("x ( 0 )", WARN)],
   ("測地線是半圓", "geodesics are half circles"),
   ("好處是分兩步：先解速度，v = ( − tanh t , 1 / cosh t )，再從速度積分出位置。右表就是這樣算的",
    "the gain: solve in two steps. First the velocity, v = ( − tanh t , 1 / cosh t ), then integrate it for the position. The table does exactly this",
    "從 a = 1 水平出發，走的是半圓，最後一欄一直是 1。這個度量的測地線，都是跟邊界垂直的半圓或直線",
    "starting horizontally at a = 1 it runs along a half circle; the last column stays 1. All geodesics of this metric are half circles or lines orthogonal to the edge"),
   grid=(("t", "v", "( a , b )", "a ² + b ²"), tab(R9)), xs=(0.95, 2.35, 4.25, 5.70), w=(0.4, 1.7, 1.7, 0.9))

 def _b10(self):
  X = FIG[0]; f = [self._sbox(X, 0.56, "T ( M )   =   M × V", INK, 1.9), self._sbox(X - 0.85, -0.46, "v ( t )", ACCENT_A, 1.2), self._sbox(X + 0.85, -0.46, "C ( t )", ACCENT_B, 1.2)] + self._arrow((X - 0.25, 0.30), (X - 0.72, -0.20), DIM) + self._arrow((X - 0.20, -0.46), (X + 0.20, -0.46), DIM)
  return self._page(f, [("1", ACCENT_A), ("2", ACCENT_B)],
   ("V 是反對稱矩陣", "V: antisymmetric matrices"),
   ("整理三個假設：切空間都等同於 V，𝒜 跟點無關，度量也跟點無關。這時速度有自己的方程式",
    "the three assumptions: all tangent spaces are identified with V, 𝒜 does not depend on the point, and neither does the metric. Then velocity has its own equation",
    "最重要的例子，是固定一點的剛體。位置是一個旋轉，速度是反對稱矩陣，下一集就把這一套用上去",
    "the most important example is a rigid body with one point fixed. Its position is a rotation and its velocity an antisymmetric matrix. That is the next episode"),
   rows=[("x   ↔   R", ACCENT_B), ("v   ↔   A   ,   A * = − A", ACCENT_A)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE160ZH, AdvCalcE160EN = make(AdvCalcE160Base, "160", prefix="AdvCalcE")

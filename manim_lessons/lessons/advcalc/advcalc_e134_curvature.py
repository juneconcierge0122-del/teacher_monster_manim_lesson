"""advcalc E134 -- chapter 11, appendix II, first part (book pp. 459 - 464 middle).

Vector-valued forms, the normal map, Gaussian curvature, the moving frame and
its structure equations, and the second fundamental form.

Ours: every surface and number; the forms are compared with finite differences
in `surf.py`. Exercises II.1 and II.2 are not solved: the facts they ask for are
quoted and shown on examples only.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX
from manim_lessons.lessons.advcalc.forms import integ
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.space import SADDLE, SpaceArt, iso
from manim_lessons.lessons.advcalc.surf import ball, conn, curv, dot, ext, tube, wed
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))

# ── beat 2: areas on the surface and on the sphere of normals ───────
SAD = lambda u, v: (u, v, u * v); R2 = []
def patch(h, k):
 return integ(lambda u: integ(lambda v: curv(SAD, (u, v))[k], -h, h, 12), -h, h, 12)
for h in (0.5, 0.1): a, b = patch(h, 0), patch(h, 1); R2.append((h, a, b, b / a))
assert abs(R2[1][3] + 1) < 0.02 and abs(curv(SAD, (0, 0))[1] + 1) < 1e-5 and all(abs(curv(SAD, p)[1] / curv(SAD, p)[0] + (1 + p[0] ** 2 + p[1] ** 2) ** -2) < 1e-5 for p in ((0.3, 0.2), (0.5, -0.4)))
CAP = lambda R: (2 * PI * R * R * (1 - math.cos(PI / 3)), 2 * PI * (1 - math.cos(PI / 3))); assert near(CAP(2), (4 * PI, PI))

# ── beats 4 - 6: frames of a sphere and a cylinder of radius 2 ──────
S, C = conn(ball(2)), conn(tube(2))
for t in (0.4, 1.1, 2.0):
 s, c = math.sin(t), math.cos(t)
 for k, v in (("1", (2, 0)), ("2", (0, 2 * s)), ("12", (0, c)), ("31", (1, 0)), ("32", (0, s))): assert near(S[k](t, 0.7), v)
 for k, v in (("1", (2, 0)), ("2", (0, 1)), ("12", (0, 0)), ("31", (1, 0)), ("32", (0, 0))): assert near(C[k](t, 0.7), v)
 p = (t, 0.7); neg = lambda w: tuple(-a for a in w)
 assert near((ext(S["1"], p), ext(S["2"], p), ext(S["12"], p)), (0, 2 * c, -s), 1e-3)
 assert near((wed(S["2"](*p), neg(S["12"](*p))), wed(S["1"](*p), S["12"](*p)), wed(neg(S["31"](*p)), S["32"](*p))), (0, 2 * c, -s))
 assert abs(wed(S["31"](*p), S["32"](*p)) / wed(S["1"](*p), S["2"](*p)) - 0.25) < 1e-6 and abs(wed(S["1"](*p), S["31"](*p)) + wed(S["2"](*p), S["32"](*p))) < 1e-6

# ── beats 7, 8: z = ( p u^2 + 2 q u v + r v^2 ) / 2 at the origin ───
Q7 = [("( u ² + v ² ) / 2", 1, 0, 1), ("u ² / 2", 1, 0, 0), ("u v", 0, 1, 0), ("u ² / 2 + v ²", 1, 0, 2)]; R7 = []
for s, p, q, r in Q7:
 G = lambda u, v: (u, v, (p * u * u + 2 * q * u * v + r * v * v) / 2); a, b = curv(G, (0, 0)); K = p * r - q * q; assert abs(a - 1) < 1e-6 and abs(b - K) < 1e-4; R7.append((s, -p, -q, -r, K))
def bend(G, t):
 """minus ( second derivative of the curve , n ) at the origin, in the direction t."""
 h = 1e-3; g = lambda e: G(e * math.cos(t), e * math.sin(t)); return -(g(h)[2] - 2 * g(0)[2] + g(-h)[2]) / h / h
SU = [lambda u, v: (u, v, u * v), lambda u, v: (u, v, u * u / 2), lambda u, v: (u, v, (u * u + v * v) / 2)]
R8 = [[bend(G, PI / 4 * k) for G in SU] for k in range(4)]; assert all(near(r, (-math.sin(PI / 2 * k), -math.cos(PI / 4 * k) ** 2, -1)) for k, r in enumerate(R8))
I = lambda v: str(int(v)).replace("-", "− ")


class AdvCalcE134Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 134

 MODE_LABEL = {
  0: {"zh": "值是向量的形式", "en": "forms with vector values"},
  1: {"zh": "看法向量怎麼動", "en": "watch the normal vector"},
  2: {"zh": "Gauss 曲率", "en": "Gaussian curvature"},
  3: {"zh": "每一點的所有標架", "en": "all frames at every point"},
  4: {"zh": "(II.1)、(II.2)：標架的微分", "en": "(II.1), (II.2): differentiating the frame"},
  5: {"zh": "(II.3)、(II.4)：再 d 一次", "en": "(II.3), (II.4): apply d once more"},
  6: {"zh": "從形式讀出曲率", "en": "curvature read off from the forms"},
  7: {"zh": "(II.10)：對稱的矩陣", "en": "(II.10): a symmetric matrix"},
  8: {"zh": "第二基本形式", "en": "the second fundamental form"},
  9: {"zh": "同樣的度量，不同的彎法", "en": "one metric, two ways to bend"},
  10: {"zh": "五個形式，一個曲面", "en": "five forms, one surface"},
 }

 def _b0(self):
  V = SADDLE; T = lambda u, v: (u, v, 0.8 * u * v); k5 = [-1, -0.5, 0, 0.5, 1]; w = self._win([[iso(T(u, v), V) for u in (-1, 1) for v in (-1, 1)]], FIG[0], FIG[1], 3.0, 1.60)
  f = self._mesh(w, T, k5, k5, ACCENT_B, 1.3, view=V); p = T(0.2, 0.1); f += self._vec3(w, p, (0.7, 0, 0.056), ACCENT_A, 3.2, view=V) + self._vec3(w, p, (0, 0.7, 0.112), WARN, 3.2, view=V)
  return self._page(f, [("X   =   ( u , v , u v )", ACCENT_B), ("∂ X / ∂ u", ACCENT_A), ("∂ X / ∂ v", WARN)],
   ("三個普通的形式，排在一起", "three ordinary forms, side by side"),
   ("把曲面放在空間裡，位置 X 是值為向量的函數。它的 d 就是三個分量各自取 d，吃切向量，吐出空間裡的向量",
    "for a surface in space the position X is a function with vector values. Its d is taken in each component, and returns vectors in space",
    "外積、d、d d = 0 的規則全部照舊。兩個這樣的形式相乘，向量的部分用內積，記成 ( ω ∧ Ω )",
    "the rules for the wedge and for d are unchanged. To multiply two such forms, use the scalar product of the vector parts: ( ω ∧ Ω )"),
   rows=[("X   =   ( u , v , u v )", INK), ("d X   =   ( d u , d v , v d u + u d v )", ACCENT_A), ("d d X   =   ( 0 , 0 , d v ∧ d u + d u ∧ d v )   =   0", ACCENT_B)])

 def _b1(self):
  T = lambda u, v: (1.5 * math.sin(u), v, 1.5 * math.cos(u)); a = self._win([[iso(T(u, v)) for u in (-0.2, 1.2) for v in (-1, 1)] + [(0, 2.3)]], LX, FIG[1], 1.5, 1.35); f = self._mesh(a, T, [-0.2, 0.15, 0.5, 0.85, 1.2], [-1, 0, 1], DIM, 1.3)
  b = self._win([((-1.05, -1.05), (1.05, 1.05))], RX, FIG[1], 1.45, 1.3); f += self._ball(b, lats=(90,), lons=(90,), sw=1.0)
  for u, c in ((-0.2, ACCENT_A), (0.5, ACCENT_B), (1.2, WARN)):
   n = (math.sin(u), 0, math.cos(u)); f += self._vec3(a, T(u, 0), tuple(0.6 * q for q in n), c, 2.8) + self._vec3(b, (0, 0, 0), n, c, 2.8)
  f += [self._space(b, [(math.sin(u / 20), 0, math.cos(u / 20)) for u in range(-4, 25)], INK, 2.6)] + self._tags("φ ( M )", INK, "S ²", INK)
  return self._page(f, [("n   :   M   →   S ²", INK), ("‖ n ‖   =   1", DIM)],
   ("曲面越彎，n 走得越多", "the more it bends, the more n moves"),
   ("每一點有一個單位法向量 n，方向由定向決定。把它搬到原點，就得到從曲面到單位球面的映射",
    "at every point there is a unit normal n, its direction fixed by the orientation. Moved to the origin, it maps the surface to the unit sphere",
    "平面的 n 不會動。左圖的圓柱，n 只沿著一條弧走；球面的 n 走遍整個球面",
    "on a plane n never moves. On the cylinder in the picture it only runs along an arc, and on a sphere it covers the whole sphere"),
   grid=(("M", "n ( M )"), tab([("z   =   0", "∙"), ("x ² + y ²   =   r ²", "S ¹"), ("x ² + y ² + z ²   =   r ²", "S ²")])), w=2.3)

 def _b2(self):
  f = self._saddle(ACCENT_B); V = SADDLE; w = self._win([[iso((u, v, 0.8 * u * v), V) for u in (-1, 1) for v in (-1, 1)]], FIG[0], FIG[1], 3.0, 1.70); h = 0.25; T = lambda u, v: (u, v, 0.8 * u * v)
  f += [self._space(w, [T(*p) for p in ((-h, -h), (h, -h), (h, h), (-h, h), (-h, -h))], ACCENT_A, 3.2, V)]
  return self._page(f, [("z   =   x y", ACCENT_B), ("| x | , | y |   ≤   h", ACCENT_A)],
   ("最後一欄是比值，方塊縮小就是 K", "the ratio tends to K as the patch shrinks"),
   ("取一小塊曲面，看它的法向量在球面上掃過多少面積。兩個面積的比，就是 Gauss 曲率 K，有正負號",
    "take a small piece of the surface and see what area its normals sweep out on the sphere. The ratio, with its sign, is the curvature K",
    "平面和圓柱的 K 是零，半徑 r 的球面是 1 / r ²。馬鞍面的法向量轉向相反，所以 K 是負的",
    "K is 0 for planes and cylinders and 1 / r ² for a sphere of radius r. On a saddle the normals turn the other way round: K is negative"),
   grid=(("", "∫ Ω", "∫ n * Ω ₍ S ₎", ""), tab([("r  =  2 ,  θ  ≤  π / 3", "4 π", "π", "1 / 4"), ("x ² + y ²  =  1 ,  0  ≤  z  ≤  1", "2 π", "0", "0")]) + [((f"z  =  x y ,  h  =  {h}", ms(a, ".3f"), ms(b, ".3f"), ms(c, ".3f")), WARN) for h, a, b, c in R2]), xs=(1.75, 3.55, 4.60, 5.65), w=(2.1, 0.9, 1.1, 0.9))

 def _b3(self):
  w = self._fig(-1.5, -0.95, 1.5, 1.45); t = PI / 5; f = [self._path(w, [(-1.35, -0.85), (1.35, -0.85), (1.35, 1.35), (-1.35, 1.35), (-1.35, -0.85)], DIM, 1.4)]
  for v, c, s in (((1, 0), DIM, 2.2), ((0, 1), DIM, 2.2), ((math.cos(t), math.sin(t)), ACCENT_A, 3.2), ((-math.sin(t), math.cos(t)), ACCENT_B, 3.2)): f += self._vec(w, (0, 0), (1.1 * v[0], 1.1 * v[1]), c, s, 0.11)
  f += [self._arc(w, 0, t, WARN, 2.4, r=0.5), self._dot(self._pt(w, 0, 0), INK, 0.06)]
  return self._page(f, [("e ₁", ACCENT_A), ("e ₂", ACCENT_B), ("τ", WARN)],
   ("兩個座標選點，一個角度選標架", "two for the point, one for the angle"),
   ("標架：切平面上一組方向正確的單位正交基底。選定第一個向量，第二個就定了，所以每一點的標架排成一個圓",
    "a frame is an oriented orthonormal basis of a tangent plane. The first vector determines the second, so the frames at a point form a circle",
    "所有點的所有標架合起來，是三維的流形 F。書上定義時寫成所有的基底，少了單位正交這個條件",
    "all frames at all points form a manifold F of dimension three. The book's definition says bases and leaves out the word orthonormal"),
   grid=(("τ", "e ₁", "e ₂"), tab([("0", "f ₁", "f ₂"), ("π / 2", "f ₂", "− f ₁"), ("π", "− f ₁", "− f ₂"), ("τ", "cos τ f ₁ + sin τ f ₂", "− sin τ f ₁ + cos τ f ₂")], True)), xs=(1.05, 2.75, 5.00), w=(0.5, 1.8, 2.0))

 def _b4(self):
  w = self._win([((-1.3, -1.05), (1.3, 1.25))], FIG[0], FIG[1], 3.0, 1.70); f = self._ball(w, lats=(45, 90, 135), lons=(0, 45, 90, 135), sw=1.0)
  p, a, b, n = ball(1)(1.05, -0.05); f += self._vec3(w, p, tuple(0.55 * c for c in a), ACCENT_A, 3.2) + self._vec3(w, p, tuple(0.55 * c for c in b), ACCENT_B, 3.2) + self._vec3(w, p, tuple(0.5 * c for c in n), WARN, 3.2)
  return self._page(f, [("e ₁", ACCENT_A), ("e ₂", ACCENT_B), ("e ₃   =   n", WARN)],
   ("半徑都是 2，跟數值微分對過", "radius 2, checked numerically"),
   ("沿著曲面走，位置和標架都在變。把這些變化用標架自己來寫，係數就是一次形式：ω ₁、ω ₂，還有帶兩個指標的 ω",
    "moving over the surface, position and frame change. Written in the frame itself, the coefficients are 1-forms: ω ₁, ω ₂ and some with two indices",
    "標架一直是單位正交，所以兩個指標交換就變號，真正要記的只有五個形式",
    "since the frame stays orthonormal, swapping the two indices changes the sign, and only five forms have to be kept"),
   grid=(("", "S ²", "S ¹ × ℝ"), tab([("ω ₁", "2 d θ", "2 d φ"), ("ω ₂", "2 sin θ d φ", "d z"), ("ω ₁₂", "cos θ d φ", "0"), ("ω ₃₁", "d θ", "d φ"), ("ω ₃₂", "sin θ d φ", "0")])))

 def _b5(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("d X , d e ₁ , d e ₂ , d e ₃", INK), ("d d   =   0", WARN), ("d ω ₁ , d ω ₂ , d ω ₁₂", ACCENT_B)))] + self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM)
  return self._page(f, [("S ²   :   r   =   2", INK), ("ω ₂₁   =   − ω ₁₂", DIM), ("ω ₁₃   =   − ω ₃₁", DIM)],
   ("左右兩邊，在三個點算過", "both sides checked at three points"),
   ("位置和標架都是函數，d 兩次一定是零。把零拆成各個分量，就得到這些形式之間的關係",
    "position and frame are functions, so d applied twice gives zero. Split that zero into components and relations between the forms appear",
    "它們叫結構方程。右表用半徑 2 的球面驗算，每一列的中間和右邊都相等",
    "they are the structure equations. The table checks them on a sphere of radius 2: middle and right agree in every row"),
   grid=(("", "", "S ²"), tab([("d ω ₁", "ω ₂ ∧ ω ₂₁", "0"), ("d ω ₂", "ω ₁ ∧ ω ₁₂", "2 cos θ d θ ∧ d φ"), ("d ω ₁₂", "ω ₁₃ ∧ ω ₃₂", "− sin θ d θ ∧ d φ")])), xs=(1.45, 2.85, 4.85), w=(0.9, 1.3, 2.3))

 def _b6(self):
  a, b = self._two(((-0.2, -0.3), (2.4, 2.3)), ((-0.2, -0.3), (2.4, 2.3)), 1.35); f = []
  for w, k, c in ((a, 2, ACCENT_B), (b, 1, ACCENT_A)):
   e, g = (0.95 * k, 0.1 * k), (0.15 * k, 0.9 * k); f += self._vec(w, (0, 0), e, c, 3) + self._vec(w, (0, 0), g, c, 3) + [self._path(w, [e, (e[0] + g[0], e[1] + g[1]), g], DIM, 1.5)]
  f += self._tags("M", ACCENT_B, "S ²", ACCENT_A)
  return self._page(f, [("ω ₁ ∧ ω ₂", ACCENT_B), ("ω ₃₁ ∧ ω ₃₂", ACCENT_A)],
   ("兩個面積的比，就是 K", "the ratio of the two areas is K"),
   ("ω ₁、ω ₂ 是位移在標架上的分量，所以外積是曲面的面積。ω ₃₁、ω ₃₂ 是法向量的位移，外積是球面上的面積",
    "ω ₁ and ω ₂ are the components of a displacement, so their wedge is area on the surface. ω ₃₁ and ω ₃₂ do the same for the normal",
    "第二個是第一個的 K 倍。圓柱往 z 方向走，法向量不動，所以 K 是零",
    "the second is K times the first. Along z on a cylinder the normal does not move, so there K is zero"),
   grid=(("", "ω ₁ ∧ ω ₂", "ω ₃₁ ∧ ω ₃₂", "K"), tab([("S ² , r = 1", "sin θ d θ ∧ d φ", "sin θ d θ ∧ d φ", "1"), ("S ² , r = 2", "4 sin θ d θ ∧ d φ", "sin θ d θ ∧ d φ", "1 / 4"), ("S ¹ × ℝ , r = 2", "2 d φ ∧ d z", "0", "0")])), xs=(1.30, 3.00, 4.75, 5.90), w=(1.25, 1.55, 1.45, 0.5))

 def _b7(self):
  V = (math.radians(35), math.radians(28)); f = []
  for cx, G, c in ((LX, lambda u, v: (u, v, 0.45 * (u * u + v * v)), ACCENT_B), (RX, lambda u, v: (u, v, 0.45 * (u * u - v * v)), WARN)):
   K = [-0.8, -0.4, 0, 0.4, 0.8]; w = self._win([[iso(G(u, v), V) for u in (-0.8, 0, 0.8) for v in (-0.8, 0, 0.8)]], cx, FIG[1], 1.45, 1.25); f += self._mesh(w, G, K, K, c, 1.3, view=V)
  f += self._tags("K   >   0", ACCENT_B, "K   <   0", WARN)
  return self._page(f, [("K   =   a c − b ²", INK), ("b   =   b ′", DIM)],
   ("都在原點，法向量朝上", "all at the origin, normal upward"),
   ("法向量的變化是切平面上的線性變換，寫成矩陣，四個數是 a、b、b ′、c，行列式就是 K",
    "the change of the normal is a linear map of the tangent plane. Its matrix has entries a, b, b ′ and c, and its determinant is K",
    "把 (II.10) 代進 (II.5)，就得到 b = b ′，矩陣是對稱的。碗和馬鞍，差別就在行列式的正負",
    "putting (II.10) into (II.5) gives b = b ′: the matrix is symmetric. Bowls and saddles differ by the sign of the determinant"),
   grid=(("z", "a", "b", "c", "K"), [((s, I(a), I(b), I(c), I(k)), WARN if k < 0 else ACCENT_B) for s, a, b, c, k in R7]), xs=(1.65, 3.15, 4.00, 4.85, 5.70), w=(1.7, 0.7, 0.7, 0.7, 0.7))

 def _b8(self):
  V = SADDLE; T = lambda u, v: (u, v, 0.8 * u * v); k5 = [-1, -0.5, 0, 0.5, 1]; w = self._win([[iso(T(u, v), V) for u in (-1, 1) for v in (-1, 1)]], FIG[0], FIG[1], 3.0, 1.70); f = self._mesh(w, T, k5, k5, DIM, 1.0, view=V)
  f += [self._space(w, [T(k / 20, k / 20) for k in range(-20, 21)], ACCENT_A, 3.4, V), self._space(w, [T(k / 20, -k / 20) for k in range(-20, 21)], WARN, 3.4, V), self._dot(self._pt(w, *iso((0, 0, 0), V)), INK, 0.06)]
  return self._page(f, [("π / 4", ACCENT_A), ("3 π / 4", WARN), ("λ ₁   =   1 ,   λ ₂   =   − 1", INK)],
   ("負的代表往 n 的方向彎", "negative means bending toward n"),
   ("第二基本形式：往方向 ζ 走，看曲面往法向量彎多少。對稱矩陣的兩個特徵值，就是最大和最小的彎度",
    "the second fundamental form II ( ζ ) tells how much the surface bends in direction ζ. Its extreme values are the two eigenvalues",
    "兩個特徵方向互相垂直，叫主曲率方向。這些性質在書上是習題，這裡只用例子看，沒有證明",
    "the two eigenvectors are perpendicular and give the principal directions. In the book this is an exercise: we only look at examples"),
   grid=(("", "z  =  x y", "z  =  x ² / 2", "z  =  ( x ² + y ² ) / 2"), tab([(s, *[ms(c, ".1f") for c in r]) for s, r in zip(("0", "π / 4", "π / 2", "3 π / 4"), R8)])), xs=(1.15, 2.35, 3.75, 5.35), w=(0.7, 1.1, 1.3, 1.6))

 def _b9(self):
  a = self._win([[iso((u, v, 0)) for u in (-1, 1) for v in (-1, 1)]], LX, FIG[1], 1.5, 1.2); T = lambda u, v: (0.75 * math.sin(u / 0.75), v, -0.75 * math.cos(u / 0.75)); b = self._win([[iso(T(u, v)) for u in (-1, 0, 1) for v in (-1, 1)]], RX, FIG[1], 1.45, 1.3); K = [-1, -0.5, 0, 0.5, 1]
  f = self._mesh(a, lambda u, v: (u, v, 0), K, K, ACCENT_B, 1.5) + self._mesh(b, T, K, K, ACCENT_A, 1.5)
  return self._page(f, [("ℝ ²", ACCENT_B), ("S ¹ × ℝ", ACCENT_A)],
   ("度量相同，K 也相同", "same metric, and the same K"),
   ("一張紙捲成圓柱，上面的長度都沒變，但是彎法不同，所以第二基本形式不同",
    "roll a sheet of paper into a cylinder: lengths on it do not change, but it bends differently, so the second fundamental form differs",
    "度量和第二基本形式都相同的兩個曲面，只差一個剛體運動。書上說了這件事，但沒有證明",
    "two surfaces with the same metric and the same second form differ by a rigid motion. The book states this without giving a proof"),
   grid=(("", "‖ ζ ‖ ²", "II ( ζ )", "K"), tab([("ℝ ²", "d u ² + d v ²", "0", "0"), ("S ¹ × ℝ", "d u ² + d v ²", "d u ²", "0"), ("S ²", "d θ ² + sin ² θ d φ ²", "d θ ² + sin ² θ d φ ²", "1")])), xs=(1.15, 2.70, 4.70, 5.90), w=(0.8, 1.65, 1.65, 0.4))

 def _b10(self):
  f = [self._sbox(FIG[0] - 0.95, 0.5, "ω ₁ , ω ₂", ACCENT_B, 1.2), self._sbox(FIG[0] + 0.95, 0.5, "ω ₃₁ , ω ₃₂", ACCENT_A, 1.2), self._sbox(FIG[0], -0.5, "ω ₁₂", WARN, 1.0)]
  f += self._arrow((FIG[0] - 0.80, 0.24), (FIG[0] - 0.25, -0.24), DIM) + self._arrow((FIG[0] + 0.80, 0.24), (FIG[0] + 0.25, -0.24), DIM)
  return self._page(f, [("X", ACCENT_B), ("n", ACCENT_A), ("?", WARN)],
   ("還有一個形式沒有解釋", "one form is still unexplained"),
   ("整理一下：曲面怎麼彎，看法向量。標架的微分給出五個形式，其中四個量位移和法向量的變化",
    "to sum up: the normal shows how a surface bends. Differentiating the frame gives five forms, four of which measure displacement and normal",
    "剩下的 ω ₁₂ 量標架自己轉了多少。下一集會看到，它只跟度量有關，曲率也是",
    "the remaining one, ω ₁₂, measures how the frame itself turns. Next we see that it depends on the metric only, and so does K"),
   rows=[("ω ₁ ∧ ω ₂   :   ∫ Ω", ACCENT_B), ("ω ₃₁ ∧ ω ₃₂   =   K ω ₁ ∧ ω ₂", ACCENT_A), ("d ω ₁₂   =   − K ω ₁ ∧ ω ₂", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE134ZH, AdvCalcE134EN = make(AdvCalcE134Base, "134", prefix="AdvCalcE")

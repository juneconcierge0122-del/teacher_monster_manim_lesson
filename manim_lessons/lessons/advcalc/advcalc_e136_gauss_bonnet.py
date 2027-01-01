"""advcalc E136 -- chapter 11, appendix II, last part (book pp. 470 bottom - 473).

Stokes' theorem for w12, (II.12); the index of a vector field at a zero; the sum
of the indices is the total curvature over 2 pi, (II.13); spheres, tori, and the
Euler characteristic.

Ours: every field, surface and number. Exercises II.11 - II.20 are not solved:
the statements of II.17 and II.19 are quoted and shown on examples only.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX
from manim_lessons.lessons.advcalc.forms import integ
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.space import SpaceArt, VIEW, iso, sph
from manim_lessons.lessons.advcalc.surf import ball, conn, curv, dot
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))
mulv = lambda k, a: tuple(k * p for p in a)

# ── beat 0: (II.12) on zones a <= theta <= b of the unit sphere ─────
W12 = conn(ball(1))["12"]; R0 = []
for sa, a, sb, b in (("π / 6", PI / 6, "π / 3", PI / 3), ("π / 3", PI / 3, "π / 2", PI / 2), ("π / 3", PI / 3, "2 π / 3", 2 * PI / 3)):
 # boundary with the zone on the left: theta = b runs with phi, theta = a against it
 rim = integ(lambda p: W12(b, p)[1] - W12(a, p)[1], 0, 2 * PI, 20); ins = integ(lambda t: curv(lambda x, y: sph(x, y), (t, 0.3))[1], a, b, 100) * 2 * PI
 assert abs(rim + ins) < 1e-4 and abs(ins - 2 * PI * (math.cos(a) - math.cos(b))) < 1e-4; R0.append((sa, sb, rim, -ins))

# ── beat 1: indices of plane fields, by following the angle ─────────
def wind(X, r=1.0, n=720):
 s, last = 0.0, None
 for k in range(n + 1):
  t = 2 * PI * k / n; u, v = X((r * math.cos(t), r * math.sin(t))); a = math.atan2(v, u)
  if last is not None: s += (a - last + PI) % (2 * PI) - PI
  last = a
 return round(s / 2 / PI, 6)
FD = [("( x , y )", lambda p: (p[0], p[1]), 1), ("( − y , x )", lambda p: (-p[1], p[0]), 1), ("( x , − y )", lambda p: (p[0], -p[1]), -1), ("( x ² − y ² , 2 x y )", lambda p: (p[0] ** 2 - p[1] ** 2, 2 * p[0] * p[1]), 2)]
assert all(wind(X) == k for _, X, k in FD)

# ── beat 3: w12 on small circles round the pole, field along the meridians
R3_ = []
for r in (0.5, 0.1, 0.01):
 v = integ(lambda p: W12(r, p)[1], 0, 2 * PI, 20); assert abs(v - 2 * PI * math.cos(r)) < 1e-4; R3_.append((r, v, v / 2 / PI))

# ── beat 5: fields on the sphere; zeros found by hand, indices computed
def local(X, q, r=1e-3):
 """The index at q: components of X in an orthonormal basis of the tangent plane at q, round a small circle."""
 a = (0.0, 0.0, 1.0) if abs(q[2]) < 0.9 else (1.0, 0.0, 0.0); c = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]); nn = lambda u: mulv(1 / math.sqrt(dot(u, u)), u)
 e = nn(c(a, q)); g = c(q, e)
 def Y(p):
  x = nn(tuple(q[i] + p[0] * e[i] + p[1] * g[i] for i in range(3))); w = X(x); return dot(w, e), dot(w, g)
 return wind(Y, r)
grad = lambda G: (lambda x: tuple(a - dot(G(x), x) * b for a, b in zip(G(x), x)))     # tangential part
H2 = math.sqrt(0.5); N_, S_ = (0.0, 0.0, 1.0), (0.0, 0.0, -1.0)
SPH = [("( − y , x , 0 )", lambda x: (-x[1], x[0], 0.0), [N_, S_]), ("grad z", grad(lambda x: (0.0, 0.0, 1.0)), [N_, S_]),
       ("grad ( x y )", grad(lambda x: (x[1], x[0], 0.0)), [(H2, H2, 0.0), (-H2, -H2, 0.0), (H2, -H2, 0.0), (-H2, H2, 0.0), N_, S_])]
IND = [[int(local(X, q)) for q in Z] for _, X, Z in SPH]; assert IND == [[1, 1], [1, 1], [1, 1, 1, 1, -1, -1]] and all(math.sqrt(dot(X(q), X(q))) < 1e-9 for _, X, Z in SPH for q in Z)
for _, X, Z in SPH:      # and no other zeros on a grid
 for i in range(1, 40):
  for j in range(80):
   x = sph(PI * i / 40, 2 * PI * j / 80)
   assert math.sqrt(dot(X(x), X(x))) > 1e-3 or min(math.dist(x, q) for q in Z) < 0.1

# ── beat 6: ellipsoids x^2 + y^2 + z^2 / c^2 = 1, total curvature ───
R6 = []
for s, c in (("1 / 2", 0.5), ("1", 1.0), ("2", 2.0), ("4", 4.0)):
 E = lambda t, p: (math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), c * math.cos(t)); k = lambda t: curv(E, (t, 0.4)); e = 1e-3
 area, tot = (2 * PI * integ(lambda t: k(t)[i], e, PI - e, 2000) for i in (0, 1)); g = k(PI / 2); assert abs(tot / 4 / PI - 1) < 1e-3; R6.append((s, area, g[1] / g[0], tot / 4 / PI))
assert abs(R6[1][1] - 4 * PI) < 1e-3

# ── beat 7: a torus ( 3 + cos s ) ───────────────────────────────────
T = lambda s, p: ((3 + math.cos(s)) * math.cos(p), (3 + math.cos(s)) * math.sin(p), math.sin(s)); KT = lambda s: curv(T, (s, 0.3))
sg = 1 if KT(0.0)[1] > 0 else -1; OUT, INN = (2 * PI * integ(lambda s: KT(s)[1], a, b, 400) for a, b in ((-PI / 2, PI / 2), (PI / 2, 3 * PI / 2)))
assert near((OUT, INN), (4 * PI, -4 * PI), 1e-2)

# ── beat 8: geodesic triangles with corners N and two equator points ─
R8 = [("ℝ ²", "π", "0"), ("π / 2 , π / 2 , π / 2", "3 π / 2", "π / 2"), ("π / 2 , π / 2 , π / 3", "4 π / 3", "π / 3"), ("π / 2 , π / 2 , π", "2 π", "π")]
for b in (PI / 2, PI / 3, PI): assert abs(integ(lambda t: math.sin(t) * b, 0, PI / 2, 200) - (PI + b - PI)) < 1e-4

# ── beat 9: cells ───────────────────────────────────────────────────
CELLS = [("4 · 3", 4, 6, 4), ("6 · 4", 6, 12, 8), ("20 · 3", 20, 30, 12), ("T ²", 9, 18, 9)]; assert [f - e + v for _, f, e, v in CELLS] == [2, 2, 2, 0]
I = lambda v: str(v).replace("-", "− ")


class AdvCalcE136Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 136

 MODE_LABEL = {
  0: {"zh": "(II.12)：用 Stokes 定理", "en": "(II.12): use Stokes' theorem"},
  1: {"zh": "零點的指數", "en": "the index at a zero"},
  2: {"zh": "用向量場選標架", "en": "a frame from a vector field"},
  3: {"zh": "繞著零點的小圈", "en": "small circles round a zero"},
  4: {"zh": "(II.13)：兩邊都不能動", "en": "(II.13): neither side can move"},
  5: {"zh": "球面：加起來是 2", "en": "the sphere: always 2"},
  6: {"zh": "球壓扁、拉長，都一樣", "en": "squash it, stretch it"},
  7: {"zh": "甜甜圈：加起來是 0", "en": "the torus: always 0"},
  8: {"zh": "三角形的角度", "en": "the angles of a triangle"},
  9: {"zh": "Euler 示性數", "en": "the Euler characteristic"},
  10: {"zh": "第 11 章結束", "en": "the end of chapter 11"},
 }

 def _b0(self):
  w = self._win([((-1.3, -1.2), (1.3, 1.3))], FIG[0], FIG[1], 3.0, 1.70); f = self._ball(w, lats=(), lons=(0, 45, 90, 135), sw=0.9)
  for T, c in ((PI / 3, WARN), (2 * PI / 3, ACCENT_A)):
   f += self._split(w, [sph(T, 2 * PI * j / 72) for j in range(73)], c, 3)
   for p in (0.1, 1.1): d = -1 if T < 1.5 else 1; f += self._vec3(w, sph(T, p), mulv(0.24 * d, (-math.sin(p), math.cos(p), 0.0)), c, 3, 0.11)
  return self._page(f, [("θ   =   a", WARN), ("θ   =   b", ACCENT_A), ("D   :   a   ≤   θ   ≤   b", DIM)],
   ("邊界和裡面，分開算", "boundary and inside, separately"),
   ("上一集有 d ω ₁₂ = − K Ω。在區域 D 上選一組標架 ψ，把它拉回 D，Stokes 定理就給出這條式子",
    "last time we had d ω ₁₂ = − K Ω. Choose a frame ψ over a region D and pull this back: Stokes' theorem gives the formula",
    "右表在單位球面的環帶上驗算，標架取經線和緯線的方向。環帶不包含兩極，那裡標架沒有定義",
    "the table checks it on zones of the unit sphere, with the frame along meridians and circles. The poles are left out: no frame there"),
   grid=(("a", "b", "∫ ₍ ∂D ₎ ψ * ω ₁₂", "− ∫ ₍ D ₎ K Ω"), tab([(a, b, ms(r, ".4f"), ms(i, ".4f")) for a, b, r, i in R0])), xs=(1.20, 2.35, 3.90, 5.55), w=(0.9, 0.9, 1.5, 1.4))

 def _b1(self):
  f = []
  for (s, X, k), (cx, cy), c in zip(FD, ((LX, 0.46), (RX, 0.46), (LX, -0.52), (RX, -0.52)), (ACCENT_A, ACCENT_B, WARN, INK)):
   w = self._win([((-1.45, -1.45), (1.45, 1.45))], cx, cy, 1.3, 0.90); f += [self._dot(self._pt(w, 0, 0), INK, 0.035)]
   for j in range(8):
    t = PI / 4 * j; p = (math.cos(t), math.sin(t)); v = X(p); q = math.hypot(*v); f += self._vec(w, (p[0] - 0.26 * v[0] / q, p[1] - 0.26 * v[1] / q), mulv(0.52 / q, v), c, 2.2, 0.06)
  return self._page(f, [("1", ACCENT_A), ("1", ACCENT_B), ("− 1", WARN), ("2", INK)],
   ("箭頭跟著你轉了幾圈", "how often the arrow turns with you"),
   ("向量場在某一點是零。繞著那一點逆時針走一圈，數箭頭轉了幾圈，就是這個零點的指數，順時針算負的",
    "let a vector field be zero at a point. Walk once round it anticlockwise and count the turns of the arrow: that is the index of the zero",
    "從中心散開、繞著轉，都是 1。像馬鞍那樣一進一出，是 − 1。左圖依序是右表的四個場",
    "flowing out and circling both give 1. A saddle, in one way and out the other, gives − 1. The pictures follow the order of the table"),
   grid=(("X", "N"), [((s, I(k)), c) for (s, _, k), c in zip(FD, (ACCENT_A, ACCENT_B, WARN, INK))]), w=2.2)

 def _b2(self):
  w = self._fig(-2.0, -1.15, 2.0, 1.15); f = [self._path(w, [(1.9 * math.cos(2 * PI * k / 80), 1.1 * math.sin(2 * PI * k / 80)) for k in range(81)], DIM, 1.6)]
  for c, X in (((-0.95, 0.05), lambda u, v: (u, v)), ((0.95, 0.0), lambda u, v: (u, -v))):
   f += [self._arc(w, 0, 2 * PI, WARN, 2.6, r=0.28, c=c), self._dot(self._pt(w, *c), INK, 0.05)]
   for k in range(8):
    t = PI / 4 * k; u, v = math.cos(t), math.sin(t); a, b = X(u, v); f += self._vec(w, (c[0] + 0.48 * u - 0.1 * a, c[1] + 0.48 * v - 0.1 * b), (0.26 * a, 0.26 * b), ACCENT_B, 2.0, 0.07)
  return self._page(f, [("f ₁", ACCENT_B), ("∂ U ₍ i ₎", WARN), ("D   =   M − ∪ U ₍ i ₎", INK)],
   ("挖掉零點，剩下都有標架", "cut out the zeros, keep the frame"),
   ("在緊緻的定向曲面 M 上取一個向量場 Y，只有有限個零點。其他地方把它除以長度，就得到標架的第一個向量",
    "on a compact oriented surface M take a field Y with finitely many zeros. Elsewhere, divide it by its length: this gives the first frame vector",
    "在每個零點周圍挖掉一個小圓盤，剩下的 D 就能用 (II.12)。它的邊界，只有這些小圓圈",
    "cut a small disc out round each zero, and (II.12) applies to what remains. The boundary of D consists of the small circles only"),
   rows=[("f ₁   =   Y / ‖ Y ‖", ACCENT_B), ("∂ D   =   − Σ ∂ U ₍ i ₎", WARN), ("Σ ∫ ₍ ∂Uᵢ ₎ ψ * ω ₁₂   =   ∫ ₍ D ₎ K Ω", INK)])

 def _b3(self):
  w = self._fig(-1.35, -1.25, 1.35, 1.25); f = [self._dot(self._pt(w, 0, 0), INK, 0.06)]
  for r, c in ((1.0, ACCENT_B), (0.6, ACCENT_A), (0.28, WARN)): f += [self._arc(w, 0, 2 * PI, c, 2.4, r=r)]
  for k in range(8): t = PI / 4 * k + PI / 8; f += self._vec(w, (1.0 * math.cos(t), 1.0 * math.sin(t)), (0.26 * math.cos(t), 0.26 * math.sin(t)), DIM, 2.2, 0.08)
  return self._page(f, [("Y", DIM), ("r   →   0", WARN)],
   ("最後一欄趨近指數 1", "the last column tends to the index, 1"),
   ("在零點附近選一組正常的標架，ω ₁₂ 就是 d τ 加上一個有界的形式。圈越小，第二項消失，只剩 τ 轉的總角度",
    "near the zero use an ordinary frame: ω ₁₂ is d τ plus a bounded form. On small circles the second part fades, and the total turn of τ is left",
    "右表是球面的北極，向量場沿著經線。小圈半徑 r，積分除以 2 π，趨近這個零點的指數",
    "the table is at the north pole of the sphere, with the field along the meridians, on circles of radius r. Divided by 2 π it tends to the index"),
   grid=(("r", "∫ ψ * ω ₁₂", "∫ ψ * ω ₁₂ / 2 π"), tab([(str(r), ms(v, ".5f"), ms(q, ".5f")) for r, v, q in R3_])), xs=(1.35, 3.25, 5.30), w=1.7)

 def _b4(self):
  f = [self._sbox(FIG[0] - 0.95, 0.45, "Σ N", ACCENT_B, 1.2), self._sbox(FIG[0] + 0.95, 0.45, "∫ K d A", ACCENT_A, 1.2), self._sbox(FIG[0], -0.5, "2 π Σ N   =   ∫ K d A", INK, 2.6)] + self._arrow((FIG[0] - 0.80, 0.19), (FIG[0] - 0.45, -0.24), DIM) + self._arrow((FIG[0] + 0.80, 0.19), (FIG[0] + 0.45, -0.24), DIM)
  return self._page(f, [("N   :   Y", ACCENT_B), ("K   :   ‖ ζ ‖ ²", ACCENT_A)],
   ("左邊是整數，右邊是積分", "a whole number, and an integral"),
   ("把圈縮到零，就得到 (II.13)：所有零點的指數加起來，等於曲率的總積分除以 2 π",
    "let the circles shrink and we have (II.13): the indices of all zeros add up to the total curvature divided by 2 π",
    "左邊跟度量無關，右邊跟向量場無關。所以兩邊都只由曲面本身決定，而且一定是整數",
    "the left side does not involve the metric, and the right side not the field. So both depend on the surface alone, and it is a whole number"),
   rows=[("Y , Y ′   :   Σ N   =   Σ N ′", ACCENT_B), ("K , K ′   :   ∫ K d A   =   ∫ K ′ d A ′", ACCENT_A), ("∫ K d A / 2 π   ∈   ℤ", INK)])

 def _b5(self):
  w = self._win([((-1.3, -1.2), (1.3, 1.3))], FIG[0], FIG[1], 3.0, 1.70); f = self._ball(w, lats=(90,), lons=(), sw=0.9); X = SPH[2][1]
  for i in range(1, 8):
   for j in range(14):
    x = sph(PI * i / 8, 2 * PI * (j + 0.5 * (i % 2)) / 14); v = X(x); q = math.sqrt(dot(v, v))
    if dot(x, VIEW) > 0.22 and q > 0.12: f += self._vec3(w, x, mulv(0.24, v), ACCENT_B, 2.0, 0.06)
  for q, k in zip(SPH[2][2], IND[2]):
   if dot(q, VIEW) > 0: f += [self._dot(self._pt(w, *iso(q)), ACCENT_A if k > 0 else WARN, 0.07)]
  return self._page(f, [("grad ( x y )", ACCENT_B), ("1", ACCENT_A), ("− 1", WARN)],
   ("不可能處處不是零", "it must vanish somewhere"),
   ("球面上，沿著經線的向量場只在兩極是零，指數都是 1，總和是 2。所以任何向量場的總和都是 2",
    "on the sphere the field along the meridians vanishes at the poles only, with index 1 each. So the sum is 2 for every vector field",
    "總和不是零，就一定有零點：球面上沒有處處不為零的向量場。左圖是第三個例子，看得到的零點塗成圓點",
    "the sum is not zero, so there must be a zero: no field on the sphere is nowhere zero. The picture shows the third field and its visible zeros"),
   grid=(("Y", "N", "Σ"), tab([(s, " , ".join(I(k) for k in r), str(sum(r))) for (s, _, _), r in zip(SPH, IND)])), xs=(1.55, 3.85, 5.75), w=(1.6, 2.3, 0.6))

 def _b6(self):
  f = []
  for cx, c, col in ((LX, 0.5, ACCENT_B), (RX, 2.0, ACCENT_A)):
   E = lambda t, p: (math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), c * math.cos(t)); L = [[iso(E(PI * i / 12, 2 * PI * j / 24)) for i in range(13) for j in range(24)]]; w = self._win(L, cx, FIG[1], 1.4, 1.5 if c > 1 else 1.1)
   f += [self._space(w, [E(PI * i / 6, 2 * PI * j / 48) for j in range(49)], col, 1.3) for i in range(1, 6)] + [self._space(w, [E(2 * PI * i / 48, PI * j / 4) for i in range(49)], col, 1.3) for j in range(4)]
  return self._page(f, [("c   =   1 / 2", ACCENT_B), ("c   =   2", ACCENT_A), ("x ² + y ² + z ² / c ²   =   1", INK)],
   ("前兩欄在變，最後一欄不動", "two columns vary, the last does not"),
   ("反過來看右邊：不管在球面上放什麼度量，曲率的總積分都是 4 π。這裡換四個橢球來試",
    "now the other side: whatever metric the sphere carries, the total curvature is 4 π. Here we try four ellipsoids",
    "面積不同，每一點的曲率也不同，總和卻不變。A 是面積，K 取在赤道上，最後一欄是積分出來的",
    "the area A changes, and so does the curvature, here K on the equator. The total, integrated numerically, stays the same"),
   grid=(("c", "A", "K", "∫ K d A / 4 π"), tab([(s, ms(a, ".3f"), ms(k, ".3f"), ms(t, ".3f")) for s, a, k, t in R6])), xs=(1.15, 2.60, 4.00, 5.50), w=(0.8, 1.2, 1.2, 1.6))

 def _b7(self):
  V = (math.radians(35), math.radians(42)); w = self._win([[iso(T(2 * PI * i / 12, 2 * PI * j / 24), V) for i in range(12) for j in range(24)]], FIG[0], FIG[1], 3.1, 1.70); f = []
  for i in range(8): s = 2 * PI * (i + 0.5) / 8; f += [self._space(w, [T(s, 2 * PI * j / 60) for j in range(61)], ACCENT_A if math.cos(s) > 0 else WARN, 1.5, V)]
  for j in range(16): f += [self._space(w, [T(-PI / 2 + PI * i / 16, 2 * PI * j / 16) for i in range(17)], ACCENT_A, 1.0, V), self._space(w, [T(PI / 2 + PI * i / 16, 2 * PI * j / 16) for i in range(17)], WARN, 1.0, V)]
  return self._page(f, [("K   >   0", ACCENT_A), ("K   <   0", WARN)],
   ("外側和內側抵銷", "outside and inside cancel"),
   ("甜甜圈上有處處不為零的向量場，例如沿著大圈走。沒有零點，所以總和是零，曲率的總積分也是零",
    "the torus has a field that vanishes nowhere, for example the one going round the long way. So the sum is 0, and so is the total curvature",
    "外側的曲率是正的，內側是負的。換別的度量，兩邊的量會變，但是總和永遠是零",
    "curvature is positive on the outside and negative on the inside. In another metric the two parts change, yet they always cancel"),
   grid=(("", "∫ K d A", "∫ K d A / π"), [(("K   >   0", ms(OUT, ".3f"), ms(OUT / PI, ".3f")), ACCENT_A), (("K   <   0", ms(INN, ".3f"), ms(INN / PI, ".3f")), WARN), (("T ²", "0", "0"), INK)]), xs=(1.45, 3.35, 5.25), w=1.6)

 def _b8(self):
  w = self._win([((-1.3, -1.2), (1.3, 1.3))], FIG[0], FIG[1], 3.0, 1.70); f = self._ball(w, lats=(90,), lons=(), sw=0.9); a, b = -0.15, PI / 2 - 0.15
  f += [self._space(w, [sph(PI / 2 * k / 30, p) for k in range(31)], ACCENT_A, 3.2) for p in (a, b)] + [self._space(w, [sph(PI / 2, a + (b - a) * k / 30) for k in range(31)], ACCENT_A, 3.2)]
  f += [self._space(w, [sph(PI / 2 * k / 30, a + (b - a) * j / 5) for k in range(31)], DIM, 1.0) for j in range(1, 5)]
  return self._page(f, [("D", ACCENT_A), ("α + β + γ − π   =   ∫ ₍ D ₎ K Ω", INK)],
   ("多出來的角度，就是曲率", "the extra angle is the curvature"),
   ("把 (II.12) 用在三邊都是測地線的三角形：三個內角加起來，比 π 多出來的部分，等於裡面曲率的積分",
    "apply (II.12) to a triangle with geodesic sides: its angles add up to π plus the integral of the curvature inside",
    "平面上剛好是 π。球面上，三個直角的三角形佔八分之一個球面。書上把證明放在習題，這裡只看例子",
    "in the plane the sum is exactly π. On the sphere, three right angles enclose one eighth of it. The proof is an exercise: here are examples only"),
   grid=(("α , β , γ", "α + β + γ", "∫ K Ω"), tab(R8)), xs=(1.85, 4.05, 5.60), w=(2.2, 1.3, 1.1))

 def _b9(self):
  V = (math.radians(28), math.radians(22)); f = []
  a = self._win([((-1.5, -1.5), (1.5, 1.5))], LX, FIG[1], 1.5, 1.35); P = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; eye = (math.cos(V[1]) * math.cos(V[0]), math.cos(V[1]) * math.sin(V[0]), math.sin(V[1]))
  hid = (-1, -1, -1)
  for i in range(8):
   for j in range(i):
    if sum(u != v for u, v in zip(P[i], P[j])) == 1: f += [self._space(a, [mulv(0.8, P[i]), mulv(0.8, P[j])], DIM if hid in (P[i], P[j]) else ACCENT_B, 1.2 if hid in (P[i], P[j]) else 2.6, V)]
  b = self._win([((-0.1, -0.1), (3.1, 3.1))], RX, FIG[1], 1.35, 1.2); f += [self._seg(b, (0, k), (3, k), ACCENT_A, 2.2) for k in range(4)] + [self._seg(b, (k, 0), (k, 3), ACCENT_A, 2.2) for k in range(4)] + self._tags("6 · 4", ACCENT_B, "T ²", ACCENT_A)
  return self._page(f, [("f", INK), ("e", INK), ("v", INK), ("χ   =   f − e + v", ACCENT_A)],
   ("球面都是 2，甜甜圈是 0", "2 for a sphere, 0 for a torus"),
   ("把曲面切成多邊形，面數減邊數加頂點數，得到的還是同一個整數，叫 Euler 示性數",
    "cut the surface into polygons: faces minus edges plus vertices gives the same whole number once more, the Euler characteristic",
    "右圖的對邊黏起來，就是甜甜圈。書上 473 頁 f − e + v 等於 ∫ K Ω，右邊少除了 2 π。證明也在習題裡",
    "glue opposite sides of the right-hand square to get a torus. Page 473 leaves out the factor 1 / 2 π. The proof, too, is an exercise"),
   grid=(("", "f", "e", "v", "χ"), tab([(s, *map(str, (x, y, z, x - y + z))) for s, x, y, z in CELLS])), xs=(1.35, 2.60, 3.65, 4.70, 5.75), w=0.9)

 def _b10(self):
  f = [self._sbox(FIG[0], 0.72, "χ ( M )", INK, 1.3, 0.42)] + [self._sbox(FIG[0] + 1.15 * (k - 1), -0.55, s, c, 1.05, 0.42, 14) for k, (s, c) in enumerate((("Σ N", ACCENT_B), ("∫ K d A", ACCENT_A), ("f − e + v", WARN)))]
  f += self._arrow((FIG[0] - 0.35, 0.46), (FIG[0] - 1.0, -0.28), DIM) + self._arrow((FIG[0], 0.46), (FIG[0], -0.28), DIM) + self._arrow((FIG[0] + 0.35, 0.46), (FIG[0] + 1.0, -0.28), DIM)
  return self._page(f, [("Y", ACCENT_B), ("K", ACCENT_A), ("f , e , v", WARN)],
   ("三種算法，同一個整數", "three counts, one whole number"),
   ("整理一下：向量場的零點、曲率的積分、切成幾塊，三種算法給出同一個整數，工具只有 Stokes 定理",
    "to sum up: zeros of a field, the integral of the curvature, and cutting into cells all give one whole number, and the tool is Stokes' theorem",
    "第 11 章到這裡結束。下一章把這些形式用在 n 維空間的位勢論，第一個主角是立體角",
    "this ends chapter 11. The next chapter uses forms for potential theory in space of dimension n, and it starts with the solid angle"),
   rows=[("S ²   :   χ   =   2", ACCENT_A), ("T ²   :   χ   =   0", ACCENT_B), ("∫ K d A   =   2 π χ", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE136ZH, AdvCalcE136EN = make(AdvCalcE136Base, "136", prefix="AdvCalcE")

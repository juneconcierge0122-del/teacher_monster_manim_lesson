"""advcalc E126 -- chapter 10, section 7 (book pp. 424 middle - 427).

Domains with almost regular boundary, Theorem 7.1, (7.1), and domains that are
handled by cutting.

Ours: the square, the cube, the triangles, the quadrilateral, the reason why a
reflex angle cannot be straightened, and every number. Two slips in the book are
named on screen: page 424 has the faces in R^(n-1), which should be R^n, and
page 426 loses the minus sign in both integrals of case (iv). Exercises
7.1 - 7.5 (pages 427 - 428) are not solved.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, det2, frac, inv2, mat, ms, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt, iso
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
def m2(m): return "( " + " ;  ".join(" , ".join(frac(v).replace(" ", "") for v in r) for r in m) + " )"
def integ(f, a, b, n=200):
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))
def ang(a, b): return math.degrees(math.atan2(det2((a, b)), a[0] * b[0] + a[1] * b[1]))

# ── beat 1: where a point of the closed corner { v >= 0 } in R^3 lies ──
V3 = [(2, 1, 3), (2, 0, 3), (0, 0, 3), (0, 0, 0)]; Z3 = [sum(c == 0 for c in v) for v in V3]; assert Z3 == [0, 1, 2, 3]

# ── beat 4: X = ( x^2 , x y ) on the unit square, side by side ──────
SIDES = [("x  =  1", 1.0), ("y  =  1", 0.5), ("x  =  0", 0.0), ("y  =  0", 0.0)]
assert abs(integ(lambda y: 1, 0, 1) - 1) < 1e-12 and abs(integ(lambda x: x, 0, 1) - 0.5) < 1e-12 and abs(integ(lambda x: 3 * x, 0, 1) - sum(v for _, v in SIDES)) < 1e-12

# ── beat 5: g = ( 1 - v1 )^2 ( 1 - v2 )^2 on the quarter plane, zero past 1 ──
S1 = integ(lambda a: (1 - a) ** 2, 0, 1); D1 = integ(lambda a: -2 * (1 - a), 0, 1); assert abs(S1 - 1 / 3) < 1e-12 and abs(D1 + 1) < 1e-12
XC = (1, 2); CASE = [(i, XC[i - 1] * D1 * S1, -XC[i - 1] * S1) for i in (1, 2)]; assert all(abs(a - b) < 1e-12 for _, a, b in CASE)

# ── beat 6: the part of the boundary integral within d of a corner ──
def near(d): return 2 * d + integ(lambda x: x, 0, d) + integ(lambda x: x, 1 - d, 1)
ND = [0.1, 0.01, 0.001]; assert all(abs(near(d) - 3 * d) < 1e-12 for d in ND)

# ── beat 7: a linear map takes any angle below pi to a right angle ──
AB = [((2, 1), (1, 3)), ((1, 0), (1, 1)), ((1, 0), (-1, 1)), ((3, 0), (-3, 1))]
LS = [(a, b, ang(a, b), inv2(((Q(a[0]), Q(b[0])), (Q(a[1]), Q(b[1]))))) for a, b in AB]
assert all(mat(L, a) == (1, 0) and mat(L, b) == (0, 1) and 0 < t < 180 for a, b, t, L in LS)

# ── beat 9: X = ( x + 1 , y ), flux through the edge P -> Q is a determinant ──
TOP, LEFT_, MID, RIGHT_ = (0, 3), (-2, -1), (0, 0), (2, -1)
def flux(p, q):
 c = det2(((p[0] + 1, p[1]), (q[0] + 1, q[1])))
 L = lambda s: (p[0] + s * (q[0] - p[0]) + 1, p[1] + s * (q[1] - p[1])); m = (q[1] - p[1], p[0] - q[0])
 assert abs(integ(lambda s: L(s)[0] * m[0] + L(s)[1] * m[1], 0, 1) - c) < 1e-9; return c
T1 = [flux(TOP, LEFT_), flux(LEFT_, MID), flux(MID, TOP)]; T2 = [flux(MID, RIGHT_), flux(RIGHT_, TOP), flux(TOP, MID)]
assert T1 == [2, 1, 3] and T2 == [-1, 10, -3] and sum(T1) == sum(T2) == 6 and T1[2] + T2[2] == 0


class AdvCalcE126Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 126

 MODE_LABEL = {
  0: {"zh": "連正方形都不能用", "en": "not even a square"},
  1: {"zh": "定義：邊界幾乎規則", "en": "almost regular boundary"},
  2: {"zh": "拆成面，和更低維的稜角", "en": "faces, and thinner edges"},
  3: {"zh": "面上的點，還是老樣子", "en": "on a face nothing is new"},
  4: {"zh": "定理 7.1：只積規則的點", "en": "Theorem 7.1: use the regular points"},
  5: {"zh": "證明：每個方向各留一項", "en": "proof: each direction leaves a term"},
  6: {"zh": "稜角不影響積分", "en": "corners do not affect the integral"},
  7: {"zh": "三角形：把角拉成直角", "en": "triangles: make the angle right"},
  8: {"zh": "凹進去的角拉不直", "en": "a reflex angle resists"},
  9: {"zh": "切成兩個三角形", "en": "cut it into two triangles"},
  10: {"zh": "第 10 章結束", "en": "the end of chapter 10"},
 }

 def _cube(self, w, col=INK, sw=2.4):
  C = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
  return [self._space(w, [a, b], DIM if (0, 0, 0) in (a, b) else col, 1.4 if (0, 0, 0) in (a, b) else sw) for a in C for b in C if a < b and sum(p != q for p, q in zip(a, b)) == 1]

 def _b0(self):
  w = self._win([((-0.05, -0.05), (1.05, 1.05))], FIG[0] - 0.84, FIG[1], 1.45, 1.35); C = [iso((x, y, z)) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
  v = self._win([C], FIG[0] + 0.84, FIG[1], 1.45, 1.6); f = [self._path(w, [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], ACCENT_B, 3)] + [self._ring(*self._pt(w, x, y)[:2], 0.07, WARN) for x in (0, 1) for y in (0, 1)] + self._cube(v, ACCENT_B, 2.6)
  return self._page(f, [("[ 0 , 1 ] ²", ACCENT_B), ("[ 0 , 1 ] ³", ACCENT_B), ("dim   =   n − 2", WARN)],
   ("壞掉的點，都比邊界再少一維", "the bad points have one dimension less"),
   ("散度定理要求邊界處處光滑，所以正方形、長方體這些最常見的區域，反而不能用",
    "the divergence theorem asks for a smooth boundary everywhere, which excludes squares and boxes, the most common regions of all",
    "可是不光滑的只有稜和角，比邊界又少了一維，積分時應該看不見。這一節就把這個想法寫成定理",
    "yet only the edges and corners are bad. They have one dimension less than the boundary, and an integral should not notice them"),
   grid=(("n", "#  ( n − 1 )", "#  ( n − 2 )"), tab([(str(n), str(2 * n), str(2 * n * (n - 1))) for n in (2, 3, 4)])))

 def _b1(self):
  E = [(0, 0, 0), (2.4, 0, 0), (0, 2.4, 0), (0, 0, 1.8)]; w = self._win([[iso(p) for p in E]], FIG[0], FIG[1], 2.8, 1.72)
  f = [self._space(w, [E[0], e], ACCENT_A, 3) for e in E[1:]] + [self._space(w, q, DIM, 1.3) for k in (0.6, 1.2, 1.8) for q in ([(k, 0, 0), (k, 1.8, 0)], [(0, k, 0), (1.8, k, 0)], [(0, k, 0), (0, k, 1.5)], [(k, 0, 0), (k, 0, 1.5)], [(0, 0, k / 1.2), (0, 1.8, k / 1.2)], [(0, 0, k / 1.2), (1.8, 0, k / 1.2)])] + [self._dot(self._pt(w, *iso(E[0])), WARN, 0.08)]
  return self._page(f, [("v ᵏ ≥ 0 , … , v ⁿ ≥ 0", ACCENT_A), ("k   =   n   :   iii )", DIM), ("k   <   n   :   iv )", INK)],
   ("幾個分量是零，就在幾個面上", "count the zeros: that many faces meet"),
   ("把定義放寬：除了原來三種卡，再允許第四種。這時 D 不只被一道牆擋住，而是被好幾道互相垂直的牆擋住",
    "widen the definition with a fourth kind of chart, in which D is bounded not by one wall but by several perpendicular walls",
    "每一點都有這四種卡之一，就說邊界幾乎規則。三維時就是面、稜、角，正好是長方體會出現的樣子，左圖是一個角",
    "if every point has a chart of one of the four kinds, the boundary is almost regular. In space: faces, edges and corners, as in a box"),
   grid=(("v", "#  0", "dim"), [((vec(v), str(z), str(3 - z)), c) for v, z, c in zip(V3, Z3, (DIM, ACCENT_B, ACCENT_A, WARN))]), w=1.9)

 def _b2(self):
  w = self._fig(-0.9, -0.6, 2.4, 1.6); q = [(0.35 + 1.15 * math.cos(2 * PI * k / 80), 0.3 + 0.85 * math.sin(2 * PI * k / 80)) for k in range(81)]
  f = [self._path(w, q, DIM, 1.8), self._seg(w, (0.0, 0.0), (2.3, 0), ACCENT_A, 3.4), self._seg(w, (0, 0), (0, 1.5), ACCENT_B, 3.4), self._ring(*self._pt(w, 0, 0)[:2], 0.08, WARN)]
  P = [((2, 0), "H ₂", ACCENT_A), ((1, 0), "H ₂", ACCENT_A), ((0, 1), "H ₁", ACCENT_B), ((0, 0), "S", WARN)]
  return self._page(f, [("H ₂   :   v ² = 0 , v ¹ > 0", ACCENT_A), ("H ₁   :   v ¹ = 0 , v ² > 0", ACCENT_B), ("S", WARN)],
   ("每個邊界點只屬於一類", "every boundary point is of one kind"),
   ("在第四種卡裡，邊界可以拆開：恰好一個分量是零的點，分成幾個平平的面；兩個以上是零的，放進 S",
    "in a chart of the fourth kind the boundary splits: points with exactly one zero lie on flat faces, those with two or more go into S",
    "面是 n − 1 維的，S 是 n − 2 維。書上 424 頁說這些面在 n − 1 維的空間裡，應該是 n 維的空間",
    "faces have dimension n − 1 and S has n − 2. On page 424 the book places the faces inside a space of dimension n − 1: it should be n"),
   grid=(("( v ¹ , v ² )", "⊂"), [((vec(v), s), c) for v, s, c in P]), w=2.2)

 def _b3(self):
  w, v = self._two(((-0.9, -0.5), (1.9, 2.2)), ((-1.5, -0.5), (1.5, 2.2))); f = [self._seg(w, (0, 0), (1.8, 0), DIM, 2.4), self._seg(w, (0, 0), (0, 2.1), ACCENT_B, 3.2), self._circ2(w, (0, 1.1), 0.55), self._dot(self._pt(w, 0, 1.1), WARN, 0.06)]
  f += [self._seg(v, (-1.4, 0), (1.4, 0), ACCENT_B, 3.2), self._arc(v, 0, PI, INK, 2.4, r=0.75), self._dot(self._pt(v, 0, 0), WARN, 0.06)]
  return self._page(f + self._tags("iv )", INK, "iii )", ACCENT_B), [("x   ∈   H ₂ ,   n = 3", WARN), ("w   =   ( v ¹ , v ³ , v ² )", INK), ("w ³   ≥   0", ACCENT_B)],
   ("零的那一格，換到最後面", "the zero moves to the last place"),
   ("如果一點在某個面上，不在稜角上，把座標重新編號，讓等於零的那個排到最後，它就是原來的第三種",
    "if a point lies on a face but not on an edge, renumber the coordinates so that the vanishing one comes last: it is the third kind again",
    "附近要取小一點，才不會碰到別的牆。這些點合起來，跟上次一樣是一個流形，叫作規則的邊界，記成 ∂D 加一個波浪",
    "take the neighbourhood small, to avoid the other walls. As before these points form a manifold, the regular boundary, ∂D with a tilde"),
   grid=(("v", "w", ""), [((vec(a), vec((a[0], a[2], a[1])), m), c) for a, m, c in (((2, 0, 3), "∈  H ₂", ACCENT_B), ((5, 0, 1), "∈  H ₂", ACCENT_B), ((1, 2, 3), "∈  int D", DIM), ((4, 0, 0), "∈  S", WARN))]), w=1.9)

 def _circ2(self, w, c, r):
  return self._arc(w, 0, 2 * PI, INK, 2.2, r=r, c=c)

 def _b4(self):
  w = self._fig(-0.25, -0.15, 2.05, 1.5); f = [self._seg(w, (1, 0), (1, 1), ACCENT_A, 3.4), self._seg(w, (0, 1), (1, 1), ACCENT_B, 3.4), self._seg(w, (0, 0), (0, 1), DIM, 2.4), self._seg(w, (0, 0), (1, 0), DIM, 2.4)]
  f += [x for y in (0.15, 0.5, 0.85) for x in self._vec(w, (1, y), (0.45, 0.45 * y), ACCENT_A, 2.6)] + [x for s in (0.35, 0.75) for x in self._vec(w, (s, 1), (0.45 * s * s, 0.45 * s), ACCENT_B, 2.6)]
  return self._page(f, [("X   =   ( x ² , x y )", INK), ("div   =   3 x", INK), ("∫ ₍ D ₎  div   =   3 / 2", WARN)],
   ("四條邊加起來是 3 / 2", "the four sides add up to 3 / 2"),
   ("定理 7.1：式子完全一樣，只是右邊改成在規則的邊界上積分，稜角直接不管",
    "Theorem 7.1: the same equation, but the right side is integrated over the regular boundary only. Edges and corners are ignored",
    "用正方形試試看。上邊和右邊有東西流出去，左邊和底邊剛好是零。四邊的總和，等於散度在裡面的積分",
    "try the unit square. Something leaves through the right and the top; the left and the bottom give zero. The sum is the integral of div"),
   grid=(("", "( X , n )", "∫"), [((s, e, ms(v, ".1f")), c) for (s, v), e, c in zip(SIDES, ("1", "x", "0", "0"), (ACCENT_A, ACCENT_B, DIM, DIM))] + [(("Σ", "", "1.5"), WARN)]))

 def _b5(self):
  w = self._fig(-0.5, -0.35, 1.9, 1.4); f = [self._seg(w, (0, 0), (1.8, 0), ACCENT_A, 3.2), self._seg(w, (0, 0), (0, 1.35), ACCENT_B, 3.2), self._path(w, [(1.05, 0), (1.05, 1.05), (0, 1.05)], DIM, 1.8)]
  for c in (0.05, 0.25, 0.55): f.append(self._path(w, [(1 - c ** (1 - k / 40) , 1 - c ** (k / 40)) for k in range(41)], INK, 1.6))
  f += self._vec(w, (1.0, 0.3), (-0.95, 0), ACCENT_B, 2.4) + self._vec(w, (0.3, 1.0), (0, -0.95), ACCENT_A, 2.4)
  return self._page(f, [("X   =   ( 1 , 2 )", INK), ("g = ( 1 − a ) ² ( 1 − b ) ²", INK), ("v   =   ( a , b )   ≥   0", DIM)],
   ("每個方向，留下自己的那個面", "each direction leaves its own face"),
   ("證明只多了一種情況：支集在角落。對哪個方向微分，就沿那個方向積分，遠的一頭是零，近的一頭是一個面",
    "the proof has one new case: support at a corner. Integrate along the direction of the derivative: zero far away, a face at the near end",
    "終點減起點，所以每一項都帶負號。書上 426 頁這兩個式子都漏掉了負號；少了它，就跟定理的正負號對不起來",
    "end minus start gives a minus sign in every term. Both formulas on page 426 lose that sign, and without it the theorem would not match"),
   grid=(("i", "∫ ₍ B ₎  ∂ ( X ᶦ g ) / ∂ v ᶦ", "− ∫ ₍ Hᵢ ₎  X ᶦ g"), tab([(str(i), ms(a), ms(b)) for i, a, b in CASE] + [("Σ", ms(sum(a for _, a, _ in CASE)), ms(sum(b for *_, b in CASE)))], last=True)), w=2.1)

 def _b6(self):
  w = self._fig(-0.3, -0.3, 1.3, 1.3); d = 0.16; f = [self._path(w, [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], ACCENT_B, 2.4)]
  for x in (0, 1):
   for y in (0, 1): f += [self._path(w, [(x - d, y - d), (x + d, y - d), (x + d, y + d), (x - d, y + d), (x - d, y - d)], DIM, 1.4), self._seg(w, (x, y), (x + (d if x == 0 else -d), y), WARN, 4), self._seg(w, (x, y), (x, y + (d if y == 0 else -d)), WARN, 4)]
  return self._page(f, [("X   =   ( x ² , x y )", INK), ("δ", WARN), ("∫ ₍ ∂D ₎   =   3 / 2", ACCENT_B)],
   ("靠近角的部分，要多小有多小", "the part near corners is as small as you like"),
   ("嚴格說，每個面的邊緣要不要算進去，差的只是一個容量零的集合，所以積分分不出來。證明最後就用到這一點",
    "whether or not a face includes its own rim makes a difference of content zero, which no integral can see. The proof ends with this",
    "右表拿正方形來看：離角 δ 以內的那些邊，總共只貢獻 3δ。δ 縮到零，貢獻也縮到零，剩下的就是全部",
    "on the square, the parts of the sides within δ of a corner contribute only 3δ. As δ goes to zero they vanish, and the rest is all"),
   grid=(("δ", "<  δ", "≥  δ"), tab([(str(d), ms(near(d)), ms(1.5 - near(d))) for d in ND])))

 def _b7(self):
  w, v = self._two(((-0.3, -0.3), (2.8, 3.2)), ((-0.3, -0.3), (1.5, 1.5))); a, b = AB[0]; L = LS[0][3]
  f = [self._path(w, [(0, 0), a, b, (0, 0)], INK, 2)] + self._vec(w, (0, 0), a, ACCENT_A, 3.2) + self._vec(w, (0, 0), b, ACCENT_B, 3.2) + [self._path(v, [(0, 0), (1, 0), (0, 1), (0, 0)], INK, 2)] + self._vec(v, (0, 0), (1, 0), ACCENT_A, 3.2) + self._vec(v, (0, 0), (0, 1), ACCENT_B, 3.2)
  return self._page(f, [("L a   =   ( 1 , 0 )", ACCENT_A), ("L b   =   ( 0 , 1 )", ACCENT_B), ("θ   <   π", INK)],
   ("小於 180 度的角，都拉得成直角", "any angle below 180° can be made right"),
   ("三角形的角不一定是直角，也可以用嗎？可以。用一個線性的座標變換，把角的兩邊送到兩條座標軸上",
    "a triangle has no right angles in general. That is fine: a linear change of coordinates sends the two sides of the angle to the axes",
    "每個角各用自己的卡，三個角就都是第四種。右表的 L 是這種變換的矩陣，不管是銳角還是鈍角，都做得到",
    "each corner gets its own chart, so all three are of the fourth kind. L is the matrix; acute and obtuse angles both work"),
   grid=(("a", "b", "θ", "L"), tab([(vec(a), vec(b), ms(t, ".1f") + " °", m2(L)) for a, b, t, L in LS])), xs=(1.15, 2.20, 3.30, 5.00), w=2.2)

 def _b8(self):
  w = self._fig(-2.6, -1.3, 2.6, 3.2); f = [self._path(w, [TOP, LEFT_, MID, RIGHT_, TOP], ACCENT_B, 3), self._arc(w, math.atan2(-1, 2), PI + math.atan2(1, 2), WARN, 2.6, r=0.6)]
  f += [self._seg(w, (-0.95, 0.0), (0.95, 0.0), ACCENT_A, 2.4), self._ring(*self._pt(w, 0, 0)[:2], 0.07, WARN)]
  t = 180 + 2 * math.degrees(math.atan2(1, 2)); AG = [(90.0, ACCENT_B), (150.0, ACCENT_B), (180.0, INK), (t, WARN)]
  return self._page(f, [("θ   =   233.1 °   >   π", WARN), ("v ,  − v   ∈   D", ACCENT_A)],
   ("最後一欄：有多少方向能直直穿過去", "last column: how many lines pass straight through"),
   ("左圖這個四邊形，下面的角凹進去，超過 180 度。沒有光滑的變換能把它拉成小於 180 度的角，所以定理不能直接用",
    "the lower angle of this quadrilateral is more than 180°. No smooth change of coordinates makes it smaller, so the theorem does not apply",
    "因為在那一點附近，變換很像線性的，直線還是直線。凹角裡有直線穿過頂點，兩頭都在裡面；直角裡沒有這樣的線",
    "near the point such a change is almost linear and keeps lines straight. Here a line can pass through the vertex inside D; in a right angle none can"),
   grid=(("θ", "θ  −  180 °"), [((ms(a, ".1f") + " °", ms(a - 180, ".1f") + " °" if a > 180 else ("0 °" if a == 180 else "—")), c) for a, c in AG]), w=2.2)

 def _b9(self):
  w = self._fig(-2.6, -1.3, 2.6, 3.2); f = [self._path(w, [(-0.07, 3), LEFT_, (-0.07, 0), (-0.07, 3)], ACCENT_B, 2.8), self._path(w, [(0.07, 3), RIGHT_, (0.07, 0), (0.07, 3)], ACCENT_A, 2.8)]
  f += self._vec(w, (-0.07, 1.5), (0.75, 0), ACCENT_B, 2.6) + self._vec(w, (0.07, 0.9), (-0.75, 0), ACCENT_A, 2.6)
  return self._page(f, [("X   =   ( x + 1 , y )", INK), ("∫ ₍ D ₁ ₎  div   =   6", ACCENT_B), ("∫ ₍ D ₂ ₎  div   =   6", ACCENT_A)],
   ("共同的邊：3 和 − 3 抵銷", "the common side: 3 and − 3 cancel"),
   ("那就切成兩個三角形，各自用定理。共同的那條邊算了兩次，可是對一邊是流出去，對另一邊是流進來，剛好抵銷",
    "so cut it into two triangles and use the theorem on each. The common side counts twice, but out of one is into the other: it cancels",
    "剩下的正好是原來四條邊，總和 12，等於整塊的散度積分。書上說，本書用到的區域，都可以這樣切開，或再取極限",
    "what remains are the four original sides, with total 12. The book says all its later cases work by such cutting, or by then taking a limit"),
   grid=(("", "D ₁", "D ₂", "Σ"), [(("( 0 , 3 ) ( ∓ 2 , − 1 )", str(T1[0]), str(T2[1]), str(T1[0] + T2[1])), INK), (("( 0 , 0 ) ( ∓ 2 , − 1 )", str(T1[1]), "− 1", "0"), INK), (("( 0 , 0 ) ( 0 , 3 )", str(T1[2]), "− 3", "0"), WARN), (("Σ", "6", "6", "12"), ACCENT_A)]), xs=(1.75, 3.55, 4.55, 5.55), w=2.1)

 def _b10(self):
  x = FIG[0]; f = [self._sbox(x, 0.66, "ρ ₍ α ₎  →  ∫  ρ", ACCENT_B, w=2.2), self._sbox(x, -0.02, "D ₍ X ₎ ρ   =   div", INK, w=2.2), self._sbox(x, -0.70, "∫ ₍ D ₎  =  ∫ ₍ ∂D ₎", ACCENT_A, w=2.2)]
  f += self._arrow((x, 0.42), (x, 0.24), DIM, 2.2, 0.08) + self._arrow((x, -0.26), (x, -0.44), DIM, 2.2, 0.08)
  return self._page(f, [("E 118  –  E 122", ACCENT_B), ("E 123", INK), ("E 124  –  E 126", ACCENT_A)],
   ("哪一種區域，用哪一個定理", "which theorem for which region"),
   ("整章的路：先找到能積分的東西，就是密度；再看它怎麼隨流動變化，就是散度；最後，散度的總和由邊界決定",
    "the road of this chapter: find what can be integrated, densities; see how they change along a flow, the divergence; then reach the boundary",
    "密度不分方向，所以進出的正負號要另外補上。下一章的外微分形式，把方向放進定義裡，正負號就會自己出現",
    "a density ignores orientation, so we had to add the signs by hand. Next chapter, exterior forms build orientation in, and signs come by themselves"),
   grid=(("D", "∂ D", ""), [(("r  ≤  1", "iii )", "6.1"), ACCENT_B), (("[ 0 , 1 ] ⁿ", "iii ) , iv )", "7.1"), ACCENT_A), (("θ  <  π", "iii ) , iv )", "7.1"), ACCENT_A), (("θ  >  π", "D ₁ ∪ D ₂", "7.1  +  7.1"), WARN)]), w=1.9)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE126ZH, AdvCalcE126EN = make(AdvCalcE126Base, "126", prefix="AdvCalcE")

"""advcalc E122 -- chapter 10, section 4, second part (book pp. 412 bottom - 414).

Two immersions and their densities, area as a limit of flat pieces close in
slope, and densities as functions of n tangent vectors, (4.2) to (4.4).

Ours: the surface z = xy, the constant for surfaces in space, the staircase, the
folded lantern (a classical example, not in the book), all numbers.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, det2, ms, mul, tab
from manim_lessons.lessons.advcalc.space import SADDLE, SpaceArt, iso
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def nrm(a): return math.sqrt(sum(x * x for x in a))
def dif(a, b): return tuple(x - y for x, y in zip(a, b))
def area(a, b):
 """The root of the Gram determinant; checked against the cross product."""
 g = [sum(x * y for x, y in zip(p, q)) for p, q in ((a, a), (a, b), (b, b))]; s = math.sqrt(max(0.0, g[0] * g[2] - g[1] ** 2))
 assert abs(s - nrm(cross(a, b))) < 1e-6 * (1 + s)
 return s

# ── beats 0, 1: (s, t, c s t); c = 1 against other heights ──────────
def tang(s, t, c=1.0): return (1.0, 0.0, c * t), (0.0, 1.0, c * s)
PTS = [(p, area(*tang(*p)), area(*tang(*p, 0.0))) for p in ((0, 0), (1, 0), (1, 1))]
EPS = []
for e in (1.0, 0.5, 0.1, 0.01):
 A, B = tang(1, 1), tang(1, 1, 1 - e); d = abs(area(*A) - area(*B)); m = sum(nrm(dif(p, q)) for p, q in zip(A, B))
 assert abs(m - 2 * e) < 1e-12 and d <= math.sqrt(2) * m; EPS.append((e, d, m))

# ── beat 2: without a bound on the vectors ──────────────────────────
BIG = [(N, area((N, 0, 0), (0, 1.1, 0)) - area((N, 0, 0), (0, 1, 0))) for N in (1, 10, 100)]; assert all(abs(d - N / 10) < 1e-6 for N, d in BIG)

# ── beats 3 - 5: S = (s, t, s t) over [-1, 1]², by plates and by triangles ─
def S(s, t): return (s, t, s * t)
def plates(n): return sum(area(*tang(-1 + (2 * i + 1) / n, -1 + (2 * j + 1) / n)) for i in range(n) for j in range(n)) * (2 / n) ** 2
def tris(n):
 h, t = 2 / n, 0.0
 for i in range(n):
  for j in range(n):
   a, b, c, d = (S(-1 + (i + p) * h, -1 + (j + q) * h) for p, q in ((0, 0), (1, 0), (1, 1), (0, 1)))
   t += (nrm(cross(dif(b, a), dif(c, a))) + nrm(cross(dif(c, a), dif(d, a)))) / 2
 return t
AREA = (4 * plates(240) - plates(120)) / 3
SUM = [(n, plates(n), tris(n)) for n in (1, 3, 9, 27)]; assert abs(AREA - 5.1231) < 2e-4 and SUM[0][1] == 4
GAP = [(n, max(abs(d) for d in (1 / n,)), AREA - p) for n, p, _ in SUM]; assert all(7 < a[2] / b[2] < 11 for a, b in zip(GAP[1:], GAP[2:]))

# ── beat 7: the lantern, 2 m n triangles in a cylinder of radius and height 1 ─
def lan(n, m):
 P = lambda k, i: (math.cos((2 * i + k % 2) * PI / n), math.sin((2 * i + k % 2) * PI / n), k / m)
 one = nrm(cross(dif(P(0, 1), P(0, 0)), dif(P(1, 0), P(0, 0)))) / 2
 v = 2 * m * n * one; assert abs(v - 2 * n * math.sin(PI / n) * math.sqrt(1 + (m * (1 - math.cos(PI / n))) ** 2)) < 1e-6 * v
 return v
LAN = [(n, lan(n, n), lan(n, n * n), lan(n, n ** 3)) for n in (4, 8, 16, 32)]
assert abs(lan(1000, 1000) - 2 * PI) < 1e-3 and abs(lan(1000, 10 ** 6) - 2 * PI * math.sqrt(1 + PI ** 4 / 4)) < 1e-3   # 2 π, and 31.6365

# ── beats 8, 9 ──────────────────────────────────────────────────────
AM = [(((2, 0), (0, 3)), 6), (((1, 1), (0, 1)), 1), (((0, 1), (1, 0)), 1), (((1, 2), (2, 4)), 0)]; assert all(abs(det2(a)) == v for a, v in AM)
XI = [((1, 0), (0, 1)), ((2, 0), (0, 1)), ((1, 1), (1, -1)), ((1, 2), (2, 4))]
RH = [(a, b, det2((a, b)), abs(det2((a, b))) * 5) for a, b in XI]
C2 = ((2, 0), (1, 1))   # another chart, e'_1 = 2 e_1, e'_2 = e_1 + e_2: density 10
for a, b, d, v in RH:
 inv = lambda p: ((p[0] - p[1]) / 2, p[1]); assert abs(abs(det2((inv(a), inv(b)))) * 5 * abs(det2(C2)) - v) < 1e-12

def m2(m): return "( " + " ;  ".join(" , ".join(str(v).replace("-", "−") for v in r) for r in m) + " )"
def v2(p): return "( " + " , ".join(str(v).replace("-", "−") for v in p) + " )"


class AdvCalcE122Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 122

 MODE_LABEL = {
  0: {"zh": "同一塊，兩種放法", "en": "one region, placed in two ways"},
  1: {"zh": "導數接近，密度就接近", "en": "close derivatives, close densities"},
  2: {"zh": "常數 K 需要上界", "en": "the constant K needs a bound"},
  3: {"zh": "每一小塊貼一片平板", "en": "a flat plate on each small piece"},
  4: {"zh": "切得越細，差得越少", "en": "finer pieces, smaller error"},
  5: {"zh": "面積是多面體的極限", "en": "area is a limit of polyhedra"},
  6: {"zh": "只有位置接近還不夠", "en": "close in position is not enough"},
  7: {"zh": "摺出來的燈籠", "en": "a folded lantern"},
  8: {"zh": "(4.2)：吃 n 個向量的密度", "en": "(4.2): a density eats n vectors"},
  9: {"zh": "(4.3)、(4.4)：兩種定義一樣", "en": "(4.3), (4.4): the definitions agree"},
  10: {"zh": "四種東西，四種換法", "en": "four objects, four rules"},
 }

 def _sad(self, z0=-1.0):
  pts = [iso(S(u, v), SADDLE) for u in (-1, 1) for v in (-1, 1)] + ([iso((u, v, z0), SADDLE) for u in (-1, 1) for v in (-1, 1)] if z0 < -1 else [])
  return self._win([pts], FIG[0], FIG[1], 3.0, 1.74)

 def _plates(self, w, n, k, col, sw):
  """Tangent plates at the centres of n x n cells, shrunk by the factor k."""
  h, f = 1 / n, []
  for i in range(n):
   for j in range(n):
    s, t = -1 + (2 * i + 1) * h, -1 + (2 * j + 1) * h; q = lambda a, b: (s + a * h * k, t + b * h * k, s * t + a * h * k * t + b * h * k * s)
    f.append(self._space(w, [q(-1, -1), q(1, -1), q(1, 1), q(-1, 1), q(-1, -1)], col, sw, SADDLE))
  return f

 def _b0(self):
  w = self._sad(-1.9); k5 = [-1, -0.5, 0, 0.5, 1]; f = self._mesh(w, S, k5, k5, ACCENT_A, 1.6, view=SADDLE) + self._mesh(w, lambda s, t: (s, t, -1.9), k5, k5, ACCENT_B, 1.4, n=2, view=SADDLE)
  return self._page(f, [("φ ₁   =   ( s , t , s t )", ACCENT_A), ("φ ₂   =   ( s , t , 0 )", ACCENT_B)],
   ("越斜的地方，密度越大", "the steeper, the larger"),
   ("同一塊區域，用兩種方式放進空間，就借來兩個度量，也就有兩個密度。左圖一個彎，一個平",
    "place one region in space in two ways, and you borrow two metrics, hence two densities. Here one copy is curved, the other flat",
    "密度只看偏導數兩兩的內積，跟放在哪裡無關。書上 412 頁說第一個度量由 φᵢ 給出，那個 i 應該是 1",
    "only products of partial derivatives count, not position. On page 412 the first metric is said to come from φ with index i: read 1"),
   grid=(("( s , t )", "σ ₁", "σ ₂"), tab([(v2(p), ms(a), ms(b)) for p, a, b in PTS])))

 def _b1(self):
  w = self._sad(); k3 = [-1, 0, 1]; f = []
  for c, col, sw in ((1.0, ACCENT_A, 2.0), (0.5, WARN, 1.4), (0.0, ACCENT_B, 1.4)): f += self._mesh(w, lambda s, t: (s, t, c * s * t), k3, k3, col, sw, view=SADDLE)
  return self._page(f, [("φ ₁   =   ( s , t , s t )", ACCENT_A), ("φ ₂ = ( s , t , ( 1 − ε ) s t )", WARN), ("s   =   t   =   1", DIM)],
   ("右邊變小，左邊跟著變小", "as the right shrinks, so does the left"),
   ("兩種放法如果偏導數接近，密度就接近。只要偏導數都不超過一個界限，密度的差就被偏導數的差控制住",
    "if the partial derivatives are close, the densities are close: while the derivatives stay bounded, their gap controls the other gap",
    "左圖把曲面壓扁，ε 越小越接近原來的。右表在角落那一點比較，兩欄一起變小，速度差不多",
    "the surface is flattened; the smaller ε, the closer to the original. The table compares at a corner: both columns shrink together"),
   grid=(("ε", "| σ ₁ − σ ₂ |", "Σ ‖ ∂ φ ₂ − ∂ φ ₁ ‖"), tab([(ms(e, ".2f"), ms(d), ms(m)) for e, d, m in EPS])), w=1.9)

 def _b2(self):
  w = self._fig(-0.2, -0.3, 6.2, 1.7); f = [self._path(w, [(0, 0), (6, 0), (6, 1), (0, 1), (0, 0)], ACCENT_B, 2.4), self._path(w, [(0, 1), (0, 1.35), (6, 1.35), (6, 1)], WARN, 2.4)] + [self._seg(w, (k / 4, 1), (k / 4, 1.35), WARN, 1.0) for k in range(1, 24)] + self._vec(w, (0, 0), (6, 0), INK, 2.6)
  return self._page(f, [("a   =   ( N , 0 , 0 )", INK), ("b   =   ( 0 , 1 , 0 )", ACCENT_B), ("b ′   =   ( 0 , 1.1 , 0 )", WARN)],
   ("同樣動 0.1，差距沒有上限", "the same 0.1, and no limit to the gap"),
   ("為什麼要先說不超過某個界限？因為面積是兩個向量相乘：一邊動一點點，差多少要看另一邊有多長",
    "why ask for a bound first? Area multiplies two vectors, so when one moves a little, the change depends on how long the other is",
    "空間裡的曲面，K 取那個界限 L 就夠：先換一個向量，再換另一個，每一步的差都不超過 L 乘上移動的量",
    "for surfaces in space K = L will do: replace one vector, then the other, and each step changes the area by at most L times the move"),
   grid=(("N", "‖ b ′ − b ‖", "| σ ₁ − σ ₂ |"), [((str(N), "0.1", ms(d, ".1f")), ACCENT_B if N < 100 else WARN) for N, d in BIG]))

 def _b3(self):
  w = self._sad(); f = self._mesh(w, S, [-1, -1 / 3, 1 / 3, 1], [-1, -1 / 3, 1 / 3, 1], DIM, 1.2, view=SADDLE) + self._plates(w, 3, 0.86, ACCENT_A, 2.4)
  return self._page(f, [("U   =   ∪  U ₍ l ₎", INK), ("z ₍ l ₎   ∈   U ₍ l ₎", INK), ("φ ₂   :   ∂ φ ₂ = ∂ φ ₁ ( z ₍ l ₎ )", ACCENT_A)],
   ("一片平板太粗，九片好多了", "one plate is crude, nine do far better"),
   ("把區域切成小塊，中間的切口容量是零。每一塊選一點，用那一點的切平面代替曲面，就得到一片小平板",
    "cut the region into small pieces; the cuts have content zero. In each pick a point, and replace the surface by its tangent plane there",
    "平板的面積上一集已經知道了。左圖畫了九片，為了看清楚，每片都縮小一點，實際上會蓋滿整塊",
    "the area of a flat plate we know from the last episode. Nine are drawn, slightly shrunk for clarity; the real ones cover everything"),
   grid=(("n", "#", "Σ  μ"), tab([(str(n), str(n * n), ms(p)) for n, p, _ in SUM])))

 def _b4(self):
  w = self._sad(); f = self._plates(w, 9, 0.9, ACCENT_A, 1.4)
  return self._page(f, [("‖ ∂ φ ₂ − ∂ φ ₁ ‖   ≤   1 / n", ACCENT_A), ("∫  σ ₁   =   " + ms(AREA), ACCENT_B)],
   ("切細三倍，誤差大約剩九分之一", "three times finer, a ninth of the error"),
   ("小塊夠小，塊裡的偏導數跟選定那一點的差就很小，所以密度的差很小，積分的差也很小",
    "if the pieces are small, derivatives within one differ little from those at its chosen point, so the densities, and the integrals, are close",
    "左圖有八十一片。右表中間是偏導數最多差多少，右邊是面積差多少。平板的總面積趨近密度的積分",
    "eighty-one plates are drawn. The middle column bounds the gap in the derivatives, the last is the gap in area: the sums converge"),
   grid=(("n", "1 / n", "∫  σ ₁  −  Σ  μ"), tab([(str(n), ms(g), ms(e)) for n, g, e in GAP])), w=1.8)

 def _b5(self):
  w = self._sad(); n = 4; h = 2 / n; f = []
  for i in range(n + 1):
   c = -1 + i * h; f += [self._space(w, [S(c, -1 + j * h) for j in range(n + 1)], ACCENT_B, 1.8, SADDLE), self._space(w, [S(-1 + j * h, c) for j in range(n + 1)], ACCENT_B, 1.8, SADDLE)]
  for i in range(n):
   for j in range(n): f.append(self._space(w, [S(-1 + i * h, -1 + j * h), S(-1 + (i + 1) * h, -1 + (j + 1) * h)], ACCENT_B, 1.4, SADDLE))
  return self._page(f, [("▱   :   ∂ φ ₁ ( z ₍ l ₎ )", ACCENT_A), ("△   :   φ ₁", ACCENT_B)],
   ("兩種平板，同一個極限", "two kinds of plates, one limit"),
   ("所以密度的積分真的可以叫作面積：它是逼近曲面的多面體，面積的極限。用別的平板逼近也可以",
    "so the integral of the density deserves the name area: it is the limit of the areas of polyhedra that approximate the surface",
    "例如把曲面上的點連成三角形，第三欄也趨近同一個數。條件只有一個：平板的斜率要接近曲面的斜率",
    "for instance, join points of the surface by triangles: column three has the same limit. One condition: slopes must be close to slopes"),
   grid=(("n", "▱", "△", "∫  σ ₁"), tab([(str(n), ms(p), ms(t), ms(AREA)) for n, p, t in SUM])))

 def _b6(self):
  w = self._fig(0, 0, 1, 1); f = [self._seg(w, (0, 0), (1, 1), ACCENT_B, 3.0)]
  for n, c, sw in ((3, WARN, 2.2), (12, ACCENT_A, 2.2)):
   p = [(0, 0)]
   for k in range(n): p += [((k + 1) / n, k / n), ((k + 1) / n, (k + 1) / n)]
   f.append(self._path(w, p, c, sw))
  return self._page(f, [("√ 2   =   1.4142", ACCENT_B), ("n   =   3", WARN), ("n   =   12", ACCENT_A)],
   ("越來越近，長度卻完全不變", "ever closer, yet the length never moves"),
   ("書上特別提醒：接近要說的是斜率，不只是位置。先看低一維的例子，用階梯去逼近一條斜線",
    "the book warns that close must refer to slope, not merely to position. Try one dimension lower: a staircase along a diagonal",
    "階梯跟斜線的距離趨近零，可是每一階不是水平就是垂直，斜率從來沒有接近過，長度永遠是 2",
    "its distance from the line goes to zero, but each step is level or upright. The slopes never come close, and the length stays 2"),
   grid=(("n", "d", "Σ"), tab([(str(n), ms(1 / n / math.sqrt(2)), "2") for n in (1, 3, 12, 100)]) + [(("—", "0", "1.4142"), ACCENT_B)]))

 def _b7(self):
  n, m = 8, 4; P = lambda k, i: (math.cos((2 * i + k % 2) * PI / n), math.sin((2 * i + k % 2) * PI / n), k / m)
  w = self._win([[iso(P(k, i)) for k in (0, 1, m) for i in range(n)]], FIG[0], FIG[1], 2.8, 1.74); V = lambda p: 0.82 * p[0] + 0.57 * p[1] > -0.12; f = []
  seg = lambda a, b: self._space(w, [a, b], ACCENT_A if V(a) and V(b) else DIM, 1.8 if V(a) and V(b) else 0.6)
  for k in range(m + 1):
   f += [seg(P(k, i), P(k, i + 1)) for i in range(n)]
   if k < m: f += [seg(P(k, i), P(k + 1, i + d)) for i in range(n) for d in ((0, -1) if k % 2 == 0 else (0, 1))]
  return self._page(f, [("r   =   h   =   1", INK), ("2 π   =   6.2832", ACCENT_B), ("#   =   2 m n", ACCENT_A)],
   ("只有第一欄趨近 2 π", "only the first column tends to 2 π"),
   ("曲面上更驚人。在圓柱裡摺一個燈籠：一圈 n 個點，疊 m 層，所有三角形的頂點都在圓柱上",
    "surfaces are more startling. Fold a lantern inside a cylinder: n points on each ring, m layers, and every corner on the cylinder",
    "層數加得太快，三角形就越來越往水平倒，斜率不接近，面積會趨近別的數，甚至無限大。這是有名的例子，書上沒有",
    "add layers too fast and the triangles tip toward level: the area tends elsewhere, even to infinity. A famous example, not in the book"),
   grid=(("n", "m = n", "m = n ²", "m = n ³"), [((str(n), ms(a), ms(b), ms(c, ".1f")), ACCENT_B) for n, a, b, c in LAN]))

 def _b8(self):
  w, v = self._two(((-0.3, -0.3), (2.3, 3.2)), ((-0.3, -0.3), (2.3, 3.2))); q = lambda W, a, b, c: [self._path(W, [(0, 0), a, (a[0] + b[0], a[1] + b[1]), b, (0, 0)], c, 2.8)]
  f = q(w, (1, 0), (0, 1), ACCENT_B) + q(v, (2, 0), (0, 3), ACCENT_A) + self._tags("ξ ₁ , ξ ₂", ACCENT_B, "A ξ ₁ , A ξ ₂", ACCENT_A)
  f += self._cross(w, -0.3, 2.3, -0.3, 3.2) + self._cross(v, -0.3, 2.3, -0.3, 3.2)
  return self._page(f, [("ξ ₁   =   ( 1 , 0 )", INK), ("ξ ₂   =   ( 0 , 1 )", INK), ("A   =   ( 2 , 0 ;  0 , 3 )", ACCENT_A)],
   ("翻面不變號，壓扁就是零", "a flip keeps the sign; flattening gives 0"),
   ("體積密度提示了另一個定義：每一點給一個函數，吃 n 個切向量；向量一起被 A 變換，值就乘上行列式的絕對值",
    "the volume density suggests another definition: at each point, a function of n tangent vectors that scales by the absolute determinant",
    "這個定義完全不提座標。右表用普通的面積：第三列把兩個向量對調，面積不變；第四列壓成一條線，是零",
    "no coordinates are mentioned. The table uses ordinary area: row three swaps the vectors, row four flattens them onto a line"),
   grid=(("A", "det A", "ρ ( A ξ ₁ , A ξ ₂ )"), tab([(m2(a), str(det2(a)).replace("-", "− "), str(v)) for a, v in AM])), w=1.9)

 def _b9(self):
  x = FIG[0]; f = [self._sbox(x, 0.60, "ρ ₍ α ₎   =   5", ACCENT_B, w=2.0), self._sbox(x, -0.56, "ρ ( ξ ₁ , … , ξ ₍ n ₎ )", ACCENT_A, w=2.4)]
  f += self._arrow((x - 0.3, 0.34), (x - 0.3, -0.30), ACCENT_A) + self._arrow((x + 0.3, -0.30), (x + 0.3, 0.34), ACCENT_B) + [self._sym(0.02, "(4.4)", ACCENT_A, 14, x=x - 0.75, w=0.7), self._sym(0.02, "(4.3)", ACCENT_B, 14, x=x + 0.75, w=0.7)]
  return self._page(f, [("ξ ₍ i ₎   =   B  ∂ / ∂ u ᶦ", INK), ("| det B |  ρ ₍ α ₎", ACCENT_A)],
   ("行列式的絕對值，乘上 5", "the absolute determinant, times 5"),
   ("兩種定義一樣。從新的到舊的：把座標向量放進去，就是卡上的數。從舊的到新的：任何 n 個向量都是座標向量變換來的",
    "the two definitions agree. Feed in the coordinate vectors to get the number in a chart; and any n vectors are a transform of those",
    "換一張卡，卡上的數變了，B 也變了，乘起來剛好不變。所以第二種定義跟用哪張卡沒有關係",
    "in another chart the number changes and so does B, while the product stays. So the second definition does not depend on the chart"),
   grid=(("ξ ₁", "ξ ₂", "det B", "ρ ( ξ ₁ , ξ ₂ )"), tab([(v2(a), v2(b), str(d).replace("-", "− "), str(v)) for a, b, d, v in RH])))

 def _b10(self):
  x = FIG[0]; f = []
  for y, a, b, c in ((0.70, "f", "1", INK), (0.24, "ω", "J ᵀ", ACCENT_B), (-0.22, "ρ", "| det J |", ACCENT_A), (-0.68, "g", "J ᵀ · J", WARN)): f += [self._sbox(x - 0.95, y, a, c, w=0.7, h=0.36), self._sbox(x + 0.65, y, b, c, w=1.5, h=0.36)] + self._arrow((x - 0.52, y), (x - 0.18, y), DIM, 2.0, 0.08)
  return self._page(f, [("f   :   M → ℝ", INK), ("ω   :   ⟨ ξ , ω ⟩", ACCENT_B), ("ρ   :   ∫", ACCENT_A), ("g   :   ( ξ , η )", WARN)],
   ("一維的換卡倍數，J 是一個數", "the factor in dimension one, J a number"),
   ("整理一下，目前有四種東西，換卡的規則都不同：函數不變，形式乘轉置，密度乘行列式的絕對值，度量左右各乘一次",
    "to sum up, four objects with four rules: functions stay, forms take the transpose, densities the absolute determinant, metrics J twice",
    "第二種定義還有一個好處：向量可以用切映射推過去，密度就能拉回來。下一集講密度的拉回和 Lie 導數",
    "the second definition has a bonus. Tangent maps push vectors forward, so densities pull back: next, pullbacks and Lie derivatives"),
   grid=(("", "J", "J = 2", "J = − 2"), [(("f", "1", "1", "1"), INK), (("ω", "J", "2", "− 2"), ACCENT_B), (("ρ", "| J |", "2", "2"), ACCENT_A), (("g", "J ²", "4", "4"), WARN)]))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE122ZH, AdvCalcE122EN = make(AdvCalcE122Base, "122", prefix="AdvCalcE")

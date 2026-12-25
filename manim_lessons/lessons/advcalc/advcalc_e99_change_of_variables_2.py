"""advcalc E99 -- chapter 8, section 11, second part (book pp. 344-345).

From the one-sided Lemma 11.1 to the theorem: composites of contented functions
are contented, Lemma 11.2 for nonnegative functions, the same inequality for the
inverse map (Lemma 11.3), signed functions, and polar coordinates.

The map is the one of E98. Integrals over V = phi(U) are found from the boundary
of V alone (Green), those over U by integrating polynomials, so the two sides of
the theorem have nothing in common. The dyadic cells inside V are decided by
rational comparisons with its four parabolic edges.

Two details of the text are adjusted: the book corrects f by M e_box with a box
around supp f, which need not lie inside V, so a contented set between the two
is used; and its open set U for polar coordinates must have theta < 2 pi.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim import VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, ACCENT_C, DIM, INK, WARN
from manim_lessons.lessons.advcalc.advcalc_e98_change_of_variables import AdvCalcE98Base, IDET, J, corners, norm, phi, ring
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.paving import fr
from manim_lessons.lessons.advcalc.panel import PANEL_X, PanelArt, SQ, det2, disc_cells, ms, poly_area
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# ── exact integrals: polynomials as {(i, j): c} in x, y or [c0, c1, ...] in t ──


def pm(a, b):
 o = {}
 for (i, j), c in a.items():
  for (k, l), d in b.items():
   o[i + k, j + l] = o.get((i + k, j + l), Q(0)) + c * d
 return o


def isq(p):
 return sum(c / ((i + 1) * (j + 1)) for (i, j), c in p.items())


ONE = {(0, 0): Q(1)}
PU, PV = {(1, 0): Q(1), (0, 2): Q(1, 2)}, {(0, 1): Q(1), (2, 0): Q(1, 4)}
DET = {(0, 0): Q(1), (1, 1): Q(-1, 2)}


def on_u(m, n):
 """Integral over U of u^m v^n composed with phi, times det J."""
 p = DET
 for _ in range(m): p = pm(p, PU)
 for _ in range(n): p = pm(p, PV)
 return isq(p)


def tm(a, b):
 o = [Q(0)] * (len(a) + len(b) - 1)
 for i, c in enumerate(a):
  for j, d in enumerate(b): o[i + j] += c * d
 return o


def on_v(m, n):
 """The same integral over V, as a line integral of u^(m+1) v^n dv / (m+1)."""
 tot = Q(0)
 for (x0, y0), (x1, y1) in zip(SQ, SQ[1:] + SQ[:1]):
  x, y = [x0, x1 - x0], [y0, y1 - y0]
  xx, yy = tm(x, x), tm(y, y)
  u = [a + b / 2 for a, b in zip(x + [Q(0)], yy)]; v = [a + b / 4 for a, b in zip(y + [Q(0)], xx)]
  p = [k * c for k, c in enumerate(v)][1:]
  for _ in range(m + 1): p = tm(p, u)
  for _ in range(n): p = tm(p, v)
  tot += sum(c / (k + 1) for k, c in enumerate(p)) / (m + 1)
 return tot


PAIRS = [(s, on_v(*e), on_u(*e)) for s, e in (("1", (0, 0)), ("u", (1, 0)), ("v", (0, 1)), ("u v", (1, 1)))]
assert all(a == b for _, a, b in PAIRS) and PAIRS[0][1] == IDET
FU = PAIRS[1][1]
assert FU == Q(53, 96)


def psi(p):
 """The inverse map, by Newton's method; used for drawing and one check."""
 u, v = map(float, p); x, y = u / 1.3, v / 1.1
 for _ in range(60):
  (a, b), (c, d) = J((x, y)); D = a * d - b * c
  e, f = u - x - y * y / 2, v - y - x * x / 4
  x, y = x + (d * e - b * f) / D, y + (a * f - c * e) / D
 return x, y


# ── beat 1: a bad strip and its preimage ────────────────────────────
KB = Q(2)
assert max(norm(J(q)) for q in corners((Q(0), Q(0)), Q(1))) == KB == max(1 / det2(J(q)) for q in corners((Q(0), Q(0)), Q(1)))
BAND = []
for k in (3, 5, 7):
 s = Q(1, 2 ** k)
 # the preimage is |x - (3/4 - y^2/2)| < s: width 2s for every y
 pre = 2 * s; img = 2 * s * (1 - Q(3, 16) + Q(1, 16))
 assert Q(1, 4) - s >= 0 and Q(3, 4) + s <= 1 and pre <= KB * img
 BAND.append((k, img, pre, KB * img))


# ── beats 2 to 4: cells inside V, and the lower sums of f = u ───────
def in_v(a, b, c, d):
 """[a,b] x [c,d] inside V. Both chains of edges rise, so two corners decide."""
 low = c >= b * b / 4 if b <= 1 else (c >= Q(1, 4) and b <= 1 + (c - Q(1, 4)) ** 2 / 2)
 upp = a >= d * d / 2 if d <= 1 else (a >= Q(1, 2) and d <= 1 + (a - Q(1, 2)) ** 2 / 4)
 return low and upp


def v_cells(r):
 h = Q(1, 2 ** r)
 return [((i * h, j * h), ((i + 1) * h, (j + 1) * h)) for i in range(3 * 2 ** r // 2) for j in range(5 * 2 ** r // 4)
         if in_v(i * h, (i + 1) * h, j * h, (j + 1) * h)]


LOW = []
for r in (2, 3, 4, 5, 6):
 C = v_cells(r)
 LOW.append((r, len(C), sum(b[0][0] for b in C) / 4 ** r, FU - sum(b[0][0] for b in C) / 4 ** r))
assert all(0 < b[3] < a[3] for a, b in zip(LOW, LOW[1:]))
C3 = v_cells(3)
BX = ((Q(3, 4), Q(1, 2)), (Q(1), Q(3, 4)))
assert in_v(Q(3, 4), Q(1), Q(1, 2), Q(3, 4))
BMU, BG = Q(1, 16), Q(3, 4)
BF = Q(7, 8) * BMU                          # integral of u over the block


def pull(b, n=6):
 (a0, c0), (a1, c1) = b; e = [(a0, c0), (a1, c0), (a1, c1), (a0, c1), (a0, c0)]
 return [psi((p[0] + (q[0] - p[0]) * Q(k, n), p[1] + (q[1] - p[1]) * Q(k, n))) for p, q in zip(e, e[1:]) for k in range(n)]


BP = pull(BX, 40)
GA = float(poly_area([(Q(x).limit_denominator(10 ** 9), Q(y).limit_denominator(10 ** 9)) for x, y in BP]))
assert abs(GA - float(BMU)) > 0.005, "the preimage has another size"

# ── beat 5: the two derivatives are inverse to each other ───────────
INV = []
for p in ((Q(0), Q(0)), (Q(1, 2), Q(1, 2)), (Q(3, 4), Q(1, 2)), (Q(1), Q(1))):
 d = det2(J(p)); q = phi(p); h = 1e-5
 a, b = psi((q[0] + Q(1, 10 ** 5), q[1])), psi((q[0] - Q(1, 10 ** 5), q[1])); c, e = psi((q[0], q[1] + Q(1, 10 ** 5))), psi((q[0], q[1] - Q(1, 10 ** 5)))
 num = ((a[0] - b[0]) * (c[1] - e[1]) - (c[0] - e[0]) * (a[1] - b[1])) / (4 * h * h)
 assert abs(num * float(d) - 1) < 1e-5, "the derivative of the inverse, by differences"
 INV.append((p, d, 1 / d))

# ── beat 7: a signed function made nonnegative ──────────────────────
SG = PAIRS[1][1] - PAIRS[2][1]              # integral of u - v
SU = PAIRS[1][2] - PAIRS[2][2]
assert SG == SU and all(phi((Q(i, 20), Q(j, 20)))[0] - phi((Q(i, 20), Q(j, 20)))[1] >= Q(-1, 2) for i in range(21) for j in range(21))

# ── beats 8 to 10: polar coordinates ────────────────────────────────
NR, NT = 4, 12
RING = []
for k in range(NR):
 a, b = Q(k, NR), Q(k + 1, NR); dt = 2 * math.pi / NT
 arc = [(float(b) * math.cos(dt * t / 400), float(b) * math.sin(dt * t / 400)) for t in range(401)] + [(float(a) * math.cos(dt * t / 400), float(a) * math.sin(dt * t / 400)) for t in range(400, -1, -1)]
 sh = abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(arc, arc[1:] + arc[:1]))) / 2
 val = float((a + b) / 2 * (b - a)) * dt
 assert abs(sh - val) < 1e-5
 RING.append((a, b, float(b - a) * dt, val))
STRIP = []
for k in (2, 4, 6, 8, 10):
 h = 0.5 / 2 ** k; R = math.sqrt(1 - h * h)
 ar = h * R + math.asin(h); pre = 2 * (math.asin(h) + h * math.log((1 + R) / h))
 n = 20000; mid = [(i + 0.5) / n for i in range(n)]
 assert abs(sum(2 * math.asin(min(1, h / r)) for r in mid) / n - pre) < 1e-3
 assert abs(sum(2 * r * math.asin(min(1, h / r)) for r in mid) / n - ar) < 1e-4
 STRIP.append((k, ar, pre))
assert all(b[1] < a[1] and b[2] < a[2] for a, b in zip(STRIP, STRIP[1:])) and STRIP[-1][2] < 0.01
DSK = []
for r in (3, 4, 5, 6, 7):
 ins, out = disc_cells((Q(0), Q(0)), Q(1), r); N = 2 ** r
 lo = sum(min(abs(i), abs(i + 1)) ** 2 + min(abs(j), abs(j + 1)) ** 2 for i, j in ins) / N ** 4
 up = sum(min(N * N, max(abs(i), abs(i + 1)) ** 2 + max(abs(j), abs(j + 1)) ** 2) for i, j in out) / N ** 4
 assert lo < math.pi / 2 < up
 DSK.append((r, lo, up))


class AdvCalcE99Base(PanelArt, ArrayArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 99
 _mesh = AdvCalcE98Base._mesh
 _two = AdvCalcE98Base._two

 MODE_LABEL = {
  0: {"zh": "手上只有一半：引理 11.1", "en": "only half in hand: Lemma 11.1"},
  1: {"zh": "合成之後還是有容量的函數", "en": "the composite is contented again"},
  2: {"zh": "引理 11.2：非負函數的不等式", "en": "Lemma 11.2: the inequality for nonnegative functions"},
  3: {"zh": "一塊一塊看：兩個不等號從哪裡來", "en": "block by block: where the two inequalities come from"},
  4: {"zh": "加起來，再讓階梯往上貼", "en": "add up, then let the steps rise"},
  5: {"zh": "把同一條用在反映射上", "en": "the same inequality for the inverse map"},
  6: {"zh": "引理 11.3：兩邊夾成等式", "en": "Lemma 11.3: two inequalities make an equality"},
  7: {"zh": "有正有負的函數：先墊高", "en": "functions of either sign: raise them first"},
  8: {"zh": "( 11.6 )：極座標", "en": "(11.6): polar coordinates"},
  9: {"zh": "條件差一點點：那條射線", "en": "the hypotheses just fail: one ray"},
  10: {"zh": "用一次：圓盤上的積分", "en": "put to use: an integral over the disk"},
 }

 def _uv(self, a="U", b="V", ca=ACCENT_A, cb=ACCENT_A, wa=1.2, wb=1.2):
  return VGroup(self._top(a, ca, x=-5.40, w=wa), self._top(b, cb, x=-3.55, w=wb))

 def _frames(self):
  a = self._fig(0, 0, 1.5, 1.25, cx=-5.40, w=1.75, h=1.6); b = self._fig(0, 0, 1.5, 1.25, cx=-3.55, w=1.75, h=1.6)
  return VGroup(self._poly(a, SQ, DIM, 1.8), self._path(b, [phi(q) for q in ring((Q(0), Q(0)), Q(1), 20)] + [phi((0, 0))], DIM, 1.8)), a, b

 def _b0(self):
  g, a, b = self._two(6)
  g.add(self._uv("U", "V   =   φ ( U )", wb=1.6))
  g.add(self._side([("φ        ≤", ACCENT_B), ("φ ⁻ ¹        ≤", ACCENT_C), ("=", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._table((("11.1        μ ( φ ( A ) )   ≤   ∫ ₍ A ₎  | det  J |", DIM), ("11.2        ∫ ₍ V ₎  f   ≤   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |        f   ≥   0", ACCENT_B), ("11.3        ∫ ₍ V ₎  f   =   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |        f   ≥   0", ACCENT_C), ("⇒        ∫ ₍ V ₎  f   =   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |", ACCENT_A)), y0=0.88, dy=0.42))
  g.add(self._cap("從集合到函數，從一邊到兩邊", "from sets to functions, from one side to both"))
  return g.add(self._foot(
   "上一集證到：像的大小不超過行列式的積分；這一集把它推廣到函數，再補上另一邊",
   "so far the size of an image is at most the integral of the determinant; now functions, and the other side",
   "用的還是同一個映射，單位正方形送成右邊彎曲的區域",
   "the map is the same as before, carrying the unit square to the curved region on the right"))

 def _b1(self):
  g, a, b = self._frames(); s = Q(1, 8); t = [Q(k, 20) for k in range(21)]
  pre = [(Q(3, 4) - s - y * y / 2, y) for y in t] + [(Q(3, 4) + s - y * y / 2, y) for y in t[::-1]]
  g.add(self._poly(a, pre, WARN, 2.6), self._poly(b, [phi(p) for p in pre], WARN, 2.6))
  g.add(self._uv("φ ⁻ ¹ ( A )", "A", WARN, WARN))
  g.add(self._side([("A   :   | u − 3/4 |   <   s", WARN), ("K   =   2", ACCENT_C), ("| det  J | ⁻ ¹   ≤   K", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._sym(1.00, "‖ x − y ‖   <   η / K        ,        x , y   ∉   φ ⁻ ¹ ( A )", ACCENT_A, 15, x=PANEL_X, w=5.1), self._sym(0.70, "⇒        | f ∘ φ ( x )  −  f ∘ φ ( y ) |   <   ε", ACCENT_A, 15, x=PANEL_X, w=5.1))
  g.add(self._grid(("s", "μ ( A )", "μ ( φ ⁻ ¹ A )", "K  μ ( A )"), [((f"1 / {2 ** k}", ms(i, ".5f"), ms(p, ".5f"), ms(u, ".5f")), ACCENT_A if k == 7 else ACCENT_B) for k, i, p, u in BAND], (1.45, 2.75, 4.20, 5.60), y0=0.38, dy=0.29, w=1.4))
  g.add(self._cap("壞的那一條搬回去，最多放大 K 倍", "pulled back, the bad strip grows at most K times"))
  return g.add(self._foot(
   "f 在一小塊之外接近均勻連續；映射把距離最多放大 K 倍，所以合成之後也是",
   "off a small set f is nearly uniformly continuous; the map stretches distances at most K times, so the composite is too",
   "壞集合搬回去的大小，用引理 11.1 套在反映射上來控制，所以 f 合成 φ 可以積分",
   "the pulled back bad set is controlled by Lemma 11.1 for the inverse map, so the composite can be integrated"))

 def _b2(self):
  g, a, b = self._frames()
  g.add(*[self._mbox(b, c, ACCENT_B, 1.4, 0.15) for c in C3], *[self._poly(a, pull(c, 4), ACCENT_B, 1.4) for c in C3])
  g.add(self._uv("φ ⁻ ¹ ( □ ᵢ )", "□ ᵢ   ⊂   V", ACCENT_B, ACCENT_B))
  g.add(self._side([("f ( u , v )   =   u", ACCENT_A), ("g   ≤   f", ACCENT_B), (f"{len(C3)}  □        r   =   3", DIM)], y0=0.50, dy=0.40))
  g.add(self._table((("∫ ₍ V ₎  f   ≤   ∫ ₍ U ₎  ( f ∘ φ )  | det  J |            f   ≥   0", ACCENT_A), ("g   =   Σ  g ᵢ  e ₍ □ ᵢ ₎   ≤   f", ACCENT_B), ("∫  g   =   Σ  g ᵢ  μ ( □ ᵢ )", ACCENT_B), ("□ ᵢ   =   φ ( φ ⁻ ¹ ( □ ᵢ ) )", ACCENT_C)), y0=0.88, dy=0.42))
  g.add(self._cap("右邊是方塊，左邊是它們的來處", "cubes on the right, where they came from on the left"))
  return g.add(self._foot(
   "取一個從下面貼著 f 的階梯函數，把右邊的方塊一塊一塊搬回左邊",
   "take a step function lying below f, and carry its cubes back to the left one at a time",
   "搬回去的不是方塊，而是一片彎曲的格子；引理 11.1 對任何有容量的集合都成立，所以不要緊",
   "what comes back is a curved cell rather than a cube, which is fine: Lemma 11.1 holds for every contented set"))

 def _b3(self):
  g, a, b = self._frames()
  g.add(self._mbox(b, BX, ACCENT_A, 3.0, 0.3), self._poly(a, pull(BX, 10), ACCENT_A, 3.0))
  g.add(self._uv("φ ⁻ ¹ ( □ )", "□"))
  g.add(self._side([("□   =   [ 3/4 , 1 ) × [ 1/2 , 3/4 )", ACCENT_A), (f"μ ( □ )   =   {fr(BMU)}", ACCENT_A), (f"μ ( φ ⁻ ¹ □ )   =   {ms(GA)}", ACCENT_B)], y0=0.50, dy=0.40))
  g.add(self._table((("μ ( □ )   ≤   ∫ ₍ φ ⁻ ¹ □ ₎  | det  J |            11.1", ACCENT_B), ("g   ≤   f ∘ φ            φ ⁻ ¹ ( □ )", ACCENT_C), ("g  μ ( □ )   ≤   ∫ ₍ φ ⁻ ¹ □ ₎  ( f ∘ φ )  | det  J |", ACCENT_A), (f"{fr(BG)}  ×  {fr(BMU)}   =   {ms(BG * BMU, '.5f')}   <   {ms(BF, '.5f')}   =   {fr(BF)}", INK)), y0=0.88, dy=0.42))
  g.add(self._cap("一塊的大小，和一塊上的高度", "the size of a block, and the height on it"))
  return g.add(self._foot(
   "第一個不等號是引理 11.1：方塊的大小不超過來處上行列式的積分",
   "the first inequality is Lemma 11.1: the cube is no larger than the integral of the determinant over its source",
   "第二個不等號是階梯在 f 下面：來處的每一點，f 合成 φ 都不低於這塊的高度",
   "the second is that the steps lie below f: over the source, the composite is never lower than the step"))

 def _b4(self):
  g, a, b = self._frames()
  g.add(*[self._mbox(b, c, ACCENT_B, 1.4, 0.15) for c in C3], *[self._poly(a, pull(c, 4), ACCENT_B, 1.4) for c in C3])
  g.add(self._uv("∪  φ ⁻ ¹ ( □ ᵢ )", "∪  □ ᵢ", ACCENT_B, ACCENT_B))
  g.add(self._side([("f   =   u", ACCENT_A), (f"∫ ₍ U ₎  ( f ∘ φ ) | det  J |   =   {fr(FU)}", ACCENT_C), (f"=   {ms(FU, '.5f')}", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "□", "∫  g", f"53/96  −  ∫ g"), [((str(r), str(n), ms(l, ".5f"), ms(d, ".5f")), ACCENT_A if r == 6 else ACCENT_B) for r, n, l, d in LOW], (1.45, 2.55, 3.95, 5.50), y0=0.95, dy=0.31, w=1.6))
  g.add(self._cap("從下面往上貼，永遠不超過", "closing in from below, never past it"))
  return g.add(self._foot(
   "每一塊都不超過，加起來也不超過；階梯越細，左邊就越接近 f 的積分",
   "no block exceeds its share, so neither does the sum; finer steps bring the left side up to the integral of f",
   "右表是右邊區域裡的方塊與它們的總和，邊緣沒蓋到的部分越來越少",
   "the table counts cubes inside the region on the right, and the part missed along the edge keeps shrinking"))

 def _b5(self):
  g, a, b = self._two(6)
  for p, *_ in INV[1:]:
   g.add(self._dot(self._pt(a, *p), WARN), self._dot(self._pt(b, *phi(p)), WARN))
  g.add(self._uv("x", "φ ( x )", WARN, WARN))
  g.add(self._side([("φ   :   U   →   V", ACCENT_B), ("φ ⁻ ¹   :   V   →   U", ACCENT_C), ("h   =   ( f ∘ φ ) | det  J |", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._sym(0.96, "∫ ₍ U ₎  h   ≤   ∫ ₍ V ₎  ( h ∘ φ ⁻ ¹ )  | det  J ₍ φ ⁻ ¹ ₎ |   =   ∫ ₍ V ₎  f", ACCENT_A, 15, x=PANEL_X, w=5.0))
  g.add(self._grid(("x", "det  J ( x )", "det  J ₍ φ ⁻ ¹ ₎ ( φ ( x ) )", "×"), [((f"( {str(p[0])} , {str(p[1])} )", fr(d), fr(i), "1"), ACCENT_B) for p, d, i in INV], (1.60, 3.00, 4.75, 6.00), y0=0.58, dy=0.28, w=1.75))
  g.add(self._cap("去一趟再回來，倍率乘起來是一", "there and back, the factors multiply to one"))
  return g.add(self._foot(
   "反映射也滿足同樣的條件，所以引理 11.2 也能用在它身上，這次搬的是右邊整個被積函數",
   "the inverse map satisfies the same hypotheses, so Lemma 11.2 applies to it, now with the whole right-hand integrand",
   "兩個導數互為反矩陣，行列式互相抵銷，剩下的正好是 f 本身",
   "the two derivatives are inverse matrices, their determinants cancel, and what is left is f itself"))

 def _b6(self):
  g, a, b = self._two(6)
  g.add(self._uv("U", "V"))
  g.add(self._side([("V   :   ∂ V", ACCENT_B), ("U   :   ∫ ₀ ¹ ∫ ₀ ¹", ACCENT_C), ("=", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._grid(("f", "∫ ₍ V ₎  f", "∫ ₍ U ₎  ( f ∘ φ )  | det  J |"), [((s, f"{fr(x)}   =   {ms(x, '.5f')}", f"{fr(y)}"), ACCENT_A if s == "u" else ACCENT_B) for s, x, y in PAIRS], (1.35, 3.10, 5.10), y0=0.92, dy=0.36, w=2.1))
  g.add(self._cap("四個函數，兩種算法，分毫不差", "four functions, two methods, no difference at all"))
  return g.add(self._foot(
   "一邊不超過另一邊，另一邊也不超過這一邊，非負函數的等式就成立了",
   "each side is at most the other, so for nonnegative functions the equality holds",
   "中間那欄只沿著 V 的邊界走一圈，右邊那欄在正方形上積多項式，兩種算法沒有共同的步驟",
   "the middle column only walks around the boundary of V, the last integrates polynomials on the square: no step in common"))

 def _b7(self):
  at = self._graph(0, 1, -1.0, 2.0); f = lambda t: 0.75 * math.sin(6.6 * t + 0.35)
  g = VGroup(self._axis(at, 0, 1), self._plot(at, f, 0, 1, ACCENT_B), self._plot(at, lambda t: f(t) + 1, 0, 1, ACCENT_A))
  g.add(*[self._curve([at(t, f(t)), at(t, f(t) + 1)], DIM, sw=1.2) for t in (0.2, 0.4, 0.6, 0.8)])
  g.add(self._top("f   ,   f  +  M  e ₍ A ₎", INK, w=2.2))
  g.add(self._side([("f  +  M  e ₍ A ₎   ≥   0", ACCENT_A), ("f", ACCENT_B), ("supp  f   ⊂   A   ⊂   V", DIM)], y0=0.50, dy=0.40))
  a, b, c, d = PAIRS[1][1], PAIRS[2][1], IDET, SG
  g.add(self._table((("f   =   ( f  +  M  e ₍ A ₎ )   −   M  e ₍ A ₎", ACCENT_A), ("f   =   u  −  v        ,        M   =   1        ,        A   =   V", ACCENT_B), (f"∫ ₍ V ₎  ( f  +  1 )   =   {fr(d + c)}", ACCENT_B), (f"∫ ₍ V ₎  f   =   {fr(d + c)}   −   {fr(c)}   =   {fr(d)}", ACCENT_B), ("f   =   f ₁  +  i  f ₂", ACCENT_C)), y0=0.95, dy=0.37))
  g.add(self._cap("兩個非負函數相減", "one nonnegative function minus another"))
  return g.add(self._foot(
   "有負值的函數先加上一個夠大的常數變成非負，算完再減掉；兩邊都是線性的，所以等式保住",
   "raise a function with negative values by a large constant, then take it off; both sides are linear, so equality survives",
   "書上加在一個大方塊上，但方塊可能超出 V，所以這裡改用夾在支集與 V 之間、有容量的 A",
   "the book adds it on a box, which may stick out of V, so here it goes on a contented A between the support and V"))

 def _b8(self):
  at = self._graph(0, 1, 0, 1, cx=-5.45, w=1.35, h=1.5); w = self._fig(-1, -1, 1, 1, cx=-3.60, w=1.65, h=1.65); T = 2 * math.pi
  g = VGroup()
  for k in range(NR + 1):
   r = k / NR
   g.add(self._curve([at(r, 0), at(r, 1)], ACCENT_B, sw=1.4))
   if k: g.add(self._path(w, [(r * math.cos(T * t / 60), r * math.sin(T * t / 60)) for t in range(61)], ACCENT_B, 1.4))
  for k in range(NT + 1):
   g.add(self._curve([at(0, k / NT), at(1, k / NT)], DIM, sw=1.2))
   if k < NT: g.add(self._seg(w, (0, 0), (math.cos(T * k / NT), math.sin(T * k / NT)), DIM, 1.2))
  c, d, e, f = 0.75, 1.0, 1 / NT, 2 / NT
  g.add(self._curve([at(c, e), at(d, e), at(d, f), at(c, f), at(c, e)], ACCENT_A, sw=3.2))
  g.add(self._path(w, [(d * math.cos(T * (e + (f - e) * t / 10)), d * math.sin(T * (e + (f - e) * t / 10))) for t in range(11)] + [(c * math.cos(T * (f + (e - f) * t / 10)), c * math.sin(T * (f + (e - f) * t / 10))) for t in range(11)] + [(d * math.cos(T * e), d * math.sin(T * e))], ACCENT_A, 3.2))
  g.add(self._top("( r , θ )", ACCENT_A, x=-5.45, w=1.0), self._top("( x , y )", ACCENT_A, x=-3.60, w=1.0))
  g.add(self._side([("x   =   r  cos  θ", INK), ("y   =   r  sin  θ", INK), ("det  J   =   r", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._grid(("r", "Δr  Δθ", "r̄  Δr  Δθ   =   μ ( φ ( □ ) )"), [((f"[ {str(a)} , {str(b)} )", ms(p, ".5f"), ms(v, ".5f")), ACCENT_A if b == 1 else ACCENT_B) for a, b, p, v in RING], (1.65, 3.15, 5.00), y0=0.92, dy=0.36, w=2.2))
  g.add(self._cap("同樣大的格子，離圓心越遠送出去越大", "equal cells, larger images farther from the centre"))
  return g.add(self._foot(
   "極座標的行列式就是 r，所以積分要多乘一個 r：離圓心越遠，同樣一格蓋住的面積越大",
   "for polar coordinates the determinant is r, so the integral carries an extra r: far cells cover more area",
   "格子的面積剛好等於平均半徑乘上兩個邊長，這裡連誤差都沒有",
   "the area of a cell is exactly the mean radius times the two side lengths, with no error at all"))

 def _b9(self):
  h = 0.16; at = self._graph(0, 1, 0, 2 * math.pi, cx=-5.45, w=1.35, h=1.5); w = self._fig(-1, -1, 1, 1, cx=-3.60, w=1.65, h=1.65); T = 2 * math.pi
  R = math.sqrt(1 - h * h); rs = [h + (1 - h) * k / 40 for k in range(41)]
  g = VGroup(self._path(w, [(math.cos(T * t / 60), math.sin(T * t / 60)) for t in range(61)], DIM, 1.8), self._seg(w, (0, 0), (1, 0), WARN, 3.0), self._path(w, [(R, h), (0, h), (0, -h), (R, -h)], ACCENT_A, 2.4))
  g.add(self._curve([at(0, 0), at(1, 0), at(1, T), at(0, T), at(0, 0)], DIM, sw=1.8))
  g.add(self._curve([at(0, math.pi / 2), at(h, math.pi / 2)] + [at(r, math.asin(min(1, h / r))) for r in rs], ACCENT_A, sw=2.4), self._curve([at(0, T - math.pi / 2), at(h, T - math.pi / 2)] + [at(r, T - math.asin(min(1, h / r))) for r in rs], ACCENT_A, sw=2.4))
  g.add(self._top("φ ⁻ ¹ ( D ₍ ε ₎ )", ACCENT_A, x=-5.45, w=1.3), self._top("D ₍ ε ₎", ACCENT_A, x=-3.60, w=1.0))
  g.add(self._side([("U   :   0  <  r  ,  0  <  θ  <  2 π", INK), ("y   =   0  ,  x   ≥   0", WARN), ("D ₍ ε ₎   :   | y |   <   ε / 2", ACCENT_A)], y0=0.50, dy=0.40))
  g.add(self._grid(("ε", "μ ( D ₍ ε ₎ )", "μ ( φ ⁻ ¹ ( D ₍ ε ₎ ) )"), [((f"1 / {2 ** k}", ms(p, ".5f"), ms(q, ".5f")), ACCENT_A if k == 10 else ACCENT_B) for k, p, q in STRIP], (1.60, 3.20, 5.10), y0=0.95, dy=0.31, w=2.0))
  g.add(self._cap("兩邊的細條都往零走", "the strips on both sides go to zero"))
  return g.add(self._foot(
   "定理要一對一、反函數可微；極座標在正 x 軸那條射線與圓心上做不到，所以先把它挖掉",
   "the theorem wants a one-to-one map with smooth inverse; polar coordinates fail along the positive x axis, so cut it out",
   "把射線包進越來越細的一條，兩邊的積分都往零走，取極限公式照樣成立；θ 的上限書上寫了等號，應該拿掉",
   "wrap the ray in a thinner and thinner strip and both integrals vanish; the book's θ ≤ 2π should be strict"))

 def _b10(self):
  w = self._fig(-1, -1, 1, 1, h=1.70); ins, out = disc_cells((Q(0), Q(0)), Q(1), 3); s = Q(1, 8); T = 2 * math.pi
  rows = {}
  for i, j in ins: rows.setdefault(j, []).append(i)
  g = VGroup(*[self._mbox(w, ((min(v) * s, j * s), ((max(v) + 1) * s, (j + 1) * s)), ACCENT_B, 1.4, 0.2) for j, v in rows.items()])
  g.add(self._path(w, [(math.cos(T * t / 72), math.sin(T * t / 72)) for t in range(73)], ACCENT_A, 3.0))
  g.add(self._top("x ²  +  y ²   ≤   1", ACCENT_A, w=1.8))
  g.add(self._side([("f   =   x ²  +  y ²", ACCENT_A), ("f ∘ φ   =   r ²", ACCENT_C), (f"π / 2   =   {ms(math.pi / 2, '.5f')}", ACCENT_C)], y0=0.50, dy=0.40))
  g.add(self._sym(0.98, "∫  f   =   ∫  r ²  r   =   2 π  ×  1/4   =   π / 2", ACCENT_C, 15, x=PANEL_X, w=4.9))
  g.add(self._grid(("r", "Σ  min", "Σ  max"), [((str(r), ms(l, ".5f"), ms(u, ".5f")), ACCENT_A if r == 7 else ACCENT_B) for r, l, u in DSK], (1.70, 3.35, 5.10), y0=0.68, dy=0.25, w=1.6))
  g.add(self._cap("數方格的人，夾住了二分之 π", "counting squares traps one half of π"))
  return g.add(self._foot(
   "換成極座標，圓盤變成長方形，被積函數變成 r 的三次方，一行就算完",
   "in polar coordinates the disk becomes a rectangle and the integrand r cubed: one line and done",
   "右表用方格直接從上從下夾，得到同一個數；下一節講怎麼一個變數一個變數地積",
   "the table brackets it with plain squares and finds the same number; next, integrating one variable at a time"))

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE99ZH, AdvCalcE99EN = make(AdvCalcE99Base, "99", prefix="AdvCalcE")

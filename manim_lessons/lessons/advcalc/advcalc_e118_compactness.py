"""advcalc E118 -- chapter 10, opening and section 1 (book pp. 403 - 405 middle).

The two standing conditions on M, compactness by open covers and by closed sets,
unions and images, the sphere, exhausting an open set, Propositions 1.1 and 1.2.

Ours: the covers of (0, 1] and [0, 1], the test sets and maps, the intervals around
the integers, the numbers in every table, the discs covering squares.
"""
import math, pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.fields import LX, RX
from manim_lessons.lessons.advcalc.panel import FIG, frac, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi

# ── beat 1: (1/n, 2) covers (0, 1]; with (-1/10, 1/10) added, [0, 1] ─
need = next(n for n in range(1, 99) if Q(1, n) < Q(1, 10)); assert need == 11

# ── beat 4: U_c = (c - 1, c + 1); how many each interval needs ──────
def fewest(a, b):
 """Greedy, which is optimal for intervals: farthest right end each time."""
 x, n = Q(a), 0
 while x <= b:
  c = max(c for c in range(-3, 12) if c - 1 < x < c + 1); x, n = Q(c + 1), n + 1
 return n
IVS = [(a, b, fewest(a, b)) for a, b in ((0, 1), (2, 3), (5, 7))]; assert [n for *_, n in IVS] == [2, 2, 3]

# ── beat 6: projection from the south pole ──────────────────────────
STE = [((x, z), x / (1 + z)) for x, z in ((Q(0), Q(1)), (Q(3, 5), Q(4, 5)), (Q(4, 5), Q(3, 5)), (Q(1), Q(0)), (Q(4, 5), Q(-3, 5)))]
assert all(x * x + z * z == 1 and (v <= 1) == (z >= 0) for (x, z), v in STE) and [v for _, v in STE] == [0, Q(1, 3), Q(1, 2), 1, 2]

# ── beat 7: A_n for three open sets of the line ─────────────────────
def exh(n):
 a, b = Q(1, n), 1 - Q(1, n)
 u = "∅" if a > b else ("{ 1 / 2 }" if a == b else f"[ {frac(a)} , {frac(b)} ]")
 return str(n), u, "{ 1 }" if n == 1 else f"[ {frac(a)} , {n} ]", f"[ − {n} , {n} ]"

# ── beat 8: pairs along the diagonals ───────────────────────────────
DIA = [(j, s - j) for s in range(2, 7) for j in range(1, s)]
assert DIA.index((3, 2)) + 1 == 9 and all(DIA.index((j, n)) + 1 == (j + n - 2) * (j + n - 1) // 2 + j for j, n in DIA)

# ── beat 9: unit discs over the square of side 2 r ──────────────────
SQR = [(r, 4 * r * r, sum(4 * k * k for k in range(1, r + 1))) for r in (1, 2, 3, 4)]
assert all(math.hypot(0.5, 0.5) < 1 for _ in SQR) and [t for *_, t in SQR] == [4, 20, 56, 120]


class AdvCalcE118Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 118

 MODE_LABEL = {
  0: {"zh": "先限制流形", "en": "first, restrict the manifolds"},
  1: {"zh": "(i)：任何開覆蓋，有限多個就夠", "en": "(i): of any open cover, finitely many suffice"},
  2: {"zh": "(ii)：用閉集說同一件事", "en": "(ii): the same with closed sets"},
  3: {"zh": "在 ℝⁿ 裡：閉而且有界", "en": "in ℝⁿ: closed and bounded"},
  4: {"zh": "(iii)：有限個聯集", "en": "(iii): finite unions"},
  5: {"zh": "(iv)：連續映射的像", "en": "(iv): continuous images"},
  6: {"zh": "整個球面是緊緻的", "en": "the whole sphere is compact"},
  7: {"zh": "開集不緊緻，但可以慢慢填滿", "en": "open sets: not compact, but exhaustible"},
  8: {"zh": "命題 1.1：可數個緊緻集", "en": "Proposition 1.1: countably many compact sets"},
  9: {"zh": "命題 1.2：可數個就夠", "en": "Proposition 1.2: countably many suffice"},
  10: {"zh": "有限，或者可數", "en": "finite, or countable"},
 }

 def _iv(self, w, a, b, y, col, sw=3.0, ends="[]", r=0.05):
  """An interval at height y; a round end is drawn as a ring."""
  f = [self._seg(w, (a, y), (b, y), col, sw)]
  for x, e in ((a, ends[0]), (b, ends[1])):
   p = self._pt(w, x, y)
   if e in "[]": f.append(self._dot(p, col, r))
   elif e in "()": f.append(self._ring(p[0], p[1], r, col, 1.8, 24))
  return f

 def _b0(self):
  w = self._fig(-1.35, -1.25, 1.35, 1.25); f = [self._arc(w, 0, 2 * PI, INK, 2.4), self._arc(w, -0.70 * PI + PI / 2, 0.70 * PI + PI / 2, ACCENT_A, 2.4, r=1.14), self._arc(w, -0.70 * PI - PI / 2, 0.70 * PI - PI / 2, ACCENT_B, 2.4, r=0.86)]
  f += [self._sym(FIG[1] + 0.30, "U ₁", ACCENT_A, 16, x=FIG[0], w=0.5), self._sym(FIG[1] - 0.30, "U ₂", ACCENT_B, 16, x=FIG[0], w=0.5)]
  return self._page(f, [("1 )   dim M   <   ∞", INK), ("2 )   { ( U ₍ i ₎ , α ₍ i ₎ ) }", INK), ("i   =   1 , 2 , 3 , …", INK)],
   ("最後一列有不可數多條直線", "the last row has uncountably many lines"),
   ("這一章要在流形上積分。書上先加兩個條件：流形是有限維的，而且可數張座標卡就能蓋滿",
    "this chapter integrates on manifolds. The book first adds two conditions: finite dimension, and an atlas of countably many charts",
    "因為之後要把一張張卡上的積分加起來。右邊的例子是我們取的，D 是不可數的離散集",
    "for later we add up integrals chart by chart. The examples are ours; D is an uncountable discrete set"),
   grid=(("M", "{ U ₍ i ₎ }", "1 )", "2 )"), [(("ℝ ⁿ", "1", "✓", "✓"), ACCENT_B), (("S ⁿ", "2", "✓", "✓"), ACCENT_B), (("ℝ × ℤ", "1 , 2 , 3 , …", "✓", "✓"), ACCENT_B), (("C ( [ 0 , 1 ] )", "1", "✗", "✓"), WARN), (("ℝ × D", "D", "✓", "✗"), WARN)]))

 def _b1(self):
  w = self._fig(-0.35, -1.05, 2.1, 0.35); f = self._iv(w, 0, 1, 0.22, INK, 3.4, "(]")
  for k, n in enumerate((1, 2, 4, 8)): f += self._iv(w, 1 / n, 2, -0.05 - 0.2 * k, ACCENT_B, 2.4, "()", 0.04)
  f += self._iv(w, -0.1, 0.1, -0.92, WARN, 3.0, "()", 0.04)
  return self._page(f, [("U ₍ n ₎   =   ( 1 / n , 2 )", ACCENT_B), ("( 0 , 1 ]   ⊂   ∪  U ₍ n ₎", INK), ("V   =   ( − 1 / 10 , 1 / 10 )", WARN)],
   ("取到第 n 個，還是漏了一點", "after n of them a point is still missing"),
   ("緊緻的意思：不管用什麼樣的開集去蓋，都能從裡面挑出有限個，照樣蓋滿",
    "compact means: however a set is covered by open sets, finitely many of them can be chosen that still cover it",
    "( 0 , 1 ] 不緊緻，永遠漏掉 0 旁邊的點。[ 0 , 1 ] 多了 0，就得多一個 V 去蓋它，於是只要 V 和第 11 個",
    "( 0 , 1 ] is not compact: points near 0 are always missed. To cover [ 0 , 1 ] we need a V around 0, and then V and the eleventh are enough"),
   grid=(("n", "U ₁ ∪ ⋯ ∪ U ₍ n ₎", "∉"), tab([(str(n), f"( {frac(Q(1, n))} , 2 )", frac(Q(1, n))) for n in (1, 2, 10, 100)])), w=1.8)

 def _b2(self):
  w = self._fig(-0.25, -1.05, 1.15, 0.3); f = self._iv(w, 0, 1, 0.18, INK, 3.4, "[]")
  for k, n in enumerate((1, 2, 4, 8, 16)): f += [self._seg(w, (-0.25, -0.08 - 0.21 * k), (1 / n, -0.08 - 0.21 * k), ACCENT_A, 2.6), self._dot(self._pt(w, 1 / n, -0.08 - 0.21 * k), ACCENT_A, 0.045)]
  return self._page(f, [("F ₍ i ₎   =   M  −  U ₍ i ₎", INK), ("F ₍ n ₎   =   ( − ∞ , 1 / n ]", ACCENT_A)],
   ("少了 0，交集就空了", "without 0 the intersection is empty"),
   ("把開集換成補集，覆蓋就變成交集。緊緻等於說：閉集合起來跟 A 沒有交點，那有限個就已經沒有",
    "pass to complements and covers become intersections: if closed sets have no common point in A, finitely many already have none",
    "反過來用更方便：只要任何有限個都有交點，全部就有。右表最後一列，左邊剩一點，右邊什麼都沒有",
    "often used in reverse: if any finitely many meet in A, all of them do. In the last row a point is left on one side, nothing on the other"),
   grid=(("n", "[ 0 , 1 ]  ∩  F ₍ n ₎", "( 0 , 1 ]  ∩  F ₍ n ₎"), tab([(str(n), "[ 0 , 1 ]" if n == 1 else f"[ 0 , {frac(Q(1, n))} ]", "( 0 , 1 ]" if n == 1 else f"( 0 , {frac(Q(1, n))} ]") for n in (1, 2, 100)]) + [(("∩", "{ 0 }", "∅"), WARN)]), xs=(1.45, 3.10, 5.15), w=1.8)

 def _b3(self):
  w = self._fig(-0.2, -1.1, 2.0, 0.3); f = self._iv(w, 0, 1, 0.2, ACCENT_B, 3.2) + self._iv(w, 0, 1, -0.1, WARN, 3.2, "(]") + self._iv(w, 0, 1.75, -0.4, WARN, 3.2, "[-") + self._arrow(self._pt(w, 1.7, -0.4), self._pt(w, 1.95, -0.4), WARN, 3.2)
  for y, c in ((-0.7, WARN), (-1.0, ACCENT_B)): f += [self._dot(self._pt(w, 1 / n, y), c, 0.04) for n in (1, 2, 3, 4, 5, 6, 8, 11, 16)]
  f.append(self._dot(self._pt(w, 0, -1.0), ACCENT_B, 0.055)); p = self._pt(w, 0, -0.7); f.append(self._ring(p[0], p[1], 0.05, WARN, 1.8, 24))
  return self._page(f, [("A   ⊂   U   ⊂   ℝ ⁿ", INK)],
   ("最後一欄：是不是緊緻", "last column: compact or not"),
   ("在 ℝⁿ 的開集裡，第四章已經證明：緊緻就是有界，而且在 ℝⁿ 裡是閉的。這讓我們很容易判斷",
    "inside an open set of ℝⁿ, chapter 4 proved: compact means bounded and closed in ℝⁿ. That makes the test easy",
    "注意是在 ℝⁿ 裡閉。( 0 , 1/2 ] 在 ( 0 , 1 ) 裡是閉的，也有界，卻不緊緻，因為它在 ℝ 裡不閉",
    "closed in ℝⁿ, mind: ( 0 , 1/2 ] is bounded and closed inside ( 0 , 1 ), yet not compact, since it is not closed in ℝ"),
   grid=(("A", "A   =   Ā", "⊂  B ₍ r ₎", ""), [(("[ 0 , 1 ]", "✓", "✓", "✓"), ACCENT_B), (("( 0 , 1 ]", "✗", "✓", "✗"), WARN), (("[ 0 , ∞ )", "✓", "✗", "✗"), WARN), (("{ 1 / n }", "✗", "✓", "✗"), WARN), (("{ 1 / n } ∪ { 0 }", "✓", "✓", "✓"), ACCENT_B)]))

 def _b4(self):
  w = self._fig(-1.2, -1.5, 8.2, 1.7); f = [self._seg(w, (-1.2, 0), (8.2, 0), DIM, 1.2)]
  for (a, b, _), c in zip(IVS, (ACCENT_A, ACCENT_B, WARN)):
   f += self._iv(w, a, b, 0, c, 4.0)
   for j in range(a, b + 1): f += self._iv(w, j - 1, j + 1, (0.7, 1.3)[j % 2] if c != ACCENT_B else (-0.7, -1.3)[j % 2], c, 2.0, "()", 0.04)
  return self._page(f, [("U ₍ c ₎   =   ( c − 1 , c + 1 )", INK), ("c   ∈   ℤ", INK), ("∪ [ 1 / n , 1 ]   =   ( 0 , 1 ]", WARN)],
   ("各自有限，加起來還是有限", "finite plus finite is finite"),
   ("有限個緊緻集合起來，還是緊緻：每一塊各自挑有限個開集，全部放在一起，還是有限個",
    "a union of finitely many compact sets is compact: choose finitely many open sets for each, and together they are still finite",
    "無限個就不行。無限多個閉區間合起來，可以變成剛才那個不緊緻的 ( 0 , 1 ]",
    "infinitely many will not do: infinitely many closed intervals can add up to ( 0 , 1 ], which we saw is not compact"),
   grid=(("j", "A ₍ j ₎", "| { U ₍ c ₎ } |"), [((str(k + 1), f"[ {a} , {b} ]", str(n)), c) for k, ((a, b, n), c) in enumerate(zip(IVS, (ACCENT_A, ACCENT_B, WARN)))] + [(("∪", "A ₁ ∪ A ₂ ∪ A ₃", "7"), INK)]), w=1.8)

 def _b5(self):
  at = self._graph(-1.3, 2.3, -0.3, 4.4, w=2.9, h=1.7); f = [self._axis(at, -1.3, 2.3), self._curve([at(-1.3, -0.3), at(-1.3, 4.4)], DIM, sw=1.6), self._plot(at, lambda x: x * x, -1, 2, INK, 2.6), self._curve([at(-1, 0), at(2, 0)], ACCENT_B, sw=4.5), self._curve([at(-1.3, 0), at(-1.3, 4)], ACCENT_A, sw=4.5)]
  f += [self._curve([at(-1.3, y), at(math.sqrt(y), y), at(math.sqrt(y), 0)], WARN, sw=1.6) for y in (2.0, 3.0)]
  return self._page(f, [("ψ   =   x ²", INK), ("A   =   [ − 1 , 2 ]", ACCENT_B), ("ψ [ A ]   =   [ 0 , 4 ]", ACCENT_A)],
   ("紅色兩列，A 本來就不緊緻", "in the red rows A is not compact"),
   ("緊緻的集合，連續映射送過去還是緊緻。證明是把覆蓋拉回來：在 A 這邊挑有限個，再送過去",
    "a continuous image of a compact set is compact. To prove it, pull the cover back, choose finitely many over A, and go across again",
    "連續映射的反像，保證把開集變成開集，所以拉回來還是開覆蓋。右表的例子是我們取的",
    "continuity guarantees that the preimage of an open set is open, so the pulled back sets do form an open cover (our examples)"),
   grid=(("A", "ψ", "ψ [ A ]", ""), [(("[ − 1 , 2 ]", "x ²", "[ 0 , 4 ]", "✓"), ACCENT_B), (("[ 0 , 2 π ]", "( cos t , sin t )", "S ¹", "✓"), ACCENT_B), (("( 0 , 1 ]", "1 / x", "[ 1 , ∞ )", "✗"), WARN), (("ℝ", "x ² / ( 1 + x ² )", "[ 0 , 1 )", "✗"), WARN)]), xs=(1.45, 3.05, 4.65, 5.75), w=1.5)

 def _b6(self):
  w = self._fig(-1.6, -1.1, 1.6, 1.1); f = [self._arc(w, 0, PI, ACCENT_A, 3.2), self._arc(w, PI, 2 * PI, DIM, 2.0), self._seg(w, (-1.6, 0), (1.6, 0), DIM, 1.4), self._seg(w, (-1, 0), (1, 0), ACCENT_B, 3.6)]
  for x, z in ((0.6, 0.8), (0.8, 0.6), (-0.6, 0.8), (-0.96, 0.28)): f += [self._seg(w, (0, -1), (x, z), INK, 1.4), self._dot(self._pt(w, x, z), ACCENT_A, 0.05), self._dot(self._pt(w, x / (1 + z), 0), ACCENT_B, 0.05)]
  f.append(self._dot(self._pt(w, 0, -1), WARN, 0.06))
  return self._page(f, [("φ ₁   =   x / ( 1 + z )", INK), ("z   ≥   0", ACCENT_A), ("‖ φ ₁ ‖   ≤   1", ACCENT_B)],
   ("最後一點在下半球，落在圓盤外", "the last point is in the lower half, outside the disc"),
   ("球面切成上下兩半。從南極投影，上半球剛好蓋住閉圓盤，圓盤有界又閉，所以上半球緊緻",
    "cut the sphere in two halves. Projected from the south pole, the upper one fills the closed disc, which is compact, so it is too",
    "下半球從北極投影，一樣。兩個緊緻的合起來，整個球面緊緻。書上說這兩張卡在 8.1 節，其實是 9.1 節",
    "the lower half is the same from the north pole, and two make the whole sphere. (The book cites section 8.1 for these charts; it is 9.1)"),
   grid=(("( x , z )", "φ ₁", "‖ φ ₁ ‖ ≤ 1"), [((vec(p), frac(v), "✓" if v <= 1 else "✗"), ACCENT_B if v <= 1 else WARN) for p, v in STE]), w=1.6)

 def _b7(self):
  w = self._fig(-0.05, -0.05, 1.05, 1.05); bx = lambda a: [(a, a), (1 - a, a), (1 - a, 1 - a), (a, 1 - a), (a, a)]
  f = [self._path(w, bx(0.0), DIM, 1.8)] + [self._path(w, bx(1 / n), c, 2.2) for n, c in ((3, WARN), (4, ACCENT_A), (6, ACCENT_B), (12, ACCENT_B))] + [self._dot(self._pt(w, 0.5, 0.5), WARN, 0.05)]
  return self._page(f, [("‖ x ‖   ≤   n", INK), ("ρ ( x , ∂ U )   ≥   1 / n", INK), ("n   =   2 , 3 , 4 , 6 , 12", DIM)],
   ("每一欄都一直變大，填滿 U", "each column grows and fills U"),
   ("ℝⁿ 裡的開集不緊緻。可是取離邊界至少 1/n、離原點不超過 n 的點，每一塊都緊緻，合起來就是整個 U",
    "an open set in ℝⁿ is not compact. But the points at least 1/n from its edge and at most n from 0 are, and together they fill U",
    "左圖是開的正方形，n 越大，裡面的方塊越靠近邊界。整條直線沒有邊界，第二個條件就不用管",
    "on the left U is an open square, and the pieces come nearer its edge. The whole line has no edge, so the second condition is void"),
   grid=(("n", "( 0 , 1 )", "( 0 , ∞ )", "ℝ"), tab([exh(n) for n in (1, 2, 3, 4)])), xs=(1.25, 2.65, 4.30, 5.60), w=1.5)

 def _b8(self):
  w = self._fig(0.6, 0.6, 5.4, 4.4); f = [self._path(w, DIA[:10], DIM, 1.4)] + [self._dot(self._pt(w, j, n), ACCENT_A if j + n < 6 else DIM, 0.055) for j in range(1, 6) for n in range(1, 5)]
  return self._page(f, [("M   =   ∪  U ₍ j ₎", INK), ("U ₍ j ₎   =   ∪  A ₍ j,n ₎", INK), ("i   ⟷   ( j , n )", ACCENT_A)],
   ("沿著斜線，一個一個排下去", "along the diagonals, one after another"),
   ("流形有可數張卡，每張卡又是可數個緊緻集。沿著斜線走，兩層可數就排成一列，這是命題 1.1",
    "a manifold has countably many charts, each a union of countably many compact sets. Walk the diagonals to list them all: Proposition 1.1",
    "橫的是第幾張卡，直的是第幾塊。這裡就用到了第二個條件：卡如果不可數，就排不完",
    "across: which chart; up: which piece. This is where the second condition is used: uncountably many charts could not be listed"),
   grid=(("i", "( j , n )", "i", "( j , n )"), tab([(str(k + 1), vec(DIA[k]), str(k + 6), vec(DIA[k + 5])) for k in range(5)])), xs=(1.45, 2.70, 4.20, 5.45))

 def _b9(self):
  w = self._fig(-2.6, -2.6, 2.6, 2.6); P = self._pt; f = []
  for i in range(-2, 2):
   for j in range(-2, 2):
    p = P(w, i + 0.5, j + 0.5); inn = i in (-1, 0) and j in (-1, 0); f.append(self._ring(p[0], p[1], w[2], ACCENT_A if inn else DIM, 1.8 if inn else 0.9, 48))
  for r, c in ((1, WARN), (2, ACCENT_B)): f.append(self._path(w, [(-r, -r), (r, -r), (r, r), (-r, r), (-r, -r)], c, 2.6))
  return self._page(f, [("A ₍ r ₎   =   [ − r , r ] ²", ACCENT_B), ("U ₍ x ₎   =   B ( x , 1 )", ACCENT_A), ("x   ∈   ℝ ²", INK)],
   ("一直取下去，總共可數個", "go on for ever: countably many in all"),
   ("流形的任何開覆蓋，都能挑出可數個蓋滿。每一塊緊緻集只要有限個，可數塊加起來就是可數個",
    "from any open cover of a manifold countably many can be chosen. Each compact piece needs finitely many, and the pieces are countable",
    "例子：平面上每一點都放一個半徑 1 的圓盤，不可數多個。邊長 2r 的方塊，用 4r² 個就夠了",
    "for example, put a disc of radius 1 at every point of the plane, uncountably many. A square of side 2r needs only 4r² of them"),
   grid=(("r", "A ₍ r ₎", "4 r ²", "Σ"), tab([(str(r), f"[ − {r} , {r} ] ²", str(k), str(t)) for r, k, t in SQR])))

 def _b10(self):
  x = FIG[0]; f = [self._sbox(x, 0.62, "{ U ₍ i ₎ }", INK, w=1.0, h=0.44), self._sbox(x - 0.82, -0.30, "U ₁ , … , U ₍ r ₎", ACCENT_B, w=1.45, h=0.44), self._sbox(x + 0.82, -0.30, "U ₁ , U ₂ , …", ACCENT_A, w=1.45, h=0.44)]
  f += self._arrow((x - 0.3, 0.37), (x - 0.78, -0.04), ACCENT_B) + self._arrow((x + 0.3, 0.37), (x + 0.78, -0.04), ACCENT_A)
  return self._page(f, [("A   :   r   <   ∞", ACCENT_B), ("M   =   ∪  A ₍ i ₎", ACCENT_A)],
   ("中間那欄：是不是緊緻", "middle column: compact or not"),
   ("整理一下：緊緻的集合，有限個開集就夠；一般的流形，可數個就夠。無限的覆蓋都變得可以處理",
    "to sum up: for a compact set finitely many open sets are enough, for a general manifold countably many. Every cover becomes manageable",
    "下一集要把函數切成小塊，每一塊只活在一張卡裡，加起來剛好是一，叫作單位分割",
    "next we break functions into small pieces, each living inside one chart, with sum exactly one: a partition of unity"),
   grid=(("A", "", "A   ⊂"), [(("S ⁿ", "✓", "U ₁ ∪ ⋯ ∪ U ₍ r ₎"), ACCENT_B), (("[ 0 , 1 ]", "✓", "U ₁ ∪ ⋯ ∪ U ₍ r ₎"), ACCENT_B), (("ℝ ⁿ", "✗", "U ₁ ∪ U ₂ ∪ ⋯"), ACCENT_A), (("( 0 , 1 )", "✗", "U ₁ ∪ U ₂ ∪ ⋯"), ACCENT_A)]), w=2.0)

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE118ZH, AdvCalcE118EN = make(AdvCalcE118Base, "118", prefix="AdvCalcE")

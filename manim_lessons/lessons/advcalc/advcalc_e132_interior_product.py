"""advcalc E132 -- chapter 11, section 6 (book pp. 452 - 457 middle).

Derivations and antiderivations, the interior product, and the formula
D_X w = X _| dw + d( X _| w ), (6.14).

Ours: the field X = d/dx + x d/dy, whose flow ( x + t , y + t x + t^2 / 2 ) is
polynomial, so that the Lie derivative can be computed from its definition and
compared with (6.14) exactly; every form and number.
"""
import pathlib, sys
from fractions import Fraction as Q

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.forms import Form, const, gens, pdiff
from manim_lessons.lessons.advcalc.panel import FIG, frac, tab, vec
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

(x, y), (dx, dy) = gens(2)
(X, Y, Z), (DX, DY, DZ) = gens(3)
O2 = const(2, 0); V = [const(2, 1), x]
FLOW = [X + Z, Y + Z * X + const(3, Q(1, 2)) * Z * Z]                 # ( x + t , y + t x + t^2 / 2 ), t the third variable


def back(w):
 """The pullback along the flow at a fixed time: dt is dropped."""
 p = w.pull(FLOW); return Form(3, {i: c for i, c in p.t.items() if 2 not in i})


def dt0(w):
 """d/dt at t = 0, as a form in x and y."""
 return Form(2, {i: {m[:2]: c for m, c in pdiff(p, 2).items() if m[2] == 0} for i, p in back(w).t.items()})


assert all(dt0(w) == w.lie(V) for w in (x, y, x * y, dx, dy, x * dy, y * dx, x * y * dy, dx * dy, (x * x + y) * dx * dy))

# ── beat 0 ──────────────────────────────────────────────────────────
F0 = [dx, dy, x * dy, dx * dy]; R0 = [(w.show(), back(w).show("xyt"), w.lie(V).show()) for w in F0]

# ── beat 1: the product rule without a sign (6.2) ───────────────────
F1 = [(x, dy), (y * dx, dy), (dy, x * dx), (dx, dy)]; R1 = []
for a, b in F1:
 l, r, s = (a * b).lie(V), a.lie(V) * b, a * b.lie(V); assert l == r + s; R1.append((a.show(), b.show(), r.show(), s.show()))

# ── beat 2: w = y dx + x dy by (6.1) - (6.3) ────────────────────────
W2 = y * dx + x * dy; assert x.lie(V) == const(2, 1) and y.lie(V) == x and W2.lie(V) == x * dx + O2 + dy + x * dx

# ── beats 4, 5: the interior product ────────────────────────────────
F4 = [x * y, dx, dy, dx * dy]; R4 = [(w.show(), w.inner(V).show()) for w in F4]
P5 = [((1, 2), (1, 0)), ((1, 2), (0, 1)), ((2, 1), (1, 1)), ((3, 0), (1, 3))]; W5 = dx * dy; R5 = []
for p, e in P5:
 a = (Q(1), Q(p[0])); u = W5.on(p, a, e); assert u == W5.inner(V).on(p, e); R5.append((p, a, e, u))

# ── beat 6: (6.12) in space ─────────────────────────────────────────
E1, E2 = [const(3, int(i == 0)) for i in range(3)], [const(3, int(i == 1)) for i in range(3)]
F6 = [DX * DY, X * DY * DZ + Y * DX * DZ, DX * DY * DZ]; R6 = [(w.show(), w.inner(E1).inner(E2).show(), w.inner(E2).inner(E1).show(), w.inner(E1).inner(E1).show()) for w in F6]; assert all(w.inner(E1).inner(E2) == -w.inner(E2).inner(E1) and not w.inner(E1).inner(E1).t for w in F6)

# ── beat 7: (6.14) term by term ─────────────────────────────────────
F7 = [dy, x * dy, y * dx, x * dx * dy]; R7 = []
for w in F7: a, b = w.d().inner(V), w.inner(V).d(); assert a + b == dt0(w); R7.append((w.show(), a.show(), b.show(), (a + b).show()))

# ── beat 9: the top form ( 1 + y^2 ) dx ^ dy, as in episode 123 ─────
OM = (y * y + 1) * dx * dy
F9 = [("( 1 , 0 )", [const(2, 1), O2]), ("( 0 , 1 )", [O2, const(2, 1)]), ("( x , 0 )", [x, O2]), ("( 0 , y )", [O2, y])]; R9 = []
for s, v in F9:
 a = y * y + 1; dv = (a * v[0]).d() * dy + dx * (a * v[1]).d(); assert OM.lie(v) == dv; R9.append((s, OM.inner(v).show(), OM.lie(v).show()))


class AdvCalcE132Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 132

 MODE_LABEL = {
  0: {"zh": "沿著流動微分", "en": "differentiating along a flow"},
  1: {"zh": "(6.2)：乘積法則，沒有正負號", "en": "(6.2): a product rule with no sign"},
  2: {"zh": "三條規則就夠算了", "en": "three rules suffice"},
  3: {"zh": "命題 6.1：看零次和一次就好", "en": "Proposition 6.1: degrees 0 and 1 decide"},
  4: {"zh": "(6.9)：往下降一次", "en": "(6.9): one degree down"},
  5: {"zh": "把 X 放進第一格", "en": "put X into the first slot"},
  6: {"zh": "(6.12)：放兩次，交換變號", "en": "(6.12): twice, and the order flips the sign"},
  7: {"zh": "(6.14)：主角公式", "en": "(6.14): the main formula"},
  8: {"zh": "為什麼成立", "en": "why it holds"},
  9: {"zh": "最高次：又見散度", "en": "top degree: divergence again"},
  10: {"zh": "一條公式，處處好用", "en": "one formula for everything"},
 }

 def _flowbox(self, w, ts, cols):
  f = []; G = lambda p, t: (p[0] + t, p[1] + t * p[0] + t * t / 2)
  for t, c in zip(ts, cols):
   e = [(k / 10, 0) for k in range(11)] + [(1, k / 10) for k in range(1, 11)] + [(1 - k / 10, 1) for k in range(1, 11)] + [(0, 1 - k / 10) for k in range(1, 11)]
   f.append(self._path(w, [G((0.8 * a - 0.9, 0.8 * b - 0.3), t) for a, b in e], c, 2.8))
  return f

 def _b0(self):
  w = self._fig(-1.1, -0.9, 1.3, 1.4); f = self._cross(w, -1.1, 1.3, -0.9, 1.4) + self._flowbox(w, (0, 0.6, 1.2), (INK, ACCENT_B, ACCENT_A))
  return self._page(f, [("X   =   ∂ / ∂ x + x ∂ / ∂ y", INK), ("φ ₍ t ₎ ¹   =   x + t", ACCENT_B), ("φ ₍ t ₎ ²   =   y + t x + t ² / 2", ACCENT_B)],
   ("最後一欄：對 t 微分，再令 t = 0", "last column: d / d t at t = 0"),
   ("第一節定義過形式的 Lie 導數：沿著流動拉回，再對時間微分。照定義算，每次都要先解出流動",
    "section 1 defined the Lie derivative of a form: pull back along the flow, then differentiate in time. That needs the flow each time",
    "這一集要找一條不用流動的公式。例子的流動剛好是多項式，可以完全照定義算，留著對答案",
    "we want a formula that does not need the flow. Our flow is polynomial, so the definition can be computed exactly and used as a check"),
   grid=(("ω", "φ ₍ t ₎ * ω", "D ₍ X ₎ ω"), tab(R0)), xs=(1.25, 3.10, 5.45), w=(0.9, 2.35, 1.3))

 def _b1(self):
  f = [self._sbox(FIG[0] - 0.95, 0.55, "ω ₁", ACCENT_A, 0.9), self._sbox(FIG[0] + 0.95, 0.55, "ω ₂", ACCENT_B, 0.9), self._sbox(FIG[0], -0.45, "D ₍ X ₎", INK, 0.9)]
  f += self._arrow((FIG[0] - 0.25, -0.20), (FIG[0] - 0.80, 0.30), ACCENT_A) + self._arrow((FIG[0] + 0.25, -0.20), (FIG[0] + 0.80, 0.30), ACCENT_B)
  f += [self._sym(-0.02, "+", ACCENT_A, 17, x=FIG[0] - 0.85, w=0.3), self._sym(-0.02, "+", ACCENT_B, 17, x=FIG[0] + 0.85, w=0.3)]
  return self._page(f, [("X   =   ( 1 , x )", INK), ("(6.1)   +", DIM), ("(6.2)   ∧", DIM), ("(6.3)   d", DIM)],
   ("後兩欄相加，就是乘積的導數", "add the last two columns"),
   ("Lie 導數有三條規則：線性，乘積法則，還有跟 d 交換。拉回保持這些運算，微分之後也保持",
    "the Lie derivative obeys three rules: it is linear, has a product rule, and commutes with d. Pullback respects all these operations",
    "跟 d 不同，這裡的乘積法則兩項都是正的，因為 Lie 導數不改變次數",
    "unlike for d, both terms of this product rule carry a plus sign, because the Lie derivative does not change the degree"),
   grid=(("ω ₁", "ω ₂", "D ₍ X ₎ ω ₁ ∧ ω ₂", "ω ₁ ∧ D ₍ X ₎ ω ₂"), tab(R1)), xs=(1.10, 2.05, 3.60, 5.35), w=(0.9, 0.9, 1.75, 1.6))

 def _b2(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.3, 0.42) for k, (s, c) in enumerate((("a d x", INK), ("( D ₍ X ₎ a ) d x", ACCENT_A), ("a d ( D ₍ X ₎ x )", ACCENT_B)))] + [self._sym(0.02 + 0.0, "", DIM)] * 0
  f += self._arrow((FIG[0], 0.48), (FIG[0], 0.26), DIM) + [self._sym(-0.33, "+", DIM, 16, x=FIG[0], w=0.3)]
  return self._page(f, [("X   =   ( 1 , x )", INK), ("D ₍ X ₎ x   =   1", ACCENT_A), ("D ₍ X ₎ y   =   x", ACCENT_A)],
   ("每個 d x 都要處理一次", "every d x needs its own turn"),
   ("有這三條規則，就不必再解流動：係數微分一次，每個座標的 d 也各微分一次，全部加起來",
    "with these rules no flow is needed: differentiate the coefficient, then each coordinate differential in turn, and add everything",
    "對，可是麻煩：次數越高，項數越多，還要展開整理。書上這一行有兩個指標印漏了下標",
    "correct but clumsy: the higher the degree the more terms to expand and collect. Two indices in this line of the book lost a subscript"),
   rows=[("ω   =   y d x + x d y", INK), ("D ₍ X ₎ ( y d x )   =   x d x + y d ( 1 )   =   x d x", ACCENT_A), ("D ₍ X ₎ ( x d y )   =   1 d y + x d ( x )   =   d y + x d x", ACCENT_B), ("D ₍ X ₎ ω   =   2 x d x + d y", INK)])

 def _b3(self):
  xs = [FIG[0] - 1.2 + 0.8 * k for k in range(4)]; f = [self._sbox(a, 0.0, s, c, 0.52, 0.44, 15) for a, s, c in zip(xs, ("Λ ⁰", "Λ ¹", "Λ ²", "Λ ³"), (ACCENT_A, ACCENT_A, DIM, DIM))]
  for a, b in zip(xs, xs[1:]):
   f += self._arrow((a + 0.05, 0.30), (b - 0.05, 0.30), ACCENT_B, 2, 0.09) + self._arrow((b - 0.05, -0.30), (a + 0.05, -0.30), WARN, 2, 0.09)
  f += [self._sym(0.52, "d", ACCENT_B, 16, x=FIG[0], w=0.4), self._sym(-0.52, "θ ( X )", WARN, 15, x=FIG[0], w=0.9)]
  return self._page(f, [("d   :   + 1", ACCENT_B), ("θ ( X )   :   − 1", WARN), ("D ₍ X ₎   :   0", INK)],
   ("r 是次數的變化", "r is the change of degree"),
   ("像 d 這樣，乘積法則帶 ( − 1 ) ᵏ 的線性算子，叫作反導算。在每張卡裡，形式都由函數和 d x 乘出來",
    "a linear operator like d, whose product rule carries ( − 1 ) ᵏ, is called an antiderivation. In a chart every form is built from functions and the d x",
    "所以只要知道它對函數和一次形式做什麼，其他次數就全都決定了。反過來，也能從零次和一次往上延伸",
    "so its action on functions and 1-forms decides everything else. Conversely, given those two, it extends uniquely to all degrees"),
   grid=(("", "r", "ω ₁ ∧ ω ₂"), [(("d", "1", "( − 1 ) ᵏ"), ACCENT_B), (("θ ( X )", "− 1", "( − 1 ) ᵏ"), WARN), (("D ₍ X ₎", "0", "+"), INK)]))

 def _b4(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 1.3, 0.42) for k, (s, c) in enumerate((("d x ∧ d y", ACCENT_B), ("d y − x d x", ACCENT_A), ("0", DIM)))]
  f += self._arrow((FIG[0], 0.48), (FIG[0], 0.26), WARN) + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), WARN) + [self._sym(y0, "X ⌟", WARN, 15, x=FIG[0] + 0.42, w=0.5) for y0 in (0.37, -0.33)]
  return self._page(f, [("X   =   ( 1 , x )", INK), ("X ⌟ f   =   0", DIM), ("X ⌟ ω   =   ⟨ X , ω ⟩", ACCENT_A)],
   ("每次少一個 d", "one d fewer each time"),
   ("給一個向量場 X，造一個往下降的反導算：對函數是零，對一次形式，就是讓 X 和它配對",
    "from a vector field X we build an antiderivation that lowers the degree: zero on functions, and the pairing with X on 1-forms",
    "它叫內乘，書上先記成 θ ( X )，後來改寫成 X ⌟ ω。對二次形式，用帶正負號的乘積法則算",
    "it is the interior product. The book first writes θ ( X ), then X ⌟ ω. On a 2-form, use the product rule with its sign"),
   grid=(("ω", "X ⌟ ω"), tab(R4)), w=2.0)

 def _b5(self):
  w = self._fig(-0.2, -0.3, 2.9, 2.5); a, e = (1, 2), (1.6, 0.2); f = self._cross(w, -0.2, 2.9, -0.3, 2.5) + [self._path(w, [a, (a[0] + e[0], a[1] + e[1]), e], DIM, 1.6)] + self._vec(w, (0, 0), a, ACCENT_A, 3.2, 0.13) + self._vec(w, (0, 0), e, ACCENT_B, 3.2, 0.13)
  return self._page(f, [("X   =   ( 1 , x )", ACCENT_A), ("ξ", ACCENT_B), ("ω   =   d x ∧ d y", INK)],
   ("最後一欄：X 和 ξ 張出的面積", "last column: the area on X and ξ"),
   ("幾何意思很簡單：k 次形式有 k 個空格，把 X 放進第一格，剩下 k − 1 格，就是低一次的形式",
    "the meaning is simple: a form of degree k has k slots. Put X into the first, and k − 1 slots are left: a form one degree lower",
    "以面積為例，固定一邊是 X，面積就只看另一邊 ξ。右表兩種算法都做過，結果相同",
    "take area: with one side fixed as X, the area depends only on the other side ξ. Both ways of computing were carried out and agree"),
   grid=(("x", "X", "ξ", "ω ( X , ξ )"), tab([(vec(p), vec(a), vec(e), frac(u)) for p, a, e, u in R5])))

 def _b6(self):
  f = [self._sbox(FIG[0] - 1.1, 0.0, "ω", INK, 0.7), self._sbox(FIG[0], 0.62, "X ⌟ ω", ACCENT_A, 1.0), self._sbox(FIG[0], -0.62, "Y ⌟ ω", ACCENT_B, 1.0), self._sbox(FIG[0] + 1.1, 0.0, "±", WARN, 0.7)]
  f += self._arrow((FIG[0] - 0.85, 0.27), (FIG[0] - 0.55, 0.50), ACCENT_A) + self._arrow((FIG[0] - 0.85, -0.27), (FIG[0] - 0.55, -0.50), ACCENT_B) + self._arrow((FIG[0] + 0.55, 0.50), (FIG[0] + 0.85, 0.27), ACCENT_B) + self._arrow((FIG[0] + 0.55, -0.50), (FIG[0] + 0.85, -0.27), ACCENT_A)
  return self._page(f, [("X   =   ∂ / ∂ x", ACCENT_A), ("Y   =   ∂ / ∂ y", ACCENT_B)],
   ("中間兩欄差一個負號，最後是零", "the middle columns are opposite"),
   ("命題 6.4：兩個反導算，依兩種順序做再相加，中間的項抵銷，得到一個沒有正負號的導算",
    "Proposition 6.4: apply two antiderivations in both orders and add. The middle terms cancel, leaving a derivation with no sign",
    "先用在內乘：X 和 Y 都放進去，換順序就變號，同一個 X 放兩次就是零",
    "first use, the interior product: putting in X and Y in the other order flips the sign, and putting in the same X twice gives zero"),
   grid=(("ω", "Y ⌟ X ⌟ ω", "X ⌟ Y ⌟ ω", "X ⌟ X ⌟ ω"), tab(R6)), xs=(1.60, 3.30, 4.50, 5.65), w=(1.9, 1.1, 1.1, 1.1))

 def _b7(self):
  f = [self._sbox(FIG[0], 0.72, "Λ ᵏ ⁺ ¹", ACCENT_B, 0.9, 0.42), self._sbox(FIG[0] - 1.05, 0.0, "Λ ᵏ", INK, 0.7, 0.42), self._sbox(FIG[0] + 1.05, 0.0, "Λ ᵏ", INK, 0.7, 0.42), self._sbox(FIG[0], -0.72, "Λ ᵏ ⁻ ¹", WARN, 0.9, 0.42)]
  f += self._arrow((FIG[0] - 0.95, 0.27), (FIG[0] - 0.52, 0.62), ACCENT_B) + self._arrow((FIG[0] + 0.52, 0.62), (FIG[0] + 0.95, 0.27), WARN) + self._arrow((FIG[0] - 0.95, -0.27), (FIG[0] - 0.52, -0.62), WARN) + self._arrow((FIG[0] + 0.52, -0.62), (FIG[0] + 0.95, -0.27), ACCENT_B)
  return self._page(f, [("X   =   ( 1 , x )", INK), ("d", ACCENT_B), ("X ⌟", WARN)],
   ("最後一欄跟照定義算的相同", "the last column matches the definition"),
   ("這一節的主角：形式的 Lie 導數，等於先 d 再內乘，加上先內乘再 d。完全不用流動",
    "the main formula of the section: the Lie derivative is d followed by X ⌟, plus X ⌟ followed by d. No flow appears",
    "右表把兩條路分開算再相加。最後一欄也用第一拍的流動直接微分過，完全一致",
    "the table computes the two routes and adds them. The last column was also obtained from the flow of the first beat: identical"),
   grid=(("ω", "X ⌟ d ω", "d ( X ⌟ ω )", "D ₍ X ₎ ω"), tab(R7)), xs=(1.35, 2.70, 4.10, 5.45), w=(1.3, 1.3, 1.3, 1.3))

 def _b8(self):
  f = [self._sbox(FIG[0], 0.72 - 0.70 * k, s, c, 2.0, 0.42) for k, (s, c) in enumerate((("f", ACCENT_A), ("d x ᶦ", ACCENT_B), ("Λ ᵏ", INK)))] + self._arrow((FIG[0], -0.22), (FIG[0], -0.44), DIM) + [self._sym(0.37, "+", DIM, 16, x=FIG[0], w=0.3)]
  return self._page(f, [("X ⌟ f   =   0", DIM), ("d d   =   0", DIM)],
   ("兩種都對，就全都對", "right on both, so right everywhere"),
   ("右邊也是導算，這是命題 6.4。兩個導算只要在函數和 d x 上相同，就處處相同，所以檢查兩件事就好",
    "by Proposition 6.4 the right side is a derivation too. Two derivations that agree on functions and on the d x agree everywhere",
    "對函數，內乘那一項是零；對 d x，d 做兩次是零。各剩一項，剛好就是 Lie 導數",
    "on a function one term drops since X ⌟ f = 0, and on d x the other since d d = 0. What remains is exactly the Lie derivative"),
   rows=[("X ⌟ d f + d ( X ⌟ f )   =   ⟨ X , d f ⟩   =   D ₍ X ₎ f", ACCENT_A), ("X ⌟ d d x ᶦ + d ( X ⌟ d x ᶦ )   =   d ( X ᶦ )", ACCENT_B), ("D ₍ X ₎ d x ᶦ   =   d ( D ₍ X ₎ x ᶦ )   =   d ( X ᶦ )", ACCENT_B)])

 def _b9(self):
  w = self._fig(-1.3, -1.1, 1.3, 1.1); K = (-1, -0.33, 0.33, 1); f = self._cross(w, -1.3, 1.3, -1.1, 1.1) + self._field(w, lambda p: (p[0], 0), [(a, b) for a in (-0.9, -0.4, 0.4, 0.9) for b in (-0.7, -0.1, 0.5)], ACCENT_A, 0.35)
  return self._page(f, [("X   =   ( x , 0 )", ACCENT_A), ("Ω   =   ( y ² + 1 ) d x ∧ d y", INK), ("d Ω   =   0", DIM)],
   ("最後一欄是散度乘上 Ω", "the last column is divergence times Ω"),
   ("最高次的形式，d 之後是零，所以公式只剩一項。一算就是上一章的散度，命題 5.2 又證了一次",
    "for a form of top degree d gives zero, so one term is left. It is the divergence of the last chapter: a second proof of Proposition 5.2",
    "對一次形式，公式展開來，就是第九章的座標公式。書上 457 頁有一個 Ω 印成了 ω",
    "for 1-forms the formula expands into the coordinate formula of chapter 9. On page 457 the book prints one Ω as ω"),
   grid=(("X", "X ⌟ Ω", "D ₍ X ₎ Ω"), tab(R9)), xs=(1.35, 3.25, 5.25), w=(1.1, 2.4, 1.6))

 def _b10(self):
  f = [self._sbox(FIG[0] - 0.95, 0.5, "d", ACCENT_B, 0.9), self._sbox(FIG[0] + 0.95, 0.5, "X ⌟", WARN, 0.9), self._sbox(FIG[0], -0.5, "D ₍ X ₎", INK, 0.9)]
  f += self._arrow((FIG[0] - 0.80, 0.24), (FIG[0] - 0.25, -0.24), DIM) + self._arrow((FIG[0] + 0.80, 0.24), (FIG[0] + 0.25, -0.24), DIM)
  return self._page(f, [("+ 1", ACCENT_B), ("− 1", WARN), ("0", INK)],
   ("最後一行：兩邊都是 d ( X ⌟ d ω )", "last line: both are d ( X ⌟ d ω )"),
   ("整理一下：d 往上一次，內乘往下一次，兩種順序相加，就是沿著流動微分",
    "to sum up: d goes up one degree, the interior product goes down one, and adding the two orders differentiates along the flow",
    "有了它，Lie 導數和 d 交換，一行就看出來。下一集用形式的眼光，看傳統的向量分析",
    "with it, one line shows that the Lie derivative commutes with d. Next, classical vector analysis seen through forms"),
   rows=[("D ₍ X ₎ ω   =   X ⌟ d ω + d ( X ⌟ ω )", ACCENT_A), ("D ₍ X ₎ Ω   =   d ( X ⌟ Ω )", ACCENT_B), ("D ₍ X ₎ d ω   =   d ( X ⌟ d ω )   =   d ( D ₍ X ₎ ω )", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE132ZH, AdvCalcE132EN = make(AdvCalcE132Base, "132", prefix="AdvCalcE")

"""advcalc E142 -- chapter 12, section 6 (book pp. 485 - 487).

Consequences of the Poisson formula: derivatives of all orders (6.1), the
Taylor series (6.2), identity of harmonic functions (6.3), bounds for the
derivatives (6.3), (6.4) and limits of sequences (Proposition 6.4).

The book says the series (6.2), written over monomials, converges in the whole
ball. That holds when terms of equal degree are added first; beat 4 is our
example where the monomials themselves do not converge.
Ours: every function and number.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import circle, lap, poisson
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

PI = math.pi
near = lambda a, b, e=1e-5: all(abs(p - q) < e for p, q in zip(a, b))
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")

# ── beat 1: derivatives through the kernel, u = e^x cos y at 0.3 , 0.2
def dk(f, x, k, h=0.02):
 """The k-th derivative in the first variable, by central differences."""
 return sum((-1) ** j * math.comb(k, j) * f((x[0] + (k / 2 - j) * h, x[1])) for j in range(k + 1)) / h ** k
X = (0.3, 0.2); U = lambda p: math.exp(p[0]) * math.cos(p[1]); R1 = []
for k in (0, 1, 2, 3):
 v = circle(lambda y, n: U(y) * dk(lambda x: poisson(x, y), X, k), n=200); e = U(X); assert abs(v - e) < 1e-3, (k, v, e); R1.append((str(k), N(v, 3), N(e, 3)))

# ── beat 2: the series by degree, u = e^x cos y ─────────────────────
term = lambda j, p: (complex(*p) ** j).real
P2 = (1.0, 1.0); R2 = [(str(m), N(sum(term(j, P2) / math.factorial(j) for j in range(m + 1)), 5)) for m in (1, 2, 4, 8)]; L2 = U(P2); assert abs(float(R2[-1][1].replace("−", "-")) - L2) < 1e-3

# ── beats 3, 4: u = log | p - x | , p = ( 1 , 0 ) ───────────────────
LG = lambda p: math.log(math.hypot(p[0] - 1, p[1])); ser = lambda p, m: -sum(term(j, p) / j for j in range(1, m + 1))
assert abs(lap(LG, (0.3, 0.2))) < 1e-4
big = lambda v: N(v, 3) if abs(v) < 1e4 else ("− " if v < 0 else "") + "1 0".replace(" ", "") + "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)] for c in str(int(round(math.log10(abs(v))))))
R3 = [(str(m), N(ser((0.5, 0.5), m), 3), N(ser((0.9, 0.0), m), 3), big(ser((-1.1, 0.0), m))) for m in (5, 20, 80, 200)]
T3 = [LG(q) for q in ((0.5, 0.5), (0.9, 0.0), (-1.1, 0.0))]; assert near([ser((0.5, 0.5), 200), ser((0.9, 0.0), 400)], T3[:2], 1e-4) and abs(ser((-1.1, 0.0), 200)) > 1e4
Q = (0.6, 0.6); mono = lambda p, m: sum(math.comb(j, i) * abs(p[0]) ** (j - i) * abs(p[1]) ** i / j for j in range(1, m + 1) for i in range(0, j + 1, 2))
R4 = [(str(m), N(ser(Q, m)), N(mono(Q, m), 1)) for m in (5, 10, 20, 40, 60)][:4]; assert abs(ser(Q, 200) - LG(Q)) < 1e-6 and mono(Q, 200) > 1e10

# ── beat 6: a smooth function that is flat at 0 ─────────────────────
BUMP = lambda t: math.exp(-1 / t ** 2) if t else 0.0; R6 = [(f"{t:g}", N(BUMP(t), 5), N(t ** 3, 5)) for t in (0.2, 0.4, 0.6, 1.0)]

# ── beat 7: derivatives against the values further out ──────────────
R7 = []
for k in (1, 2, 5, 10):
 a = max(math.hypot(*(dk(lambda p: (complex(*(p if i == 0 else p[::-1])) ** k).real if i == 0 else (complex(p[1], p[0]) ** k).real, ((0.5 * math.cos(t), 0.5 * math.sin(t)) if i == 0 else (0.5 * math.sin(t), 0.5 * math.cos(t))), 1, 1e-4) for i in (0, 1))) for t in (0.0, 0.7, 1.9)); assert abs(a - k * 0.5 ** (k - 1)) < 1e-5; R7.append((str(k), N(a), str(k)))
# ── beat 9: a converging sequence and its derivatives on | x | <= 1/2
tail = lambda k: -math.log(0.5) - sum(0.5 ** j / j for j in range(1, k + 1)); dtail = lambda k: 2 - sum(0.5 ** (j - 1) for j in range(1, k + 1))
R9 = [(str(k), N(tail(k), 5), N(dtail(k), 5), N(1 / k, 3), str(k)) for k in (1, 2, 5, 10)]


class AdvCalcE142Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 142

 MODE_LABEL = {
  0: {"zh": "只假設兩次，得到無限次", "en": "assume two, get infinitely many"},
  1: {"zh": "命題 6.1：微分積分核", "en": "Proposition 6.1: differentiate the kernel"},
  2: {"zh": "(6.2)：Taylor 級數", "en": "(6.2): the Taylor series"},
  3: {"zh": "收斂到多遠", "en": "how far it converges"},
  4: {"zh": "要照次數加", "en": "add by degree"},
  5: {"zh": "命題 6.3：一小塊決定全部", "en": "Proposition 6.3: a small piece decides"},
  6: {"zh": "一般的光滑函數做不到", "en": "smooth functions fail this"},
  7: {"zh": "(6.3)：導數被函數值控制", "en": "(6.3): values control derivatives"},
  8: {"zh": "(6.4)：緊緻集上的版本", "en": "(6.4): on compact sets"},
  9: {"zh": "命題 6.4：極限也調和", "en": "Proposition 6.4: limits are harmonic"},
  10: {"zh": "調和函數很硬", "en": "harmonic functions are rigid"},
 }

 def _reg(self, balls, pts=()):
  w = self._fig(-1.85, -1.15, 1.85, 1.15); B = lambda t: ((1.65 + 0.14 * math.cos(3 * t)) * math.cos(t), (1.0 + 0.08 * math.sin(2 * t)) * math.sin(t)); f = [self._path(w, [B(2 * PI * k / 90) for k in range(91)], DIM, 2.4)]
  return w, f + [self._arc(w, 0, 2 * PI, c, b, r=r, c=p) for p, r, c, b in balls] + [self._dot(self._pt(w, *p), c, 0.065) for p, c in pts]

 def _b0(self):
  w, f = self._reg([((0.2, 0.05), 0.75, ACCENT_B, 2.8), ((0.2, 0.05), 0.5, ACCENT_A, 2.0)], [((0.2, 0.05), WARN)])
  return self._page(f, [("U", DIM), ("S ₍ R ₎", ACCENT_B), ("‖ x ‖ ≤ R ₁", ACCENT_A)],
   ("一個變數時，不會這樣", "one real variable is different"),
   ("定義調和函數，只要求兩次連續的導數。但是在 U 裡任一點周圍放一個小球，用 Poisson 公式表示，就有所有階的導數",
    "being harmonic asks for two continuous derivatives only. But put a small ball around any point of U and use the Poisson formula: derivatives of all orders exist",
    "比較 | x | ³：它有兩次連續的導數 6 | x |，第三次在 0 就沒有了。Δ u = 0 這條方程，排除了這種情形",
    "compare | x | ³: it has the continuous second derivative 6 | x |, but no third one at 0. The equation Δ u = 0 rules such things out"),
   rows=[("| x | ³   :   6 | x |   ,   ?", DIM), ("Δ u = 0   :   D ᵅ u   ,   α = 1 , 2 , 3 , …", ACCENT_A)])

 def _b1(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3)]
  for k in range(16): c = (math.cos(PI / 8 * k), math.sin(PI / 8 * k)); f += [self._seg(w, c, X, DIM, 0.6 + 4 * poisson(X, c))]
  return self._page(f + [self._dot(self._pt(w, *X), WARN, 0.075)], [("y", ACCENT_B), ("x", WARN)],
   ("微分 x，u 沒有被微分", "u itself is not differentiated"),
   ("在 (5.3) 裡，x 只出現在積分核，不在 u 裡面。x 離球面有一段距離，分母不會是零，所以可以在積分號裡微分任意多次",
    "in (5.3) the variable x occurs in the kernel only, not in u. Away from the sphere the denominator is not zero, so we may differentiate under the integral at will",
    "右表 u = e ˣ cos y，x = ( 0.3 , 0.2 )。中欄只用邊界的值，它對 x ₁ 的每一階導數都是自己",
    "the table has u = e ˣ cos y at x = ( 0.3 , 0.2 ). The middle column uses boundary values only; every derivative in x ₁ equals u itself"),
   grid=(("k", "∫ u ∂ ᵏ P d S", "∂ ᵏ u"), tab(R1)), xs=(1.45, 3.35, 5.25), w=1.6)

 def _b2(self):
  w = self._fig(-1.15, -0.2, 1.15, 3.1); f = self._cross(w, -1.05, 1.05, 0, 3.0); T = [k / 30 for k in range(-30, 31)]
  f += [self._path(w, [(t, math.exp(t)) for t in T], ACCENT_A, 3.2), self._path(w, [(t, 1 + t) for t in T], DIM, 1.8), self._path(w, [(t, 1 + t + t * t / 2) for t in T], ACCENT_B, 2)]
  return self._page(f, [("u ( x , 0 )   =   e ˣ", ACCENT_A), ("m   =   1", DIM), ("m   =   2", ACCENT_B)],
   (f"u(1, 1) = {L2:.5f}", f"u(1, 1) = {L2:.5f}"),
   ("積分核可以展開成 x 的冪級數，逐項積分，就得到 u 的 Taylor 級數。係數由原點的各階導數決定",
    "the kernel can be expanded in powers of x. Integrating term by term gives the Taylor series of u, with coefficients given by the derivatives at the origin",
    "右表 u = e ˣ cos y，在點 ( 1 , 1 )，加到 m 次為止。每一個次數的部分，本身也是調和多項式",
    "the table is for u = e ˣ cos y at ( 1 , 1 ), summing up to degree m. The part of each degree is a harmonic polynomial by itself"),
   grid=(("m", "Σ ₍ |α| ≤ m ₎ D ᵅ u ( 0 ) x ᵅ / α !"), tab(R2)), xs=(1.40, 4.00), w=(0.8, 2.9))

 def _b3(self):
  w = self._fig(-1.45, -1.3, 1.45, 1.3); f = self._cross(w, -1.4, 1.4, -1.2, 1.2) + [self._arc(w, 0, 2 * PI, ACCENT_B, 2.8), self._dot(self._pt(w, 1, 0), WARN, 0.08)] + [self._dot(self._pt(w, *p), c, 0.06) for p, c in (((0.5, 0.5), ACCENT_A), ((0.9, 0), ACCENT_A), ((-1.1, 0), INK))]
  return self._page(f, [("p", WARN), ("‖ x ‖ < 1", ACCENT_B), ("( − 1.1 , 0 )", INK)],
   ("最後一欄發散", "the last column diverges"),
   ("級數在整個球裡都收斂，只要 u 在球裡調和。例如 u = log ‖ x − p ‖，p = ( 1 , 0 )，除了 p 以外都調和，所以可以用到半徑 1",
    "the series converges in the whole ball in which u is harmonic. Take u = log ‖ x − p ‖ with p = ( 1 , 0 ), harmonic except at p: the radius is 1",
    "出了球就不行，即使 u 在 ( − 1.1 , 0 ) 完全沒有問題。三個點的真值是 − 0.347、− 2.303、0.742",
    "outside it fails, although u is perfectly fine at ( − 1.1 , 0 ). The true values at the three points are − 0.347, − 2.303 and 0.742"),
   grid=(("m", "( 0.5 , 0.5 )", "( 0.9 , 0 )", "( − 1.1 , 0 )"), tab(R3)), xs=(1.10, 2.65, 4.20, 5.65), w=(0.7, 1.3, 1.3, 1.3))

 def _b4(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2.8), self._path(w, [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)], ACCENT_A, 2.8), self._dot(self._pt(w, *Q), WARN, 0.075)]
  return self._page(f, [("‖ x ‖ < 1", ACCENT_B), ("| x | + | y | < 1", ACCENT_A), ("( 0.6 , 0.6 )", WARN)],
   ("中欄收斂，右欄爆炸", "the middle settles, the right explodes"),
   ("這裡要小心：「收斂」是指先把同次數的項加起來。如果把單項式一個一個拆開，在圓和菱形之間的點，就不收斂了",
    "a caution: convergence means that terms of equal degree are added first. Split into single monomials, the series fails at points between the diamond and the circle",
    "書上 486 頁沒有說明這一點。右表是同一個 u 在 ( 0.6 , 0.6 )，最後一欄是單項式絕對值的和",
    "the book does not mention this on page 486. The table has the same u at ( 0.6 , 0.6 ); the last column adds the absolute values of the monomials"),
   grid=(("m", "Σ u ₍ j ₎", "Σ | c ₍ α ₎ x ᵅ |"), tab(R4)), xs=(1.45, 3.20, 5.15), w=(0.8, 1.5, 1.9))

 def _b5(self):
  c = [((-1.2, -0.1), 0.34), ((-0.95, 0.05), 0.42), ((-0.6, 0.12), 0.5), ((-0.15, 0.1), 0.6), ((0.4, 0.0), 0.68), ((0.9, -0.05), 0.5)]
  w, f = self._reg([(p, r, ACCENT_A, 1.9) for p, r in c], [((-1.2, -0.1), WARN), ((1.2, 0.0), INK)])
  return self._page(f, [("W   :   u   =   v", WARN), ("y", INK)],
   ("一個球傳給下一個球", "each ball passes it on"),
   ("命題 6.3：兩個調和函數，在連通的 U 裡某一點的所有導數都相同，就處處相同。在一小塊開集上相同，也就夠了",
    "Proposition 6.3: if two harmonic functions on a connected U have all derivatives equal at one point, they are equal everywhere. Agreement on a small open set is enough",
    "在第一個球裡，級數相同，所以函數相同；下一個球的球心在第一個球裡，導數也相同，就這樣一路傳下去",
    "in the first ball the series agree, so the functions agree. The centre of the next ball lies in the first, so its derivatives agree too, and so on"),
   rows=[("D ᵅ u ( x )   =   D ᵅ v ( x )   ,   α = 0 , 1 , 2 , …", WARN), ("B ₁   ,   B ₂   ,   …   :   u   =   v", ACCENT_A), ("U   :   u   =   v", INK)])

 def _b6(self):
  w = self._fig(-1.3, -0.15, 1.3, 0.7); f = self._cross(w, -1.25, 1.25, 0, 0.65); T = [k / 40 for k in range(-48, 49)]
  f += [self._path(w, [(t, BUMP(t)) for t in T], ACCENT_A, 3.2), self._path(w, [(t, 0) for t in T], ACCENT_B, 2.6)]
  return self._page(f, [("exp ( − 1 / x ² )", ACCENT_A), ("0", ACCENT_B)],
   ("比任何次方都平", "flatter than any power"),
   ("一般的光滑函數沒有這種性質。函數 exp ( − 1 / x ² ) 在 0 的每一階導數都是零，跟零函數一樣，可是離開 0 就不是零",
    "general smooth functions do not behave like this. All derivatives of exp ( − 1 / x ² ) at 0 are zero, like those of the zero function, yet it is not zero elsewhere",
    "所以它的 Taylor 級數是零，並不等於它自己。這是我們加的對照，它當然不是調和函數",
    "so its Taylor series is zero and does not represent it. This contrast is ours; of course the function is not harmonic"),
   grid=(("x", "exp ( − 1 / x ² )", "x ³"), tab(R6)), xs=(1.35, 3.25, 5.25), w=1.6)

 def _b7(self):
  w = self._fig(-1.25, -1.25, 1.25, 1.25); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._arc(w, 0, 2 * PI, ACCENT_A, 2.4, r=0.5), self._seg(w, (0.5, 0), (1, 0), WARN, 2.6)]
  return self._page(f, [("max | u |   =   1", ACCENT_B), ("max | D u |", ACCENT_A), ("R − R ₁", WARN)],
   ("右欄的導數沒有限制", "on the right there is no limit"),
   ("在小一點的球裡，每一階導數的大小，都被外面球面上 | u | 的最大值控制。常數只跟階數、R 和 R ₁ 有關，跟 u 無關",
    "in a smaller ball the size of every derivative is controlled by the maximum of | u | on the outer sphere. The constant depends on the order, R and R ₁, not on u",
    "右表 R = 1、R ₁ = 1 / 2：中欄是 Re z ᵏ 的梯度最大值，不會變大；sin k x 也都不超過 1，梯度卻是 k",
    "in the table R = 1 and R ₁ = 1 / 2. The middle column, the largest gradient of Re z ᵏ, stays bounded; sin k x is bounded by 1 as well, but its gradient reaches k"),
   grid=(("k", "Re z ᵏ", "sin k x"), tab(R7)), xs=(1.45, 3.35, 5.25), w=1.6)

 def _b8(self):
  w, f = self._reg([((x, y), 0.36, ACCENT_A, 1.6) for x, y in ((-0.45, 0.2), (0.05, 0.25), (0.5, 0.15), (-0.4, -0.2), (0.1, -0.22), (0.5, -0.15))]); E = lambda a, b: [(a * math.cos(2 * PI * k / 60), b * math.sin(2 * PI * k / 60)) for k in range(61)]
  f += [self._path(w, E(0.68, 0.36), WARN, 3), self._path(w, E(1.2, 0.75), ACCENT_B, 2.6)]
  return self._page(f, [("K ₁", WARN), ("K ₂", ACCENT_B), ("U", DIM)],
   ("常數要取最大的", "take the largest constant"),
   ("區域是什麼形狀都可以。K ₁ 在 K ₂ 的內部，都是緊緻的，那麼 K ₁ 上的導數，就被 K ₂ 上 | u | 的最大值控制",
    "the region may have any shape. If K ₁ lies in the interior of K ₂ and both are compact, derivatives on K ₁ are controlled by the maximum of | u | on K ₂",
    "用有限個小球蓋住 K ₁，每個球給一個常數。書上 487 頁說取最小的，應該是取最大的",
    "cover K ₁ by finitely many small balls, each with its own constant. Page 487 says to use the smallest of these; it should be the largest"),
   rows=[("K ₁   ⊂   int K ₂   ⊂   K ₂   ⊂   U", INK), ("B ₁ , … , B ₍ m ₎   :   c ₁ , … , c ₍ m ₎", ACCENT_A), ("c   =   max ( c ₁ , … , c ₍ m ₎ )", WARN)])

 def _b9(self):
  w = self._fig(-0.1, -0.15, 1.1, 1.15); f = self._cross(w, 0, 1.05, 0, 1.1); T = [0.66 * k / 40 for k in range(41)]
  f += [self._path(w, [(1.5 * t, sum(t ** j / j for j in range(1, m + 1))) for t in T], c, b) for m, c, b in ((1, DIM, 1.6), (2, ACCENT_B, 2.0), (60, ACCENT_A, 3.2))]
  return self._page(f, [("u ₁", DIM), ("u ₂", ACCENT_B), ("u", ACCENT_A)],
   ("左邊兩欄一起變小", "the left pair shrinks together"),
   ("命題 6.4：一列調和函數，在緊緻集上均勻收斂，那麼各階導數也均勻收斂，所以極限仍然是調和函數",
    "Proposition 6.4: if harmonic functions converge uniformly on compact sets, so do their derivatives of every order, and therefore the limit is harmonic",
    "u ₖ 是 Σ Re z ʲ / j 的前 k 項，右表是 ‖ x ‖ ≤ 1 / 2 上的誤差。對照 sin ( k ² x ) / k：自己趨近零，導數卻到 k",
    "u ₖ is the sum of the first k terms Re z ʲ / j; the errors are for ‖ x ‖ ≤ 1 / 2. In contrast sin ( k ² x ) / k tends to zero, but its derivative reaches k"),
   grid=(("k", "| u − u ₖ |", "| D ( u − u ₖ ) |", "1 / k", "k"), tab(R9)), xs=(1.00, 2.25, 3.80, 5.05, 5.85), w=(0.5, 1.2, 1.5, 0.8, 0.5))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.62, "( 5.3 )", INK, 1.4)] + [self._sbox(FIG[0] + dx, -0.40, s, c, 0.92) for dx, s, c in ((-1.02, "D ᵅ u", ACCENT_A), (0, "Σ x ᵅ", ACCENT_B), (1.02, "lim u ₖ", WARN))] + self._arrow((FIG[0] - 0.3, 0.38), (FIG[0] - 0.9, -0.14), DIM) + self._arrow((FIG[0], 0.38), (FIG[0], -0.14), DIM) + self._arrow((FIG[0] + 0.3, 0.38), (FIG[0] + 0.9, -0.14), DIM)
  return self._page(f, [("Δ u   =   0", INK)],
   ("都來自同一條公式", "all from a single formula"),
   ("整理一下：調和函數有所有階的導數，等於自己的 Taylor 級數，一小塊就決定全部，而且極限也調和",
    "to sum up: harmonic functions have derivatives of all orders, equal their Taylor series, are decided by a small piece, and have harmonic limits",
    "下一集再加一個條件：u 不是負的。光是這樣，就能比較兩點的值，並且得到 Harnack 定理",
    "the next episode adds one condition: u is not negative. That alone lets us compare the values at two points, and leads to Harnack's theorem"),
   rows=[("u   ∈   C ²      ⇒      u   ∈   C ∞", ACCENT_A), ("W   :   u = v      ⇒      U   :   u = v", ACCENT_B), ("u ₖ → u      ⇒      D ᵅ u ₖ → D ᵅ u", WARN)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE142ZH, AdvCalcE142EN = make(AdvCalcE142Base, "142", prefix="AdvCalcE")

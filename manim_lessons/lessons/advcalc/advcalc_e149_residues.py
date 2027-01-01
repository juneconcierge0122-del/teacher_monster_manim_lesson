"""advcalc E149 -- chapter 12, section 13 (book pp. 503 - 508).

A problem set on the calculus of residues. The episode states the definitions
and results and checks them on examples; the exercises are not solved.

Misprints changed here: 13.12 needs the derivative in z-bar twice; 13.14 has U
for g; on p. 507 the integral needs a > 1, a sum sign is superfluous and the
partial fraction has the wrong sign (the result is right). Ours: all examples
and numbers.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.potential import about, disc, gauss
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

import cmath
PI = math.pi
def cf(z, k=4):
 a, b = (0.0 if abs(v) < 0.5 * 10 ** -k else v for v in (z.real, z.imag)); f = lambda v: f"{abs(v):.{k}f}".rstrip("0").rstrip(".")
 if b == 0: return ("− " if a < 0 else "") + f(a)
 im = ("" if f(b) == "1" else f(b) + " ") + "i"
 return (("− " if a < 0 else "") + f(a) + (" − " if b < 0 else " + ") if a else ("− " if b < 0 else "")) + im
N = lambda v, k=4: ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")
h = 1e-4
dx = lambda f, z: (f(z + h) - f(z - h)) / 2 / h
dy = lambda f, z: (f(z + 1j * h) - f(z - 1j * h)) / 2 / h
dz = lambda f, z: (dx(f, z) - 1j * dy(f, z)) / 2
db = lambda f, z: (dx(f, z) + 1j * dy(f, z)) / 2
def loop(f, c=0, r=1.0, n=400):
 """Integral of f dz round a circle, by n equal steps."""
 w = [cmath.exp(2j * PI * k / n) for k in range(n)]; return sum(f(c + r * u) * 1j * r * u for u in w) * 2 * PI / n
def poly(f, pts):
 return sum(gauss(lambda t: f(a + (b - a) * (t + 1) / 2) * (b - a) / 2, -1, 1) for a, b in zip(pts, pts[1:] + pts[:1]))
sq, cj, ab = (lambda z: z * z), (lambda z: z.conjugate()), (lambda z: z * z.conjugate())
# beat 0: at z = 1 + 2 i
z0 = 1 + 2j; R0 = [(s, cf(f(z0), 3), cf(dz(f, z0), 3), cf(db(f, z0), 3)) for s, f in (("z ²", sq), ("z̄", cj), ("z z̄", ab), ("x", lambda z: complex(z.real)))]
# beat 1: the Jacobian determinant of z -> f ( z ) against | f ' |^2
R1 = []
for s, f, z in (("z ²", sq, 1 + 0.5j), ("z ³", lambda z: z ** 3, 1 + 0.5j), ("1 / z", lambda z: 1 / z, 1 + 0.5j), ("e ᶻ", cmath.exp, 1 + 0.5j)):
 a, b = dx(f, z), dy(f, z); J = a.real * b.imag - a.imag * b.real; assert abs(J - abs(dz(f, z)) ** 2) < 1e-6 and abs(db(f, z)) < 1e-6; R1.append((s, N(J), N(abs(dz(f, z)) ** 2)))
# beat 2: circle of radius 1 about 1 / 2 , both sides
R2 = []
for s, g in (("z ²", sq), ("z̄", cj), ("z̄ ²", lambda z: z.conjugate() ** 2), ("z z̄", ab)):
 a = loop(g, 0.5); b = 2j * disc(lambda p: db(g, complex(*p)), 1.0, (0.5, 0.0)); assert abs(a - b) < 1e-6; R2.append((s, cf(a), cf(b)))
# beat 3: a circle and a square round 0
SQ = [2 + 2j, -2 + 2j, -2 - 2j, 2 - 2j]; R3 = []
for s, f in (("z ²", sq), ("e ᶻ", cmath.exp), ("1 / z ²", lambda z: 1 / z ** 2), ("1 / z", lambda z: 1 / z)):
 a, b = loop(f), poly(f, SQ); assert abs(a - b) < 1e-6; R3.append((s, cf(a), cf(b)))
# beat 4: e^a from n values on the unit circle
a4 = 0.3 + 0.2j; E4 = cmath.exp(a4); R4 = []
for n in (4, 8, 16, 32): v = loop(lambda z: cmath.exp(z) / (z - a4), n=n) / (2j * PI); R4.append((str(n), cf(v, 6), f"{abs(v - E4):.1e}".replace("e-0", " · 10 ⁻ ").replace("e-", " · 10 ⁻ ")))
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"); R4 = [(a, b, c.split("⁻ ")[0] + "⁻ " + " ".join(c.split("⁻ ")[1].translate(SUP))) for a, b, c in R4]
# beat 5: functions which are not holomorphic, two terms
R5 = []
for s, g in (("z ²", sq), ("z̄", cj), ("z z̄", ab), ("z + z̄ ²", lambda z: z + z.conjugate() ** 2)):
 A = loop(lambda z: g(z) / (z - a4)) / (2j * PI); B = -about(lambda p: db(g, complex(*p)) / (complex(*p) - a4), (0.3, 0.2)) / PI; assert abs(A + B - g(a4)) < 1e-4, (s, A, B); R5.append((s, cf(A, 3), cf(B, 3), cf(g(a4), 3)))
# beat 6: poles at 0 (double), 1 and 3
F6 = lambda z: (z + 1) / (z * z * (z - 1) * (z - 3)); R6 = []
for s, c, r in (("0", 0, 0.5), ("1", 1, 0.5), ("3", 3, 0.5), ("0 , 1", 0, 2), ("0 , 1 , 3", 0, 4)): R6.append((s, N((loop(F6, c, r, 2000) / (2j * PI)).real)))
assert abs(sum(float(R6[k][1].replace("−", "-")) for k in (0, 1)) - float(R6[3][1].replace("−", "-"))) < 2e-4
# beat 7: integral of 1 / ( a + cos t ) over [ 0 , pi ]
R7 = []
for s, a in (("1.01", 1.01), ("1.25", 1.25), ("2", 2.0), ("5", 5.0)):
 v = sum(1 / (a + math.cos(2 * PI * k / 4000)) for k in range(4000)) * PI / 4000; assert abs(v - PI / math.sqrt(a * a - 1)) < 1e-6; a1 = -a + math.sqrt(a * a - 1); R7.append((s, N(a1), N(v), N(PI / math.sqrt(a * a - 1))))
# beat 8: 1 / ( 1 + x^4 ) , half circle of radius R
f8 = lambda z: 1 / (1 + z ** 4); R8 = []
for R in (2, 5, 20, 100):
 n = 40; A = 2 * sum(gauss(f8, a, b) for a, b in zip([R * (k / n) ** 2 for k in range(n)], [R * ((k + 1) / n) ** 2 for k in range(n)])); B = gauss(lambda t: f8(R * cmath.exp(1j * t)) * 1j * R * cmath.exp(1j * t), 0, PI); assert abs(A + B - PI / math.sqrt(2)) < 1e-6; R8.append((str(R), N(A, 5), cf(B, 5), N((A + B).real, 5)))
# beat 9: 1 / ( x^2 + 1 )^n , x = tan s
R9 = []
for n in (1, 2, 3, 5): v = gauss(lambda s: math.cos(s) ** (2 * n - 2), -PI / 2, PI / 2); e = PI / 4 ** (n - 1) * math.factorial(2 * n - 2) / math.factorial(n - 1) ** 2; assert abs(v - e) < 1e-9; R9.append((str(n), N(v, 5), N(e, 5)))


class AdvCalcE149Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 149

 MODE_LABEL = {
  0: {"zh": "把平面看成複數", "en": "the plane as complex numbers"},
  1: {"zh": "全純函數", "en": "holomorphic functions"},
  2: {"zh": "(13.12)：Stokes 定理的複數樣子", "en": "(13.12): Stokes with complex numbers"},
  3: {"zh": "(13.13)：繞一圈是零", "en": "(13.13): zero round a loop"},
  4: {"zh": "(13.15)：邊界決定裡面", "en": "(13.15): the boundary decides"},
  5: {"zh": "(13.14)：不全純時的修正", "en": "(13.14): the general correction"},
  6: {"zh": "(13.16)：留數", "en": "(13.16): residues"},
  7: {"zh": "繞單位圓的積分", "en": "integrals round the unit circle"},
  8: {"zh": "整條實數線上的積分", "en": "integrals over the whole line"},
  9: {"zh": "(13.20)：一個漂亮的結果", "en": "(13.20): a neat result"},
  10: {"zh": "第 12 章結束", "en": "the end of chapter 12"},
 }

 def _b0(self):
  w = self._fig(-2.6, -2.4, 2.9, 2.4); f = self._cross(w, -2.6, 2.9, -2.4, 2.4) + self._vec(w, (0, 0), (1, 2), ACCENT_A, 3) + self._vec(w, (0, 0), (1, -2), ACCENT_B, 3)
  return self._page(f, [("z   =   x + i y", ACCENT_A), ("z̄   =   x − i y", ACCENT_B)],
   ("只有第一列的最後一欄是零", "only the first row ends in 0"),
   ("最後一節是一組習題，談留數的計算。我們只介紹定義和結果，配上例子驗算，不寫習題的解答",
    "the last section is a problem set on the calculus of residues. We present the definitions and results with numerical checks, and leave the exercises to you",
    "平面上的點寫成 z = x + i y，微分改用 z 和 z̄ 兩個方向。右表在 z = 1 + 2 i：函數的值和兩個導數",
    "write points of the plane as z = x + i y and differentiate in z and z̄ instead. The table is at z = 1 + 2 i: the value and both derivatives"),
   grid=(("f", "f ( z )", "∂ f / ∂ z", "∂ f / ∂ z̄"), tab(R0)), xs=(1.30, 2.75, 4.20, 5.60), w=(0.7, 1.3, 1.3, 1.3))

 def _b1(self):
  w = self._fig(-1.0, -0.1, 4.2, 4.1); g = lambda x, y: ((x + 1j * y) ** 2); f = []
  L, R = self._win([((0.0, 0.0), (1.5, 1.5))], FIG[0] - 1.0, FIG[1], 1.2, 1.2), self._win([((-2.25, 0.0), (2.25, 4.5))], FIG[0] + 0.75, FIG[1], 1.6, 1.6)
  for k in range(7):
   c = k / 4; f += [self._seg(L, (c, 0), (c, 1.5), ACCENT_A, 1.8), self._seg(L, (0, c), (1.5, c), ACCENT_B, 1.8)]
   A, B = [g(c, j / 20 * 1.5) for j in range(21)], [g(j / 20 * 1.5, c) for j in range(21)]; f += [self._path(R, [(z.real, z.imag) for z in A], ACCENT_A, 1.8), self._path(R, [(z.real, z.imag) for z in B], ACCENT_B, 1.8)]
  return self._page(f, [("z   ↦   z ²", INK), ("∂ f / ∂ z̄   =   0", ACCENT_A)],
   ("直角還是直角", "right angles stay right"),
   ("對 z̄ 的導數是零，就叫作全純函數。多項式、eᶻ、它們的乘積與合成，都是全純的",
    "if the derivative in z̄ is zero, the function is called holomorphic. Polynomials, eᶻ, products and compositions of these are all holomorphic",
    "看成平面的映射，它保持角度，面積放大 | f ′ | ² 倍。右表在 z = 1 + i / 2，用數值微分分別算兩邊",
    "as a map of the plane it preserves angles and multiplies area by | f ′ | ². The table is at z = 1 + i / 2, both sides by numerical derivatives"),
   grid=(("f", "det", "| f ′ | ²"), tab(R1)), xs=(1.60, 3.45, 5.30), w=1.5)

 def _b2(self):
  w = self._fig(-0.8, -1.15, 1.8, 1.15); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3, c=(0.5, 0))] + self._vec(w, (1.5, -0.05), (0, 0.22), ACCENT_B, 3) + [self._sym(0.10, "U", INK, 20, x=FIG[0], w=0.5)]
  return self._page(f, [("∮   :   ∂ U", ACCENT_B), ("∫ ∫   :   U", INK)],
   ("兩欄分別積分，相同", "integrated separately, equal"),
   ("對 g d z 用 Stokes 定理：繞邊界一圈的積分，等於 2 i 乘上 ∂ g / ∂ z̄ 在裡面的積分",
    "apply Stokes' theorem to g d z: the integral round the boundary equals 2 i times the integral of ∂ g / ∂ z̄ over the inside",
    "書上 505 頁這一題把 z̄ 印成 z，由前一題就知道是 z̄。右表是圓心 1 / 2、半徑 1 的圓盤",
    "on page 505 this exercise prints z where z̄ is meant, as the one before it shows. The table uses the disc of radius 1 about 1 / 2"),
   grid=(("g", "∮ g d z", "2 i ∫ ∂ g / ∂ z̄"), tab(R2)), xs=(1.50, 3.25, 5.15), w=1.7)

 def _b3(self):
  w = self._fig(-2.3, -2.2, 2.3, 2.2); f = [self._poly(w, [(z.real, z.imag) for z in SQ], ACCENT_A, 3), self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._dot(self._pt(w, 0, 0), WARN, 0.075)]
  return self._page(f, [("‖ z ‖ = 1", ACCENT_B), ("□", ACCENT_A), ("0", WARN)],
   ("最後一列是 2 π i", "the last row is 2 π i"),
   ("所以全純函數繞邊界一圈的積分是零。中間有洞的時候，換一條路繞同一個洞，積分不變",
    "so a holomorphic function has integral zero round a boundary. And if there is a hole, any other loop round the same hole gives the same integral",
    "右表是單位圓和邊長 4 的正方形。後兩列在原點沒有定義：1 / z ² 還是零，1 / z 卻是 2 π i",
    "the table compares the unit circle with a square of side 4. The last two are not defined at 0: for 1 / z ² the integral is still zero, for 1 / z it is 2 π i"),
   grid=(("f", "∮   :   ‖ z ‖ = 1", "∮   :   □"), tab(R3)), xs=(1.50, 3.25, 5.15), w=1.7)

 def _b4(self):
  w = self._fig(-1.15, -1.1, 1.15, 1.1); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 2.6)] + [self._dot(self._pt(w, math.cos(PI * k / 8), math.sin(PI * k / 8)), ACCENT_B, 0.05) for k in range(16)] + [self._dot(self._pt(w, 0.3, 0.2), WARN, 0.08)]
  return self._page(f, [("ξ", WARN), ("z", ACCENT_B), ("n   =   16", DIM)],
   ("圓周上幾個點就很準", "a few points already suffice"),
   ("全純函數在裡面一點 ξ 的值，等於 f ( z ) / ( z − ξ ) 繞邊界一圈的積分，除以 2 π i。邊界上的值決定了一切",
    "the value of a holomorphic function at a point ξ inside is the integral of f ( z ) / ( z − ξ ) round the boundary, divided by 2 π i. The boundary values decide everything",
    "右表 f = eᶻ、ξ = 0.3 + 0.2 i，只用單位圓上平均分布的 n 個點。點數加倍，誤差就小得多",
    "the table has f = eᶻ and ξ = 0.3 + 0.2 i, using only n equally spaced points of the circle. Doubling n reduces the error enormously"),
   grid=(("n", "( 1 / 2 π i ) ∮ f d z / ( z − ξ )", "| f ( ξ ) − … |"), tab(R4)), xs=(1.10, 3.05, 5.30), w=(0.6, 2.4, 1.5))

 def _b5(self):
  w = self._fig(-1.15, -1.1, 1.15, 1.1); f = [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._arc(w, 0, 2 * PI, WARN, 2, r=0.22, c=(0.3, 0.2)), self._dot(self._pt(w, 0.3, 0.2), WARN, 0.06)]
  return self._page(f, [("∂ U", ACCENT_B), ("ξ", WARN), ("U − B", DIM)],
   ("兩項加起來就是 g ( ξ )", "the two terms add up to g ( ξ )"),
   ("函數不全純的時候，還要加上裡面的一項。先挖掉 ξ 周圍的小圓盤，用 Stokes 定理，再讓小圓盤縮小",
    "if the function is not holomorphic, a term from the inside is added. Remove a small disc about ξ, apply Stokes' theorem, and let the disc shrink",
    "書上 506 頁的公式把 g 印成 U。右表在單位圓盤上，ξ = 0.3 + 0.2 i，A 是邊界的一項，B 是裡面的一項",
    "on page 506 the formula has U where g is meant. The table is on the unit disc with ξ = 0.3 + 0.2 i; A is the boundary term, B the inside term"),
   grid=(("g", "A", "B", "g ( ξ )"), tab(R5)), xs=(1.15, 2.45, 3.95, 5.50), w=(0.8, 1.20, 1.25, 1.25))

 def _b6(self):
  w = self._fig(-1.1, -1.5, 4.0, 1.5); f = [self._path(w, [(1.45 + 2.45 * math.cos(t), 1.25 * math.sin(t) + 0.12 * math.sin(2 * t)) for t in [2 * PI * k / 80 for k in range(81)]], ACCENT_B, 3)]
  for c in (0, 1, 3): f += [self._arc(w, 0, 2 * PI, ACCENT_A, 2.2, r=0.38, c=(c, 0)), self._dot(self._pt(w, c, 0), WARN, 0.06)]
  return self._page(f, [("0 , 1 , 3", WARN), ("∂ U", ACCENT_B), ("∮ / 2 π i", ACCENT_A)],
   ("繞全部等於各個相加", "the whole is the sum of parts"),
   ("如果 f 只在幾個點有奇點，繞大圈的積分，等於繞每個點的小圈相加。每個點的貢獻，只看 ( z − a ) ⁻ ¹ 的係數，叫作留數",
    "if f is singular only at a few points, a large loop equals the sum of small loops round them. Each point contributes only the coefficient of ( z − a ) ⁻ ¹, called the residue",
    "右表 f = ( z + 1 ) / z ² ( z − 1 ) ( z − 3 )，圈住不同的點，積分再除以 2 π i",
    "the table has f = ( z + 1 ) / z ² ( z − 1 ) ( z − 3 ), with loops round different points, divided by 2 π i"),
   grid=(("{ a }", "∮ f d z / 2 π i"), tab(R6)), xs=(2.10, 4.60), w=2.0)

 def _b7(self):
  w = self._fig(-4.1, -1.35, 1.35, 1.35); a = 2.0; q = math.sqrt(3); f = self._cross(w, -4.1, 1.35, -1.3, 1.3) + [self._arc(w, 0, 2 * PI, ACCENT_B, 3), self._dot(self._pt(w, -a + q, 0), WARN, 0.075), self._dot(self._pt(w, -a - q, 0), DIM, 0.075)]
  return self._page(f, [("a ₍ 1 ₎ = − a + √ ( a ² − 1 )", WARN), ("a ₍ 2 ₎ = − a − √ ( a ² − 1 )", DIM), ("| z | = 1", ACCENT_B)],
   ("圓裡面只有一個奇點", "one singular point inside"),
   ("含 cos θ 和 sin θ 的積分，令 z = e ⁱᶿ，就變成繞單位圓的積分，只要找圓裡面的留數。例子是 1 / ( a + cos θ )",
    "for integrals in cos θ and sin θ put z = e ⁱᶿ; they become integrals round the unit circle, and only the residues inside matter. The example is 1 / ( a + cos θ )",
    "書上 507 頁寫 a > 0，應該是 a > 1，否則分母會是零；部分分式也差一個負號，不過最後的結果是對的",
    "page 507 says a > 0, but a > 1 is needed, or the denominator vanishes; the partial fraction is also off by a sign, though the final result is correct"),
   grid=(("a", "a ₍ 1 ₎", "∫ d θ / ( a + cos θ )", "π / √ ( a ² − 1 )"), tab(R7)), xs=(1.05, 2.05, 3.60, 5.35), w=(0.6, 0.8, 1.55, 1.3))

 def _b8(self):
  w = self._fig(-2.3, -0.25, 2.3, 2.25); f = [self._seg(w, (-2, 0), (2, 0), ACCENT_A, 3.2), self._arc(w, 0, PI, ACCENT_B, 3, r=2)] + self._vec(w, (0, 0), (0.5, 0), ACCENT_A, 3) + [self._dot(self._pt(w, e * math.sqrt(0.5), math.sqrt(0.5)), WARN, 0.07) for e in (-1, 1)]
  return self._page(f, [("[ − R , R ]", ACCENT_A), ("Γ ₍ R ₎", ACCENT_B), ("1 + z ⁴ = 0", WARN)],
   ("半圓上的積分消失", "the half circle fades away"),
   ("實數線上的有理函數，分母的次數至少大二，就補上一個大半圓。半圓的部分趨近零，剩下上半平面的留數",
    "for a rational function on the line whose denominator has degree at least two more, close the path with a large half circle. That part tends to zero, and the residues of the upper half plane remain",
    "右表是 1 / ( 1 + x ⁴ )，這是我們的例子。線段和半圓的積分分別計算，總和永遠是 π / √ 2",
    "the table has 1 / ( 1 + x ⁴ ), our own example. The segment and the half circle are integrated separately, and the sum is always π / √ 2"),
   grid=(("R", "[ − R , R ]", "Γ ₍ R ₎", "+"), tab(R8)), xs=(1.20, 2.60, 4.15, 5.65), w=1.25)

 def _b9(self):
  at = self._graph(-3, 3, 0, 1.05); f = [self._axis(at, -3, 3)] + [self._plot(at, lambda x: (1 + x * x) ** -n, -3, 3, c, s, 140) for n, c, s in ((1, ACCENT_A, 3), (2, ACCENT_B, 2.4), (5, DIM, 2.2))]
  return self._page(f, [("n   =   1", ACCENT_A), ("n   =   2", ACCENT_B), ("n   =   5", DIM)],
   ("直接積分，跟公式相同", "direct integration agrees"),
   ("最後一題的結果：1 / ( x ² + 1 ) ⁿ 在整條線上的積分，等於 π 乘上一個階乘的比值。這裡只有一個奇點 i，次數是 n",
    "the result of the last exercise: the integral of 1 / ( x ² + 1 ) ⁿ over the line is π times a ratio of factorials. There is a single singular point i, of order n",
    "怎麼推導留給你。右表只驗算：中欄是數值積分，右欄是公式",
    "the derivation is left to you. The table only checks it: the middle column is numerical integration, the right one is the formula"),
   grid=(("n", "∫ d x / ( x ² + 1 ) ⁿ", "π ( 2 n − 2 ) ! / 4 ⁿ ⁻ ¹ ( ( n − 1 ) ! ) ²"), tab(R9)), xs=(1.15, 2.80, 4.95), w=(0.6, 1.7, 2.4))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("∂ f / ∂ z̄   =   0", ACCENT_A), ("∮ f d z   =   0", INK), ("2 π i   Σ B ₍ 1 j ₎", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("Δ u   =   0", ACCENT_A), ("d ( f d z )   =   0", INK)],
   ("全部來自 Stokes 定理", "all of it from Stokes' theorem"),
   ("整理一下：全純就是 f d z 是閉形式，所以繞一圈的積分只看裡面的奇點。全純函數的實部和虛部都是調和函數",
    "to sum up: holomorphic means that f d z is closed, so a loop integral sees only the singular points inside. Both the real and the imaginary part of such a function are harmonic",
    "第 12 章到這裡結束。下一章是最後一章，用前面所有的工具來談古典力學",
    "this ends chapter 12. The next chapter is the last one, and uses all the tools so far to treat classical mechanics"),
   rows=[("f ( ξ )   =   ( 1 / 2 π i ) ∮ f d z / ( z − ξ )", ACCENT_A), ("∮ f d z   =   2 π i   Σ B ₍ 1 j ₎", ACCENT_B), ("f = u + i v   :   Δ u = Δ v = 0", INK)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE149ZH, AdvCalcE149EN = make(AdvCalcE149Base, "149", prefix="AdvCalcE")

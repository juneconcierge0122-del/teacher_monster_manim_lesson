"""advcalc E155 -- chapter 13, section 6, second part (book pp. 526 - 527).

The inverse square law: the orbit p / r = 1 + e cos theta, its shape from the
energy, and Kepler's first and third laws.

Ours: every number, the two foci (beat 6), the planets (beat 8) and the
unbounded orbits of beat 9, which the book leaves to the reader.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, flow, ham, track
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# m = 1 , alpha = 1 throughout; start at ( 1 , 0 ) with velocity ( 0 , v )
F = ham(lambda s: (s[2] ** 2 + s[3] ** 2) / 2 - 1 / math.hypot(s[0], s[1])); Q = lambda r, A: -1 / r + A * A / 2 / r ** 2
def shape(v): E = v * v / 2 - 1; return E, v * v, math.sqrt(max(0.0, 1 + 2 * E * v * v))
# beat 0: the lowest point of Q
R0 = []
for A in (0.8, 1.0, 1.2, 1.5): r = min((0.3 + 0.0001 * k for k in range(40000)), key=lambda x: Q(x, A)); assert abs(r - A * A) < 2e-4; R0.append((f"{A:g}", N(r, 3), N(A * A, 3), N(Q(r, A)), N(-1 / 2 / A ** 2)))
# beat 1: completing the square, E = - 0.28 , A = 1.2
E1, A1 = -0.28, 1.2; R1 = []
for x in (1.0, 1.5, 2.0, 2.5): a, b = 2 * (E1 - Q(x, A1)), 2 * E1 + 1 / A1 ** 2 - (A1 / x - 1 / A1) ** 2; assert abs(a - b) < 1e-12; R1.append((f"{x:g}", N(a), N(b)))
# beat 2: the integral against arccos
def ang(r, n=4000):
 a, h = 1.0, math.sqrt(r - 1.0); return sum(A1 / x ** 2 / math.sqrt(2 * (E1 - Q(x, A1))) * 2 * u * h / n for u, x in ((h * (k + 0.5) / n, a + (h * (k + 0.5) / n) ** 2) for k in range(n)))
D1 = math.sqrt(2 * E1 + 1 / A1 ** 2); R2 = []
for r in (1.2, 1.5, 2.0, 2.5): a, b = ang(r), math.acos((A1 / r - 1 / A1) / D1); assert abs(a - b) < 1e-5; R2.append((f"{r:g}", N(a), N(b)))
# beat 3: p / r = 1 + e cos theta on the computed orbit, v = 1.2
E3, p3, e3 = shape(1.2); R3 = []
for t in (0.0, 2.0, 5.0, 10.0):
 a = flow(F, (1.0, 0.0, 0.0, 1.2), t, 2000); r = math.hypot(*a[:2]); c = a[0] / r; assert abs(p3 / r - 1 - e3 * c) < 1e-6; R3.append((f"{t:g}", N(r), N(c), N(p3 / r), N(1 + e3 * c)))
# beat 4: the kind of orbit, by energy
R4 = []
for v, s in ((1.0, "= 0"), (1.2, "< 1"), (math.sqrt(2), "= 1"), (1.6, "> 1")): E, p, e = shape(v); R4.append(("√ 2" if abs(v - math.sqrt(2)) < 1e-9 else f"{v:g}", N(E, 3), N(e, 3), "e " + s))
# beats 5, 7: axes and period, from the trajectory
def period(v):
 E = shape(v)[0]; T = 2 * PI * (0.5 / -E) ** 1.5; tr = track(F, (1.0, 0.0, 0.0, v), 1.1 * T, 8000); h = 1.1 * T / 8000
 k = next(i for i in range(4000, 8000) if tr[i][1] < 0 <= tr[i + 1][1]); return (k + tr[k][1] / (tr[k][1] - tr[k + 1][1])) * h, tr
R5, R7 = [], []
for v in (0.9, 1.1, 1.2, 1.3):
 E, p, e = shape(v); T, tr = period(v); rr = [math.hypot(*c[:2]) for c in tr]; a, b = (min(rr) + max(rr)) / 2, max(c[1] for c in tr); assert abs(a - 0.5 / -E) < 1e-4 and abs(b - v / math.sqrt(-2 * E)) < 1e-4; R5.append((f"{v:g}", N(a), N(0.5 / -E), N(b), N(v / math.sqrt(-2 * E))))
 t = 2 * PI * (0.5 / -E) ** 1.5; assert abs(T - t) < 1e-3, (T, t); R7.append((f"{v:g}", N(T), N(2 * PI * a * b / v), N(t)))
# beat 6: distances to the two foci
A6 = 0.5 / 0.28; R6 = []
for t in (0.0, 2.0, 5.0, 7.5): a = flow(F, (1.0, 0.0, 0.0, 1.2), t, 2000); r, s = math.hypot(*a[:2]), math.hypot(a[0] + 2 * A6 * e3, a[1]); assert abs(r + s - 2 * A6) < 1e-5; R6.append((f"{t:g}", N(r), N(s), N(r + s)))
# beat 8: planets, a in astronomical units and T in years
R8 = [(f"{a:g}", f"{T:g}", N(T * T / a ** 3, 3)) for a, T in ((0.3871, 0.2408), (1.0, 1.0), (1.5237, 1.8808), (5.2029, 11.862), (9.5367, 29.457))]; assert all(abs(float(r[2]) - 1) < 2e-3 for r in R8)
# beat 9: unbounded orbits
R9 = []
for v in (math.sqrt(2), 1.5, 2.0):
 E, p, e = shape(v); a = flow(F, (1.0, 0.0, 0.0, v), 1000.0, 200000); R9.append(("√ 2" if v < 1.45 else f"{v:g}", N(math.hypot(*a[2:])), N(math.sqrt(max(0, 2 * E))), N(math.atan2(a[1], a[0]) / PI, 3), N(math.acos(max(-1, -1 / e)) / PI, 3)))
def orbit(v, lim=PI, n=120): E, p, e = shape(v); return [(p / (1 + e * math.cos(t)) * math.cos(t), p / (1 + e * math.cos(t)) * math.sin(t)) for t in [lim * (2 * k / n - 1) for k in range(n + 1)]]


class AdvCalcE155Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 155

 MODE_LABEL = {
  0: {"zh": "平方反比的力", "en": "the inverse square force"},
  1: {"zh": "配成完全平方", "en": "completing the square"},
  2: {"zh": "積分就是 arccos", "en": "the integral is an arccos"},
  3: {"zh": "(6.11)：軌道的方程式", "en": "(6.11): the equation of the orbit"},
  4: {"zh": "能量決定形狀", "en": "the energy decides the shape"},
  5: {"zh": "橢圓的兩個半軸", "en": "the two semiaxes"},
  6: {"zh": "太陽在焦點，不在中心", "en": "the sun sits at a focus"},
  7: {"zh": "繞一圈要多久", "en": "the time of one revolution"},
  8: {"zh": "Kepler 第三定律", "en": "Kepler's third law"},
  9: {"zh": "飛走的軌道", "en": "orbits that escape"},
  10: {"zh": "三條定律，一個假設", "en": "three laws from one assumption"},
 }

 def _b0(self):
  at = self._graph(0.3, 4, -0.7, 0.6); f = [self._axis(at, 0.3, 4)]
  for A, a, c in ((0.8, 0.265, DIM), (1.2, 0.555, ACCENT_A), (1.5, 0.79, ACCENT_B)): f += [self._plot(at, lambda r: Q(r, A), max(0.3, a), 4, c, 2.6), self._dot(at(A * A, Q(A * A, A)), c, 0.065)]
  return self._page(f, [("A = 0.8", DIM), ("A = 1.2", ACCENT_A), ("A = 1.5", ACCENT_B)],
   ("最低點在 A ² / m α", "lowest at A ² / m α"),
   ("上一集把中心力變成一維的問題。現在代入平方反比：P = − α / r，力的大小和距離平方成反比",
    "the last episode reduced central forces to one dimension. Now put in P = − α / r, a force inversely proportional to the distance squared",
    "右表 m = α = 1。第二欄在 Q 的圖上找最低點，第三欄是公式；角動量越大，最低點越遠、越淺",
    "the table has m = α = 1. The second column searches for the lowest point of Q, the third is the formula: more angular momentum, farther out and shallower"),
   grid=(("A", "min Q : r", "A ²", "Q", "− 1 / 2 A ²"), tab(R0)), xs=(1.10, 2.25, 3.40, 4.50, 5.60), w=(0.5, 1.05, 1.0, 1.0, 1.1))

 def _b1(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("d θ / d t   =   A / m r ²", DIM), ("ṙ ²   =   2 ( E − Q ) / m", INK), ("d θ / d r", ACCENT_A)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("D ² = 2 m E + m ² α ² / A ²", ACCENT_B), ("E = − 0.28   ,   A = 1.2", INK)],
   ("兩欄相同", "the two columns agree"),
   ("要軌道的形狀，就不要時間：兩條方程式相除，得到 θ 對 r 的導數，再積分",
    "for the shape of the orbit get rid of time: divide the two equations, obtain the derivative of θ in r, and integrate",
    "根號裡的式子，對 1 / r 是二次的，可以配成一個常數減掉平方。右表在四個 r 比較兩種寫法",
    "the expression under the root is quadratic in 1 / r, so it is a constant minus a square. The table compares both forms at four values of r"),
   grid=(("r", "2 m ( E − Q )", "D ² − ( A / r − m α / A ) ²"), tab(R1)), xs=(1.10, 2.50, 4.80), w=(0.6, 1.5, 2.6))

 def _b2(self):
  at = self._graph(1, 2.5714, 0, PI); pts = [at(1 / ((1 + e3 * math.cos(PI * k / 80)) / p3), PI * k / 80) for k in range(81)]
  return self._page([self._axis(at, 1, 2.5714), self._curve(pts, ACCENT_A, sw=3), self._dot(at(1, 0), WARN, 0.075), self._dot(at(2.5714, PI), WARN, 0.075)], [("θ ( r )", ACCENT_A), ("r ₍ 0 ₎   ,   θ = 0", WARN)],
   ("兩欄相同", "the two columns agree"),
   ("配方以後，積分就是一個 arccos。取 r₀ 是最小的距離，在那裡 θ = 0，常數就不見了",
    "after completing the square the integral is an arccos. Take r₀ to be the smallest distance with θ = 0 there, and the constant disappears",
    "右表從 r = 1 開始：中欄直接做數值積分，右欄用公式。D 是 2 m E + m ² α ² / A ² 的平方根",
    "the table starts from r = 1: the middle column integrates numerically, the right one uses the formula. D is the square root of 2 m E + m ² α ² / A ²"),
   grid=(("r", "∫ ( d θ / d r ) d r", "arccos ( … )"), tab(R2)), xs=(1.10, 2.70, 4.85), w=(0.6, 1.7, 2.4))

 def _b3(self):
  w = self._win([orbit(1.2)], FIG[0], FIG[1], 3.0, 1.7); P = flow(F, (1.0, 0.0, 0.0, 1.2), 2.0, 500)[:2]
  return self._page([self._path(w, orbit(1.2), ACCENT_A, 3), self._seg(w, (0, 0), (1, 0), DIM, 1.8), self._seg(w, (0, 0), P, ACCENT_B, 2.4), self._arc(w, 0, math.atan2(P[1], P[0]), INK, 1.8, r=0.35), self._dot(self._pt(w, 0, 0), WARN, 0.085), self._dot(self._pt(w, *P), ACCENT_B, 0.07)], [("0", WARN), ("r", ACCENT_B), ("θ", INK)],
   ("最後兩欄相同", "the last two columns agree"),
   ("解出 r，得到 p / r = 1 + e cos θ。這是圓錐曲線的方程式，原點在一個焦點：Kepler 第一定律",
    "solve for r and get p / r = 1 + e cos θ. This is the equation of a conic section with a focus at the origin: Kepler's first law",
    "右表不用這條公式，直接解運動方程式，再檢查。速度是 1.2，所以 p = 1.44、e = 0.44",
    "the table does not use the formula: it solves the equations of motion and then checks. The speed is 1.2, so p = 1.44 and e = 0.44"),
   grid=(("t", "r", "cos θ", "p / r", "1 + e cos θ"), tab(R3)), xs=(1.05, 2.05, 3.20, 4.35, 5.55), w=(0.4, 1.0, 1.0, 1.0, 1.15))

 def _b4(self):
  w = self._fig(-3.4, -2.0, 1.9, 2.0); cut = lambda q: [x for x in q if x[0] >= -3.4 and abs(x[1]) <= 2.0]; f = []
  for v, c, l in ((1.0, INK, PI), (1.2, ACCENT_A, PI), (math.sqrt(2), ACCENT_B, 2.2), (1.6, WARN, 1.9)): f.append(self._path(w, cut(orbit(v, l)), c, 2.5))
  return self._page(f + [self._dot(self._pt(w, 0, 0), INK, 0.07)], [("v = 1", INK), ("v = 1.2", ACCENT_A), ("v = √ 2", ACCENT_B), ("v = 1.6", WARN)],
   ("圓、橢圓、拋物線、雙曲線", "circle, ellipse, parabola, hyperbola"),
   ("e 由能量和角動量決定。能量是負的，e 小於 1，軌道是橢圓；零是拋物線；正的是雙曲線",
    "e depends on energy and angular momentum. Negative energy gives e below 1 and an ellipse, zero a parabola, positive a hyperbola",
    "右表都從 ( 1 , 0 ) 出發，速度往上，只有大小不同",
    "all rows start at ( 1 , 0 ) with upward velocity, and differ only in speed"),
   grid=(("v", "E", "e", ""), tab(R4)), xs=(1.20, 2.65, 4.10, 5.45), w=(0.7, 1.2, 1.2, 1.0))

 def _b5(self):
  w = self._win([orbit(1.2)], FIG[0], FIG[1], 3.0, 1.7); c = -A6 * e3; b = 1.2 / math.sqrt(0.56)
  return self._page([self._path(w, orbit(1.2), ACCENT_A, 3), self._seg(w, (c, 0), (c + A6, 0), ACCENT_B, 2.6), self._seg(w, (c, 0), (c, b), INK, 2.6), self._dot(self._pt(w, 0, 0), WARN, 0.08)], [("a", ACCENT_B), ("b", INK), ("0", WARN)],
   ("兩對都相同", "both pairs agree"),
   ("長半軸 a = α / 2 | E |，只跟能量有關；短半軸 b = A / √ ( 2 m | E | )，還跟角動量有關",
    "the major semiaxis a = α / 2 | E | depends on the energy only; the minor one b = A / √ ( 2 m | E | ) on the angular momentum as well",
    "右表的 a 和 b 是在真正的軌道上量的：最近和最遠距離的平均，還有最大的高度",
    "in the table a and b are measured on the actual orbit: the mean of the nearest and farthest distance, and the largest height"),
   grid=(("v", "a", "α / 2 | E |", "b", "A / √ ( 2 m | E | )"), tab(R5)), xs=(1.00, 2.00, 3.15, 4.25, 5.50), w=(0.4, 0.95, 1.05, 0.95, 1.3))

 def _b6(self):
  w = self._win([orbit(1.2)], FIG[0], FIG[1], 3.0, 1.7); P = flow(F, (1.0, 0.0, 0.0, 1.2), 2.0, 500)[:2]; g = (-2 * A6 * e3, 0)
  return self._page([self._path(w, orbit(1.2), DIM, 2), self._seg(w, (0, 0), P, ACCENT_A, 2.8), self._seg(w, g, P, ACCENT_B, 2.8), self._dot(self._pt(w, 0, 0), WARN, 0.085), self._dot(self._pt(w, *g), INK, 0.07), self._dot(self._pt(w, *P), INK, 0.06)], [("r", ACCENT_A), ("r ′", ACCENT_B), ("0", WARN)],
   ("總和永遠是 2 a", "the sum is always 2 a"),
   ("橢圓有兩個焦點。力的中心在其中一個，另一個是空的；橢圓的中心也什麼都沒有",
    "an ellipse has two foci. The centre of force is at one of them, the other is empty, and so is the centre of the ellipse",
    "橢圓上每一點到兩個焦點的距離，加起來都是 2 a。右表在軌道上檢查四個時間。這個例子是我們加的",
    "the distances from any point of the ellipse to the two foci add up to 2 a. The table checks four times on the orbit. This example is ours"),
   grid=(("t", "r", "r ′", "r + r ′"), tab(R6)), xs=(1.20, 2.60, 4.00, 5.40), w=(0.6, 1.2, 1.2, 1.2))

 def _b7(self):
  w = self._win([orbit(1.2)], FIG[0], FIG[1], 3.0, 1.7); tr = track(F, (1.0, 0.0, 0.0, 1.2), 2 * PI * A6 ** 1.5, 800); f = [self._path(w, orbit(1.2), ACCENT_A, 2.6)]
  for k in range(8): f.append(self._seg(w, (0, 0), tr[100 * k][:2], DIM, 1.5))
  return self._page(f + [self._dot(self._pt(w, 0, 0), WARN, 0.08)], [("π a b", ACCENT_A), ("A / 2 m", DIM)],
   ("三種算法相同", "three ways agree"),
   ("掃過面積的速率是 A / 2 m，一圈的面積是 π a b，所以週期就是面積除以速率：T = 2 π a ³ᐟ ² √ ( m / α )",
    "area is swept at the rate A / 2 m and one turn covers π a b. Divide to get the period: T = 2 π a ³ᐟ ² √ ( m / α )",
    "左圖把一圈分成八段相同的時間，八塊面積相等。右表第二欄是在軌道上量到的時間",
    "the picture divides one turn into eight equal times, with eight equal areas. The second column is the time measured on the orbit"),
   grid=(("v", "T", "2 m π a b / A", "2 π a ³ᐟ ² √ ( m / α )"), tab(R7)), xs=(1.05, 2.25, 3.65, 5.30), w=(0.5, 1.1, 1.4, 1.6))

 def _b8(self):
  at = self._graph(0, 10, 0, 31); f = [self._axis(at, 0, 10, 0), self._plot(at, lambda a: a ** 1.5, 0, 9.8, ACCENT_A, 2.6)] + [self._dot(at(float(r[0]), float(r[1])), ACCENT_B, 0.07) for r in R8]
  return self._page(f, [("a", DIM), ("T", ACCENT_B), ("T = a ³ᐟ ²", ACCENT_A)],
   ("最後一欄都接近 1", "the last column is close to 1"),
   ("週期的平方和長半軸的立方成正比，比例只跟太陽有關，跟形狀無關。因為 m / α 對每顆行星都一樣",
    "the square of the period is proportional to the cube of the major semiaxis. The shape does not matter, and m / α is the same for every planet",
    "右表是水星、地球、火星、木星、土星，長度用地球的軌道、時間用年。這些觀測的數字書上沒有",
    "the table has Mercury, Earth, Mars, Jupiter and Saturn, in units of the earth's orbit and years. These observed numbers are not in the book"),
   grid=(("a", "T", "T ² / a ³"), tab(R8)), xs=(1.60, 3.45, 5.30), w=1.4)

 def _b9(self):
  w = self._fig(-3.0, -1.0, 1.8, 3.2); cut = lambda q: [x for x in q if x[0] >= -3.0 and -1.0 <= x[1] <= 3.2]; f = []
  for v, c, l in ((math.sqrt(2), ACCENT_B, 2.4), (1.5, ACCENT_A, 2.3), (2.0, WARN, 1.85)): f.append(self._path(w, cut(orbit(v, l)), c, 2.6))
  return self._page(f + [self._dot(self._pt(w, 0, 0), INK, 0.07)], [("v = √ 2", ACCENT_B), ("v = 1.5", ACCENT_A), ("v = 2", WARN)],
   ("走得很遠以後，趨近公式", "far away they approach the formulas"),
   ("能量不是負的，粒子就不會回來。很遠的時候，速度趨近 √ ( 2 E / m )，方向趨近 cos θ = − 1 / e",
    "if the energy is not negative, the particle never returns. Far away its speed tends to √ ( 2 E / m ) and its direction to cos θ = − 1 / e",
    "右表在 t = 1000。拋物線那一列還在慢慢減速，趨近零。書上把這兩種軌道留給讀者，這裡只看數字",
    "the table is at t = 1000. The parabola, in the first row, is still slowing down to zero. The book leaves these orbits to the reader; we only watch numbers"),
   grid=(("v", "‖ ẋ ‖", "√ 2 E", "θ / π", "θ ₍ ∞ ₎ / π"), tab(R9)), xs=(1.00, 2.05, 3.10, 4.15, 5.50), w=(0.5, 0.95, 0.95, 0.9, 1.45))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("p / r   =   1 + e cos θ", ACCENT_A), ("r ² d θ / d t   =   A / m", ACCENT_B), ("T ² / a ³   =   4 π ² m / α", INK)))]
  return self._page(f, [("P = − α / r", WARN)],
   ("下一集：太陽也會動", "next: the sun moves as well"),
   ("整理一下：橢圓軌道、相等的面積、週期和大小的關係，三條 Kepler 定律都來自平方反比的力",
    "to sum up: elliptic orbits, equal areas, and the link between period and size, all three of Kepler's laws follow from the inverse square force",
    "這裡假設力的中心固定不動。其實太陽也被行星吸引，下一集就處理兩個會互相吸引的粒子",
    "here the centre of force was fixed. In fact the planet attracts the sun as well. The next episode treats two particles that attract each other"),
   rows=[("E < 0      ⇒      e < 1", ACCENT_A), ("a   =   α / 2 | E |", INK), ("T   =   2 π a ³ᐟ ² √ ( m / α )", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE155ZH, AdvCalcE155EN = make(AdvCalcE155Base, "155", prefix="AdvCalcE")

"""advcalc E163 -- chapter 13, sections 13 and 14 (book pp. 551 - 558).

Small oscillations: linearising at a minimum of U, eigenvectors, and the same
idea for a stretched string and a membrane.

Misprints: the factor 1/2 is missing in (13.2); the frequencies in (13.4) and on
p. 557 are the square roots of the eigenvalues; p. 555 d t^2 for d x^2, and
alpha = pi sqrt( c / m ). Ours: all numbers, beat 5 and the beads of beat 8.
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, INK, WARN
from manim_lessons.lessons.advcalc.panel import FIG, ms, tab
from manim_lessons.lessons.advcalc.mech import N, PI, V, flow
from manim_lessons.lessons.advcalc.space import SpaceArt
from manim_lessons.lessons.canonical_base import CanonicalBase, make
from manim_lessons.localization.advcalc import TOPICS_ADVCALC, FORMULAS_ADVCALC

# beat 1: the pendulum against x'' = - x
PEN = lambda s: (s[1], -math.sin(s[0])); R1 = []
for a in (0.1, 0.5, 1.0, 1.5): x = flow(PEN, (a, 0.0), 5.0, 2000)[0]; y = a * math.cos(5.0); R1.append((f"{a:g}", N(x), N(y), N((x - y) / a)))
assert abs(float(R1[0][3].replace("−", "-"))) < 0.01
# beats 2 - 4: two pendulums with a spring ; A = ( 2 , -1 ; -1 , 2 )
AM = ((2.0, -1.0), (-1.0, 2.0)); app = lambda A, x: tuple(sum(r[i] * x[i] for i in range(2)) for r in A); UU = lambda x, y: (1 - math.cos(x)) + (1 - math.cos(y)) + (x - y) ** 2 / 2; R2 = []
for x in ((0.5, 0.2), (0.1, 0.2), (0.1, -0.1), (0.02, 0.01)): q = sum(a * b for a, b in zip(app(AM, x), x)) / 2; R2.append((V(x), N(UU(*x), 6), N(q, 6))); assert abs(UU(*x) - q) < 0.004
R3 = [(V(e), V(app(AM, e)), f"{l}") for e, l in (((1.0, 1.0), 1), ((1.0, -1.0), 3))] + [(V((1.0, 0.0)), V(app(AM, (1.0, 0.0))), "—")]; assert app(AM, (1.0, -1.0)) == (3.0, -3.0)
LIN = lambda s: (s[2], s[3]) + tuple(-x for x in app(AM, s[:2])); W3 = math.sqrt(3); R4 = []
for t in (0.5, 1.0, 2.0, 5.0): s = flow(LIN, (1.0, 0.0, 0.0, 0.0), t, 2000); f = ((math.cos(t) + math.cos(W3 * t)) / 2, (math.cos(t) - math.cos(W3 * t)) / 2); assert max(abs(a - b) for a, b in zip(s, f)) < 1e-8; R4.append((f"{t:g}", V(s[:2], ".4f"), V(f, ".4f")))
# beat 5: weak spring ; eigenvalues 1 and 1.2
WB = math.sqrt(1.2); q5 = lambda t, s: (math.cos(t) + s * math.cos(WB * t)) / 2; v5 = lambda t, s: -(math.sin(t) + s * WB * math.sin(WB * t)) / 2; TB = PI / (WB - 1); R5 = []
for k in (0, 1, 2, 3, 4): t = k * TB / 2; e = [(v5(t, s) ** 2 + 1.1 * q5(t, s) ** 2) / 2 for s in (1, -1)]; R5.append((N(t, 2), N(e[0]), N(e[1])))
# beat 6: length of the string u = a sin( pi x )
def quad(f, a=0.0, b=1.0, n=2000): h = (b - a) / n; return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))
R6 = []
for a in (0.3, 0.1, 0.03, 0.01): d = lambda x: a * PI * math.cos(PI * x); l = quad(lambda x: math.sqrt(1 + d(x) ** 2)) - 1; q = quad(lambda x: d(x) ** 2) / 2; R6.append((f"{a:g}", N(l, 6), N(q, 6), N(l / q)))
# beat 7: integration by parts
R7 = []
for s, u, d, dd in (("sin π x", lambda x: math.sin(PI * x), lambda x: PI * math.cos(PI * x), lambda x: -PI ** 2 * math.sin(PI * x)), ("sin 2 π x", lambda x: math.sin(2 * PI * x), lambda x: 2 * PI * math.cos(2 * PI * x), lambda x: -4 * PI ** 2 * math.sin(2 * PI * x)), ("x ( 1 − x )", lambda x: x * (1 - x), lambda x: 1 - 2 * x, lambda x: -2.0)):
 a, b, c = quad(lambda x: d(x) ** 2), -quad(lambda x: u(x) * dd(x)), quad(lambda x: u(x) ** 2); assert abs(a - b) < 1e-8; R7.append((s, N(a), N(b), N(a / c)))
# beat 8: k beads on the string
R8 = []
for k in (4, 9, 99, 999):
 h = 1 / (k + 1); w = []
 for n in (1, 2, 3): u = [math.sin(n * PI * j * h) for j in range(k + 2)]; l = (2 * u[1] - u[0] - u[2]) / h ** 2 / u[1]; assert all(abs((2 * u[j] - u[j - 1] - u[j + 1]) / h ** 2 - l * u[j]) < 1e-4 for j in range(1, k + 1)); w.append(math.sqrt(l))
 R8.append((f"{k}", *[N(x) for x in w]))
R8.append(("∞", *[N(n * PI) for n in (1, 2, 3)]))
# beat 9: the square membrane
R9 = []
for m, n in ((1, 1), (1, 2), (2, 1), (2, 2)):
 G = [(i + 0.5) / 60 for i in range(60)]; num = sum((m * PI * math.cos(m * PI * x) * math.sin(n * PI * y)) ** 2 + (n * PI * math.sin(m * PI * x) * math.cos(n * PI * y)) ** 2 for x in G for y in G); den = sum((math.sin(m * PI * x) * math.sin(n * PI * y)) ** 2 for x in G for y in G); r = math.sqrt(num / den); assert abs(r - PI * math.sqrt(m * m + n * n)) < 1e-9; R9.append((f"{m} , {n}", N(num / den), N(r), N(r / PI / math.sqrt(2))))


class AdvCalcE163Base(SpaceArt, CanonicalBase):
 TOPICS_SRC = TOPICS_ADVCALC
 FORMULAS_SRC = FORMULAS_ADVCALC
 AUDIO_PREFIX = "e"
 EPISODE = 163

 MODE_LABEL = {
  0: {"zh": "平衡點附近", "en": "near an equilibrium"},
  1: {"zh": "換成線性的方程式", "en": "a linear equation instead"},
  2: {"zh": "(13.2)：二次的位能", "en": "(13.2): a quadratic potential"},
  3: {"zh": "特徵向量：一起振動", "en": "eigenvectors: moving together"},
  4: {"zh": "(13.4)：所有的解", "en": "(13.4): all solutions"},
  5: {"zh": "能量搬來搬去", "en": "energy goes back and forth"},
  6: {"zh": "一條拉緊的弦", "en": "a stretched string"},
  7: {"zh": "(14.1)：弦的方程式", "en": "(14.1): the equation of the string"},
  8: {"zh": "泛音", "en": "harmonics"},
  9: {"zh": "(14.2)：鼓面", "en": "(14.2): the membrane"},
  10: {"zh": "下一集：正則變換", "en": "next: canonical transformations"},
 }

 def _line(self, pts, col, sw):
  return self._curve([(p[0], p[1], 0.0) for p in pts], col, sw=sw)

 def _b0(self):
  at = self._graph(-1.9, 1.9, -0.1, 1.5); g = lambda x: 1 - math.cos(x); f = [self._axis(at, -1.9, 1.9), self._plot(at, g, -1.9, 1.9, ACCENT_A, 2.8), self._curve([at(-1.2, g(1.2)), at(1.2, g(1.2))], ACCENT_B, sw=2.2), self._dot(at(0, 0), WARN, 0.08)]
  return self._page(f, [("U", ACCENT_A), ("E", ACCENT_B), ("x ₍ 0 ₎", WARN)],
   ("能量小，就走不遠", "small energy, small motion"),
   ("位能在 x₀ 有最小值，粒子停在那裡就不會動。輕輕推一下，能量守恆把它關在附近，只能來回振動",
    "the potential has a minimum at x₀, and a particle resting there stays. After a slight push, conservation of energy keeps it nearby, and it swings back and forth",
    "一般的系統很難解，可是在平衡點附近，可以用簡單的系統代替。這就是這一集的想法",
    "systems are hard to solve in general, but near an equilibrium we can replace them by simple ones. This is the idea of the episode"),
   rows=[("d U ( x ₍ 0 ₎ )   =   0", ACCENT_A), ("U ( x )   >   U ( x ₍ 0 ₎ )", ACCENT_B)])

 def _b1(self):
  at = self._graph(0, 12, -1.7, 1.7); s = (1.5, 0.0); pts = [at(0, 1.5)]
  for k in range(1, 121): s = flow(PEN, s, 0.1, 20); pts.append(at(0.1 * k, s[0]))
  return self._page([self._axis(at, 0, 12), self._curve(pts, ACCENT_A, sw=2.8), self._plot(at, lambda t: 1.5 * math.cos(t), 0, 12, ACCENT_B, 2)], [("x ″ = − sin x", ACCENT_A), ("x ″ = − x", ACCENT_B)],
   ("振幅越小，差得越少", "the smaller, the closer"),
   ("單擺的方程式裡有 sin x，x 很小時差不多就是 x。左圖振幅是 1.5，兩條曲線很快就分開了",
    "the pendulum has sin x in its equation, which is close to x when x is small. In the picture the amplitude is 1.5 and the curves soon separate",
    "右表是 t = 5 的位置，最後一欄是相對的誤差。只在短時間內可靠：時間一長，再小的差也會累積",
    "the table gives the position at t = 5, with the relative error last. It is reliable only for short times: in the long run small errors add up"),
   grid=(("a", "x ″ = − sin x", "x ″ = − x", "Δ / a"), tab(R1)), xs=(1.10, 2.65, 4.20, 5.55), w=(0.6, 1.4, 1.2, 1.0))

 def _two(self, y=0.45):
  X, c = FIG[0], 0.55; f = [self._line([(X - 1.1, 0.80), (X + 1.1, 0.80)], DIM, 2)]
  for x, a, col in ((X - c, 0.35, ACCENT_A), (X + c, 0.15, ACCENT_B)): p = (x + 1.2 * math.sin(a), 0.80 - 1.2 * math.cos(a)); f += [self._line([(x, 0.80), p], INK, 2), self._dot((*p, 0.0), col, 0.11)]
  p, q = (X - c + 1.2 * math.sin(0.35) + 0.12, 0.80 - 1.2 * math.cos(0.35)), (X + c + 1.2 * math.sin(0.15) - 0.12, 0.80 - 1.2 * math.cos(0.15)); n = 12
  return f + [self._line([p] + [(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n + (0.07 if k % 2 else -0.07)) for k in range(1, n)] + [q], WARN, 1.8)]

 def _b2(self):
  return self._page(self._two(), [("x ₍ 1 ₎", ACCENT_A), ("x ₍ 2 ₎", ACCENT_B)],
   ("越小，兩欄越接近", "closer and closer"),
   ("例子：兩個單擺，用一條彈簧連起來。位能在平衡點的一階微分是零，所以最重要的是二次項，寫成一個對稱的矩陣 A",
    "an example: two pendulums joined by a spring. At the equilibrium the first derivatives of U vanish, so the quadratic terms matter: a symmetric matrix A",
    "右表比較真正的位能和二次的近似。書上 (13.2) 少印了 1 / 2，不然就跟它前面的 L 對不起來",
    "the table compares the true potential with the quadratic one. In the book (13.2) lacks the 1 / 2, without which it does not match L just above"),
   grid=(("x", "U ( x )", "( A x , x ) / 2"), tab(R2)), xs=(1.45, 3.35, 5.25), w=1.5)

 def _b3(self):
  w = self._win([((-1.3, -1.15), (1.3, 1.15))], FIG[0], FIG[1], 2.4, 1.75); r = 1 / math.sqrt(2); f = []
  for c, s in ((0.35, 1.2), (0.8, 1.6), (1.1, 2.2)): f.append(self._path(w, [(r * (a + b), r * (a - b)) for a, b in ((c * math.cos(PI * k / 40), c / W3 * math.sin(PI * k / 40)) for k in range(81))], DIM, s))
  return self._page(f + self._vec(w, (0, 0), (r, r), ACCENT_A, 3) + self._vec(w, (0, 0), (r, -r), ACCENT_B, 3), [("e ¹", ACCENT_A), ("e ²", ACCENT_B), ("U = c", DIM)],
   ("前兩列只差一個倍數", "first two: only a factor"),
   ("左圖是位能的等高線，是橢圓。它的兩條軸就是 A 的特徵向量：第 5 章的定理說，對稱的 A 一定有一組互相垂直的",
    "the level curves of the potential are ellipses. Their axes are the eigenvectors of A: by a theorem of chapter 5 a symmetric A has an orthogonal basis of them",
    "( 1 , 1 ) 是兩個單擺同方向擺，彈簧不用力；( 1 , − 1 ) 是反方向擺，彈簧會幫忙拉，所以比較快",
    "in ( 1 , 1 ) the pendulums swing together and the spring does nothing; in ( 1 , − 1 ) they swing against each other, the spring pulls, and it is faster"),
   grid=(("e", "A e", "λ"), tab(R3)), xs=(1.60, 3.55, 5.20), w=(1.3, 1.3, 0.6))

 def _b4(self):
  at = self._graph(0, 20, -1.1, 1.1); f = [self._axis(at, 0, 20), self._plot(at, lambda t: (math.cos(t) + math.cos(W3 * t)) / 2, 0, 20, ACCENT_A, 2.6, 200), self._plot(at, lambda t: (math.cos(t) - math.cos(W3 * t)) / 2, 0, 20, ACCENT_B, 2.0, 200)]
  return self._page(f, [("x ₍ 1 ₎ ( t )", ACCENT_A), ("x ₍ 2 ₎ ( t )", ACCENT_B)],
   ("兩欄相同", "the two columns agree"),
   ("沿著特徵向量，每個分量各自振動，互不干擾。看起來很亂的運動，其實只是兩個 cos 加起來",
    "along the eigenvectors each component swings by itself, without disturbing the other. Motion that looks irregular is just two cosines added together",
    "頻率是特徵值的平方根：1 和 √ 3。書上 (13.4) 把 λ 直接寫進 cos 裡，少了根號；右表驗證過",
    "the frequencies are the square roots of the eigenvalues, 1 and √ 3. In (13.4) the book puts λ itself into the cosine; the table confirms the root"),
   grid=(("t", "x ″ = − A x", "( cos t ± cos √ 3 t ) / 2"), tab(R4)), xs=(1.05, 2.95, 5.20), w=(0.5, 1.9, 1.95))

 def _b5(self):
  at = self._graph(0, 2 * TB, -2.5, 2.5); f = []
  for s, y, c in ((1, 1.25, ACCENT_A), (-1, -1.25, ACCENT_B)): f += [self._axis(at, 0, 2 * TB, y), self._plot(at, lambda t, s=s, y=y: y + 1.1 * q5(t, s), 0, 2 * TB, c, 1.9, 400)]
  return self._page(f, [("x ₍ 1 ₎", ACCENT_A), ("x ₍ 2 ₎", ACCENT_B)],
   ("能量輪流在兩邊", "the energy changes sides"),
   ("彈簧很弱的時候，只推第一個單擺。過一陣子它停了，換第二個在擺；再過一陣子，又全部還回來",
    "take a weak spring and push only the first pendulum. After a while it stops and the second one swings; later everything comes back",
    "原因是兩個頻率很接近：1 和 √ 1.2，一下同步，一下相反。右表是兩個單擺各自的能量。這一拍是我們加的",
    "the two frequencies 1 and √ 1.2 are close, so they are in step at one time and opposed at another. The table gives the energy of each. This beat is ours"),
   grid=(("t", "E ₍ 1 ₎", "E ₍ 2 ₎"), tab(R5)), xs=(1.50, 3.35, 5.20), w=1.3)

 def _b6(self):
  at = self._graph(0, 1, -0.5, 0.9); g = lambda x: 0.55 * math.sin(PI * x) + 0.18 * math.sin(3 * PI * x); f = [self._axis(at, 0, 1), self._plot(at, g, 0, 1, ACCENT_A, 3), self._dot(at(0, 0), WARN, 0.07), self._dot(at(1, 0), WARN, 0.07)]
  return self._page(f, [("u ( x )", ACCENT_A), ("0 , 1", WARN)],
   ("最後一欄接近 1", "the last column tends to 1"),
   ("弦的兩端固定，一個位置就是一條曲線，所以有無限多維。平衡點附近，用函數 u 來描述，兩端都是零",
    "the ends of a string are fixed, and a position is a whole curve, so there are infinitely many dimensions. Near equilibrium a function u, zero at both ends, describes it",
    "位能跟弦被拉長多少有關。右表 u = a sin π x：拉長的量，差不多就是 u ′ 平方積分的一半",
    "the potential depends on how much the string is stretched. In the table u = a sin π x: the extra length is about half the integral of the square of u ′"),
   grid=(("a", "L − 1", "∫ u ′ ² d x / 2", ":"), tab(R6)), xs=(1.10, 2.60, 4.25, 5.60), w=(0.6, 1.3, 1.5, 0.9))

 def _b7(self):
  at = self._graph(0, 1, -0.2, 1.1); f = [self._axis(at, 0, 1), self._plot(at, lambda x: math.sin(PI * x), 0, 1, ACCENT_A, 3)]
  for x in (0.2, 0.35, 0.5, 0.65, 0.8): y = math.sin(PI * x); f += self._arrow(at(x, y - 0.06), at(x, y * 0.45), WARN)
  return self._page(f, [("u", ACCENT_A), ("∂ ² u / ∂ t ²", WARN)],
   ("前兩欄相同", "the first two agree"),
   ("分部積分以後，位能就寫成 ( A u , u )，這裡的 A 是二次微分。彎得越厲害的地方，被拉回去的力越大",
    "integrate by parts, and the potential takes the form ( A u , u ), where A is the second derivative. Where the string bends more, it is pulled back harder",
    "右邊最後一欄是比值，前兩列剛好是 π ² 和 4 π ²，也就是特徵值。書上 555 頁的 d t ² 應該是 d x ²",
    "the last column is the quotient; in the first two rows it is π ² and 4 π ², the eigenvalues. On page 555, d t ² in the formula for A should be d x ²"),
   grid=(("u", "∫ u ′ ²", "− ∫ u u ″", "∫ u ′ ² / ∫ u ²"), tab(R7)), xs=(1.20, 2.65, 4.05, 5.50), w=(1.1, 1.1, 1.1, 1.25))

 def _b8(self):
  f = []
  for n, y, c in ((1, 0.62, ACCENT_A), (2, 0.02, ACCENT_B), (3, -0.58, WARN)):
   for a, s in ((0.24, 2.6), (0.12, 1.2), (-0.12, 1.2), (-0.24, 1.2)): f.append(self._line([(FIG[0] - 1.3 + 2.6 * k / 60, y + a * math.sin(n * PI * k / 60)) for k in range(61)], c if s > 2 else DIM, s))
  return self._page(f, [("n = 1", ACCENT_A), ("n = 2", ACCENT_B), ("n = 3", WARN)],
   ("珠子越多，越接近 n π", "more beads, closer to n π"),
   ("每個 sin n π x 都原地上下振動，頻率是最低那個的整數倍，這就是泛音。任何振動，都是它們加起來",
    "each sin n π x swings up and down in place, with a whole multiple of the lowest frequency: these are the harmonics. Every vibration is a sum of them",
    "右表把弦換成 k 顆珠子，c = m = 1，算前三個頻率。書上的 α 少了根號，應該是 π √ ( c / m )",
    "the table replaces the string by k beads, with c = m = 1, and gives three frequencies. In the book α lacks a root; it should be π √ ( c / m )"),
   grid=(("k", "n = 1", "n = 2", "n = 3"), tab(R8)), xs=(1.15, 2.60, 4.05, 5.45), w=(0.6, 1.1, 1.1, 1.1))

 def _b9(self):
  w = self._win([((-1.25, -0.75), (1.25, 0.75))], FIG[0], FIG[1], 2.8, 1.75); G = [k / 10 for k in range(11)]
  f = self._mesh(w, lambda x, y: (1.5 * x - 0.75, 1.5 * y - 0.75, 0.45 * math.sin(PI * x) * math.sin(2 * PI * y)), G, G, ACCENT_A, 1.5)
  return self._page(f, [("u = sin π x sin 2 π y", ACCENT_A)],
   ("1.58 不是整數倍", "1.58 is not a whole multiple"),
   ("鼓面也一樣，只是長度換成面積，二次微分換成 Laplace 算子。邊界固定，所以 u 在邊界上是零",
    "a membrane is the same, with area instead of length and the Laplacian instead of the second derivative. The edge is fixed, so u vanishes there",
    "右表是正方形：頻率跟最低的相比，是 1.58、2，不是整數倍，所以鼓聲聽起來不像弦。這個例子是我們加的",
    "the table takes a square: compared with the lowest, the frequencies are 1.58 and 2, not all whole multiples, so a drum does not sound like a string. This example is ours"),
   grid=(("m , n", "λ", "√ λ", "√ λ / √ λ ₍ 1 ₎"), tab(R9)), xs=(1.15, 2.60, 4.05, 5.50), w=(0.7, 1.1, 1.1, 1.25))

 def _b10(self):
  f = [self._sbox(FIG[0], 0.66 - 0.68 * k, s, c, 2.3) for k, (s, c) in enumerate((("U   →   ( A x , x ) / 2", INK), ("A e   =   λ e", ACCENT_A), ("cos √ λ t   ,   sin √ λ t", ACCENT_B)))]
  for k in (0, 1): f += self._arrow((FIG[0], 0.44 - 0.68 * k), (FIG[0], 0.20 - 0.68 * k), DIM)
  return self._page(f, [("dim < ∞", ACCENT_A), ("dim = ∞", ACCENT_B)],
   ("同一個想法，兩種維度", "one idea, any dimension"),
   ("整理一下：在平衡點附近，把位能換成二次的，找特徵向量，運動就拆成互不干擾的振動",
    "to sum up: near an equilibrium make the potential quadratic, find the eigenvectors, and the motion splits into independent oscillations",
    "弦和鼓面有無限多個特徵向量，鼓面的完整性書上放在習題。下一集回到一般的系統，換一種方法：換座標",
    "strings and membranes have infinitely many; for membranes the book leaves completeness to exercises. Next, general systems again, by changing coordinates"),
   rows=[("d ² v / d t ²   =   − A v", ACCENT_A), ("d ² u / d t ²   =   ( c / m ) Δ u", ACCENT_B)])

 def stage(self):
  m = [getattr(self, f"_b{k}")() for k in range(11)]
  return [([m[0]], [])] + [([b], [a]) for a, b in zip(m, m[1:])]


AdvCalcE163ZH, AdvCalcE163EN = make(AdvCalcE163Base, "163", prefix="AdvCalcE")

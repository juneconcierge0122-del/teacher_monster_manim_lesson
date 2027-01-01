"""Layout and exact grid counting shared by E95 to E98 (chapter 8, sections 7-11).

`paving.py` holds the box arithmetic. This holds what the second half of the
chapter needs on top of it: a larger figure window than E91-E94 used, the
caption / table / footer rows, graphs of functions of one variable, and the
inner and outer cell counts of a few plane sets -- all decided by integer or
Fraction comparisons, never by sampling.
"""
import functools
import html
import itertools
import math
import re
from fractions import Fraction as Q

from manim import DOWN, LEFT, UP, Line, MarkupText, Text, VGroup
from manim_lessons.lib.design_tokens import ACCENT_A, ACCENT_B, DIM, FS_H2, INK
from manim_lessons.lessons.advcalc.paving import PavingArt

FS_TAG = 17
FIG = (-4.60, 0.02, 3.20, 1.72)             # centre and size of the figure window
TOPY = 1.14
COLX, COLW = -1.42, 2.30
PANEL_X, PANEL_W = 3.55, 5.20


def ms(v, spec=".4f"):
 v = float(v)
 s = format(v, spec)
 if float(s) == 0:
  s = s.replace("-", "")
 return s.replace("-", "−")


def poly_area(pts):
 """Shoelace, exact when the vertices are exact."""
 return abs(sum(a[0] * b[1] - a[1] * b[0]
                for a, b in zip(pts, list(pts[1:]) + [pts[0]]))) / 2


def mat(m, p):
 return tuple(sum(a * x for a, x in zip(row, p)) for row in m)


def mul(a, b):
 return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                    for j in range(len(b[0]))) for i in range(len(a)))


def det2(m):
 return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def inv2(m):
 d = det2(m)
 return ((m[1][1] / d, -m[0][1] / d), (-m[1][0] / d, m[0][0] / d))


def rot(c, s):
 assert c * c + s * s == 1
 return ((c, -s), (s, c))


SQ = ((Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)), (Q(0), Q(1)))


@functools.lru_cache(maxsize=None)
def poly_cells(poly, r):
 """(inner, outer) level-r dyadic cells of a convex rational polygon.

 Everything is scaled to integers. A cell is inside when its four corners are
 on the inner side of every edge; it is missed when one of the cell's normals
 or one of the polygon's separates the two."""
 den = math.lcm(*[c.denominator for p in poly for c in p])
 m = den * 2 ** r
 P = [(int(x * m), int(y * m)) for x, y in poly]
 if sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(P, P[1:] + P[:1])) < 0:
  P = P[::-1]
 E = [(a[1] - b[1], b[0] - a[0], a) for a, b in zip(P, P[1:] + P[:1])]
 xs, ys = [p[0] for p in P], [p[1] for p in P]
 ins, out = set(), set()
 for i, j in itertools.product(range(min(xs) // den, max(xs) // den + 1),
                               range(min(ys) // den, max(ys) // den + 1)):
  x, y = i * den, j * den
  if x >= max(xs) or y >= max(ys):
   continue
  bx = ((x, y), (x + den, y), (x + den, y + den), (x, y + den))
  v = [[nx * (q[0] - a[0]) + ny * (q[1] - a[1]) for q in bx] for nx, ny, a in E]
  if any(max(row) <= 0 for row in v):
   continue
  out.add((i, j))
  if all(min(row) >= 0 for row in v):
   ins.add((i, j))
 return frozenset(ins), frozenset(out)


@functools.lru_cache(maxsize=None)
def disc_cells(cen, rad, r):
 """(inner, outer) level-r cells of a disc, by squared distances only."""
 den = math.lcm(*[c.denominator for c in (*cen, rad)])
 cx, cy, rr = (int(c * den * 2 ** r) for c in (*cen, rad))
 ins, out = set(), set()
 for i, j in itertools.product(range((cx - rr) // den, (cx + rr) // den + 1),
                               range((cy - rr) // den, (cy + rr) // den + 1)):
  x, y = i * den, j * den
  if max((a - cx) ** 2 + (b - cy) ** 2 for a in (x, x + den) for b in (y, y + den)) <= rr * rr:
   ins.add((i, j))
  nx, ny = min(max(cx, x), x + den), min(max(cy, y), y + den)
  if (nx - cx) ** 2 + (ny - cy) ** 2 < rr * rr:
   out.add((i, j))
 return frozenset(ins), frozenset(out)


# Rows made only of digits otherwise fall through to a CJK font, thinner than
# the serif the mixed rows get, and a table then looks half switched off.
MATH_FONT = "DejaVu Serif"
SHIFT = 60


def markup(s, fs):
 """Real subscripts for the ₍ ... ₎ groups, a real superscript i for ᶦ.

 Unicode has no subscript capitals, so `e ₍ A ₎` drawn as it stands is a full
 size A between two tiny brackets and reads as e(A). Returns None when the
 string has nothing to convert, so everything else stays an ordinary Text."""
 if "₍" not in s and "ᶦ" not in s:
  return None
 # Pango's own <sub> hangs a whole line lower at this size, so the shift is
 # set by hand: in 1024ths of a point, proportional to the font size.
 k = int(fs * SHIFT)
 low, high = (f'<span rise="{v}"><small><small>' for v in (-k, 2 * k))
 end = "</small></small></span>"
 s = re.sub(r" *₍ *(.*?) *₎", lambda m: low + m.group(1).replace(" ", "") + end,
            html.escape(s, quote=False))
 # beside a raised i the ready-made ʲ ᵏ ˡ look a size too small
 if "ᶦ" in s:
  s = re.sub(r" *([ʲᵏˡ])", lambda m: high + "jkl"["ʲᵏˡ".index(m.group(1))] + end, s)
 return re.sub(r" *ᶦ", high + "i" + end, s)


def frac(v):
 """A Fraction as the tables write it: − 3 / 4."""
 v = Q(v)
 return ("− " if v < 0 else "") + str(abs(v.numerator)) + (f" / {v.denominator}" if v.denominator > 1 else "")


def vec(p):
 return "( " + " , ".join(frac(c).replace(" ", "") for c in p) + " )"


def tab(rows, last=False):
 """Rows for `_page(grid=...)`: teal, with the last one gold on request."""
 return [(r, ACCENT_A if last and k == len(rows) - 1 else ACCENT_B) for k, r in enumerate(rows)]


class PanelArt(PavingArt):
 """The rows around the figure, and a few ways of drawing in it."""

 def _sym(self, y, s, color, size=FS_TAG, x=0.0, w=11.0):
  mk = markup(s, size)
  m = (Text(s, font_size=size, color=color, font=MATH_FONT) if mk is None else
       MarkupText(mk, font_size=size, color=color, font=MATH_FONT))
  if m.width > w:
   m.scale_to_fit_width(w)
  return m.move_to([x, y, 0])

 def formula(self, s):
  if markup(s, FS_H2) is None:
   return super().formula(s)
  # line by line: MarkupText sets two lines closer together than Text does, and
  # beats with and without a subscript would otherwise jump between the two
  g = VGroup()
  for t in s.split("\n"):
   mk = markup(t, FS_H2)
   g.add(Text(t, font_size=FS_H2, color=ACCENT_A) if mk is None
         else MarkupText(mk, font_size=FS_H2, color=ACCENT_A))
  g.arrange(DOWN, buff=0.26, aligned_edge=LEFT)
  if g.width > 12.4:
   g.scale_to_fit_width(12.4)
  return g.move_to(UP * 2.35)

 def _foot(self, zh1, en1, zh2, en2, col1=ACCENT_A, col2=DIM):
  return VGroup(self._mid(-1.22, zh1, en1, col1, FS_TAG, w=11.9),
                self._mid(-1.68, zh2, en2, col2, FS_TAG, w=11.9))

 def _table(self, rows, x=PANEL_X, w=PANEL_W, y0=0.98, dy=0.27, size=FS_TAG - 2):
  g = VGroup()
  for k, (s, c) in enumerate(rows):
   g.add(self._sym(y0 - k * dy, s, c, size, x=x, w=w))
  return g

 def _grid(self, head, rows, xs, y0=0.98, dy=0.27, size=FS_TAG - 2, w=1.30):
  """A real table: each column centred on its own x, so digits line up.

  `w` is one width for all columns, or a tuple with one for each."""
  ws = w if isinstance(w, tuple) else (w,) * len(xs)
  g = VGroup(*[self._sym(y0, s, DIM, size, x=x, w=v) for s, x, v in zip(head, xs, ws)])
  for k, (cells, col) in enumerate(rows):
   g.add(*[self._sym(y0 - (k + 1) * dy, s, col, size, x=x, w=v)
           for s, x, v in zip(cells, xs, ws)])
  return g

 def _cap(self, zh, en):
  return self._mid(-0.86, zh, en, ACCENT_A, FS_TAG, x=PANEL_X, w=PANEL_W)

 def _side(self, rows, y0=0.90, dy=0.32):
  return self._col([r if isinstance(r, tuple) else (r, INK) for r in rows],
                   x=COLX, w=COLW, y0=y0, dy=dy, size=FS_TAG - 3)

 def _top(self, s, color=ACCENT_A, x=FIG[0], w=3.20, size=FS_TAG - 1):
  return self._sym(TOPY, s, color, size, x=x, w=w)

 def _fig(self, x0, y0, x1, y1, cx=FIG[0], cy=FIG[1], w=FIG[2], h=FIG[3]):
  return self._win([((x0, y0), (x1, y1))], cx, cy, w, h)

 def _poly(self, win, pts, color, sw=2.6):
  return self._curve([self._pt(win, *p) for p in list(pts) + [pts[0]]], color, sw=sw)

 def _path(self, win, pts, color, sw=2.6):
  return self._curve([self._pt(win, *p) for p in pts], color, sw=sw, maxn=400)

 def _seg(self, win, a, b, color, sw=2.0):
  return Line(self._pt(win, *a), self._pt(win, *b), color=color, stroke_width=sw)

 def _graph(self, a, b, h0, h1, cx=FIG[0], cy=FIG[1], w=FIG[2], h=FIG[3]):
  """A window for a graph: the two axes are scaled separately.

  Returns the map from (x, y) to the screen."""
  return lambda x, y: [cx - w / 2 + (float(x) - float(a)) / float(b - a) * w,
                       cy - h / 2 + (float(y) - float(h0)) / float(h1 - h0) * h, 0]

 def _plot(self, at, f, a, b, color, sw=2.8, n=90):
  return self._curve([at(a + (b - a) * k / n, f(a + (b - a) * k / n))
                      for k in range(n + 1)], color, sw=sw)

 def _axis(self, at, a, b, y=0, color=DIM):
  return Line(at(a, y), at(b, y), color=color, stroke_width=1.6)

 def _steps(self, at, cells, color, sw=2.4):
  """A paved function of one variable: one level stroke per cell."""
  return VGroup(*[Line(at(a, v), at(b, v), color=color, stroke_width=sw)
                  for a, b, v in cells])

 def _sbox(self, x, y, s, col, w=0.8, h=0.44, size=16):
  """A box whose label goes through `_sym`, so ₍ ... ₎ becomes a subscript."""
  a, b = w / 2, h / 2
  return VGroup(self._curve([[x - a, y - b, 0], [x + a, y - b, 0], [x + a, y + b, 0], [x - a, y + b, 0], [x - a, y - b, 0]], col, sw=2.4),
                self._sym(y, s, col, size, x=x, w=w - 0.12))

 def _arrow(self, a, b, col, sw=2.2, g=0.11):
  """An arrow between two screen points: shaft and an open head."""
  d = math.hypot(b[0] - a[0], b[1] - a[1])
  u, v = (b[0] - a[0]) / d, (b[1] - a[1]) / d
  return [self._curve([[a[0], a[1], 0], [b[0], b[1], 0]], col, sw=sw),
          self._curve([[b[0] - g * (u + 0.6 * v), b[1] - g * (v - 0.6 * u), 0], [b[0], b[1], 0],
                       [b[0] - g * (u - 0.6 * v), b[1] - g * (v + 0.6 * u), 0]], col, sw=sw)]

 def _vec(self, win, p, v, col, sw=2.4, g=0.11):
  """The vector v drawn as an arrow starting at p, in window coordinates."""
  return self._arrow(self._pt(win, *p), self._pt(win, p[0] + v[0], p[1] + v[1]), col, sw, g)

 def _arc(self, win, a, b, col, sw=2.4, r=1.0, c=(0, 0), n=80):
  """The arc of a circle from angle a to angle b."""
  return self._path(win, [(c[0] + r * math.cos(a + (b - a) * k / n), c[1] + r * math.sin(a + (b - a) * k / n))
                          for k in range(n + 1)], col, sw)

 def _page(self, fig, side, cap, foot, head=None, grid=None, rows=None, xs=None, w=1.5):
  """One beat from E103 on: figure, side column, table (or list), caption, footer.

  Row spacing follows from the number of rows, so the last one always clears
  the caption. `grid` is (column heads, [(cells, colour)]); `rows` is a list."""
  g = VGroup(*fig, self._side(side, y0=0.62 if len(side) > 3 else 0.50, dy=0.36 if len(side) > 3 else 0.40))
  top = 0.95
  if head:
   g.add(self._sym(0.98, head, ACCENT_A, FS_TAG - 2, x=PANEL_X, w=PANEL_W - 0.3))
   top = 0.68
  if grid:
   n = len(grid[1])
   xs = xs or {2: (2.10, 4.80), 3: (1.70, 3.35, 5.10), 4: (1.45, 2.80, 4.20, 5.55)}[len(grid[0])]
   g.add(self._grid(grid[0], grid[1], xs, y0=top, dy=min(0.40, (top + 0.50) / n), w=w))
  if rows:
   n = len(rows)
   g.add(self._table(rows, y0=top - 0.05, dy=min(0.42, (top + 0.50) / max(n - 1, 1))))
  return g.add(self._cap(*cap), self._foot(*foot))

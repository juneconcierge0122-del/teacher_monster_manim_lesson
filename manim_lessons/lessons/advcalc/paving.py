"""Half-open boxes with exact rational corners, and the drawing that goes with them.

Chapter 8 spends its first six sections on one object -- a finite disjoint union
of half-open rectangles -- and four episodes (E91 to E94) compute with it.  The
arithmetic lives here for the reason `arrays.py` gives for the array drawing: a
helper copied between lesson files drifts apart silently, and here the drift
would be in the numbers rather than in a subscript.

Everything is `fractions.Fraction`, so a residual that should be zero is an
exact zero and not a small float.  That matters more than speed in these four
episodes, because almost every claim they check is an identity between two ways
of adding up the same area, and a float would leave 1e-16 on screen where the
book's point is that the two agree.

`mu` and `mu_cells` are the pair that makes the checking work.  `mu` adds the
side-length products over the decomposition it is handed.  `mu_cells` throws
that decomposition away: it cuts along every corner coordinate occurring
anywhere in the figure, tests the midpoint of each cell of that grid for
membership, and adds the areas of the cells that pass.  They share no code, so
a figure assembled wrongly separates them at once.

The drawing half is a mixin.  Every figure goes into a window whose scale comes
from the bounding box of what is put in it, so no box can run off the frame
when a corner moves, and text never shares a window's x range -- collide tests
a Rectangle's border against every text, and a caption laid over a paved figure
crosses several borders at once.
"""
import itertools
import math
from fractions import Fraction as Q

from manim import Dot, Rectangle, VGroup
from manim_lessons.lib.design_tokens import DIM, INK

FS_TAG = 17
UNIT = ((Q(0), Q(0)), (Q(1), Q(1)))


def fr(q):
 """An exact rational as a fraction, or as a plain integer when it is one."""
 q = Q(q)
 return str(q.numerator) if q.denominator == 1 else f"{q.numerator} / {q.denominator}"


def area(r):
 """The product of the side lengths, zero as soon as one side is empty -- (3.2)."""
 p = Q(1)
 for ai, bi in zip(*r):
  if bi <= ai:
   return Q(0)
  p *= bi - ai
 return p


def inter(r, s):
 """(3.3): the intersection of two boxes is a box, max of lower, min of upper."""
 return (tuple(max(x, y) for x, y in zip(r[0], s[0])),
         tuple(min(x, y) for x, y in zip(r[1], s[1])))


def minus(r, s):
 """r without s, as a disjoint list of boxes: peel slabs off one axis at a time."""
 if area(inter(r, s)) == 0:
  return [r]
 e, f = inter(r, s)
 lo, hi, out = list(r[0]), list(r[1]), []
 for k in range(len(lo)):
  if e[k] > lo[k]:
   h = list(hi); h[k] = e[k]; out.append((tuple(lo), tuple(h)))
  if f[k] < hi[k]:
   l = list(lo); l[k] = f[k]; out.append((tuple(l), tuple(hi)))
  lo[k], hi[k] = e[k], f[k]
 return [t for t in out if area(t) > 0]


def disjoint(f):
 return all(area(inter(f[i], f[j])) == 0
            for i in range(len(f)) for j in range(i + 1, len(f)))


def mu(f):
 """mu by the decomposition we were handed: add up the side-length products."""
 return sum((area(r) for r in f), Q(0))


def inside(x, r):
 return all(ai <= xi < bi for xi, ai, bi in zip(x, r[0], r[1]))


def cells(f):
 """The boxes of the grid cut along every corner coordinate the figure uses."""
 if not f:
  return []
 cuts = [sorted({c[k] for r in f for c in r}) for k in range(len(f[0][0]))]
 return [(tuple(p for p, _ in box), tuple(q for _, q in box))
         for box in itertools.product(*[list(zip(c, c[1:])) for c in cuts])]


def mu_cells(f):
 """The same number as `mu`, computed with nothing in common with it."""
 tot = Q(0)
 for c in cells(f):
  if any(inside(tuple((p + q) / 2 for p, q in zip(*c)), r) for r in f):
   tot += area(c)
 return tot


def mu_sweep(f):
 """A third route to the area, for figures in the plane.

 Sweep along x: between two consecutive x-corners the vertical slice is the
 same union of y-intervals throughout, and the total length of that union is
 found by sorting the intervals and merging the overlaps. There is no
 two-dimensional grid and no midpoint test, so when this agrees with `mu` and
 `mu_cells` the three agreements are worth something -- which matters in
 section 5, where the whole point is that two ways of cutting one figure give
 one number.
 """
 xs = sorted({c[0] for r in f for c in r})
 tot = Q(0)
 for x0, x1 in zip(xs, xs[1:]):
  xm = (x0 + x1) / 2
  cur, length = None, Q(0)
  for lo, hi in sorted((r[0][1], r[1][1]) for r in f if r[0][0] <= xm < r[1][0]):
   if cur is None or lo > cur[1]:
    if cur is not None:
     length += cur[1] - cur[0]
    cur = [lo, hi]
   else:
    cur[1] = max(cur[1], hi)
  if cur is not None:
   length += cur[1] - cur[0]
  tot += length * (x1 - x0)
 return tot


def runs(keys, r):
 """Merge a set of level-r lattice cells into maximal runs along x.

 Drawing a grid of cells one Rectangle each is honest and unusably slow: a few
 hundred of them per beat take the layout gates minutes and the renderer
 longer. A run of consecutive cells in one row is itself a rectangle, so the
 merged list is the same paving of the same figure drawn with an order of
 magnitude fewer mobjects -- which the caller should assert by comparing the
 area, since a merge bug would silently redraw the wrong set.
 """
 out = []
 for row in sorted({k[1] for k in keys}):
  xs = sorted(k[0] for k in keys if k[1] == row)
  start = prev = xs[0]
  for x in xs[1:] + [None]:
   if x != prev + 1:
    out.append(((Q(start, 2 ** r), Q(row, 2 ** r)),
                (Q(prev + 1, 2 ** r), Q(row + 1, 2 ** r))))
    start = x
   prev = x if x is not None else prev
 return out


def carve(rs):
 """A disjoint list with the same union: cut each new box against the kept ones."""
 keep = []
 for r in rs:
  todo = [r]
  for k in keep:
   todo = [t for u in todo for t in minus(u, k)]
  keep += todo
 return keep


def cut_out(f, g):
 """Every box of f, with everything in g removed."""
 out = []
 for r in f:
  todo = [r]
  for k in g:
   todo = [t for u in todo for t in minus(u, k)]
  out += todo
 return out


def shift(f, v):
 """(3.4): translating a box translates its corners, and nothing else happens."""
 return [(tuple(x + t for x, t in zip(r[0], v)), tuple(x + t for x, t in zip(r[1], v)))
         for r in f]


def grow(r, d):
 return (tuple(x - d for x in r[0]), tuple(x + d for x in r[1]))


# ── the left half of the screen ─────────────────────────────────────
WIN = (-5.00, 0.20, 1.70, 1.44)             # centre and size of the single window
TOPY = 1.12                                 # the one label allowed above a window
LBX, LBW = -3.05, 1.40                      # the column of numbers beside it
LBY, LBD = 0.98, 0.30


class PavingArt:
 """Mixin for the chapter 8 episodes. Needs `_mid` and `_curve` from the base."""

 def _win(self, boxes, cx=WIN[0], cy=WIN[1], w=WIN[2], h=WIN[3]):
  """A screen window scaled so `boxes` exactly fill it, aspect ratio kept."""
  xs = [float(c[0]) for r in boxes for c in r]
  ys = [float(c[1]) for r in boxes for c in r]
  sx, sy = max(xs) - min(xs), max(ys) - min(ys)
  s = min(w / sx if sx > 0 else w, h / sy if sy > 0 else h)
  return (cx, cy, s, ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2))

 def _pt(self, win, x, y):
  cx, cy, s, mc = win
  return [cx + (float(x) - mc[0]) * s, cy + (float(y) - mc[1]) * s, 0]

 def _mbox(self, win, r, color, sw=2.2, fill=0.0):
  (a0, a1), (b0, b1) = r
  s = win[2]
  m = Rectangle(width=(float(b0) - float(a0)) * s, height=(float(b1) - float(a1)) * s,
                color=color, stroke_width=sw, fill_color=color, fill_opacity=fill)
  return m.move_to(self._pt(win, (a0 + b0) / 2, (a1 + b1) / 2))

 def _draw(self, win, boxes, color, sw=2.2, fill=0.0):
  return VGroup(*[self._mbox(win, r, color, sw, fill) for r in boxes])

 def _dot(self, p, color, r=0.055):
  """A marked point. A real Dot, never Text("•"): collide reads the glyph as a
  stroke and reports it running through whatever else shares its line."""
  return Dot(p, radius=r, color=color)

 def _ring(self, cx, cy, rad, color, sw=2.2, n=72):
  """A circle as a closed polyline: a stroke, and not one of collide's containers."""
  return self._curve([[cx + rad * math.cos(2 * math.pi * k / n),
                       cy + rad * math.sin(2 * math.pi * k / n), 0]
                      for k in range(n + 1)], color, sw=sw)

 def _col(self, entries, x=LBX, w=LBW, y0=LBY, dy=LBD, size=FS_TAG - 4):
  """The column of numbers that sits beside a window, never inside one."""
  g = VGroup()
  for k, e in enumerate(entries):
   s, c = e if isinstance(e, tuple) else (e, INK)
   g.add(self._sym(y0 - k * dy, s, c, size, x=x, w=w))
  return g

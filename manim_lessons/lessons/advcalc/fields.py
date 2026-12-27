"""Vector fields on the plane: exact derivatives and a few drawing helpers (E111 on).

Every derivative here is a five-point central difference with step 1, which is
exact for polynomials of degree at most 4. All our fields and functions are
polynomials of low degree with rational values, so nothing is approximated.
"""
import math
from fractions import Fraction as Q

from manim_lessons.lib.design_tokens import DIM
from manim_lessons.lessons.advcalc.arrays import ArrayArt
from manim_lessons.lessons.advcalc.panel import FIG, PanelArt

LX, RX, HW = FIG[0] - 0.84, FIG[0] + 0.84, 1.45


def der(g):
 """g'(0), exact for polynomials of degree <= 4; g may return a tuple."""
 a, b, c, d = (g(Q(k)) for k in (-2, -1, 1, 2))
 one = lambda a, b, c, d: Q(a - 8 * b + 8 * c - d) / 12
 return tuple(map(one, a, b, c, d)) if isinstance(a, tuple) else one(a, b, c, d)


def along(F, p, v):
 """The derivative of F at p in the direction v."""
 return der(lambda t: F(tuple(a + t * b for a, b in zip(p, v))))


def lie(X, f):
 """D_X f as a function."""
 return lambda p: along(f, p, X(p))


def sub(a, b):
 return tuple(x - y for x, y in zip(a, b))


def scale(k, a):
 return tuple(k * x for x in a)


def bracket(X, Y):
 """(6.10): the derivative of Y along X minus that of X along Y."""
 return lambda p: sub(along(Y, p, X(p)), along(X, p, Y(p)))


def jac(psi, p):
 """The matrix of psi at p, by columns of exact partial derivatives."""
 a, b = along(psi, p, (1, 0)), along(psi, p, (0, 1))
 return ((a[0], b[0]), (a[1], b[1]))


class FieldArt(PanelArt, ArrayArt):
 def _two(self, a, b, h=1.45):
  """Two windows side by side, each scaled to its own box."""
  return self._win([a], LX, FIG[1], HW, h), self._win([b], RX, FIG[1], HW, h)

 def _cross(self, w, x0, x1, y0, y1, col=DIM):
  return [self._seg(w, (x0, 0), (x1, 0), col, 1.5), self._seg(w, (0, y0), (0, y1), col, 1.5)]

 def _field(self, w, X, pts, col, k=1.0, sw=2.4, g=0.08):
  """Arrows k X(p) starting at each p; zeros are drawn as dots."""
  out = []
  for p in pts:
   v = scale(k, X(p))
   out += self._vec(w, p, v, col, sw, g) if math.hypot(*map(float, v)) > 1e-9 else [self._dot(self._pt(w, *p), col, 0.04)]
  return out

 def _tags(self, a, ca, b, cb, w=1.4):
  return [self._top(a, ca, x=LX, w=w), self._top(b, cb, x=RX, w=w)]

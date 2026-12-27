"""Pictures of surfaces in space for chapter 9, section 9 on (E115 on).

One fixed parallel projection, a mesh for a parametrised surface, and the unit
sphere with its hidden half drawn thin. Only lines, so the layout tools see them.
"""
import math

from manim_lessons.lib.design_tokens import DIM, INK
from manim_lessons.lessons.advcalc.fields import FieldArt
from manim_lessons.lessons.advcalc.panel import FIG

AZ, EL = math.radians(35), math.radians(24)
VIEW = (math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL))


SADDLE = (math.radians(-62), math.radians(32))   # from the low side, so both high corners show


def iso(p, view=(AZ, EL)):
 x, y, z = map(float, p); a, e = view
 return (-math.sin(a) * x + math.cos(a) * y,
         -math.sin(e) * (math.cos(a) * x + math.sin(a) * y) + math.cos(e) * z)


def sph(th, ph, r=1.0):
 """The book's order: theta from the north pole, phi around the axis."""
 return (r * math.cos(ph) * math.sin(th), r * math.sin(ph) * math.sin(th), r * math.cos(th))


class SpaceArt(FieldArt):
 def _space(self, win, pts, col, sw=2.0, view=(AZ, EL)):
  return self._path(win, [iso(p, view) for p in pts], col, sw)

 def _vec3(self, win, p, v, col, sw=2.8, g=0.10, view=(AZ, EL)):
  a, b = iso(p, view), iso([x + y for x, y in zip(p, v)], view)
  return self._vec(win, a, (b[0] - a[0], b[1] - a[1]), col, sw, g)

 def _saddle(self, col, tangents=()):
  """The surface (s, t, 0.8 s t) over a square, with tangent vectors at (1/2, 1/2)."""
  S = lambda u, v: (u, v, 0.8 * u * v); k5 = [-1, -0.5, 0, 0.5, 1]
  w = self._win([[iso(S(u, v), SADDLE) for u in (-1, 1) for v in (-1, 1)]], FIG[0], FIG[1], 3.0, 1.70)
  f = self._mesh(w, S, k5, k5, col, 1.5, view=SADDLE)
  for v, c in tangents: f += self._vec3(w, S(0.5, 0.5), v, c, 3.4, view=SADDLE)
  return f + ([self._dot(self._pt(w, *iso(S(0.5, 0.5), SADDLE)), INK, 0.06)] if tangents else [])

 def _mesh(self, win, S, us, vs, col=DIM, sw=1.3, n=24, view=(AZ, EL)):
  a, b, c, d = us[0], us[-1], vs[0], vs[-1]
  return ([self._space(win, [S(u, c + (d - c) * k / n) for k in range(n + 1)], col, sw, view) for u in us]
          + [self._space(win, [S(a + (b - a) * k / n, v) for k in range(n + 1)], col, sw, view) for v in vs])

 def _split(self, win, pts, col, sw, back=DIM, bsw=0.8):
  """A curve on the unit sphere, thin where the sphere hides it."""
  out, run, vis = [], [], None
  for p in pts:
   v = sum(a * b for a, b in zip(p, VIEW)) >= 0
   if vis is not None and v != vis:
    run.append(p); out.append((run, vis)); run = []
   run.append(p); vis = v
  out.append((run, vis))
  return [self._space(win, r, col if v else back, sw if v else bsw) for r, v in out if len(r) > 1]

 def _ball(self, win, lats=(45, 90, 135), lons=(0, 45, 90, 135), col=DIM, sw=1.2):
  R = math.radians; P = 2 * math.pi
  f = [self._path(win, [(math.cos(P * k / 80), math.sin(P * k / 80)) for k in range(81)], col, 1.8)]
  for t in lats:
   f += self._split(win, [sph(R(t), P * k / 72) for k in range(73)], col, sw)
  for t in lons:
   f += self._split(win, [sph(P * k / 72, R(t)) for k in range(73)], col, sw)
  return f

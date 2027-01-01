"""Surfaces in space, numerically (chapter 11, appendix II; E134 on).

A frame is ( X , e1 , e2 , e3 ) as functions of ( s , t ). The connection forms
are central differences, so the printed formulas are checked, not assumed.
"""
import math

H = 1e-4
dot = lambda a, b: sum(p * q for p, q in zip(a, b))
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
unit = lambda a: tuple(p / math.sqrt(dot(a, a)) for p in a)


def part(F, p, k):
 """The partial derivative of F (number or tuple) at p by coordinate k."""
 a, b = list(p), list(p); a[k] += H; b[k] -= H; u, v = F(*a), F(*b)
 return tuple((x - y) / 2 / H for x, y in zip(u, v)) if isinstance(u, tuple) else (u - v) / 2 / H


def conn(frame):
 """The coefficient functions of ω1, ω2, ω12, ω31, ω32 on ( ds , dt )."""
 def w(a, b):
  return lambda s, t: tuple(dot(part(lambda *q: tuple(frame(*q)[a]), (s, t), k), frame(s, t)[b]) for k in (0, 1))
 return {"1": w(0, 1), "2": w(0, 2), "12": w(1, 2), "31": w(3, 1), "32": w(3, 2)}


def wed(a, b):
 return a[0] * b[1] - a[1] * b[0]


def ext(w, p):
 """The coefficient of ds ^ dt in dw."""
 return part(lambda *q: w(*q)[1], p, 0) - part(lambda *q: w(*q)[0], p, 1)


def ball(R):
 """Radius R, s = theta, t = phi, outward normal."""
 def f(s, t):
  n = (math.sin(s) * math.cos(t), math.sin(s) * math.sin(t), math.cos(s))
  return tuple(R * c for c in n), (math.cos(s) * math.cos(t), math.cos(s) * math.sin(t), -math.sin(s)), (-math.sin(t), math.cos(t), 0.0), n
 return f


def tube(R):
 """Cylinder of radius R, s = phi, t = z, outward normal."""
 return lambda s, t: ((R * math.cos(s), R * math.sin(s), t), (-math.sin(s), math.cos(s), 0.0), (0.0, 0.0, 1.0), (math.cos(s), math.sin(s), 0.0))


def curv(S, p):
 """(area, signed area of the normals) per unit of parameter area at p."""
 n = lambda a, b: unit(cross(part(S, (a, b), 0), part(S, (a, b), 1)))
 m = cross(part(S, p, 0), part(S, p, 1))
 return math.sqrt(dot(m, m)), dot(cross(part(n, p, 0), part(n, p, 1)), n(*p))

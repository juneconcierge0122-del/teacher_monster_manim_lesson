"""Mechanics, numerically (chapter 13; E151 on).

A point of T*( M ) is a tuple ( q1 .. qn , p1 .. pn ). Flows are computed by
Runge-Kutta steps, derivatives by central differences, so conservation laws are
observed on real trajectories instead of being put in by hand.
"""
import math

from manim_lessons.lessons.advcalc.panel import ms

PI = math.pi


def N(v, k=4):
 return ms(v if abs(v) > 0.5 * 10 ** -k else 0.0, f".{k}f")


def V(v, spec=".4g"):
 """A vector as the tables write it."""
 return "( " + " , ".join(ms(x if abs(x) > 5e-7 else 0.0, spec) for x in v) + " )"


def step(F, s, h):
 a = F(s); b = F(tuple(x + h / 2 * y for x, y in zip(s, a))); c = F(tuple(x + h / 2 * y for x, y in zip(s, b))); d = F(tuple(x + h * y for x, y in zip(s, c)))
 return tuple(x + h / 6 * (p + 2 * q + 2 * r + w) for x, p, q, r, w in zip(s, a, b, c, d))


def flow(F, s, t, n=400):
 """The state after time t, by n Runge-Kutta steps."""
 for _ in range(n): s = step(F, s, t / n)
 return s


def track(F, s, t, n=400):
 """All n + 1 states on the way."""
 out = [s]
 for _ in range(n): out.append(step(F, out[-1], t / n))
 return out


def der(f, s, i, h=1e-4):
 a, b = list(s), list(s); a[i] += h; b[i] -= h; return (f(tuple(a)) - f(tuple(b))) / 2 / h


def dd(f, s, v, h=1e-4):
 """The derivative of f at s along v; f may return a tuple."""
 a, b = f(tuple(x + h * y for x, y in zip(s, v))), f(tuple(x - h * y for x, y in zip(s, v)))
 return tuple((x - y) / 2 / h for x, y in zip(a, b)) if isinstance(a, tuple) else (a - b) / 2 / h


def ham(H):
 """The vector field of - dH, (5.1): dq/dt = dH/dp , dp/dt = - dH/dq."""
 def F(s):
  n = len(s) // 2; return tuple(der(H, s, n + i) for i in range(n)) + tuple(-der(H, s, i) for i in range(n))
 return F


def sharp(F):
 """The vector field of dF, (4.12)."""
 X = ham(F); return lambda s: tuple(-x for x in X(s))


def brace(F, G, h=1e-3):
 """The Poisson bracket (4.13)."""
 def f(s):
  n = len(s) // 2; return sum(der(F, s, i, h) * der(G, s, n + i, h) - der(F, s, n + i, h) * der(G, s, i, h) for i in range(n))
 return f


def shoelace(pts):
 return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2


def loop(pts):
 """The integral of p dq round a closed polygon of points ( q , p )."""
 return sum((a[1] + b[1]) / 2 * (b[0] - a[0]) for a, b in zip(pts, pts[1:] + pts[:1]))

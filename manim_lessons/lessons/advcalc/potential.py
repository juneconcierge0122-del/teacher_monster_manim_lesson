"""Potential theory, numerically (chapter 12; E137 on).

Integrals over spheres, balls, discs and cubes by Gauss-Legendre rules, and the
gradient and Laplacian by central differences, so both sides of every formula
are computed separately.
"""
import math

import numpy as np

PI = math.pi
GX, GW = np.polynomial.legendre.leggauss(32)


def gauss(f, a, b):
 """The integral of f over [ a , b ]."""
 m, h = (a + b) / 2, (b - a) / 2
 return h * sum(w * f(m + h * x) for x, w in zip(GX, GW))


def circle(f, a=1.0, c=(0.0, 0.0), n=128):
 """The integral of f ( point , outward normal ) over a circle, by arc length."""
 s = 0.0
 for k in range(n):
  t = 2 * PI * k / n; u = (math.cos(t), math.sin(t)); s += f((c[0] + a * u[0], c[1] + a * u[1]), u)
 return s * 2 * PI * a / n


def sphere(f, a=1.0, c=(0.0, 0.0, 0.0), n=48):
 """The integral of f ( point , outward normal ) over a sphere in space, by area."""
 s = 0.0
 for z, w in zip(GX, GW):
  q = math.sqrt(1 - z * z)
  for k in range(n):
   t = 2 * PI * (k + 0.5) / n; u = (q * math.cos(t), q * math.sin(t), z); s += w * f(tuple(c[i] + a * u[i] for i in range(3)), u)
 return s * 2 * PI / n * a * a


def disc(f, a=1.0, c=(0.0, 0.0)):
 return gauss(lambda r: circle(lambda p, n: f(p), r, c, 64), 0, a)


def solid(f, a=1.0, c=(0.0, 0.0, 0.0)):
 """The integral of f over a ball in space."""
 return gauss(lambda r: sphere(lambda p, n: f(p), r, c, 24), 0, a)


def cube(f, h=1.0):
 """The integral of f ( point , outward normal ) over the surface of [ - h , h ]^3."""
 s = 0.0
 for i in range(3):
  for e in (-1, 1):
   n = tuple(float(e * (j == i)) for j in range(3))
   def g(u, v):
    p = [u, v]; p.insert(i, e * h); return f(tuple(p), n)
   s += gauss(lambda u: gauss(lambda v: g(u, v), -h, h), -h, h)
 return s


def grad(u, p, h=1e-4):
 out = []
 for i in range(len(p)):
  a, b = list(p), list(p); a[i] += h; b[i] -= h; out.append((u(tuple(a)) - u(tuple(b))) / 2 / h)
 return tuple(out)


def lap(u, p, h=1e-3):
 s = 0.0
 for i in range(len(p)):
  a, b = list(p), list(p); a[i] += h; b[i] -= h; s += (u(tuple(a)) - 2 * u(tuple(p)) + u(tuple(b))) / h / h
 return s


dot = lambda a, b: sum(x * y for x, y in zip(a, b))
norm = lambda a: math.sqrt(dot(a, a))
ball_vol = lambda n: PI ** (n / 2) / math.gamma(n / 2 + 1)      # V_n
area = lambda n: n * ball_vol(n)                                # A_{n-1}, the unit sphere in dimension n


# ── the ball (E140 on) ──────────────────────────────────────────────
def K(x, y):
 """K_n ( x , y ) with the sign that makes * d K = tau_x / A: ln r / 2 pi, or - 1 / ( n - 2 ) A r^(n-2)."""
 n, r = len(x), norm(tuple(a - b for a, b in zip(x, y)))
 return math.log(r) / 2 / PI if n == 2 else -1 / ((n - 2) * area(n) * r ** (n - 2))


def image(x, R=1.0):
 k = R * R / dot(x, x); return tuple(k * c for c in x)


def green(x, y, R=1.0):
 """Green's function of the ball of radius R about 0, in the same sign."""
 n, m = len(x), norm(x)
 if m < 1e-12: return K(x, y) - K(x, (R,) + (0.0,) * (n - 1))
 z = image(x, R); d = norm(tuple(a - b for a, b in zip(z, y)))
 return K(x, y) - (math.log(m * d / R) / 2 / PI if n == 2 else -(R / m) ** (n - 2) / ((n - 2) * area(n) * d ** (n - 2)))


def poisson(x, y, R=1.0):
 """( R^2 - |x|^2 ) / ( R A |y - x|^n )"""
 n = len(x); return (R * R - dot(x, x)) / (R * area(n) * norm(tuple(a - b for a, b in zip(x, y))) ** n)


def about(f, x, n=96):
 """The integral of f over the unit disc in polar coordinates about x, for f singular at x."""
 s = 0.0
 for k in range(n):
  t = 2 * PI * (k + 0.5) / n; u = (math.cos(t), math.sin(t)); b = dot(x, u); L = -b + math.sqrt(b * b + 1 - dot(x, x))
  s += gauss(lambda q: f((x[0] + q * q * u[0], x[1] + q * q * u[1])) * q * q * 2 * q, 0, math.sqrt(L))
 return s * 2 * PI / n


def relax(f, n, steps):
 """Dirichlet's problem on [ -1 , 1 ]^2 by repeated averaging of the four neighbours; values at the centre after each number of steps."""
 g = np.linspace(-1, 1, n); u = np.array([[f(a, b) if i in (0, n - 1) or j in (0, n - 1) else 0.0 for j, b in enumerate(g)] for i, a in enumerate(g)]); out = []
 for k in range(max(steps) + 1):
  if k in steps: out.append((k, u[n // 2, n // 2], u[n // 4, n // 2]))
  u[1:-1, 1:-1] = (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2]) / 4
 return out, u

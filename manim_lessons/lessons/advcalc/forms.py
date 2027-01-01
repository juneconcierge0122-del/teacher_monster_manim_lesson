"""Exterior forms with polynomial coefficients, exactly (chapter 11, E127 on).

A polynomial is {exponents: Fraction}; a form is {increasing index tuple: polynomial}.
Every wedge product, d and pullback printed on screen comes from here.
"""
import itertools
from fractions import Fraction as Q

SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹"


def sign(p):
 """Sign of the permutation that sorts p; 0 when an entry repeats."""
 if len(set(p)) < len(p):
  return 0
 return (-1) ** sum(a > b for a, b in itertools.combinations(p, 2))


def padd(a, b, k=1):
 r = dict(a)
 for m, c in b.items():
  r[m] = r.get(m, 0) + k * c
 return {m: c for m, c in r.items() if c}


def pmul(a, b):
 r = {}
 for m, c in a.items():
  for n, d in b.items():
   e = tuple(x + y for x, y in zip(m, n)); r[e] = r.get(e, 0) + c * d
 return {m: c for m, c in r.items() if c}


def pdiff(a, i):
 return {m[:i] + (m[i] - 1,) + m[i + 1:]: c * m[i] for m, c in a.items() if m[i]}


class Form:
 def __init__(self, n, t):
  self.n, self.t = n, {i: p for i, p in t.items() if p}

 def __add__(self, o):
  o = o if isinstance(o, Form) else const(self.n, o)
  r = dict(self.t)
  for i, p in o.t.items():
   r[i] = padd(r.get(i, {}), p)
  return Form(self.n, r)

 def __neg__(self):
  return Form(self.n, {i: {m: -c for m, c in p.items()} for i, p in self.t.items()})

 def __sub__(self, o):
  return self + (-o)

 def __rsub__(self, o):
  return const(self.n, o) - self

 __radd__ = __add__

 def __mul__(self, o):
  """The wedge product; for two functions, or a function and a form, the usual product."""
  o = o if isinstance(o, Form) else const(self.n, o)
  r = Form(self.n, {})
  for i, p in self.t.items():
   for j, q in o.t.items():
    s = sign(i + j)
    if s:
     r += Form(self.n, {tuple(sorted(i + j)): {m: s * c for m, c in pmul(p, q).items()}})
  return r

 def __rmul__(self, c):
  return const(self.n, c) * self

 def __eq__(self, o):
  return not (self - o).t

 def d(self):
  """(3.3)"""
  r = Form(self.n, {})
  for i, p in self.t.items():
   for k in range(self.n):
    r += Form(self.n, {(k,): pdiff(p, k)}) * Form(self.n, {i: {(0,) * self.n: Q(1)}})
  return r

 def pull(self, f):
  """Pullback by the map whose components are the functions f (1.12), (1.13)."""
  n = f[0].n; r = Form(n, {})
  for i, p in self.t.items():
   for m, c in p.items():
    u = const(n, c)
    for g, e in zip(f, m):
     for _ in range(e):
      u = u * g
    for k in i:
     u = u * f[k].d()
    r += u
  return r

 def inner(self, X):
  """X _| w: the vector field X (a list of functions) put into the first slot."""
  r = Form(self.n, {})
  for i, p in self.t.items():
   for k in range(len(i)):
    r += X[i[k]] * Form(self.n, {i[:k] + i[k + 1:]: {m: (-1) ** k * c for m, c in p.items()}})
  return r

 def lie(self, X):
  """(6.14)"""
  return self.d().inner(X) + self.inner(X).d()

 def star(self):
  """The star operator of oriented Euclidean space, rectangular coordinates."""
  r = Form(self.n, {})
  for i, p in self.t.items():
   j = tuple(k for k in range(self.n) if k not in i)
   r += Form(self.n, {j: {m: sign(i + j) * c for m, c in p.items()}})
  return r

 def at(self, p, i=()):
  """The coefficient of dx^i at the point p."""
  s = Q(0)
  for m, c in self.t.get(tuple(i), {}).items():
   for x, e in zip(p, m):
    c = c * x ** e
   s += c
  return s

 def on(self, p, *v):
  """The value at p on the vectors v."""
  s = Q(0)
  for i in self.t:
   for q in itertools.permutations(range(len(i))):
    t = self.at(p, i) * sign(q)
    for a, b in zip(q, v):
     t *= b[i[a]]
    s += t
  return s

 def show(self, names="xyz"):
  """As the tables print it: 2 x y  d x ∧ d y."""
  out = []
  for i in sorted(self.t):
   p = self.t[i]; w = " ∧ ".join("d " + names[k] for k in i)
   ms = []
   for m in sorted(p, reverse=True):
    c = p[m]; v = " ".join(names[k] + (" " + SUP[e] if e > 1 else "") for k, e in enumerate(m) if e)
    a = abs(c); k = "" if a == 1 and (v or (w and len(p) == 1)) else str(a).replace("/", " / ")
    ms.append((c < 0, " ".join(x for x in (k, v) if x)))
   if len(ms) > 1 and w:
    s = "".join((" − " if neg else (" + " if j else "")) + u for j, (neg, u) in enumerate(ms)).strip()
    out.append((False, f"( {s} ) {w}"))
   else:
    out += [(neg, " ".join(x for x in (u, w) if x)) for neg, u in ms]
  if not out:
   return "0"
  return "".join(("− " if neg else "") + s if j == 0 else ("  −  " if neg else "  +  ") + s for j, (neg, s) in enumerate(out))


def const(n, c):
 return Form(n, {(): {(0,) * n: Q(c)} if c else {}})


def gens(n):
 """The coordinate functions and their differentials."""
 x = [Form(n, {(): {tuple(int(i == k) for i in range(n)): Q(1)}}) for k in range(n)]
 return x, [f.d() for f in x]


def integ(f, a, b, n=400):
 """Simpson's rule."""
 h = (b - a) / n
 return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


def line(w, c, dc, a, b):
 """The integral of a 1-form over the curve c with velocity dc."""
 return integ(lambda t: float(sum(w.at(c(t), (i,)) * v for i, v in enumerate(dc(t)))), a, b)

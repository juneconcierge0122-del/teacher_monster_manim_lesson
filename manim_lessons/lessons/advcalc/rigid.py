"""Rotations and rigid bodies in space (chapter 13, section 12; E161 and E162).

Matrices are tuples of rows. A vector a stands for the antisymmetric matrix A
with A p = a x p, that is a1 E23 - a2 E13 + a3 E12 in the book's notation.
"""
import math

from manim_lessons.lessons.advcalc.mech import step


def cross(a, b):
 return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
 return sum(x * y for x, y in zip(a, b))


def mul(A, B):
 return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def act(A, p):
 return tuple(dot(r, p) for r in A)


def tr(A):
 return tuple(zip(*A))


def skew(a):
 return ((0.0, -a[2], a[1]), (a[2], 0.0, -a[0]), (-a[1], a[0], 0.0))


def axis(A):
 """The vector of an antisymmetric matrix."""
 return ((A[2][1] - A[1][2]) / 2, (A[0][2] - A[2][0]) / 2, (A[1][0] - A[0][1]) / 2)


def rot(a, t=1.0):
 """exp( t A ), by Rodrigues' formula."""
 w = math.sqrt(dot(a, a)) * t
 if abs(w) < 1e-15: return ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
 K = skew(tuple(x * t / w for x in a)); K2 = mul(K, K); s, c = math.sin(w), 1 - math.cos(w)
 return tuple(tuple((i == j) + s * K[i][j] + c * K2[i][j] for j in range(3)) for i in range(3))


def body(J, k=0.0):
 """Motion of a body with moments J about its axes; U = k times the height of b3.
 State: ( a1 a2 a3 , rows of R ), R' = R A, and J a' = J a x a - k e3 x g with g = R* e3."""
 def F(s):
  a, R = s[:3], (s[3:6], s[6:9], s[9:12]); g = R[2]; m = cross(tuple(x * y for x, y in zip(J, a)), a); D = mul(R, skew(a))
  return ((m[0] + k * g[1]) / J[0], (m[1] - k * g[0]) / J[1], m[2] / J[2]) + D[0] + D[1] + D[2]
 return F


def R_of(s):
 return (s[3:6], s[6:9], s[9:12])


def euler(th, ps, ph):
 """The position with Euler angles as in Fig. 13.5: columns b1 , b2 , b3."""
 n = (math.cos(ps), math.sin(ps), 0.0); b3 = (math.sin(th) * math.sin(ps), -math.sin(th) * math.cos(ps), math.cos(th)); m = cross(b3, n); c, d = math.cos(ph), math.sin(ph)
 return tr((tuple(c * x + d * y for x, y in zip(n, m)), tuple(-d * x + c * y for x, y in zip(n, m)), b3))


def run(J, s, t, n, k=0.0):
 F = body(J, k); out = [s]
 for _ in range(n): out.append(step(F, out[-1], t / n))
 return out

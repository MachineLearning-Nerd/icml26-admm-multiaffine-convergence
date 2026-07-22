"""Clean-room ADMM for multi-affine quadratic equality constrained problems
(Chao, Ciebielski, Etesami, Khadiv; arXiv 2603.11919). numpy, CPU.

Problem: min F(x)+phi(z)  s.t.  A(x)+Qz=0,  A(x)_i = 1/2 x^T C_i x + d_i^T x + e_i.
Each block subproblem is strongly convex with an AFFINE constraint in x_i (since
the diagonal blocks of C_i are zero), hence a closed-form 1D quadratic solve.

Test problems:
  q-problem (Fig 2):  min mux/2*sum x_i^2 + muz/2*z^2  s.t.  x1 x2 - x3 x4 + q z + 1 = 0
    - large q (>=10) => linear convergence (Thm 3.2 / Eq 4: ||C|| small relative to Q)
    - small q        => sublinear (Thm 3.1)
  delta-t problem: nonlinearity coefficient scales as (dt)^3 => linear for small dt
    (Cor 4.2: locomotion nonlinear term ~ (dt)^3)
"""
from __future__ import annotations
import numpy as np


def admm_qproblem(q, mux, muz, rho, x0, z0, w0, K, box=None):
    """ADMM on  min mux/2 sum x_i^2 + muz/2 z^2  s.t.  g=x1 x2 - x3 x4 + q z + 1=0.
    Closed-form block updates. Returns history of (L, ||g||)."""
    x = np.array(x0, dtype=float); z = float(z0); w = float(w0)
    LH = []; GH = []
    def project(v):
        return v if box is None else np.clip(v, box[0], box[1])
    for k in range(K):
        x1, x2, x3, x4 = x
        # block x1: g = x1*x2 + b1, b1 = -x3 x4 + q z + 1
        b1 = -x3 * x4 + q * z + 1.0
        x1 = project(-x2 * (w + rho * b1) / (mux + rho * x2 ** 2))
        # block x2: g = x1*x2 + b1
        x2 = project(-x1 * (w + rho * b1) / (mux + rho * x1 ** 2))
        # block x3: g = -x3 x4 + b3, b3 = x1 x2 + q z + 1 ; a = -x4
        b3 = x1 * x2 + q * z + 1.0; a3 = -x4
        x3 = project(-a3 * (w + rho * b3) / (mux + rho * a3 ** 2))
        # block x4: a = -x3
        a4 = -x3
        x4 = project(-a4 * (w + rho * b3) / (mux + rho * a4 ** 2))
        x = np.array([x1, x2, x3, x4])
        # block z: g = q z + c, c = x1 x2 - x3 x4 + 1
        c = x1 * x2 - x3 * x4 + 1.0
        z = -q * (w + rho * c) / (muz + rho * q ** 2)
        # dual
        g = x1 * x2 - x3 * x4 + q * z + 1.0
        w = w + rho * g
        L = 0.5 * mux * np.sum(x ** 2) + 0.5 * muz * z ** 2 + w * g + 0.5 * rho * g ** 2
        LH.append(L); GH.append(abs(g))
    return np.array(LH), np.array(GH), x, z, w


def admm_deltat(dt, mux, muz, rho, x0, z0, w0, K):
    """Nonlinearity coefficient = dt^3:  g = x1 x2 * dt^3 - x3 x4 * dt^3 + z + 1 = 0
    (linear part z+1 dominates as dt->0 => linear convergence, Cor 4.2)."""
    q = 1.0  # linear coefficient fixed at 1; nonlinearity scaled by dt^3
    nl = dt ** 3
    x = np.array(x0, float); z = float(z0); w = float(w0)
    LH = []; GH = []
    for k in range(K):
        x1, x2, x3, x4 = x
        b1 = nl * (-x3 * x4) + q * z + 1.0
        x1 = -nl * x2 * (w + rho * b1) / (mux + rho * (nl * x2) ** 2)
        x2 = -nl * x1 * (w + rho * b1) / (mux + rho * (nl * x1) ** 2)
        b3 = nl * (x1 * x2) + q * z + 1.0; a3 = -nl * x4
        x3 = -a3 * (w + rho * b3) / (mux + rho * a3 ** 2)
        a4 = -nl * x3
        x4 = -a4 * (w + rho * b3) / (mux + rho * a4 ** 2)
        x = np.array([x1, x2, x3, x4])
        c = nl * (x1 * x2 - x3 * x4) + 1.0
        z = -q * (w + rho * c) / (muz + rho * q ** 2)
        g = nl * (x1 * x2 - x3 * x4) + q * z + 1.0
        w = w + rho * g
        L = 0.5 * mux * np.sum(x ** 2) + 0.5 * muz * z ** 2 + w * g + 0.5 * rho * g ** 2
        LH.append(L); GH.append(abs(g))
    return np.array(LH), np.array(GH), x, z, w


def rate_classify(L, burn=3, floor=1e-10):
    """Classify convergence as linear vs sublinear using log(L-L*) vs k, fit on the
    ACTIVELY-DECAYING region (gap decreasing and above the noise floor), not the
    saturated tail. linear: high R^2 straight line, ratio<1; sublinear: curved, ratio->1."""
    Lstar = L[-1]
    gap = np.maximum(L - Lstar, 1e-300)
    kk = np.arange(len(gap))
    # active region: above floor AND (skip first 'burn') AND while still decreasing
    active = (gap > floor) & (np.arange(len(gap)) >= burn)
    # keep only the contiguous decreasing run before it flattens
    idx = np.where(active)[0]
    if len(idx) > 3:
        kg = kk[idx].astype(float); lg = np.log(gap[idx])
        slope, intercept = np.polyfit(kg, lg, 1)
        pred = slope * kg + intercept
        ss_res = np.sum((lg - pred) ** 2); ss_tot = np.sum((lg - lg.mean()) ** 2)
        r2 = 1 - ss_res / max(ss_tot, 1e-30)
    else:
        slope, r2 = 0.0, 0.0
    # per-step ratio over the active region (linear => constant <1)
    g2 = gap[idx] if len(idx) > 1 else gap
    ratios = g2[1:] / np.maximum(g2[:-1], 1e-300)
    tail_ratio = float(np.mean(ratios[-8:])) if len(ratios) >= 2 else 1.0
    return slope, r2, tail_ratio


def baseline_grad_descent(q, mux, muz, rho, x0, z0, w0, K, lr):
    """Naive baseline: gradient descent on the augmented Lagrangian (no block
    minimization) -- a weaker solver. Returns constraint-violation history."""
    x = np.array(x0, float); z = float(z0); w = float(w0)
    GH = []
    for k in range(K):
        x1, x2, x3, x4 = x
        g = x1 * x2 - x3 * x4 + q * z + 1.0
        dLdx1 = mux * x1 + (w + rho * g) * x2
        dLdx2 = mux * x2 + (w + rho * g) * x1
        dLdx3 = mux * x3 + (w + rho * g) * (-x4)
        dLdx4 = mux * x4 + (w + rho * g) * (-x3)
        dLdz = muz * z + (w + rho * g) * q
        x = x - lr * np.array([dLdx1, dLdx2, dLdx3, dLdx4])
        z = z - lr * dLdz
        w = w + rho * g
        GH.append(abs(x[0] * x[1] - x[2] * x[3] + q * z + 1.0))
    return np.array(GH)

from typing import Callable, Optional
import numpy as np
from scipy.optimize import minimize
from base import ProblemaRestrito


def lagrangeano_aumentado(
    p: ProblemaRestrito,
    x0: Optional[np.ndarray] = None,
    rho0: float = 1.0,
    tol_r: float = 1e-5,
    tol_grad: float = 1e-4,
    k_max: int = 35,
    subsolver: Optional[Callable] = None,
) -> dict:
    """
    Método do Lagrangeano Aumentado (Hestenes-Powell / Powell-Rockafellar)
    para restrições gerais de igualdade h_j(x) = 0 e desigualdade g_i(x) <= 0.
    """
    xk = p.x0.copy() if x0 is None else np.asarray(x0, dtype=float).copy()
    h0 = np.atleast_1d(p.h(xk))
    g0 = np.atleast_1d(p.g(xk))
    l_eq = h0.size
    m_ineq = g0.size

    lam = np.zeros(l_eq, dtype=float)
    mu = np.zeros(m_ineq, dtype=float)
    rho = float(rho0)

    def grad_lagrangiano(x: np.ndarray, l_vec: np.ndarray, m_vec: np.ndarray) -> np.ndarray:
        gl = p.grad(x).copy()
        if l_eq > 0:
            gl += p.jac_h(x).T @ l_vec
        if m_ineq > 0:
            gl += p.jac_g(x).T @ m_vec
        return gl

    r_atual = p.violacao(xk)
    norma_gl = float(np.linalg.norm(grad_lagrangiano(xk, lam, mu)))

    trajetoria_x = [xk.copy()]
    historico_r = [r_atual]
    historico_kappa = []
    iter_internas_total = 0
    status = f"Max Iter ({k_max})"

    for _ in range(1, k_max + 1):
        def obj_la(x: np.ndarray) -> float:
            val = float(p.f(x))
            if l_eq > 0:
                hx = np.atleast_1d(p.h(x))
                val += float(np.dot(lam, hx) + 0.5 * rho * np.sum(hx ** 2))
            if m_ineq > 0:
                gx = np.atleast_1d(p.g(x))
                termo = np.maximum(0.0, mu + rho * gx)
                val += float(np.sum(termo ** 2 - mu ** 2) / (2.0 * rho))
            return val

        def grad_la(x: np.ndarray) -> np.ndarray:
            g_val = p.grad(x).copy()
            if l_eq > 0:
                hx = np.atleast_1d(p.h(x))
                g_val += p.jac_h(x).T @ (lam + rho * hx)
            if m_ineq > 0:
                gx = np.atleast_1d(p.g(x))
                termo = np.maximum(0.0, mu + rho * gx)
                g_val += p.jac_g(x).T @ termo
            return g_val

        if subsolver is not None:
            x_prox, nit_int = subsolver(obj_la, grad_la, xk)
        else:
            res_int = minimize(
                obj_la,
                xk,
                jac=grad_la,
                method="BFGS",
                options={"gtol": 1e-7, "maxiter": 500},
            )
            x_prox = res_int.x.copy()
            nit_int = int(res_int.nit)

        iter_internas_total += nit_int

        # Atualização explícita dos multiplicadores
        if l_eq > 0:
            lam = lam + rho * np.atleast_1d(p.h(x_prox))
        if m_ineq > 0:
            mu = np.maximum(0.0, mu + rho * np.atleast_1d(p.g(x_prox)))

        r_prox = p.violacao(x_prox)
        norma_gl = float(np.linalg.norm(grad_lagrangiano(x_prox, lam, mu)))

        trajetoria_x.append(x_prox.copy())
        historico_r.append(r_prox)

        # Critério de parada externo
        if r_prox <= tol_r and norma_gl <= tol_grad:
            xk = x_prox
            r_atual = r_prox
            status = "Convergiu"
            break

        # Atualização adaptativa da penalidade rho_k
        if r_prox > 0.25 * r_atual:
            rho *= 10.0

        xk = x_prox
        r_atual = r_prox

    return {
        "metodo": "Lagrangeano Aumentado",
        "x_final": xk,
        "f_final": float(p.f(xk)),
        "violacao_final": float(r_atual),
        "norma_grad_lag": float(norma_gl),
        "iter_externas": len(trajetoria_x) - 1,
        "iter_internas_total": iter_internas_total,
        "status": status,
        "trajetoria_x": trajetoria_x,
        "historico_r": historico_r,
        "historico_kappa": historico_kappa,
    }
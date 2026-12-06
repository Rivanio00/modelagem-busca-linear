from typing import Optional
import numpy as np
from scipy.optimize import minimize
from base import ProblemaRestrito


def resolver_scipy(
    p: ProblemaRestrito,
    x0: Optional[np.ndarray] = None,
    metodo: str = "SLSQP",
) -> dict:
    """
    Wrapper de benchmark profissional utilizando scipy.optimize.minimize
    ('SLSQP' ou 'trust-constr') no mesmo contrato de saída dos métodos próprios.
    """
    xk = p.x0.copy() if x0 is None else np.asarray(x0, dtype=float).copy()
    constraints = []

    if np.atleast_1d(p.h(xk)).size > 0:
        constraints.append({"type": "eq", "fun": p.h, "jac": p.jac_h})

    if np.atleast_1d(p.g(xk)).size > 0:
        # SciPy adota g_scipy(x) >= 0, enquanto define g(x) <= 0
        constraints.append({
            "type": "ineq",
            "fun": lambda x: -np.atleast_1d(p.g(x)),
            "jac": lambda x: -p.jac_g(x),
        })

    trajetoria_x = [xk.copy()]
    historico_r = [p.violacao(xk)]

    def callback(x_curr, *args):
        trajetoria_x.append(np.asarray(x_curr, dtype=float).copy())
        historico_r.append(p.violacao(x_curr))

    options = {"ftol": 1e-10, "maxiter": 500} if metodo == "SLSQP" else {"gtol": 1e-8, "maxiter": 500}

    res = minimize(
        p.f,
        xk,
        jac=p.grad,
        method=metodo,
        constraints=constraints,
        callback=callback,
        options=options,
    )

    xf = res.x.copy()
    if len(trajetoria_x) == 1 or not np.allclose(trajetoria_x[-1], xf):
        trajetoria_x.append(xf.copy())
        historico_r.append(p.violacao(xf))

    return {
        "metodo": f"SciPy ({metodo})",
        "x_final": xf,
        "f_final": float(p.f(xf)),
        "violacao_final": float(p.violacao(xf)),
        "norma_grad_lag": float(np.linalg.norm(res.jac)) if hasattr(res, "jac") and res.jac is not None else float("nan"),
        "iter_externas": int(res.nit),
        "iter_internas_total": int(res.nfev),
        "status": "Convergiu" if res.success else f"Falha ({res.message})",
        "trajetoria_x": trajetoria_x,
        "historico_r": historico_r,
        "historico_kappa": [],
    }
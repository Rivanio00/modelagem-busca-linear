import numpy as np
from base import ProblemaRestrito


# ==============================================================================
# GRUPO 1: TP 6 (Restrições de Igualdade)
# f6(x) = 0.5 * x1^2 + x2^2 - x1
# h1(x) = x1 + x2 - 3 = 0
# h2(x) = x1 - x2 - 1 = 0
# ==============================================================================
def _f6(x: np.ndarray) -> float:
    return float(0.5 * x[0] ** 2 + x[1] ** 2 - x[0])


def _grad6(x: np.ndarray) -> np.ndarray:
    return np.array([x[0] - 1.0, 2.0 * x[1]], dtype=float)


def _hess6(x: np.ndarray) -> np.ndarray:
    return np.array([[1.0, 0.0], [0.0, 2.0]], dtype=float)


def _h6(x: np.ndarray) -> np.ndarray:
    return np.array([x[0] + x[1] - 3.0, x[0] - x[1] - 1.0], dtype=float)


def _jac_h6(x: np.ndarray) -> np.ndarray:
    return np.array([[1.0, 1.0], [1.0, -1.0]], dtype=float)


def _hess_h6(x: np.ndarray):
    return [np.zeros((2, 2), dtype=float), np.zeros((2, 2), dtype=float)]


TP6 = ProblemaRestrito(
    nome="TP6",
    f=_f6,
    grad=_grad6,
    hess=_hess6,
    h=_h6,
    jac_h=_jac_h6,
    hess_h=_hess_h6,
    x0=np.array([-4.0, -2.0], dtype=float),
    x0_refletido=np.array([4.0, 2.0], dtype=float),
)


# ==============================================================================
# GRUPO 2: TP 7 (Restrições de Desigualdade)
# f7(x) = [-13 + x1 + ((5 - x2)*x2 - 2)*x2]^2 + [-29 + x1 + ((x2 + 1)*x2 - 14)*x2]^2
# g1(x) = x1^2 + x2^2 - 25 <= 0
# g2(x) = x1 + x2 - 6 <= 0
# ==============================================================================
def _f7(x: np.ndarray) -> float:
    u = x[0] - x[1] ** 3 + 5.0 * x[1] ** 2 - 2.0 * x[1] - 13.0
    v = x[0] + x[1] ** 3 + x[1] ** 2 - 14.0 * x[1] - 29.0
    return float(u ** 2 + v ** 2)


def _grad7(x: np.ndarray) -> np.ndarray:
    u = x[0] - x[1] ** 3 + 5.0 * x[1] ** 2 - 2.0 * x[1] - 13.0
    v = x[0] + x[1] ** 3 + x[1] ** 2 - 14.0 * x[1] - 29.0
    du_dx2 = -3.0 * x[1] ** 2 + 10.0 * x[1] - 2.0
    dv_dx2 = 3.0 * x[1] ** 2 + 2.0 * x[1] - 14.0
    df_dx1 = 2.0 * u + 2.0 * v
    df_dx2 = 2.0 * u * du_dx2 + 2.0 * v * dv_dx2
    return np.array([df_dx1, df_dx2], dtype=float)


def _hess7(x: np.ndarray) -> np.ndarray:
    u = x[0] - x[1] ** 3 + 5.0 * x[1] ** 2 - 2.0 * x[1] - 13.0
    v = x[0] + x[1] ** 3 + x[1] ** 2 - 14.0 * x[1] - 29.0
    du_dx2 = -3.0 * x[1] ** 2 + 10.0 * x[1] - 2.0
    dv_dx2 = 3.0 * x[1] ** 2 + 2.0 * x[1] - 14.0
    d2u_dx2 = -6.0 * x[1] + 10.0
    d2v_dx2 = 6.0 * x[1] + 2.0

    h11 = 4.0
    h12 = 2.0 * du_dx2 + 2.0 * dv_dx2
    h22 = (
        2.0 * (du_dx2 ** 2)
        + 2.0 * u * d2u_dx2
        + 2.0 * (dv_dx2 ** 2)
        + 2.0 * v * d2v_dx2
    )
    return np.array([[h11, h12], [h12, h22]], dtype=float)


def _g7(x: np.ndarray) -> np.ndarray:
    return np.array([x[0] ** 2 + x[1] ** 2 - 25.0, x[0] + x[1] - 6.0], dtype=float)


def _jac_g7(x: np.ndarray) -> np.ndarray:
    return np.array([[2.0 * x[0], 2.0 * x[1]], [1.0, 1.0]], dtype=float)


def _hess_g7(x: np.ndarray):
    return [np.array([[2.0, 0.0], [0.0, 2.0]], dtype=float), np.zeros((2, 2), dtype=float)]


TP7 = ProblemaRestrito(
    nome="TP7",
    f=_f7,
    grad=_grad7,
    hess=_hess7,
    g=_g7,
    jac_g=_jac_g7,
    hess_g=_hess_g7,
    x0=np.array([15.0, -2.0], dtype=float),
    x0_refletido=np.array([-15.0, 2.0], dtype=float),
)


# ==============================================================================
# GRUPO 2: TP 12 (Restrições de Desigualdade — Himmelblau Restrito)
# f12(x) = (x1^2 + x2 - 11)^2 + (x1 + x2^2 - 7)^2
# g1(x) = x1^2 + x2^2 - 4 <= 0
# g2(x) = x1 + x2 - 1 <= 0
# ==============================================================================
def _f12(x: np.ndarray) -> float:
    return float((x[0] ** 2 + x[1] - 11.0) ** 2 + (x[0] + x[1] ** 2 - 7.0) ** 2)


def _grad12(x: np.ndarray) -> np.ndarray:
    u = x[0] ** 2 + x[1] - 11.0
    v = x[0] + x[1] ** 2 - 7.0
    df_dx1 = 4.0 * x[0] * u + 2.0 * v
    df_dx2 = 2.0 * u + 4.0 * x[1] * v
    return np.array([df_dx1, df_dx2], dtype=float)


def _hess12(x: np.ndarray) -> np.ndarray:
    h11 = 12.0 * x[0] ** 2 + 4.0 * x[1] - 42.0
    h12 = 4.0 * x[0] + 4.0 * x[1]
    h22 = 4.0 * x[0] + 12.0 * x[1] ** 2 - 26.0
    return np.array([[h11, h12], [h12, h22]], dtype=float)


def _g12(x: np.ndarray) -> np.ndarray:
    return np.array([x[0] ** 2 + x[1] ** 2 - 4.0, x[0] + x[1] - 1.0], dtype=float)


def _jac_g12(x: np.ndarray) -> np.ndarray:
    return np.array([[2.0 * x[0], 2.0 * x[1]], [1.0, 1.0]], dtype=float)


def _hess_g12(x: np.ndarray):
    return [np.array([[2.0, 0.0], [0.0, 2.0]], dtype=float), np.zeros((2, 2), dtype=float)]


TP12 = ProblemaRestrito(
    nome="TP12",
    f=_f12,
    grad=_grad12,
    hess=_hess12,
    g=_g12,
    jac_g=_jac_g12,
    hess_g=_hess_g12,
    x0=np.array([1.0, 1.0], dtype=float),
    x0_refletido=np.array([-1.0, -1.0], dtype=float),
)


# ==============================================================================
# GRUPO 3: TP 15 (Restrições Mistas)
# f15(x) = [10*(x1 - x2^2)^2 + (x1 - 1)^2]^(1/4)
# h1(x) = x1 + x2 - 1 = 0
# g1(x) = x1 - x2 <= 0
# ==============================================================================
def _f15(x: np.ndarray) -> float:
    a = 10.0 * (x[0] - x[1] ** 2) ** 2 + (x[0] - 1.0) ** 2
    return float(a ** 0.25)


def _grad15(x: np.ndarray) -> np.ndarray:
    a = 10.0 * (x[0] - x[1] ** 2) ** 2 + (x[0] - 1.0) ** 2
    if a < 1e-16:
        return np.zeros(2, dtype=float)
    grad_a = np.array([
        20.0 * (x[0] - x[1] ** 2) + 2.0 * (x[0] - 1.0),
        -40.0 * x[1] * (x[0] - x[1] ** 2),
    ], dtype=float)
    return 0.25 * (a ** (-0.75)) * grad_a


def _hess15(x: np.ndarray) -> np.ndarray:
    a = 10.0 * (x[0] - x[1] ** 2) ** 2 + (x[0] - 1.0) ** 2
    if a < 1e-16:
        return np.eye(2, dtype=float)
    grad_a = np.array([
        20.0 * (x[0] - x[1] ** 2) + 2.0 * (x[0] - 1.0),
        -40.0 * x[1] * (x[0] - x[1] ** 2),
    ], dtype=float)
    hess_a = np.array([
        [22.0, -40.0 * x[1]],
        [-40.0 * x[1], 120.0 * x[1] ** 2 - 40.0 * x[0]],
    ], dtype=float)
    return 0.25 * (a ** (-0.75)) * hess_a - (3.0 / 16.0) * (a ** (-1.75)) * np.outer(grad_a, grad_a)


def _h15(x: np.ndarray) -> np.ndarray:
    return np.array([x[0] + x[1] - 1.0], dtype=float)


def _jac_h15(x: np.ndarray) -> np.ndarray:
    return np.array([[1.0, 1.0]], dtype=float)


def _hess_h15(x: np.ndarray):
    return [np.zeros((2, 2), dtype=float)]


def _g15(x: np.ndarray) -> np.ndarray:
    return np.array([x[0] - x[1]], dtype=float)


def _jac_g15(x: np.ndarray) -> np.ndarray:
    return np.array([[1.0, -1.0]], dtype=float)


def _hess_g15(x: np.ndarray):
    return [np.zeros((2, 2), dtype=float)]


TP15 = ProblemaRestrito(
    nome="TP15",
    f=_f15,
    grad=_grad15,
    hess=_hess15,
    h=_h15,
    jac_h=_jac_h15,
    hess_h=_hess_h15,
    g=_g15,
    jac_g=_jac_g15,
    hess_g=_hess_g15,
    x0=np.array([-1.2, 1.0], dtype=float),
    x0_refletido=np.array([1.2, -1.0], dtype=float),
)
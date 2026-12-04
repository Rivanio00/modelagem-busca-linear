from dataclasses import dataclass
from typing import Callable
import numpy as np


@dataclass
class Problema:
    nome: str
    f: Callable[[np.ndarray], float]    # funcao + numero, ex: f6
    grad: Callable[[np.ndarray], np.ndarray]    # vetor gradiente
    hess: Callable[[np.ndarray], np.ndarray]    # vetor hessiana
    x0: np.ndarray  # ponto inicial


def make_phi(p, x0, d):
    """Devolve (phi, dphi, d2phi), funcoes de alpha ao longo de x0 + alpha*d"""
    x0 = np.asarray(x0, dtype=float)   # ponto inicial 
    d = np.asarray(d, dtype=float)  # direcao de descida

    def phi(a):
        return p.f(x0 + a * d)  # f no ponto seguinte

    def dphi(a):
        return p.grad(x0 + a * d) @ d   #  gradiente no ponto seguinte

    def d2phi(a):
        return d @ p.hess(x0 + a * d) @ d   # hessiana no ponto seguinte

    return phi, dphi, d2phi


@dataclass
class ProblemaRestrito(Problema):
    """
    Estende Problema com restrições gerais de igualdade h_j(x) = 0
    e desigualdade g_i(x) <= 0, além de suas Jacobianas e Hessianas.
    """
    h: Callable[[np.ndarray], np.ndarray] = field(default=lambda x: np.array([], dtype=float))
    jac_h: Callable[[np.ndarray], np.ndarray] = field(default=lambda x: np.zeros((0, len(x)), dtype=float))
    hess_h: Callable[[np.ndarray], List[np.ndarray]] = field(default=lambda x: [])
    g: Callable[[np.ndarray], np.ndarray] = field(default=lambda x: np.array([], dtype=float))
    jac_g: Callable[[np.ndarray], np.ndarray] = field(default=lambda x: np.zeros((0, len(x)), dtype=float))
    hess_g: Callable[[np.ndarray], List[np.ndarray]] = field(default=lambda x: [])
    x0_refletido: np.ndarray = None

    def __post_init__(self):
        self.x0 = np.asarray(self.x0, dtype=float)
        if self.x0_refletido is None:
            if np.allclose(self.x0, 0.0):
                self.x0_refletido = -np.ones_like(self.x0, dtype=float)
            else:
                self.x0_refletido = -self.x0.copy()
        else:
            self.x0_refletido = np.asarray(self.x0_refletido, dtype=float)
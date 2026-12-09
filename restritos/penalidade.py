import numpy as np
from base import ProblemaRestrito, Problema
from metodos.gradiente_conjugado import gradiente_conjugado

LIMIT = 100


class ProblemaPenalidade(Problema):
    #Forma irrestrita para solução do método dos pontos exteriores
    # q(x) = f(x) + c * psi(x),  psi(x) = sum_j h_j(x)^2 + sum_i max(0, g_i(x))^2
    def __init__(self, p: ProblemaRestrito, c: float):
        self.p = p
        self.c = float(c)
        super().__init__(
            nome=f"{p.nome}_penalidade",
            f=self._f,
            grad=self._grad,
            hess=self._hess,
            x0=p.x0.copy(),
        )

    def _f(self, x: np.ndarray) -> float:
        h_val = np.atleast_1d(self.p.h(x))
        g_plus = np.maximum(0.0, np.atleast_1d(self.p.g(x)))
        return float(self.p.f(x) + self.c * (np.sum(h_val ** 2) + np.sum(g_plus ** 2)))

    def _grad(self, x: np.ndarray) -> np.ndarray:
        h_val = np.atleast_1d(self.p.h(x))
        g_plus = np.maximum(0.0, np.atleast_1d(self.p.g(x)))
        grad = np.asarray(self.p.grad(x), dtype=float).copy()
        # grad sum h_j^2 = 2 J_h^T h
        if h_val.size > 0:
            grad += 2.0 * self.c * (self.p.jac_h(x).T @ h_val)
        # grad sum max(0, g_i)^2 = 2 J_g^T max(0, g)
        if g_plus.size > 0:
            grad += 2.0 * self.c * (self.p.jac_g(x).T @ g_plus)
        return grad

    def _hess(self, x: np.ndarray) -> np.ndarray:
        h_val = np.atleast_1d(self.p.h(x))
        g_val = np.atleast_1d(self.p.g(x))
        H = np.asarray(self.p.hess(x), dtype=float).copy()
        # hess h_j^2 = 2 (grad h_j grad h_j^T + h_j hess h_j), para todo j
        if h_val.size > 0:
            J = self.p.jac_h(x)
            hess_h = self.p.hess_h(x)
            for j in range(h_val.size):
                H += 2.0 * self.c * (np.outer(J[j], J[j]) + h_val[j] * hess_h[j])
        # hess max(0, g_i)^2 = 2 (grad g_i grad g_i^T + g_i hess g_i), so se g_i > 0
        if g_val.size > 0:
            J = self.p.jac_g(x)
            hess_g = self.p.hess_g(x)
            for i in np.where(g_val > 0.0)[0]:
                H += 2.0 * self.c * (np.outer(J[i], J[i]) + g_val[i] * hess_g[i])
        return H


def condicionamento(H: np.ndarray) -> float:
    # calculando o condicionamento espectral
    autovalores = np.abs(np.linalg.eigvalsh(H))
    lam_min = float(np.min(autovalores))
    return float(np.max(autovalores)) / lam_min if lam_min > 0.0 else float("inf")


def penalidade_exterior(c: float, gamma: float, p: ProblemaRestrito, x0: np.ndarray = None, k: int = 0, limit = LIMIT, err = 1e-5):
        #convertendo para forma irrestrita de penalidade
        new_p = ProblemaPenalidade(p, c)
        x = new_p.x0.copy() if x0 is None else np.asarray(x0, dtype=float).copy()

        # Dados para os gráficos
        trajetoria_x = [x.copy()]
        historico_r = [p.violacao(x)]
        historico_kappa = [condicionamento(new_p.hess(x))]
        historico_c = [new_p.c]
        iter_internas_total = 0

        while True:
            #resolvendo o irrestrito com gradiente conjugado
            res = gradiente_conjugado(new_p, x0=x, err=err)
            x = res["x_final"]
            iter_internas_total += res["iteracoes"]
            k += 1

            trajetoria_x.append(x.copy())
            historico_r.append(p.violacao(x))
            historico_kappa.append(condicionamento(new_p.hess(x)))
            historico_c.append(new_p.c)

            if historico_r[-1] <= err:
                status = "Convergiu"
                print(f"Convergiu para o problema {p.nome}!")
                print(f"Iterações externas: {k} | c final: {new_p.c:.3e}")
                break

            if k >= limit:
                status = f"Max Iter ({limit})"
                print(f"Atingiu o limite de iterações ({limit}) para o problema {p.nome}!")
                print(f"c final: {new_p.c:.3e}")
                break

            new_p.c *= gamma

        return {
            "metodo": "Penalidade Exterior Quadrática",
            "x_final": x,
            "f_final": float(p.f(x)),
            "violacao_final": float(historico_r[-1]),
            "norma_grad": float(np.linalg.norm(new_p.grad(x))),
            "iter_externas": k,
            "iter_internas_total": iter_internas_total,
            "status": status,
            "trajetoria_x": trajetoria_x,
            "historico_r": historico_r,
            "historico_kappa": historico_kappa,
            "historico_c": historico_c,
        }

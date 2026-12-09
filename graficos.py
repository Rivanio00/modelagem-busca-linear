import os
import numpy as np
import matplotlib

matplotlib.use("Agg")  # salva em arquivo sem precisar de janela
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

from base import ProblemaRestrito

_CORES = ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple"]
# espessuras decrescentes: curvas sobrepostas continuam visíveis
_LARGURAS = [4.0, 2.6, 1.3, 1.0, 1.0]
_MARCAS = [7, 5, 3.5, 3, 3]


def _avaliar_grade(p: ProblemaRestrito, X1: np.ndarray, X2: np.ndarray):
    """Avalia f, h_j e g_i em cada ponto da grade (problemas em R^2)."""
    pontos = np.stack([X1.ravel(), X2.ravel()], axis=1)
    F = np.array([p.f(x) for x in pontos]).reshape(X1.shape)
    H = np.array([np.atleast_1d(p.h(x)) for x in pontos])
    G = np.array([np.atleast_1d(p.g(x)) for x in pontos])
    H = [H[:, j].reshape(X1.shape) for j in range(H.shape[1])] if H.ndim == 2 else []
    G = [G[:, i].reshape(X1.shape) for i in range(G.shape[1])] if G.ndim == 2 else []
    return F, H, G


def _limites(trajetorias, margem: float = 0.15):
    todos = np.vstack(trajetorias)
    lo, hi = todos.min(axis=0), todos.max(axis=0)
    folga = np.maximum((hi - lo) * margem, 0.5)
    return lo - folga, hi + folga


def _plot_trajetorias(ax, p: ProblemaRestrito, resultados: dict):
    """Gráfico 1: iterados x_k no plano (x1, x2) sobre as curvas de nível de f."""
    trajetorias = [np.asarray(r["trajetoria_x"]) for r in resultados.values()]
    lo, hi = _limites(trajetorias)
    X1, X2 = np.meshgrid(np.linspace(lo[0], hi[0], 250), np.linspace(lo[1], hi[1], 250))
    F, H, G = _avaliar_grade(p, X1, X2)

    # Curvas de nível de f (escala por quantis, robusta a f com grande amplitude)
    niveis = np.unique(np.quantile(F, np.linspace(0.02, 0.98, 25)))
    ax.contour(X1, X2, F, levels=niveis, cmap="Greys", linewidths=0.6, alpha=0.7)

    # Região viável e fronteiras das restrições
    for Hj in H:
        ax.contour(X1, X2, Hj, levels=[0.0], colors="black", linewidths=1.6)
    if G:
        inviavel = np.any(np.stack(G) > 0.0, axis=0)
        ax.contourf(X1, X2, inviavel.astype(float), levels=[0.5, 1.5], colors=["#f2c4c4"], alpha=0.45)
        for Gi in G:
            ax.contour(X1, X2, Gi, levels=[0.0], colors="black", linestyles="--", linewidths=1.4)

    for cor, lw, ms, (rotulo, r) in zip(_CORES, _LARGURAS, _MARCAS, resultados.items()):
        T = np.asarray(r["trajetoria_x"])
        ax.plot(T[:, 0], T[:, 1], "-o", color=cor, ms=ms, lw=lw, label=rotulo)
        ax.plot(*T[-1], marker="*", color=cor, ms=13, mec="black", mew=0.6)

    x0 = trajetorias[0][0]
    ax.plot(*x0, "s", color="black", ms=7, label="$x_0$")
    ax.set_xlim(lo[0], hi[0])
    ax.set_ylim(lo[1], hi[1])
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_title("Iterados $x_k$ no plano das variáveis")
    ax.legend(fontsize=8, loc="best")


def _plot_violacao(ax, resultados: dict, tol: float):
    """Gráfico 2: decaimento da violação r(x_k)."""
    for cor, (rotulo, r) in zip(_CORES, resultados.items()):
        hist = np.maximum(np.asarray(r["historico_r"], dtype=float), 1e-16)
        ax.semilogy(range(len(hist)), hist, "-o", color=cor, ms=3.5, label=rotulo)
    ax.axhline(tol, color="black", ls=":", lw=1, label=f"tolerância ({tol:.0e})")
    ax.set_xlabel("iteração externa $k$")
    ax.set_ylabel("$r(x_k)$")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_title("Decaimento da violação $r(x_k)$")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=8)


def _plot_condicionamento(ax, resultados: dict):
    """Gráfico 3: condicionamento kappa da Hessiana da função penalizada."""
    finitos = []
    for cor, (rotulo, r) in zip(_CORES, resultados.items()):
        kappa = np.asarray(r["historico_kappa"], dtype=float)
        k = np.arange(len(kappa))
        finito = np.isfinite(kappa)
        finitos.append(kappa[finito])
        ax.plot(k[finito], kappa[finito], "-o", color=cor, ms=3.5, label=rotulo)
    todos = np.concatenate(finitos) if finitos else np.array([1.0])
    # escala log só quando kappa varia mais de uma ordem de grandeza
    if todos.size and todos.min() > 0 and todos.max() / todos.min() > 10:
        ax.set_yscale("log")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_xlabel("iteração externa $k$")
    ax.set_ylabel(r"$\kappa(\nabla^2 P(x_k))$")
    ax.set_title(r"Condicionamento $\kappa(\nabla^2 P)$")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=8)


def graficos_penalidade(
    p: ProblemaRestrito,
    resultados: dict,
    titulo: str = "",
    arquivo: str = None,
    tol: float = 1e-5,
):
    """
    Gera os 3 gráficos do método de penalidade exterior para um problema:
      1. iterados x_k no plano (x1, x2), com curvas de nível de f e restrições;
      2. decaimento da violação r(x_k) (escala log);
      3. condicionamento kappa(∇²P(x_k)) (escala log).

    `resultados` mapeia um rótulo (ex.: "γ = 10") para o dicionário devolvido
    por `penalidade_exterior`. Se `arquivo` for dado, a figura é salva nele.
    """
    fig, axs = plt.subplots(1, 3, figsize=(18, 5.5))
    _plot_trajetorias(axs[0], p, resultados)
    _plot_violacao(axs[1], resultados, tol)
    _plot_condicionamento(axs[2], resultados)
    fig.suptitle(titulo or f"Penalidade exterior — {p.nome}", fontsize=13)
    fig.tight_layout()

    if arquivo:
        os.makedirs(os.path.dirname(arquivo) or ".", exist_ok=True)
        fig.savefig(arquivo, dpi=130)
        plt.close(fig)
    return fig

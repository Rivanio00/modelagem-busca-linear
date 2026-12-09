import numpy as np
from tabulate import tabulate
from problemas import TP6, TP7, TP12, TP15
from restritos import lagrangeano_aumentado, resolver_scipy, penalidade_exterior
from graficos import graficos_penalidade


def _formatar_vetor(v: np.ndarray) -> str:
    return "[" + ", ".join(f"{val:.4f}" for val in v) + "]"


def _executar_configuracao(prob, x0: np.ndarray, config: str) -> dict:
    if config.startswith("Penalidade"):
        gamma = float(config.split("=")[1].rstrip(")"))
        if penalidade_exterior is None:
            return {
                "metodo": config,
                "x_final": np.full_like(x0, np.nan),
                "f_final": float("nan"),
                "violacao_final": float("nan"),
                "norma_grad_lag": float("nan"),
                "iter_externas": 0,
                "iter_internas_total": 0,
                "status": "Pendente (Penalidade)",
            }
        return penalidade_exterior(c=1, gamma=gamma, p=prob, x0=x0)

    if config == "Lagrangeano Aumentado":
        return lagrangeano_aumentado(prob, x0=x0)

    if config == "SciPy (SLSQP)":
        return resolver_scipy(prob, x0=x0, metodo="SLSQP")

    raise ValueError(f"Configuração desconhecida: {config}")


def executar_bateria_40(resultados_penalidade: dict = None):
    """
    Se `resultados_penalidade` for um dict, ele é preenchido com as saídas do
    método de penalidade: {(nome_problema, nome_ponto): {"γ = 2": res, ...}}.
    """
    problemas = [TP6, TP7, TP12, TP15]
    configuracoes = [
        "Penalidade (gamma=2)",
        "Penalidade (gamma=10)",
        "Penalidade (gamma=50)",
        "Lagrangeano Aumentado",
        "SciPy (SLSQP)",
    ]

    linhas = []
    for prob in problemas:
        pontos = [
            ("Padrão (x0_A)", prob.x0),
            ("Refletido (x0_B)", prob.x0_refletido),
        ]
        for nome_pt, pt in pontos:
            for cfg in configuracoes:
                res = _executar_configuracao(prob, pt, cfg)
                if (
                    resultados_penalidade is not None
                    and cfg.startswith("Penalidade")
                    and "trajetoria_x" in res
                ):
                    gamma = cfg.split("=")[1].rstrip(")")
                    resultados_penalidade.setdefault((prob.nome, nome_pt), {})[f"γ = {gamma}"] = res
                x_str = (
                    "Pendente"
                    if np.isnan(res["x_final"]).any()
                    else _formatar_vetor(res["x_final"])
                )
                f_str = "—" if np.isnan(res["f_final"]) else f"{res['f_final']:.6g}"
                r_str = (
                    "—"
                    if np.isnan(res["violacao_final"])
                    else f"{res['violacao_final']:.2e}"
                )
                g_str = (
                    "—"
                    if np.isnan(res.get("norma_grad_lag", float("nan")))
                    else f"{res['norma_grad_lag']:.2e}"
                )

                linhas.append([
                    prob.nome,
                    nome_pt,
                    _formatar_vetor(pt),
                    cfg,
                    res["iter_externas"],
                    res.get("iter_internas_total", "—"),
                    x_str,
                    f_str,
                    r_str,
                    g_str,
                    res["status"],
                ])

    cabecalho = [
        "Problema",
        "Ponto Inicial",
        "x0",
        "Método / Configuração",
        "Iter Ext",
        "Iter Int",
        "x_final",
        "f(x_final)",
        "Violação r(x)",
        "‖∇L‖",
        "Status",
    ]
    return tabulate(linhas, headers=cabecalho, tablefmt="github"), len(linhas)


def gerar_graficos_penalidade(resultados_penalidade: dict, pasta: str = "docs/graficos") -> list:
    """Gera uma figura (com os 3 gráficos) por problema e ponto inicial."""
    problemas = {p.nome: p for p in (TP6, TP7, TP12, TP15)}
    arquivos = []
    for (nome_prob, nome_pt), resultados in resultados_penalidade.items():
        sufixo = "x0_A" if "x0_A" in nome_pt else "x0_B"
        arquivo = f"{pasta}/penalidade_{nome_prob}_{sufixo}.png"
        graficos_penalidade(
            problemas[nome_prob],
            resultados,
            titulo=f"Penalidade exterior — {nome_prob} — {nome_pt}",
            arquivo=arquivo,
        )
        arquivos.append(arquivo)
    return arquivos


def executar_testes_robustez():
    """
    Observação Adicional sobre Robustez:
    Testa pontos iniciais alternativos (viáveis, inviáveis distantes e próximos a pontos de sela)
    para avaliar a estabilidade do Lagrangeano Aumentado frente ao SciPy (SLSQP).
    """
    casos_extras = [
        (TP6, "Origem (0, 0)", np.array([0.0, 0.0])),
        (TP7, "Interior Viável (1, 1)", np.array([1.0, 1.0])),
        (TP12, "Origem / Sela (0, 0)", np.array([0.0, 0.0])),
        (TP12, "3º Quadrante (-2.5, -2.5)", np.array([-2.5, -2.5])),
        (TP15, "Viável na Reta (0.2, 0.8)", np.array([0.2, 0.8])),
        (TP15, "Inviável Distante (3.0, -2.0)", np.array([3.0, -2.0])),
    ]

    linhas = []
    for prob, desc, x_extra in casos_extras:
        for fn in (lagrangeano_aumentado, resolver_scipy):
            res = fn(prob, x0=x_extra)
            linhas.append([
                prob.nome,
                desc,
                _formatar_vetor(x_extra),
                res["metodo"],
                res["iter_externas"],
                _formatar_vetor(res["x_final"]),
                f"{res['f_final']:.6g}",
                f"{res['violacao_final']:.2e}",
                res["status"],
            ])

    cabecalho = [
        "Problema",
        "Cenário Extra",
        "x0 Extra",
        "Método",
        "Iter Ext",
        "x_final",
        "f(x_final)",
        "Violação r(x)",
        "Status",
    ]
    return tabulate(linhas, headers=cabecalho, tablefmt="github")


if __name__ == "__main__":
    print("=" * 110)
    print("EXECUTANDO BATERIA DE 40 EXPERIMENTOS — OTIMIZAÇÃO RESTRITA (TP6, TP7, TP12, TP15)")
    print("=" * 110)
    resultados_penalidade = {}
    tabela_40, total = executar_bateria_40(resultados_penalidade)
    print(tabela_40)

    print("\n" + "=" * 110)
    print("TESTES EXTRAS DE ROBUSTEZ — PONTOS INICIAIS ALTERNATIVOS")
    print("=" * 110)
    tabela_rob = executar_testes_robustez()
    print(tabela_rob)

    with open("docs/tabela_40_experimentos.md", "w", encoding="utf-8") as f:
        f.write("# Resultados Experimentais — Otimização Restrita\n\n")
        f.write("## 1. Bateria Oficial (40 Experimentos)\n\n")
        f.write(tabela_40 + "\n\n")
        f.write("## 2. Testes Extras de Robustez (Pontos Iniciais Alternativos)\n\n")
        f.write(tabela_rob + "\n")

    arquivos_graficos = gerar_graficos_penalidade(resultados_penalidade)
    print(f"\n[OK] {len(arquivos_graficos)} figuras da penalidade salvas em 'docs/graficos/'.")

    print(f"\n[OK] Arquivo 'docs/tabela_40_experimentos.md' salvo ({total} cenários oficiais + 12 testes extras).")

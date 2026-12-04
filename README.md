# modelagem-busca-linear
O objetivo deste projeto computacional é implementar, validar e analisar algoritmos de otimização multidimensional com restrições gerais de igualdade e desigualdade, investigando a sensibilidade ao parâmetro de penalidade, o comportamento do Lagrangeano Aumentado e a comparação com solvers profissionais em problemas de teste canônicos.

---

# Terceira Atividade Computacional - Programação Não Linear (PNL)

Este repositório contém a implementação e análise computacional de métodos de otimização restrita — **Método da Penalidade Quadrática Exterior** (sob três taxas de atualização $\gamma \in \{2, 10, 50\}$), **Método do Lagrangeano Aumentado (Hestenes-Powell / Powell-Rockafellar)** e benchmarking frente a um **Solver Profissional (`scipy.optimize.minimize`)** — aplicados às funções de teste **TP6, TP7, TP12 e TP15** com restrições ativas a partir do ponto padrão ($x_A^0$) e do ponto refletido ($x_B^0 = -x_A^0$).

---

## Estrutura do Repositório

```text
.
├── base.py                    # Classes base (Problema e ProblemaRestrito)
├── problemas.py               # Definição e validação das funções de teste e restrições (TP6, TP7, TP12, TP15)
├── condicoes.py               # Motor de busca linear e condições de descida (Armijo, Wolfe e Goldstein)
├── direcoes.py                # Direção básica de descida (fallback de segurança para busca linear)
├── busca_iterativa.py         # Utilitário legado de passo iterativo
├── experimentos.py            # Script executor da bateria de 40 experimentos (Otimização Restrita)
├── graficos.py                # Gerador dos gráficos obrigatórios (G.1 Trajetória, G.2 Violação, G.3 Condicionamento)
├── requirements.txt           # Dependências do projeto (numpy, scipy, pandas, tabulate, matplotlib)
├── restritos/                 # Suíte de métodos de otimização com restrições
│   ├── __init__.py
│   ├── penalidade.py          # Método da Penalidade Quadrática Exterior (gamma = 2, 10, 50)
│   ├── lagrangeano_aumentado.py # Método do Lagrangeano Aumentado
│   └── solver_scipy.py        # Wrapper de benchmark profissional (SLSQP / trust-constr)
├── metodos/                   # Suíte de métodos irrestritos (reaproveitados da Atividade 2)
│   ├── __init__.py
│   ├── gradiente.py
│   ├── sr1.py
│   └── gradiente_conjugado.py
├── busca_linear/              # Módulos dos métodos de busca 1D (reaproveitados da Atividade 1)
│   ├── __init__.py
│   └── fibonacci.py
└── docs/                      # Relatórios, tabela consolidada de testes, gráficos, análises e apêndices
```

---

## Documentação

Na pasta `/docs` organizamos a documentação técnica do projeto, incluindo a dedução analítica dos problemas e restrições (`problemas.md`), a tabela consolidada dos 40 experimentos (`tabela_40_experimentos.md`), os gráficos comparativos, a análise de sensibilidade e conclusões (`conclusao.md`), o manual de uso (`manual_de_uso.md`) e o apêndice de auditoria de IA (`ia-log.md`).

---

## Executando o Projeto

### 1. Clone o repositório

```bash
git clone https://github.com/Rivanio00/modelagem-busca-linear.git
cd modelagem-busca-linear
```

### 2. Configurar o Ambiente Virtual e Instalar Dependências

Criar e ativar o ambiente virtual:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

# Instalar dependências
pip install -r requirements.txt
```

### 3. Executar a Bateria de Experimentos e Gráficos

Para rodar a combinação dos $4 \text{ Problemas} \times 2 \text{ Pontos Iniciais } (x_A^0 \text{ e } x_B^0 = -x_A^0) \times 5 \text{ Configurações}$ (Penalidade $\gamma \in \{2,10,50\}$, Lagrangeano Aumentado e Solver SciPy) e gerar a tabela consolidada:

```bash
python experimentos.py
python graficos.py
```

---

# Matriz de Responsabilidades (Taxonomia CReDiT)

| Tarefa | José Rivânio | Pedro Wagner | Detalhes / Observações |
| :--- | :---: | :---: | :--- |
| **Estruturação da Branch & Contrato `ProblemaRestrito`** | X |   | Adaptação de `base.py`, diretório `restritos/` e limpeza de templates. |
| **Formulação e Testes dos Problemas (Liderança)** | X | X | Rivânio: TP6 (G1) e TP7 (G2) \| Pedro: TP12 (G2) e TP15 (G3) + derivadas analíticas. |
| **Método da Penalidade Quadrática Exterior** | X |   | Implementação parametrizada para $\gamma \in \{2, 10, 50\}$, histórico de $r(x_k)$ e $\kappa(\nabla^2 P)$. |
| **Método do Lagrangeano Aumentado** |   | X | Implementação da Eq. (3) com atualização explícita de $\lambda^{(k)}$, $\mu^{(k)}$ e $\rho_k$. |
| **Benchmark com Solver Profissional (SciPy)** |   | X | Integração com `scipy.optimize.minimize` (`SLSQP` / `trust-constr`). |
| **Geração dos Gráficos Obrigatórios (G.1, G.2, G.3)** | X |   | Trajetórias 2D, decaimento $\log_{10} r(x_k)$ e condicionamento espectral $\kappa(\nabla^2 P)$. |
| **Script dos 40 Experimentos & Testes de Robustez** |   | X | Automação da bateria de 40 execuções + pontos iniciais extras de robustez. |
| **Análise de Sensibilidade ($\gamma$) & Manual de Uso** | X |   | Estudo das 3 taxas de penalidade, análise de TP6/TP7 e atualização de `manual_de_uso.md`. |
| **Análise Lagrangeano/SciPy & Auditoria de IA** |   | X | Análise de TP12/TP15, comparação com solver profissional e registro em `ia-log.md`. |
| **Revisão e Compilação Final** | X | X | Conferência dos entregáveis, gráficos e geração do relatório técnico final. |

---

## Resumo dos Resultados dos Experimentos (Otimização Restrita)

1. **Sensibilidade à Taxa de Atualização da Penalidade ($\gamma \in \{2, 10, 50\}$):** *[Preencher após execução: comparar laços externos, suavidade do warm-start vs. explosão do número de condicionamento $\kappa(\nabla^2 P) > 10^8$]*
2. **Penalidade Exterior vs. Lagrangeano Aumentado:** *[Preencher após execução: comparar precisão na fronteira ativa e necessidade de $\mu_k \to \infty$ vs. convergência dos multiplicadores $\lambda^{(k)}, \mu^{(k)}$ com $\rho_k$ moderado]*
3. **Desempenho por Grupo de Problemas (TP6, TP7, TP12 e TP15):** *[Preencher após execução: comportamento em igualdades puras (TP6), desigualdades não-convexas (TP7, TP12) e restrições mistas (TP15)]*
4. **Validação frente ao Solver Profissional (`scipy.optimize.minimize`):** *[Preencher após execução: proximidade de $x^*$, $f(x^*)$ e resíduo de viabilidade $r(x^*)$]*
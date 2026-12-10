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
├── experimentos.py            # Script executor da bateria de 40 experimentos + testes extras de robustez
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
| **Estruturação da Branch & Contrato `ProblemaRestrito`** | X |   | Adaptação de `base.py`, diretório `restritos/`, validação por diferenças finitas e templates. |
| **Formulação e Testes dos Problemas (Liderança)** | X | X | Rivânio: TP12 (G2) e TP15 (G3) \| Pedro: TP6 (G1) e TP7 (G2) + derivadas analíticas. |
| **Método do Lagrangeano Aumentado** | X |   | Implementação da Eq. (3) com atualização explícita de $\lambda^{(k)}$, $\mu^{(k)}$ e $\rho_k$. |
| **Benchmark com Solver Profissional (SciPy)** | X |   | Integração com `scipy.optimize.minimize` (`SLSQP`) e conversão de sinal de desigualdade. |
| **Script dos 40 Experimentos & Testes de Robustez** | X |   | Automação da bateria de 40 execuções + 12 testes extras de pontos iniciais em `experimentos.py`. |
| **Método da Penalidade Quadrática Exterior** |   | X | Implementação parametrizada para $\gamma \in \{2, 10, 50\}$, histórico de $r(x_k)$ e $\kappa(\nabla^2 P)$. |
| **Geração dos Gráficos Obrigatórios (G.1, G.2, G.3)** |   | X | Trajetórias 2D, decaimento $\log_{10} r(x_k)$ e condicionamento espectral $\kappa(\nabla^2 P)$. |
| **Análise Lagrangeano/SciPy, Robustez & Auditoria IA** | X | X | Análise de TP12/TP15, comparativo com solver profissional, testes extras e registro em `ia-log.md`. |
| **Análise de Sensibilidade ($\gamma$) & Manual de Uso** |   | X | Estudo das 3 taxas de penalidade ($\gamma = 2, 10, 50$), análise de TP6/TP7 e `manual_de_uso.md`. |
| **Revisão e Compilação Final** | X | X | Conferência dos entregáveis, gráficos e geração do relatório técnico final. |

---

## Resumo dos Resultados dos Experimentos (Otimização Restrita)

1. **Lagrangeano Aumentado vs. Solver Profissional (`SLSQP`):** O método do Lagrangeano Aumentado convergiu em **4 a 8 laços externos** nos quatro problemas (tanto em $x_A^0$ quanto em $x_B^0$), atingindo viabilidade $r(x) \le 6{,}49 \times 10^{-6}$ e coincidindo nos valores de $f(x^*)$ com o `SLSQP` do SciPy.
2. **Desempenho por Grupo de Problemas (TP6, TP7, TP12 e TP15):** No TP6 (igualdades lineares), converge para $[2, 1]^T$ ($f=1{,}0$); no TP7 e TP12 (desigualdades quadráticas/lineares), captura mínimos locais na fronteira ativa conforme o quadrante inicial; no TP15 (misto), converge de forma unimodal sobre $x_1 + x_2 = 1$ para $[0{,}3943;\; 0{,}6057]^T$ ($f \approx 0{,}7822$).
3. **Robustez a Pontos Iniciais Alternativos:** Nos 12 testes extras (origem/sela, interior viável e pontos inviáveis distantes), o Lagrangeano Aumentado manteve 100% de taxa de convergência.
4. **Sensibilidade à Taxa de Atualização da Penalidade ($\gamma \in \{2, 10, 50\}$):** O regime lento ($\gamma = 2$) exige **16 a 22 laços externos** com subproblemas suaves via *warm-start*, porém alto custo interno acumulado (até 1.932 avaliações no TP15); o padrão ($\gamma = 10$) equilibra convergência em **6 a 8 laços externos** com alta precisão ($r(x) \le 9{,}54 \times 10^{-6}$); e o agressivo ($\gamma = 50$) reduz para **4 a 5 laços**, mas eleva o condicionamento espectral ($\kappa(\nabla^2 P) > 10^8$), induzindo saltos entre bacias no TP12 ($x_A^0$) e ligeira perda de precisão na fronteira ($f = 92{,}5103$ em $x_B^0$).
# Apêndice: Auditoria de Uso de Inteligência Artificial

Projeto Computacional 3: Métodos de Otimização Restrita (Penalidade Exterior, Lagrangeano Aumentado e Benchmarking)
---

## 1. Visão geral do uso

**Integrantes:** José Rivânio e Pedro Wagner


| Ferramenta / modelo | Quem usou | Finalidades principais |
|---------------------|-----------|------------------------|
| Gemini | Rivânio | Estruturação do projeto, modelagem das restrições, Lagrangeano Aumentado, benchmark SciPy, bateria de 40 experimentos e análise |
| ChatGPT / Gemini | Wagner | Implementação do método da penalidade exterior, scripts gráficos (G.1–G.3) e documentação |

---

## 2. Registro de prompts

Resumo das principais solicitações feitas aos modelos.

| # | Data | Quem | Ferramenta | Objetivo | Resumo do prompt | Resultado e uso | Como foi verificado |
|---|------|------|------------|----------|------------------|-----------------|---------------------|
| 1 | 05/12 | Rivânio | Gemini | Preparar estrutura e templates | Organizar,templates `.md` utilizando o padrão da entrega anterior | `base.py`, `problemas.py`, `README.md`, `docs/*.md` | Validação numérica das derivadas e Jacobianas por diferenças finitas |
| 2 | 05/12 | Rivânio | Gemini | Revisar e corrigir Lagrangeano Aumentado e SciPy | Executar`restritos/lagrangeano_aumentado.py` e `restritos/solver_scipy.py` para casos com erro e apontar bugs| `restritos/lagrangeano_aumentado.py`, `restritos/solver_scipy.py` | Execução nos 4 problemas (TP6, TP7, TP12, TP15) em $x_A^0$ e $x_B^0$ |
| 3 | 05/12 | Rivânio | Gemini | Automatizar 40 experimentos e robustez | Criar `experimentos.py` com a bateria oficial de 40 execuções e testes extras de pontos iniciais | `experimentos.py`, `docs/tabela_40_experimentos.md` | Conferência da tabela gerada e validação cruzada com `SLSQP` |
| 4 | 06/12 | Rivânio | Gemini | Revisar e preencher `conclusao.md` a partir dos resultados | Alterar `conclusao.md` pontuando o resultado dos experimentos | `docs/conclusao.md` | Verificação  a partir dos resultado e validação dos conceitos apresentados |
| 5 | 08/12 | Wagner | Claude Code | Revisar código de implementação do método dos pontos exteriores | Alterar o código de `penalidade.py` para se adequar corretamente à anotação esperada em experimentos.py | `restritos/penalidade.py` | Código inicial e lógica do método feitos à mão |
| 6 | 09/12 | Wagner | Claude Code | Integrar código de geração de gráficos | Integrar o código base de geração de gráficos usando o matplotlib com a bateria de experimentos em `experimentos.py` | `graficos.py` `experimentos.py` | Código de geração de gráfico feito à mão |

---

## 3. Auditoria Crítica de erros

### Registro 1 (Etapa 3 — Otimização Restrita)

Erro: Convenção de sinal das restrições de desigualdade e métrica de gradiente no wrapper `scipy.optimize.minimize` (`SLSQP`)

Integrante que identificou: José Rivânio

Contexto: Integração do benchmark profissional (`restritos/solver_scipy.py`) com a classe `ProblemaRestrito` e geração da tabela comparativa em `experimentos.py`.

Tipo de erro: Incompatibilidade de convenção matemática entre as especificações do trabalho ($g_i(x) \le 0$) e a interface do SciPy ($c_i(x) \ge 0$), além da interpretação de `res.jac` como norma do gradiente do Lagrangeano.

O que o modelo produziu:

Em uma primeira versão do wrapper, passar `p.g` diretamente em `{"type": "ineq", "fun": p.g}` faria o SciPy impor $g_i(x) \ge 0$ em vez de $g_i(x) \le 0$. Além disso, ao extrair `np.linalg.norm(res.jac)` para preencher a coluna `‖∇L‖` do `SLSQP`, o atributo `res.jac` retorna apenas $\nabla f(x^*)$ (que não é nulo quando há restrições ativas), exibindo valores como `7.10e+01` no TP12 mesmo no ponto ótimo.

Por que está errado:

Matematicamente, no ponto ótimo restrito $x^*$, as condições KKT garantem $\nabla \mathcal{L}(x^*, \lambda^*, \mu^*) = \nabla f(x^*) + J_h(x^*)^T \lambda^* + J_g(x^*)^T \mu^* = 0$, mas $\nabla f(x^*) \ne 0$ sempre que algum multiplicador ativo é não nulo. Já para a desigualdade, a região viável exige $g_i(x) \le 0 \iff -g_i(x) \ge 0$.

Como foi detectado:

A convenção de sinal foi auditada antes da execução nos problemas TP7 e TP12 (garantindo que os mínimos irrestritos fossem excluídos e a solução caísse na fronteira $x_1^2 + x_2^2 = 4$), e a diferença entre $\nabla f(x^*)$ e $\nabla \mathcal{L}(x^*)$ foi identificada ao inspecionar a coluna `‖∇L‖` gerada na tabela experimental.

Correção analítica:

Aplicou-se a inversão de sinal explícita `"fun": lambda x: -np.atleast_1d(p.g(x))` e `"jac": lambda x: -p.jac_g(x)` no dicionário de restrições do SciPy, validando que os pontos finais obtidos pelo Lagrangeano Aumentado e pelo `SLSQP` coincidem com precisão de 6 casas decimais e resíduo $r(x^*) \le 10^{-5}$.

---

## 4. Distribuição do uso por integrante

| Integrante | Principais usos de IA | Principais verificações feitas |
|------------|----------------------|--------------------------------|
| José Rivânio | Estruturação da arquitetura restrita, wrapper do SciPy, orquestrador dos 40 experimentos e redação das análises de TP12/TP15 | Validação numérica por diferenças finitas, auditoria de convenção KKT/SciPy e conferência dos resultados experimentais |
| Pedro Wagner | Revisão e integração dos códigos do método da penalidade e geração de gráficos dos experimentos | Códigos iniciais e lógica feita manualmente, acompanhamento próximo das ações do modelo e gerência da arquitetura do código |
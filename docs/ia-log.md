# Apêndice: Auditoria de Uso de Inteligência Artificial

Projeto Computacional 3: Métodos de Otimização Restrita (Penalidade Exterior, Lagrangeano Aumentado e Benchmarking)
---

## 1. Visão geral do uso

**Integrantes:** José Rivânio e Pedro Wagner


| Ferramenta / modelo | Quem usou | Finalidades principais |
|---------------------|-----------|------------------------|
| Gemini | Rivânio | Estruturação da branch, modelagem das restrições, método da penalidade, gráficos e documentação |
| ChatGPT / Gemini | Wagner | Implementação do Lagrangeano Aumentado, benchmark com SciPy e verificação de resultados |

---

## 2. Registro de prompts

Resumo das principais solicitações feitas aos modelos.

| # | Data | Quem | Ferramenta | Objetivo | Resumo do prompt | Resultado e uso | Como foi verificado |
|---|------|------|------------|----------|------------------|-----------------|---------------------|
| 1 | *[Data]* | Rivânio | Gemini | *[Ex: Implementar Penalidade e Gráficos G.1–G.3]* | *[Resumo do prompt utilizado]* | `restritos/penalidade.py`, `graficos.py` | *[Como foi validado]* |
| 2 | *[Data]* | Wagner | *[Ferramenta]* | *[Ex: Implementar Lagrangeano Aumentado e SciPy]* | *[Resumo do prompt utilizado]* | `restritos/lagrangeano_aumentado.py`, `restritos/solver_scipy.py` | *[Como foi validado]* |

---

## 3. Auditoria Crítica de erros

### Registro 1 (Etapa 2 — Mantido para Histórico)

Erro: Ausência de condição de parada por variação da função no algoritmo de Gradiente Conjugado

Integrante que identificou: Pedro Wagner

Contexto: Implementação e execução do algoritmo de Gradiente Conjugado para otimização irrestrita, durante a realização da bateria de testes com diferentes problemas e configurações.

Tipo de erro: Ausência de critério de convergência e encerramento inadequado da execução.

O que o modelo produziu:

O modelo gerou uma implementação do algoritmo de Gradiente Conjugado que não contemplava uma condição de parada baseada na variação do valor da função objetivo entre iterações consecutivas.

Sem essa verificação, o algoritmo continuava executando mesmo quando os valores da função já apresentavam variações numericamente insignificantes.

Correção analítica:

A correção foi realizada manualmente, incorporando ao algoritmo uma condição adicional de parada baseada na variação absoluta/relativa da função objetivo entre duas iterações consecutivas, alinhando o comportamento ao esperado nos testes.

---

### Registro 2 (Etapa 3 — Otimização Restrita)

Erro: *[Preencher com algum bug, derivada ou formulação incorreta gerada pela IA durante a Etapa 3 — ex.: sinal da atualização dos multiplicadores $\lambda^{(k+1)}$ / $\mu^{(k+1)}$, definição do resíduo $r(x_k)$, ou cálculo da Hessiana da penalidade $\nabla^2 P(x;\mu_k)$ em restrições não-lineares]*

Integrante que identificou: *[José Rivânio ou Pedro Wagner]*

Contexto: *[Descrever em qual arquivo/função da Etapa 3 ocorreu]*

Tipo de erro: *[Ex.: Erro na expressão analítica da Hessiana / violação de critério de parada externo]*

O que o modelo produziu:

*[Descrever o código ou equação incorreta sugerida]*

Por que está errado:

*[Explicar matematicamente o erro com base nas Eqs. (1)–(6) do edital]*

Como foi detectado:

*[Como os testes unitários ou a execução no TP6/TP7/TP12/TP15 evidenciaram a falha]*

Correção analítica:

*[Mostrar a correção aplicada no código/equação e o resultado após o ajuste]*

---

## 4. Distribuição do uso por integrante

| Integrante | Principais usos de IA | Principais verificações feitas |
|------------|----------------------|--------------------------------|
| José Rivânio | Geração de documentação, implementação do método da penalidade e scripts de visualização gráfica a partir da arquitetura base | Validação numérica das restrições, conferência dos gráficos G.1–G.3 e revisão textual |
| Pedro Wagner | Apoio na implementação do Lagrangeano Aumentado, wrapper do SciPy e verificação de resultados | Comparação com soluções analíticas/solver profissional e auditoria dos critérios de parada |
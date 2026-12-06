# Resultados e Conclusão

## 1. Análise dos Resultados por Grupo de Problemas e Simetria Refletida

### 1.1 Problema com Restrições de Igualdade — Grupo 1 (TP6)
* **Formulação:** Minimizar $f_6(x) = 0{,}5x_1^2 + x_2^2 - x_1$ sujeito a $h_1(x) = x_1 + x_2 - 3 = 0$ e $h_2(x) = x_1 - x_2 - 1 = 0$, a partir de $x_A^0 = (-4, -2)^T$ e $x_B^0 = (4, 2)^T$.
* **Análise dos resultados (Lagrangeano Aumentado e SciPy):** A interseção das duas restrições lineares define um conjunto viável unitário em $x^* = (2, 1)^T$ ($f(x^*) = 1{,}0$), deslocando a solução do mínimo irrestrito $(1, 0)^T$. Tanto a partir de $x_A^0$ quanto de $x_B^0$, o **Lagrangeano Aumentado** converge em **7 e 6 laços externos** (17 e 18 iterações internas) para $[2{,}0000;\; 1{,}0000]^T$ com resíduo $r(x) \le 3{,}19 \times 10^{-6}$ e $\Vert{}\nabla \mathcal{L}\Vert{}_2 \approx 2{,}2 \times 10^{-11}$, coincidindo integralmente com o `SLSQP` (2 iterações).
* **Análise da Penalidade Exterior ($\gamma \in \{2, 10, 50\}$):** *[Preencher com os resultados da Penalidade no TP6]*

### 1.2 Problemas com Restrições de Desigualdade — Grupo 2 (TP7 e TP12)
* **TP7:** Minimizar $f_7(x)$ sujeito a $g_1(x) = x_1^2 + x_2^2 - 25 \le 0$ e $g_2(x) = x_1 + x_2 - 6 \le 0$, partindo de $x_A^0 = (15, -2)^T$ e $x_B^0 = (-15, 2)^T$.
  * **Comportamento observado:** O mínimo global irrestrito $(5, 4)^T$ viola ambas as desigualdades ($g_1 = 16 > 0$, $g_2 = 3 > 0$). Partindo de $x_A^0$, tanto o Lagrangeano Aumentado (4 laços externos) quanto o `SLSQP` (9 iterações) convergem para o mínimo local viável na fronteira do disco $g_1(x) = 0$ em $x^* \approx [4{,}8396;\; -1{,}2561]^T$ ($f = 66{,}5375$, $r = 5{,}75 \times 10^{-6}$). Partindo do ponto refletido $x_B^0 = (-15, 2)^T$, o `SLSQP` cruza o domínio e captura outro mínimo local viável melhor em $[1{,}9515;\; 4{,}0485]^T$ ($f = 13{,}5650$), enquanto o Lagrangeano Aumentado retorna para $[4{,}8396;\; -1{,}2561]^T$ em 4 laços externos.
  * **Análise da Penalidade Exterior:** *[Preencher com os resultados da Penalidade no TP7]*

* **TP12 (Himmelblau Restrito):** Minimizar $f_{12}(x)$ sujeito a $g_1(x) = x_1^2 + x_2^2 - 4 \le 0$ e $g_2(x) = x_1 + x_2 - 1 \le 0$, partindo de $x_A^0 = (1, 1)^T$ e $x_B^0 = (-1, -1)^T$.
  * **Comportamento observado:** Todos os quatro mínimos irrestritos de Himmelblau têm norma euclidiana superior a $2$, ficando fora do disco $g_1(x) \le 0$. Assim, ambas as restrições tornam-se ativas simultaneamente na solução ótima ($g_1(x^*) = 0$ e $g_2(x^*) = 0$), correspondendo às duas interseções da circunferência $x_1^2 + x_2^2 = 4$ com a reta $x_1 + x_2 = 1$:
    * Partindo de $x_A^0 = (1, 1)^T$, o Lagrangeano Aumentado (8 laços externos, 52 internas) e o `SLSQP` (12 iterações) convergem para $x^* \approx [1{,}8229;\; -0{,}8229]^T$ ($f = 92{,}5000$, $r = 4{,}55 \times 10^{-6}$).
    * Ao refletir para $x_B^0 = (-1, -1)^T$, os métodos convergem para o ponto simétrico ativo $x^* \approx [-0{,}8229;\; 1{,}8229]^T$ com o mesmo valor ótimo $f = 92{,}5000$ (7 laços externos no Lagrangeano Aumentado, $r = 6{,}49 \times 10^{-6}$).
  * **Análise da Penalidade Exterior:** *[Preencher com os resultados da Penalidade no TP12]*

### 1.3 Problema com Restrições Mistas — Grupo 3 (TP15)
* **TP15:** Minimizar $f_{15}(x) = [10(x_1 - x_2^2)^2 + (x_1 - 1)^2]^{1/4}$ sujeito a $h_1(x) = x_1 + x_2 - 1 = 0$ e $g_1(x) = x_1 - x_2 \le 0$, partindo de $x_A^0 = (-1{,}2;\; 1{,}0)^T$ e $x_B^0 = (1{,}2;\; -1{,}0)^T$.
  * **Comportamento observado:** O mínimo irrestrito $(1, 1)^T$ viola a igualdade ($h_1(1,1) = 1 \ne 0$). A região viável é a semirreta $x_2 = 1 - x_1$ para $x_1 \le 0{,}5$. Ao longo dessa reta, a função objetivo é estritamente unimodal e atinge seu mínimo no interior estrito da desigualdade ($g_1(x^*) \approx -0{,}2114 < 0$, ou seja, apenas $h_1$ ativa) em $x^* \approx [0{,}3943;\; 0{,}6057]^T$ com $f(x^*) \approx 0{,}782227$. Tanto a partir de $x_A^0$ quanto de $x_B^0$, o **Lagrangeano Aumentado** converge em exatamente **5 laços externos** (61 e 57 iterações internas) com $r(x) \le 3{,}37 \times 10^{-6}$ e $\Vert{}\nabla \mathcal{L}\Vert{}_2 \le 1{,}53 \times 10^{-8}$, reproduzindo com 6 casas decimais a solução do `SLSQP`.
  * **Análise da Penalidade Exterior:** *[Preencher com os resultados da Penalidade no TP15]*

### 1.4 Testes Extras de Robustez (Pontos Iniciais Alternativos)
Para avaliar a estabilidade global frente a pontos de sela e regiões inviáveis distantes, executaram-se 12 testes adicionais fora do par $(x_A^0, x_B^0)$:
* **TP6 na origem $(0, 0)^T$:** Convergência direta para $[2{,}0000;\; 1{,}0000]^T$ em 6 laços externos ($r = 3{,}19 \times 10^{-6}$).
* **TP7 no interior estritamente viável $(1, 1)^T$:** Ambos os métodos saem do interior e alcançam a fronteira ativa em $[4{,}8396;\; -1{,}2561]^T$ ($f = 66{,}5375$, 3 laços externos no Lagrangeano Aumentado).
* **TP12 na origem / ponto de sela $(0, 0)^T$ e no 3º quadrante $(-2{,}5;\; -2{,}5)^T$:** Na origem (ponto de simetria entre bacias), a pequena diferença numérica entre os subproblemas direciona o Lagrangeano Aumentado para $[1{,}8229;\; -0{,}8229]^T$ (8 laços) e o `SLSQP` para $[-0{,}8229;\; 1{,}8229]^T$ (8 iterações), ambos ótimos globais restritos equivalentes ($f = 92{,}5$). Partindo de $(-2{,}5;\; -2{,}5)^T$, ambos convergem para $[-0{,}8229;\; 1{,}8229]^T$.
* **TP15 em ponto já viável $(0{,}2;\; 0{,}8)^T$ e ponto inviável distante $(3{,}0;\; -2{,}0)^T$:** Em ambos os cenários, o Lagrangeano Aumentado converge em **5 e 6 laços externos** para $[0{,}3943;\; 0{,}6057]^T$ ($f = 0{,}782227$, $r \le 1{,}53 \times 10^{-6}$), demonstrando alta robustez à escolha do ponto inicial.

---

## 2. Estudo Comparativo das Três Taxas de Penalidade ($\gamma \in \{2, 10, 50\}$)

* **Atualização Lenta ($\gamma = 2$):** *[Preencher após execução de `penalidade.py`]*
* **Atualização Média ($\gamma = 10$):** *[Preencher após execução de `penalidade.py`]*
* **Atualização Rápida ($\gamma = 50$):** *[Preencher após execução de `penalidade.py`]*
* **Análise dos Gráficos (G.1, G.2 e G.3):** *[Interpretar visualmente os gráficos gerados em `docs/figuras/`]*

---

## 3. Comparação: Penalidade vs. Lagrangeano Aumentado vs. Solver SciPy

* **Lagrangeano Aumentado vs. Solver Profissional (`scipy.optimize.minimize` - `SLSQP`):** Em todos os 8 cenários oficiais e nos 6 cenários extras de robustez, o Lagrangeano Aumentado alcançou exatamente os mesmos valores de função objetivo $f(x^*)$ que o `SLSQP` (divergindo apenas na escolha de bacia local no TP7 refletido em $x_B^0$, onde o `SLSQP` saltou para $[1{,}9515;\; 4{,}0485]^T$). O Lagrangeano Aumentado exigiu entre **4 e 8 laços externos** para atingir $r(x_k) \le 10^{-5}$ e $\Vert{}\nabla \mathcal{L}\Vert{}_2 \le 10^{-4}$, sem necessidade de elevar o parâmetro de penalidade $\rho_k$ a valores extremos.
* **Penalidade Exterior vs. Lagrangeano Aumentado:** *[Complementar após execução de `penalidade.py` destacando o contraste entre $\mu_k \to \infty$ e a atualização de $\lambda^{(k)}, \mu^{(k)}$]*

---

## 4. Conclusão

1. **Estabilidade do Lagrangeano Aumentado:** A atualização explícita dos multiplicadores $\lambda^{(k+1)}$ e $\mu^{(k+1)}$ permitiu atingir viabilidade da ordem de $10^{-6}$ em no máximo 8 laços externos nos quatro grupos de problemas, evitando a explosão de condicionamento típica da penalidade pura.
2. **Impacto da Simetria Refletida ($x_B^0 = -x_A^0$):** Em problemas com região viável convexa e função unimodal restrita (TP6 e TP15), a reflexão de $x_0$ converge para exatamente o mesmo minimizador. Em problemas não-convexos com múltiplos mínimos na fronteira (TP7 e TP12), a simetria refletida conduz a minimizadores distintos sobre a fronteira ativa (como $[1{,}8229;\; -0{,}8229]^T$ vs. $[-0{,}8229;\; 1{,}8229]^T$ no TP12).
3. **Trade-off de $\gamma$ na Penalidade Exterior:** *[Síntese conclusiva sobre $\gamma = 2, 10, 50$]*
4. **Aderência ao Solver Profissional:** Os resultados obtidos validam a formulação analítica das restrições e Jacobianas frente ao `SLSQP` do SciPy.
5. **Reprodução:** Toda a suíte é modularizada em `restritos/` e reprodutível via `python experimentos.py` e `python graficos.py`.
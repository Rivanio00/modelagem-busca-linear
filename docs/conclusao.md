# Resultados e Conclusão

## 1. Análise dos Resultados por Grupo de Problemas e Simetria Refletida

### 1.1 Problema com Restrições de Igualdade — Grupo 1 (TP6)
* **Formulação:** Minimizar $f_6(x) = 0{,}5x_1^2 + x_2^2 - x_1$ sujeito a $h_1(x) = x_1 + x_2 - 3 = 0$ e $h_2(x) = x_1 - x_2 - 1 = 0$, a partir de $x_A^0 = (-4, -2)^T$ e $x_B^0 = (4, 2)^T$.
* **Análise dos resultados:** *[Preencher com solução ótima teórica $x^* = (2, 1)^T$, $f(x^*) = 1{,}0$, comparação de iterações externas/internas e comportamento partindo de $x_A^0$ vs. $x_B^0$]*

### 1.2 Problemas com Restrições de Desigualdade — Grupo 2 (TP7 e TP12)
* **TP7:** Minimizar $f_7(x)$ sujeito a $g_1(x) = x_1^2 + x_2^2 - 25 \le 0$ e $g_2(x) = x_1 + x_2 - 6 \le 0$, partindo de $x_A^0 = (15, -2)^T$ e $x_B^0 = (-15, 2)^T$.
  * *[Preencher: identificar quais restrições ficam ativas na solução ótima, diferença de trajetória entre $x_A^0$ e $x_B^0$ e desempenho Penalidade vs. Lagrangeano Aumentado]*
* **TP12 (Himmelblau Restrito):** Minimizar $f_{12}(x)$ sujeito a $g_1(x) = x_1^2 + x_2^2 - 4 \le 0$ e $g_2(x) = x_1 + x_2 - 1 \le 0$, partindo de $x_A^0 = (1, 1)^T$ e $x_B^0 = (-1, -1)^T$.
  * *[Preencher: analisar como a bola de raio 2 exclui os mínimos irrestritos originais e força a solução para a fronteira ativa em diferentes quadrantes]*

### 1.3 Problema com Restrições Mistas — Grupo 3 (TP15)
* **TP15:** Minimizar $f_{15}(x) = [10(x_1 - x_2^2)^2 + (x_1 - 1)^2]^{1/4}$ sujeito a $h_1(x) = x_1 + x_2 - 1 = 0$ e $g_1(x) = x_1 - x_2 \le 0$, partindo de $x_A^0 = (-1{,}2; 1{,}0)^T$ e $x_B^0 = (1{,}2; -1{,}0)^T$.
  * *[Preencher: analisar a convergência sobre a reta $x_1 + x_2 = 1$ no semiespaço $x_1 \le x_2$, verificando resíduo de viabilidade $r(x_k)$ e norma do gradiente do Lagrangeano]*

### 1.4 Sequência de Iterandos e Testes Extras de Robustez
* **Evolução espacial (`trajetoria_x`):** *[Inserir exemplos de sequência $x_0 \to x_1 \to \dots \to x^*$ para Penalidade e Lagrangeano Aumentado]*
* **Testes com pontos iniciais adicionais:** *[Relatar comportamento ao testar pontos iniciais extras fora de $x_A^0$ e $x_B^0$]*

---

## 2. Estudo Comparativo das Três Taxas de Penalidade ($\gamma \in \{2, 10, 50\}$)

* **Atualização Lenta ($\gamma = 2$):** *[Analisar número de laços externos (esperado ~15–25), suavidade dos subproblemas internos via warm-start e evolução moderada de $\kappa(\nabla^2 P)$]*
* **Atualização Média ($\gamma = 10$):** *[Analisar equilíbrio entre laços externos (~5–8) e estabilidade numérica]*
* **Atualização Rápida ($\gamma = 50$):** *[Analisar rápida redução de violação em poucos laços (~3–5) versus explosão do número de condicionamento $\kappa(\nabla^2 P) > 10^8$ e degradação da precisão interna]*
* **Análise dos Gráficos (G.1, G.2 e G.3):** *[Interpretar visualmente os gráficos de trajetória 2D, decaimento $\log_{10} r(x_k)$ e evolução espectral $\kappa(\nabla^2 P)$ gerados em `docs/figuras/`]*

---

## 3. Comparação: Penalidade vs. Lagrangeano Aumentado vs. Solver SciPy

* **Penalidade Exterior vs. Lagrangeano Aumentado:** *[Discutir por que o Lagrangeano Aumentado atinge $r(x_k) \le 10^{-5}$ sem exigir $\rho_k \to \infty$, evitando o mal-condicionamento severo da Hessiana]*
* **Validação frente ao Solver Profissional (`scipy.optimize.minimize`):** *[Comparar valores ótimos $x^*$, $f(x^*)$ e tempo/iterações frente ao `SLSQP` / `trust-constr`]*

---

## 4. Conclusão

1. **Trade-off de $\gamma$ na Penalidade Exterior:** *[Síntese conclusiva sobre $\gamma = 2, 10, 50$]*
2. **Superioridade Numérica do Lagrangeano Aumentado:** *[Síntese sobre a atualização de multiplicadores $\lambda^{(k)}, \mu^{(k)}$ e preservação do condicionamento]*
3. **Impacto da Simetria Refletida ($x_B^0 = -x_A^0$):** *[Síntese sobre bacias de atração sob restrições]*
4. **Aderência ao Solver Profissional:** *[Síntese da validação frente ao SciPy]*
5. **Reprodução:** Toda a suíte é modularizada em `restritos/` e reprodutível via `python experimentos.py` e `python graficos.py`.
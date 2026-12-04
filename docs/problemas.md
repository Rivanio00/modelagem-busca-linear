# Funções de Teste Sorteadas e Restrições

Projeto Computacional 3: Métodos de Otimização Restrita

---

## Resumo em tabela

| TP | Grupo | $f(\mathbf{x})$ | Restrições | $\mathbf{x}_A^0$ | $\mathbf{x}_B^0$ |
|----|-------|-----------------|------------|------------------|------------------|
| 6  | G1 | $\tfrac{1}{2}x_1^2 + x_2^2 - x_1$ | $h_1(\mathbf{x}) = x_1 + x_2 - 3 = 0$<br>$h_2(\mathbf{x}) = x_1 - x_2 - 1 = 0$ | $(-4,\,-2)^T$ | $(4,\,2)^T$ |
| 7  | G2 | $[-13 + x_1 + ((5-x_2)x_2 - 2)x_2]^2 + [-29 + x_1 + ((x_2+1)x_2 - 14)x_2]^2$ | $g_1(\mathbf{x}) = x_1^2 + x_2^2 - 25 \le 0$<br>$g_2(\mathbf{x}) = x_1 + x_2 - 6 \le 0$ | $(15,\,-2)^T$ | $(-15,\,2)^T$ |
| 12 | G2 | $(x_1^2 + x_2 - 11)^2 + (x_1 + x_2^2 - 7)^2$ | $g_1(\mathbf{x}) = x_1^2 + x_2^2 - 4 \le 0$<br>$g_2(\mathbf{x}) = x_1 + x_2 - 1 \le 0$ | $(1,\,1)^T$ | $(-1,\,-1)^T$ |
| 15 | G3 | $[10(x_1 - x_2^2)^2 + (x_1 - 1)^2]^{1/4}$ | $h_1(\mathbf{x}) = x_1 + x_2 - 1 = 0$<br>$g_1(\mathbf{x}) = x_1 - x_2 \le 0$ | $(-1{,}2,\,1{,}0)^T$ | $(1{,}2,\,-1{,}0)^T$ |

---

## Grupo 1: TP 6 (Restrições de Igualdade)

$$
f_6(\mathbf{x}) = \tfrac{1}{2}\,x_1^2 + x_2^2 - x_1
$$

Pontos iniciais: $\mathbf{x}_A^0 = (-4, -2)^T$ e $\mathbf{x}_B^0 = (4, 2)^T$.

### Gradiente e Hessiana da Objetivo

$$
\nabla f_6(\mathbf{x}) = \begin{pmatrix} x_1 - 1 \\ 2x_2 \end{pmatrix}, \qquad
\nabla^2 f_6(\mathbf{x}) = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}
$$

### Restrições, Jacobiana e Hessianas das Restrições

$$
h_1(\mathbf{x}) = x_1 + x_2 - 3 = 0, \qquad h_2(\mathbf{x}) = x_1 - x_2 - 1 = 0
$$

$$
J_h(\mathbf{x}) = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad
\nabla^2 h_1(\mathbf{x}) = \nabla^2 h_2(\mathbf{x}) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}
$$

* **Análise da viabilidade:** O mínimo irrestrito $\mathbf{x}_{\text{irr}}^* = (1, 0)^T$ viola ambas as igualdades ($h_1 = -2$, $h_2 = 0$). A interseção das duas retas determina o único ponto viável $\mathbf{x}^* = (2, 1)^T$, com $f_6(\mathbf{x}^*) = 1{,}0$.

---

## Grupo 2: TP 7 (Restrições de Desigualdade)

$$
f_7(\mathbf{x}) = \Big[-13 + x_1 + \big((5 - x_2)\,x_2 - 2\big)\,x_2\Big]^2 + \Big[-29 + x_1 + \big((x_2 + 1)\,x_2 - 14\big)\,x_2\Big]^2
$$

Pontos iniciais: $\mathbf{x}_A^0 = (15, -2)^T$ e $\mathbf{x}_B^0 = (-15, 2)^T$.

### Gradiente e Hessiana da Objetivo

Definindo $u(\mathbf{x}) = x_1 - x_2^3 + 5x_2^2 - 2x_2 - 13$ e $v(\mathbf{x}) = x_1 + x_2^3 + x_2^2 - 14x_2 - 29$:

$$
\nabla f_7(\mathbf{x}) =
\begin{pmatrix}
2u + 2v \\[4pt]
2u\left(-3x_2^2 + 10x_2 - 2\right) + 2v\left(3x_2^2 + 2x_2 - 14\right)
\end{pmatrix}
$$

$$
\nabla^2 f_7(\mathbf{x}) =
\begin{pmatrix}
4 & 2\left(-3x_2^2 + 10x_2 - 2\right) + 2\left(3x_2^2 + 2x_2 - 14\right) \\[4pt]
\text{Simétrico} & 2\left(-3x_2^2 + 10x_2 - 2\right)^2 + 2u\left(-6x_2 + 10\right) + 2\left(3x_2^2 + 2x_2 - 14\right)^2 + 2v\left(6x_2 + 2\right)
\end{pmatrix}
$$

### Restrições, Jacobiana e Hessianas das Restrições

$$
g_1(\mathbf{x}) = x_1^2 + x_2^2 - 25 \le 0, \qquad g_2(\mathbf{x}) = x_1 + x_2 - 6 \le 0
$$

$$
\nabla g_1(\mathbf{x}) = \begin{pmatrix} 2x_1 \\ 2x_2 \end{pmatrix}, \quad \nabla^2 g_1(\mathbf{x}) = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix}, \qquad
\nabla g_2(\mathbf{x}) = \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \quad \nabla^2 g_2(\mathbf{x}) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}
$$

* **Análise da viabilidade:** O mínimo global irrestrito $\mathbf{x}_{\text{irr}}^* = (5, 4)^T$ viola ambas as desigualdades ($g_1(5,4) = 16 > 0$ e $g_2(5,4) = 3 > 0$), forçando a solução para a fronteira ativa da região viável.

---

## Grupo 2: TP 12 (Restrições de Desigualdade)

$$
f_{12}(\mathbf{x}) = \left(x_1^2 + x_2 - 11\right)^2 + \left(x_1 + x_2^2 - 7\right)^2
$$

Pontos iniciais: $\mathbf{x}_A^0 = (1, 1)^T$ e $\mathbf{x}_B^0 = (-1, -1)^T$.

### Gradiente e Hessiana da Objetivo

$$
\nabla f_{12}(\mathbf{x}) =
\begin{pmatrix}
4x_1\left(x_1^2 + x_2 - 11\right) + 2\left(x_1 + x_2^2 - 7\right) \\[4pt]
2\left(x_1^2 + x_2 - 11\right) + 4x_2\left(x_1 + x_2^2 - 7\right)
\end{pmatrix}, \qquad
\nabla^2 f_{12}(\mathbf{x}) =
\begin{pmatrix}
12x_1^2 + 4x_2 - 42 & 4x_1 + 4x_2 \\[4pt]
4x_1 + 4x_2 & 4x_1 + 12x_2^2 - 26
\end{pmatrix}
$$

### Restrições, Jacobiana e Hessianas das Restrições

$$
g_1(\mathbf{x}) = x_1^2 + x_2^2 - 4 \le 0, \qquad g_2(\mathbf{x}) = x_1 + x_2 - 1 \le 0
$$

$$
\nabla g_1(\mathbf{x}) = \begin{pmatrix} 2x_1 \\ 2x_2 \end{pmatrix}, \quad \nabla^2 g_1(\mathbf{x}) = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix}, \qquad
\nabla g_2(\mathbf{x}) = \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \quad \nabla^2 g_2(\mathbf{x}) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}
$$

* **Análise da viabilidade:** Todos os quatro mínimos irrestritos de Himmelblau têm norma $\|\mathbf{x}^*\|_2 > 2$ (por exemplo, $g_1(3,2) = 9 > 0$ e $g_2(3,2) = 4 > 0$), tornando-os estritamente inviáveis.

---

## Grupo 3: TP 15 (Restrições Mistas)

$$
f_{15}(\mathbf{x}) = \Big[\,10\left(x_1 - x_2^2\right)^2 + \left(x_1 - 1\right)^2\,\Big]^{1/4}
$$

Pontos iniciais: $\mathbf{x}_A^0 = (-1{,}2;\, 1{,}0)^T$ e $\mathbf{x}_B^0 = (1{,}2;\, -1{,}0)^T$.

### Gradiente e Hessiana da Objetivo

Definindo $a(\mathbf{x}) = 10(x_1 - x_2^2)^2 + (x_1 - 1)^2$:

$$
\nabla a(\mathbf{x}) = \begin{pmatrix} 20(x_1 - x_2^2) + 2(x_1 - 1) \\[4pt] -40x_2(x_1 - x_2^2) \end{pmatrix}, \qquad
\nabla^2 a(\mathbf{x}) = \begin{pmatrix} 22 & -40x_2 \\[4pt] -40x_2 & 120x_2^2 - 40x_1 \end{pmatrix}
$$

$$
\nabla f_{15}(\mathbf{x}) = \tfrac{1}{4} \, a(\mathbf{x})^{-3/4} \, \nabla a(\mathbf{x}), \qquad
\nabla^2 f_{15}(\mathbf{x}) = \tfrac{1}{4} \, a(\mathbf{x})^{-3/4} \, \nabla^2 a(\mathbf{x}) - \tfrac{3}{16} \, a(\mathbf{x})^{-7/4} \, \nabla a(\mathbf{x}) \, \nabla a(\mathbf{x})^T
$$

### Restrições, Jacobiana e Hessianas das Restrições

$$
h_1(\mathbf{x}) = x_1 + x_2 - 1 = 0, \qquad g_1(\mathbf{x}) = x_1 - x_2 \le 0
$$

$$
\nabla h_1(\mathbf{x}) = \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \qquad
\nabla g_1(\mathbf{x}) = \begin{pmatrix} 1 \\ -1 \end{pmatrix}, \qquad
\nabla^2 h_1(\mathbf{x}) = \nabla^2 g_1(\mathbf{x}) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}
$$

* **Análise da viabilidade:** O mínimo irrestrito $\mathbf{x}_{\text{irr}}^* = (1, 1)^T$ viola a restrição de igualdade ($h_1(1,1) = 1 \ne 0$). A região viável corresponde à semirreta $x_2 = 1 - x_1$ com $x_1 \le 0{,}5$.

---

## Formulações Auxiliares dos Métodos Restritos

### Função de Penalidade Quadrática Exterior

$$
P(\mathbf{x}; \mu_k) = f(\mathbf{x}) + \frac{\mu_k}{2}\left(\sum_{j=1}^{l}[h_j(\mathbf{x})]^2 + \sum_{i=1}^{m}[\max(0, g_i(\mathbf{x}))]^2\right), \qquad \mu_{k+1} = \gamma \mu_k
$$

### Função Lagrangeano Aumentado (Hestenes-Powell / Powell-Rockafellar)

$$
\mathcal{L}_A(\mathbf{x}, \lambda^{(k)}, \mu^{(k)}; \rho_k) = f(\mathbf{x}) + \sum_{j=1}^{l}\lambda_j^{(k)} h_j(\mathbf{x}) + \frac{\rho_k}{2}\sum_{j=1}^{l}[h_j(\mathbf{x})]^2 + \frac{1}{2\rho_k}\sum_{i=1}^{m}\left([\max(0, \mu_i^{(k)} + \rho_k g_i(\mathbf{x}))]^2 - (\mu_i^{(k)})^2\right)
$$
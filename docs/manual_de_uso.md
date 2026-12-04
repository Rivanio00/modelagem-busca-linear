# Manual de Uso — Suíte de Otimização Multidimensional com Restrições

Este manual descreve a arquitetura de entrada e saída dos programas desenvolvidos para a Terceira Atividade Computacional, detalhando como configurar problemas restritos, parametrizar os otimizadores e interpretar os resultados e gráficos gerados. Para configurar o ambiente e executar os scripts principais, siga os passos descritos em `README.md`.

---

## 1. Como Entrar com Dados

Os algoritmos de otimização restrita estão centralizados no pacote `restritos` e aceitam qualquer instância compatível com a classe `ProblemaRestrito` (definida em `base.py`).

### 1.1 Assinatura Padrão dos Otimizadores

```python
import numpy as np
from problemas import TP6, TP7, TP12, TP15
from restritos import penalidade_exterior, lagrangeano_aumentado, resolver_scipy

# 1. Método da Penalidade Quadrática Exterior
res_pen = penalidade_exterior(
    p=TP7,                          # Instância de ProblemaRestrito
    x0=np.array([15.0, -2.0]),      # Ponto inicial opcional (padrão: p.x0)
    gamma=10.0,                     # Fator de crescimento: 2 (Lento), 10 (Médio) ou 50 (Rápido)
    mu0=1.0,                        # Parâmetro inicial de penalidade (padrão: 1.0)
    tol_r=1e-5,                     # Tolerância para violação máxima r(x_k)
    tol_grad=1e-4,                  # Tolerância para ||grad L||
    k_max=35,                       # Limite máximo de laços externos
)

# 2. Método do Lagrangeano Aumentado
res_lag = lagrangeano_aumentado(
    p=TP15,
    x0=np.array([-1.2, 1.0]),
    rho0=1.0,                       # Peso inicial de penalidade
    tol_r=1e-5,
    tol_grad=1e-4,
    k_max=35,
)

# 3. Benchmark com Solver Profissional (SciPy)
res_scipy = resolver_scipy(p=TP15, x0=np.array([-1.2, 1.0]), metodo="SLSQP")
```

### 1.2 Parâmetros de Entrada Disponíveis

| Parâmetro | Tipo | Padrão | Descrição |
| :--- | :--- | :--- | :--- |
| `p` | `ProblemaRestrito` | *(obrigatório)* | Objeto contendo `f`, `grad`, `hess`, `h`, `jac_h`, `g`, `jac_g`, `x0` e `x0_refletido`. |
| `x0` | `np.ndarray` | `None` | Vetor unidimensional com o ponto de partida. Se `None`, utiliza `p.x0.copy()`. |
| `gamma` | `float` | `10.0` | *(Exclusivo `penalidade_exterior`)* Taxa de atualização $\mu_{k+1} = \gamma \mu_k$ (`2`, `10` ou `50`). |
| `mu0` / `rho0` | `float` | `1.0` | Peso inicial de penalização no laço externo $k = 0$. |
| `tol_r` | `float` | `1e-5` | Limiar de parada para o resíduo máximo de viabilidade $r(x_k) \le 10^{-5}$. |
| `tol_grad` | `float` | `1e-4` | Limiar de parada para a norma do gradiente do Lagrangeano ($\|\nabla \mathcal{L}\|_2 \le 10^{-4}$). |
| `k_max` | `int` | `35` | Número máximo de laços externos permitidos. |

### 1.3 Definindo um Novo Problema Restrito Customizado

Para testar um problema próprio $\min f(x)$ sujeito a $h(x) = 0$ e $g(x) \le 0$, instancie `ProblemaRestrito` em `base.py`:

```python
import numpy as np
from base import ProblemaRestrito
from restritos import lagrangeano_aumentado

meu_problema = ProblemaRestrito(
    nome="Teste Restrito",
    f=lambda x: (x[0] - 2.0)**2 + (x[1] - 2.0)**2,
    grad=lambda x: np.array([2.0 * (x[0] - 2.0), 2.0 * (x[1] - 2.0)]),
    hess=lambda x: np.array([[2.0, 0.0], [0.0, 2.0]]),
    h=lambda x: np.array([x[0] + x[1] - 2.0]),
    jac_h=lambda x: np.array([[1.0, 1.0]]),
    g=lambda x: np.array([-x[0]]),
    jac_g=lambda x: np.array([[-1.0, 0.0]]),
    x0=np.array([0.0, 0.0]),
)

res = lagrangeano_aumentado(meu_problema)
```

---

## 2. Como Ler e Interpretar as Saídas

Cada chamada aos métodos de `restritos/` retorna um dicionário Python (`dict`) padronizado:

```python
{
    "metodo": "Penalidade (gamma=10)",
    "x_final": array([2., 1.]),
    "f_final": 1.0,
    "violacao_final": 1.42e-06,
    "norma_grad_lag": 3.18e-05,
    "iter_externas": 6,
    "iter_internas_total": 24,
    "status": "Convergiu",
    "trajetoria_x": [...],
    "historico_r": [...],
    "historico_kappa": [...]
}
```

### 2.1 Significado das Chaves de Retorno

* **`metodo` (`str`):** Nome identificador do método e configuração executada.
* **`x_final` (`np.ndarray`):** Coordenadas do último iterando $x_k$ obtido.
* **`f_final` (`float`):** Valor escalar de $f(x_{\text{final}})$.
* **`violacao_final` (`float`):** Resíduo máximo de viabilidade $r(x_{\text{final}}) = \max\big(\max_j |h_j(x)|, \max_i \max(0, g_i(x))\big)$.
* **`norma_grad_lag` (`float`):** Norma Euclidiana do gradiente da função penalizada ou do Lagrangeano Aumentado no ponto final.
* **`iter_externas` (`int`):** Quantidade de atualizações externas ($k \le 35$) executadas.
* **`iter_internas_total` (`int`):** Soma total de iterações do resolvedor irrestrito interno ao longo de todos os laços externos.
* **`trajetoria_x` (`list[np.ndarray]`):** Sequência $[x_0, x_1, \dots, x_k]$ utilizada para plotar o **Gráfico G.1** (trajetórias no plano 2D).
* **`historico_r` (`list[float]`):** Histórico $[r(x_0), r(x_1), \dots, r(x_k)]$ utilizado no **Gráfico G.2** (decaimento semilogarítmico $\log_{10} r(x_k)$).
* **`historico_kappa` (`list[float]`):** Histórico do número de condicionamento espectral $\kappa(\nabla^2 P(x_k; \mu_k)) = \lambda_{\max}/\lambda_{\min}$ utilizado no **Gráfico G.3**.

### 2.2 Códigos de Status (`status`)

1. **`"Convergiu"`**: Sucesso — o método satisfez simultaneamente $r(x_k) \le 10^{-5}$ e $\|\nabla \mathcal{L}\|_2 \le 10^{-4}$ antes de 35 laços externos.
2. **`"Max Iter (35)"`**: O algoritmo atingiu o teto de 35 laços externos sem satisfazer ambas as tolerâncias simultaneamente (comum quando $\gamma = 2$ é lento demais ou quando $\gamma = 50$ gera mal-condicionamento severo).
3. **`"Falha (...)"`**: Interrupção controlada por instabilidade numérica no subproblema interno.
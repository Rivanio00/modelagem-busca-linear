# Resultados Experimentais — Otimização Restrita

## 1. Bateria Oficial (40 Experimentos)

| Problema   | Ponto Inicial    | x0                 | Método / Configuração   |   Iter Ext |   Iter Int | x_final           | f(x_final)   | Violação r(x)   | ‖∇L‖     | Status                |
|------------|------------------|--------------------|-------------------------|------------|------------|-------------------|--------------|-----------------|----------|-----------------------|
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Lagrangeano Aumentado   |          7 |         17 | [2.0000, 1.0000]  | 0.999997     | 1.58e-06        | 2.31e-11 | Convergiu             |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | SciPy (SLSQP)           |          2 |          2 | [2.0000, 1.0000]  | 1            | 8.88e-16        | 2.24e+00 | Convergiu             |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Lagrangeano Aumentado   |          6 |         18 | [2.0000, 1.0000]  | 0.999994     | 3.19e-06        | 2.19e-11 | Convergiu             |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | SciPy (SLSQP)           |          2 |          2 | [2.0000, 1.0000]  | 1            | 0.00e+00        | 2.24e+00 | Convergiu             |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Lagrangeano Aumentado   |          4 |         31 | [4.8396, -1.2561] | 66.5375      | 5.75e-06        | 1.23e-09 | Convergiu             |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | SciPy (SLSQP)           |          9 |         12 | [4.8396, -1.2561] | 66.5375      | 2.20e-13        | 5.69e+00 | Convergiu             |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Lagrangeano Aumentado   |          4 |         37 | [4.8396, -1.2561] | 66.5375      | 5.75e-06        | 1.23e-09 | Convergiu             |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | SciPy (SLSQP)           |         10 |         16 | [1.9515, 4.0485]  | 13.565       | 2.76e-13        | 1.28e+01 | Convergiu             |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Lagrangeano Aumentado   |          8 |         52 | [1.8229, -0.8229] | 92.4999      | 4.55e-06        | 2.14e-07 | Convergiu             |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | SciPy (SLSQP)           |         12 |          9 | [1.8229, -0.8229] | 92.5         | 1.34e-11        | 7.10e+01 | Convergiu             |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Lagrangeano Aumentado   |          7 |         53 | [-0.8229, 1.8229] | 92.4999      | 6.49e-06        | 1.63e-07 | Convergiu             |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | SciPy (SLSQP)           |          8 |         18 | [-0.8229, 1.8229] | 92.5         | 2.99e-11        | 5.33e+01 | Convergiu             |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Lagrangeano Aumentado   |          5 |         61 | [0.3943, 0.6057]  | 0.782226     | 1.53e-06        | 1.53e-08 | Convergiu             |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | SciPy (SLSQP)           |          5 |          6 | [0.3943, 0.6057]  | 0.782227     | 0.00e+00        | 4.90e-01 | Convergiu             |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Penalidade (gamma=2)    |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Penalidade (gamma=10)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Penalidade (gamma=50)   |          0 |          0 | Pendente          | —            | —               | —        | Pendente (Penalidade) |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Lagrangeano Aumentado   |          5 |         57 | [0.3943, 0.6057]  | 0.782228     | 3.37e-06        | 6.87e-09 | Convergiu             |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | SciPy (SLSQP)           |          7 |          9 | [0.3943, 0.6057]  | 0.782227     | 0.00e+00        | 4.90e-01 | Convergiu             |

## 2. Testes Extras de Robustez (Pontos Iniciais Alternativos)

| Problema   | Cenário Extra                 | x0 Extra           | Método                |   Iter Ext | x_final           |   f(x_final) |   Violação r(x) | Status    |
|------------|-------------------------------|--------------------|-----------------------|------------|-------------------|--------------|-----------------|-----------|
| TP6        | Origem (0, 0)                 | [0.0000, 0.0000]   | Lagrangeano Aumentado |          6 | [2.0000, 1.0000]  |     0.999994 |        3.19e-06 | Convergiu |
| TP6        | Origem (0, 0)                 | [0.0000, 0.0000]   | SciPy (SLSQP)         |          2 | [2.0000, 1.0000]  |     1        |        2.22e-16 | Convergiu |
| TP7        | Interior Viável (1, 1)        | [1.0000, 1.0000]   | Lagrangeano Aumentado |          3 | [4.8396, -1.2561] |    66.5375   |        2.74e-06 | Convergiu |
| TP7        | Interior Viável (1, 1)        | [1.0000, 1.0000]   | SciPy (SLSQP)         |         14 | [4.8396, -1.2561] |    66.5375   |        0        | Convergiu |
| TP12       | Origem / Sela (0, 0)          | [0.0000, 0.0000]   | Lagrangeano Aumentado |          8 | [1.8229, -0.8229] |    92.4999   |        4.55e-06 | Convergiu |
| TP12       | Origem / Sela (0, 0)          | [0.0000, 0.0000]   | SciPy (SLSQP)         |          8 | [-0.8229, 1.8229] |    92.5      |        4.92e-13 | Convergiu |
| TP12       | 3º Quadrante (-2.5, -2.5)     | [-2.5000, -2.5000] | Lagrangeano Aumentado |          7 | [-0.8229, 1.8229] |    92.4999   |        6.5e-06  | Convergiu |
| TP12       | 3º Quadrante (-2.5, -2.5)     | [-2.5000, -2.5000] | SciPy (SLSQP)         |         15 | [-0.8229, 1.8229] |    92.5      |        1.8e-12  | Convergiu |
| TP15       | Viável na Reta (0.2, 0.8)     | [0.2000, 0.8000]   | Lagrangeano Aumentado |          5 | [0.3943, 0.6057]  |     0.782226 |        1.53e-06 | Convergiu |
| TP15       | Viável na Reta (0.2, 0.8)     | [0.2000, 0.8000]   | SciPy (SLSQP)         |          7 | [0.3943, 0.6057]  |     0.782227 |        0        | Convergiu |
| TP15       | Inviável Distante (3.0, -2.0) | [3.0000, -2.0000]  | Lagrangeano Aumentado |          6 | [0.3943, 0.6057]  |     0.782227 |        6.76e-07 | Convergiu |
| TP15       | Inviável Distante (3.0, -2.0) | [3.0000, -2.0000]  | SciPy (SLSQP)         |          7 | [0.3943, 0.6057]  |     0.782227 |        1.11e-16 | Convergiu |

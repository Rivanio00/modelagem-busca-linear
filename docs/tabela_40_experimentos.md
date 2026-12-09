# Resultados Experimentais — Otimização Restrita

## 1. Bateria Oficial (40 Experimentos)

| Problema   | Ponto Inicial    | x0                 | Método / Configuração   |   Iter Ext |   Iter Int | x_final           |   f(x_final) |   Violação r(x) | ‖∇L‖     | Status    |
|------------|------------------|--------------------|-------------------------|------------|------------|-------------------|--------------|-----------------|----------|-----------|
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Penalidade (gamma=2)    |         18 |         59 | [2.0000, 1.0000]  |     0.99999  |        5.72e-06 | —        | Convergiu |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Penalidade (gamma=10)   |          6 |        167 | [2.0000, 1.0000]  |     0.999987 |        7.89e-06 | —        | Convergiu |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Penalidade (gamma=50)   |          4 |         93 | [2.0000, 1.0000]  |     0.999993 |        4.3e-06  | —        | Convergiu |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | Lagrangeano Aumentado   |          7 |         17 | [2.0000, 1.0000]  |     0.999997 |        1.58e-06 | 2.62e-10 | Convergiu |
| TP6        | Padrão (x0_A)    | [-4.0000, -2.0000] | SciPy (SLSQP)           |          2 |          2 | [2.0000, 1.0000]  |     1        |        8.88e-16 | 2.24e+00 | Convergiu |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Penalidade (gamma=2)    |         18 |         58 | [2.0000, 1.0000]  |     0.99999  |        5.72e-06 | —        | Convergiu |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Penalidade (gamma=10)   |          6 |        166 | [2.0000, 1.0000]  |     0.999987 |        7.89e-06 | —        | Convergiu |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Penalidade (gamma=50)   |          4 |         92 | [2.0000, 1.0000]  |     0.999993 |        4.3e-06  | —        | Convergiu |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | Lagrangeano Aumentado   |          6 |         18 | [2.0000, 1.0000]  |     0.999994 |        3.19e-06 | 7.59e-11 | Convergiu |
| TP6        | Refletido (x0_B) | [4.0000, 2.0000]   | SciPy (SLSQP)           |          2 |          2 | [2.0000, 1.0000]  |     1        |        0        | 2.24e+00 | Convergiu |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Penalidade (gamma=2)    |         16 |        101 | [4.8397, -1.2560] |    66.5375   |        7.03e-06 | —        | Convergiu |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Penalidade (gamma=10)   |          6 |         61 | [4.8396, -1.2563] |    66.5375   |        2.66e-06 | —        | Convergiu |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Penalidade (gamma=50)   |          4 |         57 | [4.8396, -1.2563] |    66.5375   |        7.19e-06 | —        | Convergiu |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | Lagrangeano Aumentado   |          4 |         31 | [4.8396, -1.2561] |    66.5375   |        5.75e-06 | 1.23e-09 | Convergiu |
| TP7        | Padrão (x0_A)    | [15.0000, -2.0000] | SciPy (SLSQP)           |          9 |         12 | [4.8396, -1.2561] |    66.5375   |        2.56e-13 | 5.69e+00 | Convergiu |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Penalidade (gamma=2)    |         16 |         97 | [4.8397, -1.2560] |    66.5375   |        7.03e-06 | —        | Convergiu |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Penalidade (gamma=10)   |          7 |         60 | [4.8397, -1.2557] |    66.5376   |        6.44e-07 | —        | Convergiu |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Penalidade (gamma=50)   |          4 |         56 | [4.8396, -1.2564] |    66.5375   |        4.82e-06 | —        | Convergiu |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | Lagrangeano Aumentado   |          4 |         37 | [4.8396, -1.2561] |    66.5375   |        5.75e-06 | 1.23e-09 | Convergiu |
| TP7        | Refletido (x0_B) | [-15.0000, 2.0000] | SciPy (SLSQP)           |         10 |         13 | [1.9515, 4.0485]  |    13.565    |        0        | 1.28e+01 | Convergiu |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Penalidade (gamma=2)    |         22 |        256 | [1.8229, -0.8229] |    92.4998   |        6.96e-06 | —        | Convergiu |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Penalidade (gamma=10)   |          8 |        164 | [1.8229, -0.8229] |    92.5      |        2.08e-06 | —        | Convergiu |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Penalidade (gamma=50)   |          5 |        127 | [-0.8231, 1.8228] |    92.5007   |        5.16e-07 | —        | Convergiu |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | Lagrangeano Aumentado   |          8 |         52 | [1.8229, -0.8229] |    92.4999   |        4.55e-06 | 2.14e-07 | Convergiu |
| TP12       | Padrão (x0_A)    | [1.0000, 1.0000]   | SciPy (SLSQP)           |          8 |         20 | [1.8229, -0.8229] |    92.5      |        3.34e-11 | 7.10e+01 | Convergiu |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Penalidade (gamma=2)    |         22 |        254 | [1.8229, -0.8229] |    92.4999   |        4.5e-06  | —        | Convergiu |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Penalidade (gamma=10)   |          7 |        141 | [1.8229, -0.8229] |    92.4997   |        9.54e-06 | —        | Convergiu |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Penalidade (gamma=50)   |          5 |        131 | [-0.8258, 1.8215] |    92.5103   |        1.14e-06 | —        | Convergiu |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | Lagrangeano Aumentado   |          7 |         53 | [-0.8229, 1.8229] |    92.4999   |        6.49e-06 | 1.63e-07 | Convergiu |
| TP12       | Refletido (x0_B) | [-1.0000, -1.0000] | SciPy (SLSQP)           |          8 |         20 | [-0.8229, 1.8229] |    92.5      |        3.11e-11 | 5.33e+01 | Convergiu |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Penalidade (gamma=2)    |         16 |       1932 | [0.3943, 0.6057]  |     0.782225 |        5.27e-06 | —        | Convergiu |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Penalidade (gamma=10)   |          6 |        131 | [0.3944, 0.6056]  |     0.782226 |        2.07e-06 | —        | Convergiu |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Penalidade (gamma=50)   |          4 |         79 | [0.3945, 0.6055]  |     0.782226 |        3.24e-06 | —        | Convergiu |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | Lagrangeano Aumentado   |          5 |         61 | [0.3943, 0.6057]  |     0.782226 |        1.53e-06 | 1.53e-08 | Convergiu |
| TP15       | Padrão (x0_A)    | [-1.2000, 1.0000]  | SciPy (SLSQP)           |          5 |          6 | [0.3943, 0.6057]  |     0.782227 |        0        | 4.90e-01 | Convergiu |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Penalidade (gamma=2)    |         16 |       1918 | [0.3943, 0.6057]  |     0.782225 |        5.27e-06 | —        | Convergiu |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Penalidade (gamma=10)   |          6 |        119 | [0.3943, 0.6057]  |     0.782226 |        2.07e-06 | —        | Convergiu |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Penalidade (gamma=50)   |          4 |         70 | [0.3946, 0.6054]  |     0.782228 |        3.18e-06 | —        | Convergiu |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | Lagrangeano Aumentado   |          5 |         57 | [0.3943, 0.6057]  |     0.782228 |        3.37e-06 | 6.87e-09 | Convergiu |
| TP15       | Refletido (x0_B) | [1.2000, -1.0000]  | SciPy (SLSQP)           |          7 |          9 | [0.3943, 0.6057]  |     0.782227 |        2.22e-16 | 4.90e-01 | Convergiu |

## 2. Testes Extras de Robustez (Pontos Iniciais Alternativos)

| Problema   | Cenário Extra                 | x0 Extra           | Método                |   Iter Ext | x_final           |   f(x_final) |   Violação r(x) | Status    |
|------------|-------------------------------|--------------------|-----------------------|------------|-------------------|--------------|-----------------|-----------|
| TP6        | Origem (0, 0)                 | [0.0000, 0.0000]   | Lagrangeano Aumentado |          6 | [2.0000, 1.0000]  |     0.999994 |        3.19e-06 | Convergiu |
| TP6        | Origem (0, 0)                 | [0.0000, 0.0000]   | SciPy (SLSQP)         |          2 | [2.0000, 1.0000]  |     1        |        2.22e-16 | Convergiu |
| TP7        | Interior Viável (1, 1)        | [1.0000, 1.0000]   | Lagrangeano Aumentado |          3 | [4.8396, -1.2561] |    66.5375   |        2.74e-06 | Convergiu |
| TP7        | Interior Viável (1, 1)        | [1.0000, 1.0000]   | SciPy (SLSQP)         |         14 | [4.8396, -1.2561] |    66.5375   |        7.11e-15 | Convergiu |
| TP12       | Origem / Sela (0, 0)          | [0.0000, 0.0000]   | Lagrangeano Aumentado |          8 | [1.8229, -0.8229] |    92.4999   |        4.55e-06 | Convergiu |
| TP12       | Origem / Sela (0, 0)          | [0.0000, 0.0000]   | SciPy (SLSQP)         |         12 | [-0.8229, 1.8229] |    92.5      |        4.77e-12 | Convergiu |
| TP12       | 3º Quadrante (-2.5, -2.5)     | [-2.5000, -2.5000] | Lagrangeano Aumentado |          7 | [-0.8229, 1.8229] |    92.4999   |        6.5e-06  | Convergiu |
| TP12       | 3º Quadrante (-2.5, -2.5)     | [-2.5000, -2.5000] | SciPy (SLSQP)         |         15 | [-0.8229, 1.8229] |    92.5      |        3.98e-12 | Convergiu |
| TP15       | Viável na Reta (0.2, 0.8)     | [0.2000, 0.8000]   | Lagrangeano Aumentado |          5 | [0.3943, 0.6057]  |     0.782226 |        1.53e-06 | Convergiu |
| TP15       | Viável na Reta (0.2, 0.8)     | [0.2000, 0.8000]   | SciPy (SLSQP)         |          7 | [0.3943, 0.6057]  |     0.782227 |        0        | Convergiu |
| TP15       | Inviável Distante (3.0, -2.0) | [3.0000, -2.0000]  | Lagrangeano Aumentado |          6 | [0.3943, 0.6057]  |     0.782227 |        6.76e-07 | Convergiu |
| TP15       | Inviável Distante (3.0, -2.0) | [3.0000, -2.0000]  | SciPy (SLSQP)         |          7 | [0.3943, 0.6057]  |     0.782227 |        0        | Convergiu |

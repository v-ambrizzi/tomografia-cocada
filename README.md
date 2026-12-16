# Tomografia algébrica — Trabalho de CoCADa

**Projeto acadêmico:** reconstrução de imagens a partir de projeções, modelada por sistemas lineares `Ax = b`.

Este repositório documenta uma implementação reproduzível dos conceitos de sistemas lineares, posto, núcleo, solução de norma mínima, mínimos quadrados e métodos iterativos estudados em Computação Científica e Análise de Dados (CoCADa, UFRJ).

> **Estado atual:** M5 em validação — ruído gaussiano relativo nas medições e comparação de reconstruções por mínimos quadrados. M1–M4 permanecem validados pelo estudante.

## Modelo

Cada pixel `(i, j)` pertence, para uma direção inteira `(p, q)`, ao raio identificado por

\[
c = q i - p j.
\]

Cada raio não vazio gera uma linha de `A`, com coeficiente 1 nos pixels pertencentes ao raio e 0 nos demais. A ordem das colunas é row-major. Para `k >= 1`, `directions_for_order(k)` gera `(1,0)` e todos os pares coprimos com `|p| <= k` e `1 <= q <= k`.

## Ambiente

Requer Python 3.11 ou superior (versão estável). Em máquinas compartilhadas ou sistemas sem `ensurepip` no Python do sistema, pode-se usar `uv` sem privilégios de administrador:

```bash
uv python install 3.12
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -e "[dev]"
```

## Executar os experimentos

```bash
python experiments/exp1_e5.py
python experiments/exp_m2_phantom_5x5.py
python experiments/exp2_axis_projections.py
python experiments/exp3_shepp_logan_projections.py
python experiments/exp4_minimum_norm_5x5.py
python experiments/exp5_noise_robustness.py
python experiments/exp6_gradient_descent_e5.py
python experiments/exp7_method_comparison_5x5.py
python -m pytest -q
```

- **EXP1:** exemplo E5: posto 3, núcleo gerado por `(1,-1,-1,1)` e solução de norma mínima `(1.5,3.5,2.5,4.5)`.
- **M2:** phantom binário 5×5 do Caderno CoCADa, com projeções `k=1` e `k=2`.
- **EXP2/EXP3:** projeções com mais direções, phantom Shepp–Logan 64×64, matrizes esparsas e análise de posto/núcleo.
- **EXP4:** reconstrução de norma mínima do phantom 5×5 com `k=1`. A diferença em relação à imagem verdadeira pertence ao núcleo e, portanto, não altera as medições.
- **EXP5:** ruído gaussiano relativo de 0%, 1% e 5% nas medições do phantom 5×5 com `k=2`; compara gradiente descendente e QR de mínimos quadrados usando a mesma realização de ruído.
- **EXP6:** gradiente descendente no E5. O experimento compara o fator de contração previsto pelos autovalores positivos de `A.T @ A` com a convergência numérica e exibe um passo acima de `2/lambda_max`.
- **EXP7:** comparação, no caso exato do phantom 5×5 com `k=1`, entre QR de norma mínima, gradiente descendente, Gauss-Seidel em `A A.T` e Kaczmarz cíclico. Os tempos dependem da máquina.

## Métodos numéricos implementados

- `minimum_norm_solution_qr`: seleciona linhas independentes por Gram-Schmidt modificado, fatora `A_ind.T = Q R` e calcula `x_min = Q (R.T)^(-1) b_ind` por substituição triangular.
- `least_squares_qr`: usa Gram-Schmidt modificado nas colunas de uma matriz de posto-coluna completo e resolve `R x = Q.T b`.
- `gradient_descent`: minimiza `0.5 * ||A x - b||²` por produtos matriz-vetor; aceita matrizes densas e esparsas. Com `x0=0`, converge para a solução de mínimos quadrados de norma mínima quando o passo respeita `0 < alpha < 2/lambda_max`.
- `add_relative_gaussian_noise`: gera uma perturbação reproduzível `epsilon = rho * ||b|| * z / ||z||`, devolvendo medições limpas, ruído e medições perturbadas.
- `gauss_seidel_gram`: aplica Gauss-Seidel a `(A A.T)y=b` e retorna `x=A.T y`. No caso exato consistente estudado, suas atualizações coincidem com as projeções cíclicas de Kaczmarz.
- `kaczmarz`: aplica diretamente as projeções sucessivas nas equações (linhas de `A`).

QR e Gauss-Seidel são usados apenas nos casos pequenos. Não se forma uma fatoração densa para `N=64`. Gauss-Seidel/Kaczmarz não são usados para dados inconsistentes com ruído; esse caso é tratado por mínimos quadrados com gradiente descendente. O modelo de ruído, a métrica de reconstrução e as limitações estão descritos em `docs/m5_noise_pt.md`.

## Escopo e limitações

O projeto segue a especificação acadêmica registrada em `docs/context/`. A geometria usa retas discretas com coeficientes 0/1, não raios físicos com comprimentos de interseção. A solução de norma mínima é um critério de escolha, não garantia de recuperar a imagem verdadeira. Os resultados são demonstrações do modelo algébrico simplificado, não reconstruções clínicas.

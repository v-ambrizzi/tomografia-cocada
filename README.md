# Tomografia algébrica — Trabalho de CoCADa

[Português](#português) · [English](#english)

---

# Português

## Visão geral

Projeto acadêmico de **tomografia algébrica** desenvolvido para a disciplina *Computação Científica e Análise de Dados* (CoCADa), da UFRJ. O objetivo é estudar como medições de projeções podem ser representadas por um sistema linear e quais conclusões matemáticas são possíveis quando o número de medições não determina todos os pixels da imagem.

O modelo parte de

\[
Ax=b,
\]

em que cada incógnita representa a densidade de um pixel, cada linha de \(A\) representa um raio discreto e cada componente de \(b\) é a soma das densidades atravessadas por esse raio.

**Estado dos marcos:** M0–M5 concluídos e validados. M5 foi revalidado em Windows com Python 3.12.10 e 21 testes aprovados. A documentação matemática bilíngue deste repositório descreve o modelo, os métodos e os resultados. A integração contínua executa a suíte de testes em pushes e pull requests.

## Modelo de projeção

A imagem é uma matriz \(N\times N\), vetorizada em ordem *row-major*, com \(n=N^2\) incógnitas. Para uma direção inteira primitiva \((p,q)\), com \(q\geq 0\) e a convenção \((p,q)=(1,0)\) quando \(q=0\), o pixel \((i,j)\) pertence ao raio identificado por

\[
c=qi-pj.
\]

Cada raio não vazio gera uma linha de \(A\). A entrada \(A_{rj}\) vale 1 quando o pixel \(j\) pertence ao raio \(r\), e 0 caso contrário. A matriz tem, portanto, coeficientes 0/1 e é esparsa nos casos maiores.

A implementação usa aritmética inteira para agrupar pixels em raios. Essa é uma **discretização algébrica didática**, não uma simulação física completa de um tomógrafo.

## O que o projeto demonstra

- **Posto e núcleo:** medições redundantes e padrões de imagem invisíveis aos raios (*fantasmas*).
- **Solução de norma mínima por QR:** fatoração de \(A^T\), com seleção de linhas independentes no caso exato e consistente.
- **Mínimos quadrados:** tratamento de medições ruidosas ou inconsistentes.
- **Gradiente descendente:** solução iterativa de mínimos quadrados e relação entre a taxa de convergência e os autovalores de \(A^TA\).
- **Gauss–Seidel e Kaczmarz:** comparação no caso exato e consistente, com a equivalência das atualizações derivada na documentação matemática.
- **Ruído relativo:** comparação entre gradiente descendente e QR de mínimos quadrados usando exatamente as mesmas medições perturbadas.

A implementação dos métodos numéricos é própria, com NumPy e SciPy usados para operações vetoriais/esparsas. As rotinas numéricas de referência são usadas nos testes, não como substitutas silenciosas dos algoritmos estudados.

## Experimentos e resultados de referência

| Experimento | Caso | Resultado principal |
|---|---|---|
| EXP1 | Exercício E5 do livro, grade 2×2 | \(\operatorname{rank}(A)=3\), núcleo gerado por \((1,-1,-1,1)\), infinitas soluções e solução de norma mínima. |
| M2 | Phantom binário 5×5 do Caderno | Para \(k=1\): \(A\in\mathbb{R}^{28\times25}\), posto 21; para \(k=2\): \(A\in\mathbb{R}^{80\times25}\), posto 25. |
| EXP2 | Shepp–Logan 64×64, raios horizontais e verticais | \(A\in\mathbb{R}^{128\times4096}\), 8192 elementos não nulos, posto 127 e nulidade 3969. |
| EXP3 | Shepp–Logan 64×64, \(k=3\) e \(k=5\) | \(k=3\): 3410×4096, 65 536 não nulos, posto numérico de referência 2727; \(k=5\): 13 898×4096, 163 840 não nulos e posto-coluna completo 4096. |
| EXP4 | Phantom 5×5, \(k=1\) | Reconstrução de norma mínima; a diferença em relação ao phantom verdadeiro pertence ao núcleo. |
| EXP5 | Phantom 5×5, \(k=2\), ruído 0%, 1% e 5% | Comparação reprodutível de mínimos quadrados por gradiente descendente e QR. |
| EXP6 | Exercício E5 | Autovalores de referência de \(A^TA\): \((0,2,2,4)\); ilustração da condição de passo do gradiente descendente. |
| EXP7 | Phantom 5×5, \(k=1\) | Comparação entre QR de norma mínima, gradiente descendente, Gauss–Seidel em \(AA^T\) e Kaczmarz cíclico. |

### EXP5 — robustez ao ruído

O protocolo utiliza

\[
\varepsilon=\rho\,\|b\|_2\frac{z}{\|z\|_2},\qquad
z\sim\mathcal{N}(0,I),\qquad b_{\rm noisy}=b+\varepsilon.
\]

A semente é `20261216`. A mesma direção aleatória normalizada é usada nos três níveis e, em cada nível, os dois métodos recebem o mesmo vetor de medições perturbadas. Como a normalização fixa \(\|\varepsilon\|_2/\|b\|_2=\rho\), `rho` controla a norma total do ruído; não é o desvio padrão independente de cada componente após a normalização.

| Ruído \(\rho\) | \(\|\varepsilon\|/\|b\|\) | Resíduo LS \(\|A\hat x-b_{noisy}\|\) | Erro relativo da imagem | Iterações GD | Distância GD–QR |
|---:|---:|---:|---:|---:|---:|
| 0% | 0 | 2.0314×10⁻⁹ | 3.6897×10⁻¹⁰ | 931 | 9.7621×10⁻¹⁰ |
| 1% | 0.01 | 7.4045×10⁻² | 9.2488×10⁻³ | 931 | 9.7999×10⁻¹⁰ |
| 5% | 0.05 | 3.7022×10⁻¹ | 4.6244×10⁻² | 932 | 9.7543×10⁻¹⁰ |

O erro relativo da imagem é \(\|\hat x-x_{true}\|_2/\|x_{true}\|_2\); ele não é o resíduo das medições. A figura e o relatório textual são gerados por `experiments/exp5_noise_robustness.py`:

![Resultados do EXP5: robustez ao ruído relativo](results/exp5_noise_robustness.png)

## Métodos implementados

- `build_ray_matrix` e `build_sparse_ray_matrix`: construção das matrizes de projeção densa e esparsa a partir das retas discretas.
- `minimum_norm_solution_qr`: seleção de linhas independentes por Gram–Schmidt modificado, fatoração de \(A_{ind}^T=QR\) e solução triangular para a solução de norma mínima.
- `least_squares_qr`: QR por Gram–Schmidt modificado nas colunas de uma matriz com posto-coluna completo.
- `gradient_descent`: minimização de \(\frac12\|Ax-b\|_2^2\) usando produtos matriz-vetor; aceita matrizes densas e esparsas.
- `gauss_seidel_gram`: Gauss–Seidel em \((AA^T)y=b\), com \(x=A^Ty\), no caso exato e consistente estudado.
- `kaczmarz`: projeções cíclicas sobre as equações (linhas) do sistema.
- `add_relative_gaussian_noise`: geração reproduzível de ruído com norma relativa prescrita.

A documentação em [`docs/math_pt.md`](docs/math_pt.md) apresenta as deduções matemáticas; [`docs/m4_methods_pt.md`](docs/m4_methods_pt.md) e [`docs/m5_noise_pt.md`](docs/m5_noise_pt.md) registram detalhes dos marcos correspondentes.

## Instalação

O `pyproject.toml` requer Python estável 3.11 ou superior. Python 3.12 é a versão de referência usada nas validações relatadas.

### Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Se a política do PowerShell bloquear a ativação, a alternativa é usar o executável diretamente: `\.venv\Scripts\python.exe -m pip install -e ".[dev]"`.

### Linux / macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Alternativa com uv

```bash
uv python install 3.12
uv venv --python 3.12 .venv
# Linux/macOS:
source .venv/bin/activate
uv pip install -e ".[dev]"
```

## Reproduzir os experimentos e executar os testes

Na raiz do repositório:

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

A suíte integrada M1–M5 foi validada pelo estudante em Linux Mint e Windows; no Windows, com Python 3.12.10, o comando `python -m pytest -q` retornou `21 passed in 11.42s`. A execução dos experimentos grava relatórios e figuras em `results/`.

## Limitações e interpretação correta

1. A matriz de medição usa retas discretas e coeficientes 0/1; não usa comprimentos físicos de interseção nem modela toda a física da atenuação de raios X.
2. Quando \(A\) tem núcleo, componentes nesse núcleo não alteram as medições. Nenhum método consegue inferir essas componentes sem hipóteses adicionais.
3. A solução de norma mínima é um critério matemático de escolha, não uma garantia de recuperar a imagem verdadeira. O exemplo E5 mostra explicitamente duas imagens distintas com as mesmas medições.
4. No caso ruidoso, o sistema é em geral inconsistente e o objetivo é mínimos quadrados. O resíduo de medição e o erro relativo em relação ao phantom conhecido são métricas diferentes.
5. Gauss–Seidel/Kaczmarz são comparados apenas no caso exato e consistente definido no projeto; não são usados como solver das medições inconsistentes do EXP5.
6. O projeto é uma demonstração acadêmica do modelo algébrico simplificado, não uma ferramenta de diagnóstico nem uma reconstrução clínica.

## Referências, citação e licença

As referências completas e a proveniência por páginas estão em [`docs/references.md`](docs/references.md). A referência de citação do software está em [`CITATION.cff`](CITATION.cff). O projeto está sob a licença MIT; consulte [`LICENSE`](LICENSE).

---

# English

## Overview

An academic **algebraic tomography** project developed for the *Scientific Computing and Data Analysis* (CoCADa) course at UFRJ. It studies how projection measurements can be represented by a linear system and what can be concluded when the measurements do not uniquely determine every image pixel.

The model is

\[
Ax=b,
\]

where each unknown represents a pixel density, each row of \(A\) represents a discrete ray, and each entry of \(b\) is the sum of the densities crossed by that ray.

**Milestone status:** M0–M5 are complete and validated. M5 was revalidated on Windows with Python 3.12.10 and 21 passing tests. The bilingual mathematical documentation describes the model, methods, and results. Continuous integration runs the test suite on pushes and pull requests.

## Projection model

The image is an \(N\times N\) matrix, vectorized in *row-major* order, with \(n=N^2\) unknowns. For a primitive integer direction \((p,q)\), with \(q\geq0\) and the convention \((p,q)=(1,0)\) when \(q=0\), pixel \((i,j)\) belongs to the ray indexed by

\[
c=qi-pj.
\]

Each nonempty ray produces one row of \(A\). Entry \(A_{rj}\) equals 1 when pixel \(j\) belongs to ray \(r\), and 0 otherwise. Thus the matrix has binary coefficients and is sparse for the larger cases.

Integer arithmetic is used to group pixels into rays. This is a **didactic algebraic discretization**, not a complete physical simulation of a CT scanner.

## What the project demonstrates

- **Rank and null space:** redundant measurements and image patterns invisible to the rays (*ghosts*).
- **Minimum-norm solution by QR:** factorization of \(A^T\), selecting independent rows in the exact, consistent case.
- **Least squares:** treatment of noisy or inconsistent measurements.
- **Gradient descent:** an iterative least-squares method and the relationship between convergence rate and the eigenvalues of \(A^TA\).
- **Gauss–Seidel and Kaczmarz:** comparison in the exact, consistent case, with the equivalence of their updates derived in the mathematical documentation.
- **Relative noise:** comparison between gradient descent and least-squares QR using exactly the same perturbed measurements.

The numerical methods are implemented in the project. NumPy and SciPy provide array and sparse-matrix operations; numerical reference routines are used in tests rather than silently replacing the algorithms under study.

## Experiments and reference results

| Experiment | Case | Main result |
|---|---|---|
| EXP1 | Book Exercise E5, 2×2 grid | \(\operatorname{rank}(A)=3\), null space generated by \((1,-1,-1,1)\), infinitely many solutions, and a minimum-norm solution. |
| M2 | 5×5 binary phantom from the course notebook | For \(k=1\): \(A\in\mathbb{R}^{28\times25}\), rank 21; for \(k=2\): \(A\in\mathbb{R}^{80\times25}\), rank 25. |
| EXP2 | 64×64 Shepp–Logan, horizontal and vertical rays | \(A\in\mathbb{R}^{128\times4096}\), 8192 nonzeros, rank 127, nullity 3969. |
| EXP3 | 64×64 Shepp–Logan, \(k=3\) and \(k=5\) | \(k=3\): 3410×4096, 65,536 nonzeros, reference numerical rank 2727; \(k=5\): 13,898×4096, 163,840 nonzeros, full column rank 4096. |
| EXP4 | 5×5 phantom, \(k=1\) | Minimum-norm reconstruction; its difference from the true phantom belongs to the null space. |
| EXP5 | 5×5 phantom, \(k=2\), 0%, 1%, and 5% noise | Reproducible least-squares comparison between gradient descent and QR. |
| EXP6 | Exercise E5 | Reference eigenvalues of \(A^TA\): \((0,2,2,4)\); illustrates the gradient-descent step-size condition. |
| EXP7 | 5×5 phantom, \(k=1\) | Comparison of minimum-norm QR, gradient descent, Gauss–Seidel on \(AA^T\), and cyclic Kaczmarz. |

### EXP5 — robustness to noise

The experiment uses

\[
\varepsilon=\rho\,\|b\|_2\frac{z}{\|z\|_2},\qquad
z\sim\mathcal{N}(0,I),\qquad b_{\rm noisy}=b+\varepsilon.
\]

The seed is `20261216`. The same normalized random direction is used at all three noise levels and, within each level, both methods receive the same perturbed measurement vector. Since normalization fixes \(\|\varepsilon\|_2/\|b\|_2=\rho\), `rho` controls the total noise norm; it is not the independent standard deviation of each component after normalization.

| Noise \(\rho\) | \(\|\varepsilon\|/\|b\|\) | LS residual \(\|A\hat x-b_{noisy}\|\) | Relative image error | GD iterations | GD–QR distance |
|---:|---:|---:|---:|---:|---:|
| 0% | 0 | 2.0314×10⁻⁹ | 3.6897×10⁻¹⁰ | 931 | 9.7621×10⁻¹⁰ |
| 1% | 0.01 | 7.4045×10⁻² | 9.2488×10⁻³ | 931 | 9.7999×10⁻¹⁰ |
| 5% | 0.05 | 3.7022×10⁻¹ | 4.6244×10⁻² | 932 | 9.7543×10⁻¹⁰ |

Relative image error is \(\|\hat x-x_{true}\|_2/\|x_{true}\|_2\); it is not the measurement residual. The figure and text report are generated by `experiments/exp5_noise_robustness.py`:

![EXP5 results: robustness to relative noise](results/exp5_noise_robustness.png)

## Implemented methods

- `build_ray_matrix` and `build_sparse_ray_matrix`: dense and sparse projection matrices from discrete lines.
- `minimum_norm_solution_qr`: independent-row selection by modified Gram–Schmidt, factorization of \(A_{ind}^T=QR\), and a triangular solve for the minimum-norm solution.
- `least_squares_qr`: modified Gram–Schmidt QR on the columns of a full-column-rank matrix.
- `gradient_descent`: minimizes \(\frac12\|Ax-b\|_2^2\) using matrix-vector products and accepts dense and sparse matrices.
- `gauss_seidel_gram`: Gauss–Seidel on \((AA^T)y=b\), with \(x=A^Ty\), for the exact and consistent case studied.
- `kaczmarz`: cyclic projections onto the system equations (rows).
- `add_relative_gaussian_noise`: reproducible noise generation with a prescribed relative norm.

[`docs/math_en.md`](docs/math_en.md) contains the mathematical derivations. [`docs/m4_methods_pt.md`](docs/m4_methods_pt.md) and [`docs/m5_noise_pt.md`](docs/m5_noise_pt.md) record details of the corresponding milestones.

## Installation

The `pyproject.toml` requires stable Python 3.11 or newer. Python 3.12 is the reference version used in the reported validations.

### Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

If PowerShell blocks activation, call the environment executable directly: `\.venv\Scripts\python.exe -m pip install -e ".[dev]"`.

### Linux / macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Alternative using uv

```bash
uv python install 3.12
uv venv --python 3.12 .venv
# Linux/macOS:
source .venv/bin/activate
uv pip install -e ".[dev]"
```

## Reproduce the experiments and run the tests

From the repository root:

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

The integrated M1–M5 suite was validated by the student on Linux Mint and Windows. On Windows, using Python 3.12.10, `python -m pytest -q` returned `21 passed in 11.42s`. Experiments write reports and figures to `results/`.

## Limitations and correct interpretation

1. The measurement matrix uses discrete lines and 0/1 coefficients; it does not use physical ray-pixel intersection lengths or model the full physics of X-ray attenuation.
2. When \(A\) has a nontrivial null space, null-space components do not change the measurements. No method can infer those components without additional assumptions.
3. The minimum-norm solution is a mathematical selection criterion, not a guarantee of recovering the true image. Exercise E5 explicitly shows two distinct images with identical measurements.
4. With noisy data, the system is generally inconsistent and the objective is least squares. Measurement residual and relative error against a known phantom are different metrics.
5. Gauss–Seidel/Kaczmarz are compared only in the exact, consistent case defined by the project; they are not used as solvers for the inconsistent EXP5 measurements.
6. This project is an academic demonstration of a simplified algebraic model, not a diagnostic tool or clinical reconstruction.

## References, citation, and license

Complete references and page-level provenance are listed in [`docs/references.md`](docs/references.md). The software citation is provided in [`CITATION.cff`](CITATION.cff). The project is licensed under the MIT License; see [`LICENSE`](LICENSE).

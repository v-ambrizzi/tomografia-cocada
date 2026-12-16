# Tomografia algébrica — Trabalho de CoCADa

**Projeto acadêmico:** reconstrução de imagens a partir de projeções, modelada por sistemas lineares `Ax = b`.

Este repositório documenta uma implementação reproduzível dos conceitos de sistemas lineares, posto, núcleo, solução de norma mínima, mínimos quadrados e métodos iterativos estudados em Computação Científica e Análise de Dados (CoCADa, UFRJ).

> **Estado atual:** M3 em validação — phantom Shepp–Logan 64×64, matrizes esparsas e experimentos de projeção/posto. M1 e M2 permanecem cobertos pelos testes.

## Modelo

Cada pixel `(i, j)` pertence, para uma direção inteira `(p, q)`, ao raio identificado por

\[
c = q i - p j.
\]

Cada raio não vazio gera uma linha de `A`, com coeficiente 1 nos pixels pertencentes ao raio e 0 nos demais. A ordem das colunas é row-major: `(0,0), (0,1), ..., (N-1,N-1)`. Para `k >= 1`, `directions_for_order(k)` gera `(1,0)` e todos os pares coprimos com `|p| <= k` e `1 <= q <= k`.

## Ambiente

Requer Python 3.11 ou superior (versão estável). Em máquinas compartilhadas ou sistemas sem `ensurepip` no Python do sistema, pode-se usar `uv` sem privilégios de administrador:

```bash
uv python install 3.12
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

A instalação do projeto inclui NumPy, SciPy (matrizes esparsas), scikit-image (phantom Shepp–Logan) e Matplotlib (figuras). Pytest é dependência de desenvolvimento.

## Executar os experimentos

```bash
python experiments/exp1_e5.py
python experiments/exp_m2_phantom_5x5.py
python experiments/exp2_axis_projections.py
python experiments/exp3_shepp_logan_projections.py
python -m pytest -q
```

- **EXP1:** exemplo 2×2 do exercício E5: `rank(A) = 3`, núcleo gerado por `(1, -1, -1, 1)` e solução de norma mínima `(1.5, 3.5, 2.5, 4.5)`.
- **M2:** phantom binário 5×5 do Caderno CoCADa (p. 18), com projeções para `k=1` e `k=2`. As matrizes têm dimensões `(28,25)` e `(80,25)`, com postos 21 e 25.
- **EXP2:** grade 64×64 com raios horizontais e verticais. As 128 medições têm uma dependência linear, portanto o posto é `2N−1 = 127`. Um padrão alternado 2×2 pertence ao núcleo e é invisível às projeções.
- **EXP3:** phantom Shepp–Logan 64×64, obtido de scikit-image e redimensionado com antialiasing. Para `k=3`, `A` tem dimensão `(3410,4096)`, 65.536 elementos não nulos, posto real de referência 2727 e nulidade 1369. Para `k=5`, `A` tem dimensão `(13898,4096)`, 163.840 elementos não nulos e posto-coluna completo 4096.

A rotina `rank_lower_bound_mod2` calcula o posto sobre o corpo finito GF(2). Esse valor é um limite inferior para o posto real: no caso `k=5`, alcançar 4096 prova posto-coluna completo; no caso `k=3`, o limite inferior 2727 coincide com o posto numérico de referência previamente medido, mas não é, isoladamente, uma prova de que o posto real não seja maior.

Os experimentos salvam seus relatórios `.txt` e figuras `.png` em `results/`. A reconstrução dos phantoms e os solucionadores numéricos ainda serão desenvolvidos no M4.

## Estrutura

- `src/tomo/`: construção própria das matrizes de raios, geração de imagens e diagnóstico de posto módulo 2.
- `tests/`: testes de referência do E5, phantom 5×5 e tabela N=64.
- `experiments/`: scripts reproduzíveis EXP1, EXP2 e EXP3, além da validação intermediária do M2.
- `results/`: relatórios e figuras gerados pelos experimentos.
- `docs/context/`: especificação acadêmica e histórico de decisões.

## Escopo e limitações

O projeto segue a especificação acadêmica registrada em `docs/context/`. A geometria usa retas discretas com coeficientes 0/1, não raios físicos com comprimentos de interseção. SciPy é usado para armazenar `A` esparsamente; a regra que determina a quais raios cada pixel pertence continua implementada no projeto. O posto módulo 2 é um limite inferior do posto real. A reconstrução ainda não é realizada nesta etapa; os métodos serão implementados no M4. Os resultados não são reconstruções clínicas nem garantem recuperar a imagem verdadeira.

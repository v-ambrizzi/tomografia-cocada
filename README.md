# Tomografia algébrica — Trabalho de CoCADa

**Projeto acadêmico:** reconstrução de imagens a partir de projeções, modelada por sistemas lineares `Ax = b`.

Este repositório documenta uma implementação reproduzível dos conceitos de sistemas lineares, posto, núcleo, solução de norma mínima, mínimos quadrados e métodos iterativos estudados em Computação Científica e Análise de Dados (CoCADa, UFRJ).

> **Estado atual:** M2 — phantom 5×5 do Caderno CoCADa e projeções nas famílias de direções `k=1` e `k=2`. M1 (matriz de raios e referência E5) permanece coberto pelos testes.

## Modelo

Cada pixel `(i, j)` pertence, para uma direção inteira `(p, q)`, ao raio identificado por

\[
c = q i - p j.
\]

Cada raio não vazio gera uma linha de `A`, com coeficiente 1 nos pixels pertencentes ao raio e 0 nos demais. A ordem das colunas é row-major: `(0,0), (0,1), ..., (N-1,N-1)`.

Para um inteiro `k >= 1`, o conjunto de direções contém `(1,0)` e todos os pares coprimos `(p,q)` com `|p| <= k` e `1 <= q <= k`. Assim, `k=1` contém quatro direções e `k=2` contém oito.

## Ambiente

Requer Python 3.11 ou superior (versão estável). Em uma máquina com `venv` e `pip` disponíveis:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

Em máquinas compartilhadas ou sistemas sem `ensurepip` no Python fornecido pelo sistema, pode-se usar `uv` sem privilégios de administrador. Depois de instalar o `uv` no diretório do usuário:

```bash
uv python install 3.12
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

## Executar os experimentos

```bash
python experiments/exp1_e5.py
python experiments/exp_m2_phantom_5x5.py
python -m pytest
```

O EXP1 reproduz o exemplo 2×2 do exercício E5: `rank(A) = 3`, núcleo gerado por `(1, -1, -1, 1)` e solução de norma mínima `(1.5, 3.5, 2.5, 4.5)`.

O experimento do M2 usa o phantom binário 5×5 transcrito do Caderno CoCADa (p. 18) e calcula `b = A @ x_true` para `k=1` e `k=2`. As matrizes resultantes têm dimensões `(28, 25)` e `(80, 25)` e postos 21 e 25, respectivamente. Os postos são conferidos nos testes com NumPy como oráculo numérico; a implementação de `A` permanece própria.

## Estrutura

- `src/tomo/`: construção das direções e matrizes e imagens sintéticas.
- `tests/`: testes de referência do E5 e do phantom 5×5.
- `experiments/`: scripts reproduzíveis dos experimentos definidos.
- `results/`: resultados selecionados e reproduzíveis.
- `docs/context/`: especificação acadêmica e histórico de decisões.

## Escopo e limitações

O projeto segue a especificação acadêmica registrada em `docs/context/`. Bibliotecas numéricas são usadas como oráculos nos testes quando indicado; a implementação dos métodos centrais permanece própria. A etapa M2 calcula projeções, não reconstrói ainda a imagem: os métodos de reconstrução serão implementados no M4. Os resultados são demonstrações do modelo algébrico simplificado, não reconstruções clínicas nem garantia de recuperação da imagem verdadeira.

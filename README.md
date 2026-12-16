# Tomografia algébrica — Trabalho de CoCADa

**Projeto acadêmico:** reconstrução de imagens a partir de projeções, modelada por sistemas lineares `Ax = b`.

Este repositório documenta uma implementação reproduzível dos conceitos de sistemas lineares, posto, núcleo, solução de norma mínima, mínimos quadrados e métodos iterativos estudados em Computação Científica e Análise de Dados (CoCADa, UFRJ).

> **Estado atual:** marco M1 — matriz de raios discretos e referência do exercício E5 (grade 2×2).

## Modelo

Cada pixel `(i, j)` pertence, para uma direção inteira `(p, q)`, ao raio identificado por

\[
c = q i - p j.
\]

Cada raio não vazio gera uma linha de `A`, com coeficiente 1 nos pixels pertencentes ao raio e 0 nos demais. A ordem das colunas é row-major: `(0,0), (0,1), ..., (N-1,N-1)`.

## Configuração

Requer Python 3.11 ou superior (versão estável).

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
```

## Executar o marco M1

```bash
python experiments/exp1_e5.py
pytest
```

O teste de referência verifica a matriz horizontal/vertical do exemplo 2×2, `rank(A) = 3`, o vetor do núcleo `(1, -1, -1, 1)` e a solução de norma mínima `(1.5, 3.5, 2.5, 4.5)`. A condição de norma mínima é verificada pela ortogonalidade da solução ao núcleo, sem antecipar a implementação do solucionador QR, prevista para M4.

## Estrutura prevista

- `src/tomo/`: implementação própria dos algoritmos do projeto.
- `tests/`: testes com os valores de referência já definidos no contexto.
- `experiments/`: scripts reproduzíveis dos experimentos previamente especificados.
- `docs/`: desenvolvimento matemático, referências e histórico de decisões.
- `results/`: resultados gerados e selecionados para documentação.

## Escopo

O projeto segue a especificação acadêmica registrada em `docs/context/`. Bibliotecas numéricas são usadas como oráculos nos testes quando indicado; a implementação dos métodos centrais permanece própria. Os resultados são demonstrações do modelo algébrico simplificado, não reconstruções clínicas nem garantia de recuperação da imagem verdadeira.

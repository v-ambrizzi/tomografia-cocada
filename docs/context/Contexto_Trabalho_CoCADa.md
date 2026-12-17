# Documento de contexto — Trabalho final de CoCADa
## Tema: Tomografia — reconstruir uma imagem a partir de projeções (Partes 1 e 3)

**Arquivo:** `Contexto_Trabalho_CoCADa - GPT (21).md`  |  **Versão:** 21  |  **Data:** 17 dez. 2026 (horário de Brasília)
**Disciplina:** Computação Científica e Análise de Dados (CoCADa; código ICP248 no SIGA), UFRJ
**Entregável acadêmico:** vídeo de 15 a 20 minutos (alvo ~19 min), com referências
**Entregável paralelo:** artefato de portfólio profissional, documentado, reproduzível e referenciável
**Prazo original:** 23h59 de 16 dez. 2026 (já transcorrido em 17 dez. 2026; o estudante ainda não informou nesta conversa se o vídeo foi entregue).
**Estado do projeto:** decisões de tema, modelagem, raios, escopo, ferramentas, organização e divisão de trabalho permanecem fechadas. M0–M5 foram validados pelo estudante. M5 foi novamente executado em Windows com Python 3.12.10: `21 passed in 11.42s`; EXP5 foi executado e gerou relatório/figura. No estado local informado, apenas `results/exp5_noise_robustness.png` e `results/exp5_noise_robustness.txt` aparecem modificados; devem ser preservados e não misturados automaticamente ao commit M6. O repositório público `main` foi consultado em 17 dez. 2026: a página mostra 21 commits, e o `pyproject.toml` publicado declara as dependências NumPy, SciPy, scikit-image e Matplotlib com versões fixadas. M6 foi preparado nesta atualização (README bilíngue, deduções PT/EN, referências, CITATION.cff e GitHub Actions), mas ainda precisa ser aplicado à cópia local, revisado e validado após integração. M7/entrega do vídeo não foram confirmados nesta conversa.

---

## 0. Instruções para a IA que receber este documento

1. Leia o documento inteiro antes de responder. Ele é a especificação atual do tema.
2. **Tema, modelo, regra dos raios, escopo, linguagem, idioma, arquitetura geral, orçamento do vídeo e divisão de implementação estão decididos (seção 10).** Respeite-os. A divisão da seção 10.3 foi aprovada; não a reabra. Continue pelo próximo marco pendente da seção 10.4.
3. O estudante quer **profundidade matemática** e clareza da ligação com o conteúdo de CoCADa. O núcleo é a modelagem `Ax = b`, o espaço nulo, a solução de norma mínima (via QR), mínimos quadrados e os métodos iterativos/gradiente descendente com análise de convergência por autovalores.
4. Distinga sempre três categorias: **(a)** o que está explicitamente nos materiais da disciplina, **(b)** extensões que exigem estudo adicional e **(c)** fatos que ainda precisam ser verificados. A seção 3 traz a proveniência; as seções 4 e 8 marcam as extensões com **[EXTERNO]**.
5. **Não afirme** que o método "recupera a imagem verdadeira". Com poucos raios o sistema tem infinitas soluções, e a solução de norma mínima é uma escolha (um critério), não uma recuperação. Veja a seção 7.
6. O estudante **não quer centrar o trabalho na Parte 2** (PCA, clusterização, K-means). SVD/pseudoinversa podem aparecer, no máximo, como observação.
7. Mantenha a intenção de portfólio: tudo deve poder ser verificado, reproduzido e documentado.
8. **Disciplina de escopo (regra do estudante, prioritária):** atenha-se **estritamente** ao que o estudante determinou neste documento. Não proponha casos de teste, verificações, experimentos, demonstrações ou extensões novas, nem amplie o escopo. A profundidade matemática é a do **Caderno CoCADa (Juliana)**, que reflete como o professor apresentou o conteúdo; o livro de Pereira e Paixão tem nível mais alto e **não** deve servir de pretexto para aumentar o escopo (usá-lo apenas para a seção 1.1.5 e o exercício E5). Fontes externas só no estritamente necessário. Se algo não está especificado aqui, não o invente: omita ou pergunte. Detalhes do prazo na seção 10.5.
9. **Este documento é autossuficiente.** Em uma conversa nova, o estudante anexa este arquivo e os materiais de referência (Caderno CoCADa, livro de Pereira e Paixão, Apostila do Marcello e Sugestões de Temas, em PDF). A IA deve ler este documento por inteiro, resumir em poucas linhas o estado atual e continuar pelo próximo marco pendente (seção 10.4), sem reabrir decisões já tomadas. A cada nova resposta, gerar a versão seguinte do contexto e do histórico, identificadas como `GPT (n)` e com os contadores incrementados. A versão de contexto vigente é GPT (21) e a de histórico é GPT (11); as próximas atualizações devem avançar para GPT (22) e GPT (12).

---

## 1. Contexto acadêmico e restrições

### 1.1. O trabalho
O trabalho final consiste em desenvolver uma aplicação, apresentação ou vídeo que demonstre uma aplicação possível de qualquer assunto da disciplina. A intenção é promover troca entre alunos: um colega, **apenas com o que foi visto em CoCADa**, deve reconhecer como o projeto articula algum conteúdo da matéria para atingir seu objetivo. O vídeo será avaliado, e deve conter detalhes aprofundados da carga matemática e da relação do artefato com o conteúdo da disciplina.

### 1.2. Partes da disciplina (segundo o estudante)
- **Parte 1:** mínimos quadrados e regressão/ajuste de curvas.
- **Parte 2:** análise de componentes principais, clusterização e k-means (**o estudante quer evitar**, pois a maioria dos trabalhos da turma já foi nessa linha).
- **Parte 3:** sistemas dinâmicos, EDOs, gradiente descendente e back-propagation.

### 1.3. Ementa oficial (SIGA/UFRJ, consultada em 15 dez. 2026)
Sistemas lineares: modelagem, métodos diretos (fatoração LU e QR), métodos iterativos (Gauss-Jacobi, Gauss-Seidel). Ajuste de curvas: modelagem, mínimos quadrados, splines. SVD e autovalores: sistemas lineares dinâmicos, método da potência, algoritmo QR, aplicações (redução de dimensão, **pseudoinversa**). Sistemas não lineares: modelagem, método de Newton, gradiente descendente.
Fonte: https://www.siga.ufrj.br/sira/repositorio-curriculo/disciplinas/EB969EC3-0A2A-0890-4824-AA596BC30556.html
Bibliografia básica da ementa: Burden & Faires; Holmes; Chapra; Trefethen & Bau; Solomon (*Numerical Algorithms*); Boyd & Vandenberghe (*Introduction to Applied Linear Algebra*); Coutinho (notas de Cálculo Numérico).

---

## 2. Decisão de tema

### 2.1. Por que tomografia
Foram discutidas seis candidatas (tomografia; equação do calor/placa de temperaturas; ranking do Brasileirão por mínimos quadrados; micrograd com análise de convergência; dinâmica populacional por faixas etárias; ajuste de curvas com splines). O estudante escolheu **tomografia**: aparece de forma explícita no livro da disciplina (seção 1.1.5 e exercício E5), no caderno de aula (problema da tomografia e norma mínima), e na lista de sugestões do professor ("corpo fantasma na tomografia (núcleo)"). Cobre as **Partes 1 e 3** em um único artefato, com narrativa visual forte.

### 2.2. A tese em uma frase
> Reconstruir uma imagem a partir de somas ao longo de raios é resolver um sistema linear `Ax = b` com **mais incógnitas que equações**; o sistema tem infinitas soluções (o espaço nulo são os "corpos fantasmas"); escolhemos a de **norma mínima**, que calculamos por **QR** (Parte 1) ou por **métodos iterativos/gradiente descendente** (Parte 3), cuja convergência é governada pelos **autovalores** da matriz de iteração.

### 2.3. Pergunta central possível
**"Quando as medições de raios não bastam para determinar a imagem, o que a matemática de CoCADa nos permite afirmar sobre a imagem reconstruída, como calculá-la com eficiência e quais são os limites dessa reconstrução?"**

---

## 3. Onde o tema aparece nos materiais da disciplina (proveniência)

> Observação: o caderno é manuscrito (escaneado). As citações ao caderno e a página do E5 foram **conferidas pelo estudante**. As referências externas (11.2) serão conferidas ao final. A equivalência Gauss-Seidel ≡ Kaczmarz será **derivada** no trabalho (acordado).

| Fonte | Onde | O que contém |
|---|---|---|
| Livro *Computação Científica e Análise de Dados* (Pereira & Paixão, 14 out. 2026) | Seção **1.1.5 Tomografia** (p. impressa 11–12) e Figura F7 | Modelo 2D simplificado: corpo como grade 2×2, feixes horizontais e verticais, cada equação é combinação linear das densidades `xᵢ` com coeficientes 0 ou 1; sistema `Ax = b` com `A` de zeros e uns. |
| Mesmo livro | **Exercício E5** (p. impressa 78, conferida pelo estudante) | Grade 2×2, matriz `A ∈ R^{4×4}` (ordem `h₁,h₂,v₁,v₂`), determinante, falha da LU sem pivoteamento para `b = (5,7,4,8)`, dependência linear das linhas pela relação "massa total horizontal = massa total vertical", `rank(A)`, e como um feixe diagonal (`x₁+x₄`) restabelece a unicidade. |
| Caderno CoCADa (Juliana) | **p. 18** | "Problema da tomografia": boneco em grade 5×5, imagem binária, raios horizontais/verticais/diagonais; muitas variáveis, poucas equações, infinitas soluções; busca da "melhor solução" = a de `‖x‖` mínimo (exemplo de duas soluções com a mesma soma por linha, uma delas com valores como −300 e 302). |
| Caderno | **p. 19–20** | Dedução da solução de norma mínima: `Aᵀ = QR` (aqui chamada `M = RᵀQᵀ`), `argmin ‖x‖²` s.t. `Mx = b`, resultado `x = Q(Rᵀ)⁻¹b`; "solução de norma mínima" vs "solução de mínimos quadrados". |
| Caderno | **p. 20–21** | Exemplo `M = [[1,1,0],[0,0,1]]`, `b = (2,1)`: solução de norma mínima `(1,1,1)`; atalho `x = Mᵀb` só vale com linhas ortonormais (aqui daria `(2,2,1)`, que **não** é mínima). Também a dedução de que `P = QQᵀ` projeta. |
| Caderno | **p. 5–8, 11–13** | Equação normal `AᵀAx̃ = Aᵀb`, projeção ortogonal, Gram-Schmidt, `A = QR`, `Rx = Qᵀb`, unicidade (R inversível se colunas LI), complexidade. |
| Caderno | **p. 12** | Quebra do Gram-Schmidt quando os vetores de entrada **não** são LI (relevante: os raios de tomografia costumam ser linearmente dependentes). |
| Caderno | **p. 37–43, 50** | Métodos iterativos: ponto fixo `x^{k+1} = Mx^k + C`, erro `e^k = M^k e^0`, condição `|autovalores de M| < 1`, Gauss-Jacobi, Gauss-Seidel, matrizes esparsas. |
| Caderno | **p. 45–48** | Gradiente descendente `x^{k+1} = x^k − α∇f(x^k)`, caso quadrático `∇f(u) = Hu + g`, matriz de iteração `M = I − αH`, autovalores `1 − αλᵢ`, regra de convergência, e o **caso `|μᵢ| = 1`** (se `μ = 1`: converge se existe ponto crítico). |
| Apostila (Marcello, abr. 2026) | **Cap. 4** (4.1 convergência, 4.2–4.3 Jacobi/Seidel, 4.4 matriz definida positiva) | Reforço teórico dos métodos iterativos. (A apostila foi lida só no nível de índice e abertura; conferir o conteúdo antes de citar resultados.) |
| *Sugestões de Temas* (professor) | Itens 5(b), 7(f), 85 | "Corpo fantasma na tomografia (núcleo)", "Tomografia" em sistemas lineares, "Reconstituição de imagens (tomografia)". |

---

## 4. Modelo matemático

### 4.1. Discretização e variáveis
A imagem (corte do corpo) é uma grade `N × N` de pixels. Ordenando os pixels (por linhas, por exemplo), obtemos o vetor de incógnitas
$$x \in \mathbb{R}^n,\quad n = N^2,$$
em que `xⱼ` é a densidade do pixel `j`. As `m` medições formam o vetor `b ∈ R^m`.

### 4.2. Matriz de medição
Cada raio `i` produz uma medição que é uma soma ponderada das densidades dos pixels que ele atravessa:
$$b_i = \sum_{j=1}^{n} A_{ij}\,x_j \quad\Longleftrightarrow\quad Ax = b,\qquad A \in \mathbb{R}^{m\times n}.$$

- **Versão do livro (simplificada):** `Aᵢⱼ ∈ {0, 1}` (o pixel contribui ou não). É a versão que a disciplina usa.
- **Versão geométrica (opcional):** `Aᵢⱼ` = comprimento da interseção do raio `i` com o pixel `j` (ou outra ponderação). **[EXTERNO]** É uma escolha de modelagem a justificar.
- **[EXTERNO]** Física: em raios X reais, a medição é o logaritmo da atenuação da intensidade (lei de Beer-Lambert), que torna a medição uma integral de linha da densidade de atenuação. O livro simplifica para somas. O trabalho pode mencionar isso como contexto sem desenvolvê-lo.
- Cada linha de `A` tem poucos elementos não nulos (cerca de `N` de `N²`): **`A` é esparsa**.

### 4.3. Exemplo 2×2 do livro (exercício E5), com números verificados
Pixels `x = (x₁,x₂,x₃,x₄)`, com `x₁,x₂` na linha superior. Raios: `h₁ = x₁+x₂`, `h₂ = x₃+x₄`, `v₁ = x₁+x₃`, `v₂ = x₂+x₄`.
$$A=\begin{bmatrix}1&1&0&0\\0&0&1&1\\1&0&1&0\\0&1&0&1\end{bmatrix},\qquad b=\begin{bmatrix}5\\7\\4\\8\end{bmatrix}.$$

Fatos (conferidos numericamente em uma checagem independente):
- `det(A) = 0` e `rank(A) = 3`. As linhas satisfazem `h₁ + h₂ = v₁ + v₂` (massa total medida pelos dois conjuntos de feixes). É a dependência linear pedida no E5.
- O núcleo `N(A)` tem dimensão 1 e é gerado por `n = (1, −1, −1, 1)`. É o **padrão "tabuleiro"**: uma alteração invisível a todos os raios.
- Para este `b` o sistema é consistente (`5+7 = 4+8 = 12`) e as soluções são `x = (1.5, 3.5, 2.5, 4.5) + t·(1,−1,−1,1)`, com `t ∈ R`.
- A solução de **norma mínima** é `t = 0`: `x_min = (1.5, 3.5, 2.5, 4.5)`.
- Se a imagem verdadeira fosse `x_true = (2, 3, 2, 5)`, ela gera exatamente o mesmo `b` e vale `x_true = x_min + 0.5·n`. **Ou seja: a imagem verdadeira e a de norma mínima são indistinguíveis pelas medições, e a de norma mínima não é a verdadeira.** Esse é o ponto didático central.
- Adicionando o raio diagonal `x₁ + x₄`, o posto passa a 4 (porque `n·(1,0,0,1) = 2 ≠ 0`) e a solução fica única. Nesse caso, com `b` consistente, o sistema sobredeterminado recupera `x_true`.

### 4.4. Regra dos raios (0/1) — retas discretas

**Regra confirmada.** Os pixels são indexados por `(i, j)` com `i, j ∈ {0,…,N−1}`. Uma **direção** é um par de inteiros coprimos `(p, q)` com `q ≥ 0` (e `p = 1` se `q = 0`). Para a direção `(p, q)`, o pixel `(i, j)` pertence ao raio de índice
$$c = q\,i - p\,j .$$
Cada raio é o conjunto de pixels com o mesmo `c`; cada raio com pelo menos um pixel gera **uma linha** de `A`, com coeficiente 1 nos pixels do raio e 0 nos demais. Assim `A ∈ {0,1}^{m×n}`, cada pixel entra em exatamente um raio por direção, e `A` é esparsa.

- A regra usa **apenas aritmética inteira**: não há arredondamento nem empates. (Em uma discretização por ângulos reais com `floor(s + 1/2)`, empates em múltiplos de 90° dependem do erro de ponto flutuante de `sin` e `cos`; uma reprodução mostrou que isso altera o número de linhas e o posto. A regra inteira evita esse problema.)
- Reproduz exatamente os raios horizontais `(0,1)`, verticais `(1,0)` e diagonais `(1,1)`, `(−1,1)` do caderno (p. 18) e do livro (exercício E5), e gera outras inclinações com a mesma regra.
- **Limitação a declarar:** em inclinações altas, um raio toca pixels espaçados, o que se afasta da geometria real de um feixe. O modelo é uma discretização algébrica, não física.
- Notação: `k` denota o conjunto de todas as direções coprimas com `|p| ≤ k` e `0 ≤ q ≤ k`. Então `k=1` são 4 direções (horizontal, vertical e as duas diagonais), `k=2` são 8, `k=3` são 16, `k=4` são 24, `k=5` são 40.

**Resultados medidos** (calculados numericamente; servem de valores de referência para os testes do projeto, que não devem acrescentar outros casos):

| Grade | Direções | `m` (raios) | `n` | posto | núcleo | observações |
|---|---|---|---|---|---|---|
| N=2 | `(0,1),(1,0)` (como no E5) | 4 | 4 | 3 | 1 | coincide com o exercício E5 |
| N=2 | `k=1` | 10 | 4 | 4 | 0 | `cond⁺(AᵀA) ≈ 2,3` |
| N=5 | `k=1` | 28 | 25 | 21 | 4 | |
| N=5 | `k=2` | 80 | 25 | 25 | 0 | |
| N=64 | `k=1` | 382 | 4096 | 375 | 3721 | |
| N=64 | `k=2` | 1142 | 4096 | 1071 | 3025 | |
| N=64 | `k=3` | 3410 | 4096 | 2727 | 1369 | `cond⁺(AᵀA) ≈ 5,9·10⁶` |
| N=64 | `k=4` | 6418 | 4096 | 3927 | 169 | `cond⁺(AᵀA) ≈ 8,6·10⁶` |
| N=64 | `k=5` | 13898 | 4096 | **4096** | 0 | `cond(AᵀA) ≈ 3,9·10³` |

**Padrão observado (conjectura a demonstrar).** Seja `s = Σ|pᵢ| = Σqᵢ` sobre as direções usadas (iguais por simetria). Em todos os casos acima com `s < N`, a dimensão do núcleo é `(N − s)²` e o posto é `N² − (N−s)²`; para `s ≥ N` o posto é completo. Exemplos: `N=64`, `k=1` (`s=3`): núcleo `61² = 3721`; `k=2` (`s=9`): `55²`; `k=3` (`s=27`): `37²`; `k=4` (`s=51`): `13²`; `k=5` (`s=111 ≥ 64`): 0. Isso explica o `rank = 6N−9` com quatro direções (`N² − (N−3)²`). Compatível com o **critério de Katz** da transformada de Mojette **[EXTERNO, a verificar]**: unicidade se `Σ|pᵢ| ≥ N` ou `Σqᵢ ≥ N`.

**Como o posto foi certificado.** Posto numérico por autovalores de `AᵀA` (tolerância relativa `10⁻⁹`) e, de forma exata, o posto de `A` módulo 2 (eliminação em `GF(2)`), que é um **limite inferior** para o posto real: se atinge `n`, existe um menor de ordem `n` com determinante ímpar, logo não nulo, e há posto-coluna completo sobre `R`. Um posto modular menor que `n` **não** determina sozinho o posto real. No caso `N=64`, `k=5`, o `GF(2)` atingiu 4096.

**Posto completo não é estabilidade.** Em `N=64`, `k=3` e `k=4` a parte positiva do espectro de `AᵀA` tem número de condição ~10⁷; só em `k=5` o sistema é bem condicionado (~4·10³). Isso deve ser medido e mostrado (relaciona-se com a taxa do gradiente descendente).

**Os fantasmas.** Os vetores do núcleo são imagens (padrões de tabuleiro e suas generalizações) com soma nula em todos os raios; devem ser exibidos como imagens.

### 4.5. Existência e unicidade
- `m < n` ou `rank(A) < n`: se consistente, **infinitas soluções** (`x_p + N(A)`).
- `rank(A) = n`: a solução, se existe, é única.
- `rank(A) < m` (raios redundantes, como no E5): o sistema só é consistente se `b` respeitar as relações entre as linhas. **Com ruído, isso quase nunca ocorre** (por exemplo, `h₁ + h₂ ≠ v₁ + v₂`). Daí a necessidade de mínimos quadrados (4.8).

### 4.6. Critério de escolha: norma mínima
Entre as infinitas soluções, escolhe-se
$$\boxed{\;x_{\min} = \underset{x}{\operatorname{argmin}}\ \|x\|_2^2 \quad\text{s.a.}\quad Ax = b\;}$$
(caderno, p. 18–20). **Esse critério é uma hipótese a priori** (prefere imagens de "pouca energia", sem valores extremos), não uma verdade sobre o objeto.

### 4.7. Cálculo por QR (Parte 1)
Suponha `A ∈ R^{m×n}` larga e com **linhas LI** (`rank(A) = m`). Fatore `Aᵀ = QR`, com `Q ∈ R^{n×m}` de colunas ortonormais e `R ∈ R^{m×m}` triangular superior e inversível. Então `A = RᵀQᵀ` e:
1. `Ax = b ⟺ RᵀQᵀx = b ⟺ Qᵀx = (Rᵀ)⁻¹b =: v`, onde `v` é obtido resolvendo `Rᵀv = b` (substituição direta, sistema triangular inferior).
2. Qualquer solução se decompõe como `x = Qv + z` com `z` ortogonal às colunas de `Q`. Pela ortonormalidade, `‖x‖² = ‖v‖² + ‖z‖²`, mínimo em `z = 0`.
3. Logo
$$\boxed{x_{\min} = Q\,(R^{T})^{-1}\,b = Qv,}$$
que coincide com `x_min = Aᵀ(AAᵀ)⁻¹b`. O passo 2 (decomposição ortogonal) é o argumento geométrico: `x_min` é a única solução que pertence ao espaço gerado pelas linhas de `A` (espaço-linha), ortogonal ao núcleo. Essa formulação via espaço-linha/núcleo é **[EXTERNO/complementar]** em relação ao caderno, que faz a dedução pelo `argmin`.

**Cuidado com a hipótese (ponto técnico importante):** em tomografia, as linhas de `A` costumam ser **linearmente dependentes** (como no E5). O Gram-Schmidt clássico da disciplina assume vetores LI (caderno p. 12). Opções conceituais: (i) remover raios redundantes, caso em que `x_min` é o mesmo, se o sistema for consistente; (ii) tratar a redundância explicitamente (QR com pivoteamento ou pseudoinversa, **[EXTERNO]**). Decisão: a dedução por QR de `Aᵀ` usa um **subconjunto de linhas linearmente independentes** no caso exato e consistente (por exemplo, retirar uma equação redundante do E5). **Não** se removem linhas redundantes do conjunto usado em mínimos quadrados com ruído, pois isso altera o peso relativo das observações; para o sistema completo com ruído usa-se gradiente descendente. QR com pivoteamento/pseudoinversa fica fora do núcleo obrigatório.

### 4.8. Dados com ruído: mínimos quadrados (Parte 1)
Modelo realista: `b = Ax_true + ε`. Se `b` não está no espaço-coluna de `A`, não há solução exata. Minimiza-se
$$E(x) = \|Ax - b\|_2^2 \quad\Rightarrow\quad A^TA\,x = A^Tb\ \ \text{(equação normal; caderno p. 5, 7)}.$$
Como `A` tem núcleo, `AᵀA` é **singular** (tem autovalor 0) e a equação normal também tem infinitas soluções. Entre elas, escolhe-se a de norma mínima (a mesma `x_min` quando `b` é consistente). Essa combinação "mínimos quadrados + norma mínima" é a **pseudoinversa** `x = A⁺b` (tópico da ementa; sua construção via SVD é **[EXTERNO]** e entra no máximo como observação).
**Alerta:** ajustar exatamente dados ruidosos (norma mínima com `b` inconsistente tornado consistente) pode amplificar o ruído. Veja 7 e 8.

### 4.9. Métodos iterativos e gradiente descendente (Parte 3)
Motivação: `A` é grande e **esparsa**. Fatorar (QR denso) custa memória e tempo; iterar com produtos matriz-vetor aproveita a esparsidade (compare com a motivação "código compacto que não usa muita memória", caderno p. 38). Os custos exatos são a **medir/derivar**, não a presumir.

**(a) Gradiente descendente sobre `E(x)`.** Com `E(x) = ½‖Ax−b‖²`, temos `∇E(x) = Aᵀ(Ax − b) = Hx + g`, `H = AᵀA`, `g = −Aᵀb` (forma `∇f(u) = Hu + g` do caderno, p. 47). *Nota de convenção:* com `E = ‖Ax−b‖²` (sem o ½) aparece `H = 2AᵀA`; escolha uma convenção e mantenha-a.
$$x^{k+1} = (I - \alpha H)\,x^k + \alpha A^Tb,\qquad M = I - \alpha H,\quad \mu_i = 1 - \alpha\lambda_i,$$
com `λᵢ ≥ 0` os autovalores de `H` (simétrica semidefinida positiva).
- **Convergência dos componentes não nulos:** `|1 − αλᵢ| < 1 ⟺ 0 < α < 2/λ_max` (caderno p. 48).
- **Caso `|μ| = 1` do caderno:** os autovalores `λ = 0` (direções do núcleo) dão `μ = 1`. O caderno afirma que, nesse caso, a convergência depende de `g` e que há convergência se existe ponto crítico, o que aqui é verdade (a equação normal sempre tem solução).
- **Resultado a demonstrar:** os componentes do erro na direção do núcleo **não mudam** a cada passo (multiplicados por 1). Portanto
$$\lim_{k\to\infty} x^k = x_{\min} + P_{N(A)}\,x^0,$$
onde `P_{N(A)}` é a projeção ortogonal no núcleo. **Começando em `x⁰ = 0`, o limite é exatamente a solução de norma mínima.** Isso liga a Parte 3 (gradiente descendente, autovalores de `M`) à Parte 1 (norma mínima). Confirmado numericamente no exemplo 2×2 do E5.
- **Taxa:** governada por `max |1 − αλᵢ|` entre os `λᵢ > 0`; o pior caso é `λ_min⁺` (menor autovalor positivo). Quanto menor ele for em relação a `λ_max`, mais lenta a convergência (número de condição efetivo).
- (No exemplo 2×2, os autovalores de `AAᵀ`, que coincidem com os positivos de `AᵀA`, são `0, 2, 2, 4`.)

**(b) Gauss-Jacobi / Gauss-Seidel.** Esses métodos pedem sistema **quadrado** com diagonal não nula. Candidatos: `AAᵀ y = b` com `x = Aᵀy` (que fornece `x` na forma de espaço-linha, ou seja, de norma mínima), e as equações normais `AᵀAx = Aᵀb`. Pontos a estudar:
- No caso **exato e consistente**, Gauss-Seidel aplicado a `AAᵀy = b`, com `x = Aᵀy`, produz as mesmas atualizações de projeção por linha do método de Kaczmarz / ART. **[EXTERNO/complementar]** A equivalência será **derivada passo a passo**, nas hipóteses efetivamente usadas. Ela **não** autoriza usar Gauss-Seidel como solver de mínimos quadrados para `b` inconsistente por ruído: nesse caso `AAᵀy = b` pode não ter solução e a iteração pode não convergir ao minimizador. Para o caso ruidoso o método é o gradiente descendente sobre `½‖Ax−b‖²`, com `lstsq` apenas como oráculo de teste.
- A convergência para matrizes definidas positivas é tema da apostila (cap. 4.4). Quando `AAᵀ` é só semidefinida (raios redundantes), a garantia usual não se aplica diretamente: usar Gauss-Seidel só após estabelecer as hipóteses, ou tratar o caso como investigação experimental.
- Jacobi: `(AᵀA)ᵢᵢ` é o número de raios que passam pelo pixel `i` (no modelo 0/1), logo é positivo; a convergência exige análise do raio espectral da matriz de iteração (`|autovalores de M| < 1`, caderno p. 38/42).

**(c) Comparações conceituais (a medir):** método direto (QR) vs. Gauss-Seidel/Kaczmarz vs. gradiente descendente, em precisão, custo por iteração, número de iterações até uma tolerância, memória e sensibilidade ao ruído.

### 4.10. Mapa conteúdo da disciplina → papel no tema

| Conteúdo (parte) | Papel no tema |
|---|---|
| Sistemas lineares, combinação linear (P1) | Cada raio é uma equação; a medição é uma combinação linear das densidades. |
| Posto, independência linear, determinante (P1) | `det(A) = 0`, `rank(A) = 2N−1`, raios redundantes, efeito do raio diagonal (E5). |
| Existência/unicidade, infinitas soluções (P1) | Núcleo = fantasmas; `x_p + N(A)`. |
| Norma e distância (P1) | Critério `‖x‖` mínimo; erro `‖Ax−b‖`. |
| Mínimos quadrados, equação normal, projeção (P1) | Dados com ruído; geometria da melhor aproximação. |
| Gram-Schmidt e QR (P1) | `Aᵀ = QR`, `x_min = Q(Rᵀ)⁻¹b`; limite quando as linhas não são LI. |
| Métodos iterativos, ponto fixo, Jacobi/Seidel (P3) | Resolver o sistema esparso sem fatorar; `e^k = M^k e⁰`. |
| Autovalores e convergência `|μ| < 1` (P3) | Condição de convergência e taxa. |
| Gradiente descendente, `M = I − αH` (P3) | Reconstrução como minimização iterativa; o caso `μ = 1` e o limite em norma mínima. |

---

## 5. Perguntas de pesquisa orientadoras

1. Quando as medições determinam a imagem de forma única, e o que o posto e o núcleo de `A` dizem sobre isso?
2. Quantos e quais raios (ângulos) são necessários para eliminar o núcleo, e como a dimensão do núcleo cai conforme adicionamos direções?
3. Por que a solução de norma mínima é única e como ela se relaciona com o espaço-linha de `A`? Como obtê-la por QR?
4. O que o ruído faz com a reconstrução, e por que ajustar exatamente os dados pode ser prejudicial?
5. Como o gradiente descendente (e Gauss-Seidel/Kaczmarz) se relaciona com a solução de norma mínima, e como o espectro de `AᵀA` prevê a velocidade de convergência?
6. Qual é a vantagem de um método iterativo sobre o direto quando `A` é grande e esparsa?

---

## 6. Experimentos

**Convenção de nomes:** `EXP1…EXP9` são experimentos deste trabalho. `E5` (sem prefixo EXP) refere-se sempre ao **exercício E5 do livro** de Pereira e Paixão.

Classificação sugerida: **N** = núcleo (recomendado), **O** = opcional.

| ID | Experimento | O que mostra | |
|---|---|---|---|
| EXP1 | Exemplo 2×2 do livro (exercício E5 do livro), passo a passo (seção 4.3) | Posto, núcleo `(1,−1,−1,1)`, solução de norma mínima vs. imagem verdadeira, efeito do raio diagonal. Serve como **teste de referência** com números exatos. | N |
| EXP2 | Grade `N×N` com raios horizontais e verticais | `rank = 2N−1`; os fantasmas como imagens; "o que os raios não veem". | N |
| EXP3 | Acrescentar direções de raios | Posto crescendo e núcleo encolhendo conforme `(N−s)²`; fantasmas como imagens. No N = 64, os casos `k=3` e `k=5` (a varredura `k=1…5` só se houver tempo). | N |
| EXP4 | Reconstrução por norma mínima de um phantom com poucos ângulos | Artefatos/suavização: a imagem de norma mínima difere da verdadeira por um elemento do núcleo. | N |
| EXP5 | Ruído nas medições | Inconsistência, mínimos quadrados, erro vs. nível de ruído. | N |
| EXP6 | Gradiente descendente: verificar `lim x^k = x_min + P_N x⁰`, a taxa `max|1−αλᵢ|`, e divergência para `α > 2/λ_max` | Teoria prevendo o experimento (a "virada" matemática). | N |
| EXP7 | Gauss-Seidel/Kaczmarz vs. GD vs. QR direto | Custo, convergência, memória em `A` esparsa. | N/O |
| EXP8 | `x⁰ ≠ 0` | O limite desloca-se por `P_N x⁰`, ou seja, ilustra que a "solução" depende do chute inicial na direção do núcleo. | O |
| EXP9 | Comparar `x_min` vs. `x` de equações normais resolvidas literalmente (condicionamento) | `cond(AᵀA) = cond(A)²`; quando QR é preferível. | O |

**Escopo mínimo (obrigatório):** EXP1 a EXP7. **EXP8 e EXP9 ficam fora do escopo mínimo** (só se sobrar tempo, o que não se espera). **Fio condutor:** EXP1 → EXP2 → EXP3 → EXP4 → EXP5 → EXP6 → EXP7.

---

## 7. Hipóteses, limitações e o que NÃO afirmar

**Hipóteses do modelo:** (1) a imagem é bem representada por uma grade de valores constantes por pixel; (2) as medições são somas lineares com coeficientes conhecidos; (3) a geometria dos raios é conhecida; (4) as diferenças entre a medição e o modelo são tratadas como ruído/resíduo.

**Limitações e cuidados:**
- **Informação perdida é perdida.** Componentes no núcleo não afetam nenhuma medição; **nenhum algoritmo** recupera sua parte da imagem sem hipóteses adicionais. A norma mínima atribui **zero** a essa parte (por construção, ela escolhe o ponto do espaço-linha).
- **Norma mínima é um prior, não uma verdade.** Ela favorece soluções de baixa energia; nada garante que a imagem real seja assim.
- **Densidades não negativas.** O modelo físico exige `x ≥ 0`; mínimos quadrados/norma mínima podem gerar valores negativos. Impor `x ≥ 0` é um problema de otimização com restrições (o livro menciona a restrição de não negatividade em outro exemplo, o do nutricionista); **[EXTERNO]** para este trabalho.
- **"Inverse crime" [EXTERNO]:** gerar as medições com a mesma `A` usada na reconstrução e sem ruído torna o problema artificialmente fácil. Deve-se declarar isso, ou usar ruído/uma discretização diferente para gerar os dados.
- **Mal condicionamento:** autovalores positivos pequenos de `AᵀA` tornam a convergência lenta e amplificam o ruído na solução exata.
- **Não é tomografia clínica.** Reconstrução real usa outros modelos e algoritmos (retroprojeção filtrada, transformada de Radon, correções físicas). O trabalho demonstra a **formulação algébrica** em um modelo simplificado, como o do livro. Não prometa qualidade clínica.
- **Não estender para além do verificável:** toda afirmação de convergência ou equivalência (por exemplo, Seidel ≡ Kaczmarz, caso semidefinido) deve ser derivada ou testada antes de ser afirmada no vídeo.

---

## 8. Extensões possíveis (todas **[EXTERNO]**, nenhuma obrigatória)

- Regularização de Tikhonov (`‖Ax−b‖² + λ‖x‖²`), parada antecipada do GD como regularização ("semi-convergência" com ruído).
- Mínimos quadrados não negativos; regularização por variação total ou esparsidade.
- Retroprojeção filtrada / transformada de Radon / teorema da fatia de Fourier, como contraste com a abordagem algébrica.
- Pseudoinversa e SVD truncada (cuidado: tangencia a Parte 2; usar só como observação).
- Geometria de raios mais realista: comprimentos de interseção, feixes em leque e discretizações por ângulos reais com bins de detector (exigem tratar empates numéricos com cuidado).
- Gauss-Newton/Newton para modelos não lineares de atenuação (ementa menciona Newton).
Critério para incluir: só se couber com profundidade; o documento de contexto anterior do estudante já recomenda **poucos experimentos bem analisados** em vez de muitos superficiais.

---

## 9. Direção de portfólio

Intenção do estudante: o artefato deve permanecer disponível, bem documentado e referenciável como evidência de competência. Isso sugere preservar:
- documentação da modelagem (equação ↔ cálculo);
- **casos de referência verificáveis** (por exemplo, o 2×2 do E5 com `x_min = (1.5, 3.5, 2.5, 4.5)`; a identidade de ranks `2N−1`);
- registro de experimentos e parâmetros (semente, nível de ruído, ângulos, `α`, tolerância);
- testes de casos-limite (posto deficiente, `α` fora do limite, linhas dependentes, ruído alto);
- resultados reproduzíveis por terceiros;
- referências completas e histórico de decisões.

### 9.1. Estrutura do repositório

```
tomografia-cocada/
├── README.md                     # português primeiro, inglês depois; resultados-chave e como reproduzir
├── LICENSE                       # MIT
├── CITATION.cff
├── pyproject.toml                # dependências com versões fixadas
├── .gitignore
├── .github/workflows/tests.yml   # roda o pytest a cada push
├── docs/
│   ├── context/                  # todas as versões do documento de contexto (seção 10.6)
│   ├── math_pt.md                # dedução no nível do Caderno (PT); math_en.md (EN, secundário)
│   └── references.md             # referências com links (seção 11)
├── src/tomo/
│   ├── rays.py                   # matriz A por retas discretas, aritmética inteira (seção 4.4)
│   ├── phantoms.py               # boneco 5×5 e Shepp-Logan N×N
│   ├── solvers.py                # Gram-Schmidt/QR próprio, norma mínima, gradiente descendente, Gauss-Seidel/Kaczmarz
│   └── noise.py                  # ruído relativo ρ
├── tests/
│   ├── test_e5.py                # exercício E5 (valores exatos)
│   └── test_rank_table.py        # postos e núcleos da tabela da seção 4.4
├── experiments/                  # um script por experimento EXP1…EXP7, semente fixa
├── results/                      # figuras e dados gerados
└── video/                        # roteiro e slides (o MP4 final não precisa ir ao repositório)
```

Os nomes de módulos acima são o plano; mudanças de nome não alteram o escopo.

---

## 10. Requisitos e decisões do projeto

### 10.1. Tema, modelo e escopo

| Item | Requisito |
|---|---|
| Tema | Tomografia: reconstruir uma imagem a partir de projeções (Partes 1 e 3). |
| Modelo de `A` | `Aᵢⱼ ∈ {0,1}`, como no livro e no caderno. O trabalho **cita explicitamente** as alternativas **[EXTERNO]**: comprimentos de interseção raio-pixel e a medição como logaritmo da atenuação da intensidade (lei de Beer-Lambert), como justificativa da simplificação. |
| Regra dos raios | **Retas discretas** `c = q·i − p·j` por direção `(p,q)`, em aritmética inteira (seção 4.4). |
| Direções por grade | **N = 2:** `(0,1),(1,0)` (reproduz o E5) e depois `k=1`. **N = 5:** `k=1` (núcleo 4) e `k=2` (núcleo 0). **N = 64:** `k=3` (aquisição limitada, núcleo 1369) e `k=5` (aquisição completa, posto 4096) como casos principais; varredura `k=1…5` só se houver tempo. |
| Níveis de ruído | `ρ ∈ {0%, 1%, 5%}`; `10%` como estresse opcional. Para `ρ > 0`: `z ~ N(0,I)`, `ε = ρ‖b‖₂ z/‖z‖₂`, `b_ruidoso = b + ε`; sementes fixas e **a mesma realização de ruído** ao comparar métodos. |
| Imagens | Duas, sintéticas: o **boneco de palitos do caderno** (p. 18, grade 5×5, binário) e o **Shepp-Logan** (tons de cinza). |
| Grades | **N = 2** (exemplo exato do livro, seção 1.1.5 e exercício E5, p. impressa 78), **N = 5** (boneco) e **N = 64** (Shepp-Logan, `n = 4096`), para mostrar como o aumento de `N` afeta a reconstrução. |
| Raios redundantes | A dedução por QR de `Aᵀ` usa linhas LI no caso exato e consistente (retirando, por exemplo, uma equação redundante do E5). Em mínimos quadrados com ruído **não** se removem linhas; usa-se gradiente descendente, com `lstsq` só como oráculo de teste. |
| Ruído e *inverse crime* | Dois regimes. Experimentos sobre núcleo e norma mínima: dados **sem ruído**, com o *inverse crime* declarado (gerar e reconstruir com a mesma `A`). Experimentos de robustez: **ruído gaussiano aditivo em `b`**. O *inverse crime* não será quebrado (falta um segundo modelo natural com 0/1); apenas discutido como limitação. |
| Métodos | **Núcleo:** QR de `Aᵀ` para a norma mínima (sistema exato subdeterminado, linhas LI); gradiente descendente para mínimos quadrados, inclusive com ruído; Gauss-Seidel sobre `AAᵀy = b` **apenas** no caso exato e consistente, com **derivação** da equivalência com Kaczmarz. Jacobi e demais variantes ficam **fora do escopo**. |
| Extensões | Nenhuma. Apenas uma frase final sobre o que vem depois (não negatividade, Tikhonov, retroprojeção filtrada). A parada antecipada do gradiente descendente só entra se sobrar tempo. |
| Formato | **Experimentos pré-definidos e reproduzíveis** (figuras e animações geradas por scripts, resultados registrados). Aplicação interativa só como bônus posterior. |

### 10.2. Tecnologia e organização

| Item | Requisito |
|---|---|
| Linguagem | **Python.** |
| Princípio 1 | **Núcleo próprio, bibliotecas como oráculo.** A construção de `A`, o Gram-Schmidt e a solução `x = Q(Rᵀ)⁻¹b`, o gradiente descendente e o Gauss-Seidel/Kaczmarz são implementados em NumPy pelo estudante. `numpy.linalg.qr`, `scipy.linalg.lstsq` e `numpy.linalg.pinv` entram apenas nos **testes**. |
| Bibliotecas | NumPy (núcleo), SciPy (`sparse`), Matplotlib (figuras e animações), scikit-image (apenas para obter e redimensionar o Shepp-Logan), pytest (testes). Sem Jupyter, PyTorch ou frameworks de ML; notebooks só para visualização, se necessário. |
| Boneco de palitos | Padrão da p. 18 do caderno **transcrito para uma matriz 5×5 de zeros e uns** no código; a imagem é renderizada a partir dessa matriz (não é desenho manual nem arquivo externo). |
| Custo em N = 64 | O Gram-Schmidt próprio serve para N = 2 e N = 5. Em N = 64 ele fica lento e perde ortogonalidade com raios quase dependentes; isso é tratado como **experimento** (próprio vs. QR de biblioteca em estabilidade e tempo). A reconstrução em N = 64 usa o QR de biblioteca ou os métodos iterativos (o experimento Gram-Schmidt próprio vs. biblioteca em N = 64 só se houver tempo). |
| Idioma | Trabalho **bilíngue**: **português** como língua principal (primeiro) e **inglês** como versão secundária, em README e documentação. Objetivo primário: acadêmico; secundário: portfólio. |
| Idioma do código | Identificadores e docstrings em **inglês**; comentários explicativos em **português**. |
| Reprodutibilidade | Cada experimento roda com um comando, semente e parâmetros registrados; testes com valores conhecidos (o 2×2 do E5 com `x_min = (1.5, 3.5, 2.5, 4.5)`; os postos e núcleos da tabela da seção 4.4); dependências com versões fixadas; integração contínua no GitHub; licença (por exemplo MIT) e `CITATION.cff`. A construção de `A` em aritmética inteira, para que os resultados sejam exatos e reproduzíveis. |
| Estrutura do repositório | Esboço na seção 9.1. |
| Orçamento de tempo do vídeo | ~19 min, conforme a tabela abaixo. **Princípio:** o professor já domina o conteúdo; as deduções entram como recordação objetiva dos passos essenciais e não podem faltar (comprovam a ligação com CoCADa); o espaço do vídeo valoriza o que foi produzido (experimentos, resultados, análises). |
| Gravação e edição do vídeo | Qualquer ferramenta que cumpra o propósito, priorizando rapidez de configuração. Opções: gravação de tela e voz com **OBS Studio** (Windows/macOS/Linux, gratuito, https://obsproject.com/) ou com o gravador nativo do sistema (Windows: Xbox Game Bar, `Win+G`; macOS: `Shift+Cmd+5`). Edição leve (cortar erros e exportar MP4): **Clipchamp** (Windows), **iMovie** (macOS), **Kdenlive** ou **Shotcut** (Linux/Windows/macOS) ou **CapCut**. Caminho mais rápido: gravar em uma ou duas tomadas com slides + figuras/terminal, cortar só os erros e exportar MP4. Slides em Google Slides ou PowerPoint, com as equações escritas no próprio slide. |
| Entrega do vídeo | Via **Google Classroom**. Preferência do estudante: **link compartilhável** (YouTube como não listado, ou Google Drive com acesso por link). Alternativa: anexar o MP4. **A conferir no Classroom:** se aceita link e o limite de tamanho do arquivo; garantir que o professor tem permissão de visualização. |

**Distribuição do vídeo:**

| Bloco | Min | Conteúdo |
|---|---|---|
| Abertura e problema | 1,5 | Tomografia, motivação, pergunta central |
| Modelo e exemplo 2×2 | 3,5 | `Ax = b`, posto, núcleo, imagem verdadeira vs. norma mínima (exercício E5 do livro) |
| Grade `N×N` | 2 | Posto e fantasmas como imagens; efeito das direções de raios |
| Norma mínima por QR | 3,5 | `x = Q(Rᵀ)⁻¹b` |
| Reconstruções | 2 | Boneco, Shepp-Logan, efeito de `N` (2 → 5 → 64) |
| Ruído e mínimos quadrados | 1,5 | Equação normal, robustez |
| Iterativos | 3,5 | Gradiente descendente, autovalores, Gauss-Seidel/Kaczmarz no caso exato consistente |
| Conclusões e limites | 1 | O que se afirma e o que não |
| Referências | 0,5 | |

Se apertar, o primeiro corte é o Jacobi (já opcional) e a parada antecipada; as deduções de QR e de convergência não são reduzidas.

### 10.3. Divisão do trabalho de implementação — RESOLVIDA

O estudante aprovou a seguinte divisão:

- **GPT:** propor a arquitetura de cada módulo, elaborar a implementação dos algoritmos conforme o escopo fechado, explicar as decisões matemáticas e revisar a consistência do código e dos resultados.
- **Estudante:** acompanhar e compreender a implementação, executar os experimentos no próprio ambiente, verificar os resultados, manter o repositório Git/GitHub e realizar os commits após cada etapa entendida e validada.
- **Regra de autoria e compreensão:** o código não deve ser tratado como caixa-preta. GPT deve explicar as partes relevantes, e o estudante deve ser capaz de justificar a implementação e os resultados na apresentação.

O Princípio 1 permanece inalterado: núcleo próprio; bibliotecas numéricas como oráculos apenas nos testes, nos pontos previstos.

### 10.4. Marcos de implementação e próximos passos

Prazo: todos os marcos, incluindo o vídeo gravado e entregue, até **23h59 de 16 dez. 2026**.

| Marco | Estado | Entregáveis | Concluído quando |
|---|---|---|---|
| M0 | **Concluído** | Especificação fechada (seções 4 e 10) | Decisões registradas |
| M1 | **Concluído por GPT (13); teste executado** | `src/tomo/rays.py`, `tests/test_e5.py`, `experiments/exp1_e5.py` | A matriz para `(0,1),(1,0)` em N = 2 reproduz a ordem `h₁,h₂,v₁,v₂`, `b = (5,7,4,8)`, `rank = 3`, núcleo gerado por `(1,−1,−1,1)` e referência `x_min = (1.5,3.5,2.5,4.5)`. O teste verifica consistência e ortogonalidade de `x_min` ao núcleo; o solucionador QR próprio continua reservado a M4. `pytest`: 1 teste aprovado. O script EXP1 foi executado e imprimiu a matriz e as medições esperadas. |
| M2 | **Validado pelo estudante** | `src/tomo/phantoms.py`, `directions_for_order(k)`, `experiments/exp_m2_phantom_5x5.py`, `tests/test_phantom_5x5.py` | O estudante informou `3 passed` para o conjunto de testes. Para N = 5: `k=1` gera `A` de dimensão 28×25 e posto 21; `k=2` gera 80×25 e posto 25. M2 cobre phantom e projeções; **não** inclui reconstrução, reservada a M4. |
| M3 | **Validado pelo estudante** | Shepp–Logan 64×64, matriz CSR, posto GF(2), testes e EXP2/EXP3 | O estudante confirmou seis testes aprovados e os resultados dos experimentos no Linux Mint. Referências: k=3: A=(3410,4096), nnz=65.536, posto real de referência 2727 e nulidade 1369; k=5: A=(13898,4096), nnz=163.840, posto completo 4096. |
| M4 | **Validado pelo estudante** | `src/tomo/solvers.py`, `tests/test_solvers.py`, `docs/m4_methods_pt.md`, EXP4, EXP6, EXP7 e resultados | O estudante confirmou os dez testes, os três experimentos e a correção da divergência entre `main` e `origin/main`. QR, gradiente descendente e Gauss-Seidel/Kaczmarz ficam validados. |
| M5 | **Validado pelo estudante em Linux Mint e Windows** | `src/tomo/noise.py`, `tests/test_noise.py`, `experiments/exp5_noise_robustness.py`, `docs/m5_noise_pt.md` e resultados | O estudante confirmou 21 testes aprovados no Windows (Python 3.12.10; 11.42 s), além da execução do EXP5. Protocolo, parâmetros e tabela de resultados constam no registro GPT (11). |
| M6 | **Preparado em GPT (21); aguardando aplicação e validação integrada** | `README.md`, `docs/math_pt.md`, `docs/math_en.md`, `docs/references.md`, `CITATION.cff`, `.github/workflows/tests.yml`, além deste contexto e histórico | Aplicar o pacote complementar, revisar diffs, executar a suíte, publicar e confirmar o resultado da GitHub Actions. O pacote não altera os resultados M5 modificados localmente. |
| M7 | **Não confirmado nesta conversa** | Slides, gravação, edição, upload e entrega | Registrar somente após confirmação efetiva da entrega; o prazo original de 16 dez. 2026 já passou. |

**Mapa de experimentos por marco:** EXP1 em M1; EXP2 e EXP3 em M3; EXP4, EXP6 e EXP7 em M4; EXP5 em M5. O script `exp_m2_phantom_5x5.py` é um passo de preparação/validação do phantom 5×5 e não substitui nem renumera os EXP2/EXP3 já definidos.

**Método aplicável por caso** (derivado da tabela da seção 4.4; confirmar em M4):

| Caso | Situação de `A` | Método |
|---|---|---|
| N = 2, `(0,1),(1,0)` | 4 linhas, posto 3 | QR de `Aᵀ` sobre as linhas independentes (o próprio Gram-Schmidt descarta linhas com resíduo ≈ 0), como no E5 |
| N = 2, `k=1` | `m = 10 > n = 4`, posto 4 | Sistema sobredeterminado com solução única: QR de `A` e `Rx = Qᵀb` (caderno p. 5, 11–13) |
| N = 5, `k=1` | `m = 28`, posto 21 `< n = 25` | QR de `Aᵀ` sobre 21 linhas independentes (norma mínima) |
| N = 5, `k=2` | `m = 80`, posto 25 `= n` | QR de `A` e `Rx = Qᵀb` |
| N = 64, `k=3` | `m = 3410`, posto 2727 `< n = 4096` (linhas redundantes) | Gradiente descendente com `x⁰ = 0` (converge à norma mínima), validado contra `pinv`/`lstsq` como oráculo |
| N = 64, `k=5` | `m = 13898`, posto 4096 `= n` | QR de `A` (biblioteca) e gradiente descendente |

**Registro histórico da conferência remota:** em 16 dez. 2026, uma captura pública antiga mostrou conteúdo M2, em conflito com o relato de atualização. Na consulta pública de 17 dez. 2026, a página do repositório já mostra 21 commits, o README remoto descreve o M5 e o `pyproject.toml` lista NumPy, SciPy, scikit-image e Matplotlib com versões fixadas. A divergência anterior é tratada como snapshot/captura desatualizada, não como evidência de que o branch atual esteja em M2. A cópia local deve continuar sendo conferida antes de commits; nunca usar `push --force` para resolver diferenças.

### 10.5. Escopo e prazo (regras do estudante)

- **Prazo:** código, resultados e vídeo gravado entregues até **23h59 de 16 dez. 2026**. A execução só é viável com escopo fechado.
- **Escopo estrito:** fazer apenas o que está nas seções 10.1 e 10.2. Nenhum caso de teste, verificação, experimento, visualização ou demonstração além do especificado. Os testes cobrem somente os valores de referência já registrados (exercício E5 e a tabela da seção 4.4).
- **Profundidade:** a do Caderno CoCADa (Juliana): equação normal, Gram-Schmidt e QR, norma mínima, gradiente descendente com `M = I − αH` e autovalores, Gauss-Jacobi/Seidel. O livro de Pereira e Paixão entra apenas pela seção 1.1.5 e pelo exercício E5. Itens marcados **[EXTERNO]** só aparecem no vídeo se forem essenciais.
- **Ordem de corte, se faltar tempo:** (1) EXP8, EXP9, parada antecipada e o experimento de Gram-Schmidt em N = 64; (2) a varredura `k=1…5` do EXP3 (ficam `k=3` e `k=5`); (3) o nível de ruído de 10%. A distribuição do vídeo e as deduções de QR e de convergência não são cortadas.

### 10.6. Histórico dos documentos de contexto

Preservar os documentos de contexto e histórico efetivamente disponíveis, sem alterar versões anteriores e mantendo seus nomes originais. Nesta etapa estão disponíveis:

- `Contexto_Trabalho_CoCADa - Claude (11).md` — especificação recebida;
- `Contexto_Trabalho_CoCADa - GPT (13).md` — sucessora atualizada;
- `Historico_Conversa_CoCADa - Claude (1).md` — histórico recebido;
- `Historico_Conversa_CoCADa - GPT (2).md` — histórico atualizado.

Se o estudante possuir versões anteriores (GPT 1, Claude 2–10 etc.), poderá arquivá-las em `docs/context/` com os nomes originais. Não recriar arquivos antigos ausentes nem declarar que foram incluídos sem verificar sua existência. As cópias dos PDFs do livro, caderno e apostila não devem ser publicadas no GitHub; registrar referências bibliográficas e páginas consultadas.

O procedimento de versionamento e a sequência de commits do portfólio estão na seção 10.8 e em `docs/portfolio_commits.md`.

### 10.7. Plano de execução revisado (16 dez. 2026, 14h32; horário de Brasília)

O cronograma iniciado às 09h30 da versão 11 ficou desatualizado. Não tratar os horários antigos como realizados. Restam aproximadamente 9h27 até o prazo final de 23h59. A sequência de execução é:

1. M2: phantom 5×5 e projeções para `k=1` e `k=2`.
2. M3: matriz esparsa N=64, Shepp-Logan e postos/núcleos dos casos principais.
3. M4: solucionadores QR próprio, gradiente descendente e Gauss-Seidel/Kaczmarz no caso autorizado.
4. M5: ruído relativo gaussiano e experimento de robustez.
5. M6: documentação mínima reproduzível, referências, testes e publicação do código.
6. M7: slides, gravação e entrega no Classroom.

Aplicar a ordem de corte da seção 10.5 sem ampliar o escopo. Não sacrificar as deduções matemáticas essenciais de QR e convergência. Se não for possível completar tudo com qualidade, registrar honestamente o que foi implementado e priorizar um vídeo correto, com limitações explícitas, em vez de alegar resultados não produzidos.

### 10.8. Portfólio GitHub e desenvolvimento em commits orgânicos

O GitHub será o repositório principal do artefato de portfólio. O histórico deve representar etapas reais de desenvolvimento: commits pequenos, com intenção única, executáveis e verificáveis. **Não retroagir datas, criar commits vazios nem dividir artificialmente alterações para simular uma cronologia falsa.** A sequência abaixo organiza a implementação a partir da criação real do repositório.

| Ordem | Etapa | Arquivos a adicionar | Mensagem sugerida |
|---|---|---|---|
| 0 | Estrutura inicial | `.gitignore`, `LICENSE`, `pyproject.toml`, `README.md` | `chore: initialize project structure and Python environment` |
| 1 | Registro de decisões | versões disponíveis de contexto e histórico em `docs/context/` | `docs(context): preserve project specification and decision history` |
| 2 | Matriz de raios | `src/tomo/__init__.py`, `src/tomo/rays.py` | `feat(rays): build projection matrix from integer discrete lines` |
| 3 | Referência E5 | `tests/test_e5.py` | `test(rays): verify the 2x2 tomography reference case` |
| 4 | EXP1 | `experiments/exp1_e5.py`, `results/exp1_e5.txt` | `feat(experiments): reproduce the E5 projection example` |
| 5 | M2 | `src/tomo/phantoms.py`, `src/tomo/rays.py` (gerador das direções por `k`), `src/tomo/__init__.py`, `tests/test_phantom_5x5.py`, `experiments/exp_m2_phantom_5x5.py`, `results/m2_phantom_5x5.txt`, `.gitignore` e atualização do `README.md` | `feat(phantoms): add 5x5 notebook phantom and N=5 projections` |
| 6 | M3 | `pyproject.toml`, `src/tomo/rays.py`, `src/tomo/phantoms.py`, `src/tomo/diagnostics.py`, `src/tomo/__init__.py`, `tests/test_rank_table.py`, `experiments/exp2_axis_projections.py`, `experiments/exp3_shepp_logan_projections.py`, relatórios/figuras em `results/`, `.gitignore` e `README.md` | `feat(rays): support sparse projections for the 64x64 phantom` |
| 7 | M4 | `src/tomo/solvers.py`, `tests/test_solvers.py`, `docs/m4_methods_pt.md`, scripts/resultados EXP4/EXP6/EXP7 e atualização do README | `feat(solvers): implement minimum-norm and iterative methods` |
| 8 | M5 | `src/tomo/noise.py`, EXP5 e resultados | `feat(noise): add reproducible relative Gaussian measurement noise` |
| 9 | M6 | README PT/EN, `docs/math_pt.md`, `docs/math_en.md`, `docs/references.md`, `CITATION.cff`, `.github/workflows/tests.yml` | `docs: document the mathematical model and reproducible workflow` |
| 10 | M7 | roteiro e slides em `video/`, referências finais | `docs(video): add presentation script and final slides` |

O roteiro de terminal, com comandos `git add` e `git commit`, é mantido externamente em `portfolio_commits - GPT (n).md` e **não deve ser incluído no repositório**. Após o último commit, criar a tag `v1.0-submission` e publicar `main` e a tag no GitHub.

**Cuidados de publicação:** não incluir `.venv/`, caches, credenciais, arquivos pessoais nem os PDFs integrais dos materiais da disciplina. Não publicar documentos de terceiros cuja distribuição não esteja autorizada. Usar `docs/references.md` para identificar as fontes e as páginas. Antes de tornar o repositório público, conferir autoria, licença, links, documentação e resultados.

**Princípio de apresentação profissional:** o README deve explicar o problema, a formulação matemática, o que foi implementado, como instalar/executar, resultados principais, limitações e referências. A seção matemática deve permitir que um leitor reproduza o raciocínio; os scripts e testes devem permitir reproduzir os resultados. O vídeo pode ser hospedado externamente (YouTube não listado ou Drive) e referenciado no README, sem obrigar o repositório a armazenar o MP4.

---

## 11. Referências e proveniência

Links conferidos por busca em 16 dez. 2026, salvo onde indicado "conferir".

### 11.1. Materiais da disciplina
- UFRJ/SIGA. *ICP248 — Computação Científica e Análise de Dados* (ementa). Consultada em 15 dez. 2026. https://www.siga.ufrj.br/sira/repositorio-curriculo/disciplinas/EB969EC3-0A2A-0890-4824-AA596BC30556.html
- PEREIRA, J. V. L.; PAIXÃO, J. A. R. *Computação Científica e Análise de Dados*. Rio de Janeiro, 14 out. 2026. Seção 1.1.5 (Tomografia), Figura F7, Exercício E5 (p. impressa 78).
- *Caderno CoCADa — Juliana* (anotações manuscritas); páginas listadas na seção 3.
- TEIXEIRA, M. G. *Apostila de CoCADa*. Abr. 2026. Cap. 4 (Métodos iterativos).
- *Sugestões de Temas.pdf* (material informal do professor): itens 5(b), 7(f), 85.

### 11.2. Tomografia e reconstrução algébrica (problemas semelhantes)
- Kak, A. C.; Slaney, M. *Principles of Computerized Tomographic Imaging*. SIAM, 2001 (Classics in Applied Mathematics 33; reedição de IEEE Press, 1988). Cópia eletrônica autorizada para uso pessoal: https://engineering.purdue.edu/~malcolm/pct (o capítulo 7 trata de algoritmos de reconstrução algébrica).
- Gordon, R.; Bender, R.; Herman, G. T. Algebraic Reconstruction Techniques (ART) for three-dimensional electron microscopy and X-ray photography. *Journal of Theoretical Biology*, 29(3), 471–481, 1970. https://doi.org/10.1016/0022-5193(70)90109-8
- Verbete "Algebraic reconstruction technique" (ART é conhecido como método de Kaczmarz em álgebra linear numérica): https://en.wikipedia.org/wiki/Algebraic_Reconstruction_Technique
- Kaczmarz, S. Angenäherte Auflösung von Systemen linearer Gleichungen. *Bulletin International de l'Académie Polonaise des Sciences et des Lettres, A*, 35, 355–357, 1937 (conferir dados antes de citar).
- Shepp, L. A.; Logan, B. F. The Fourier reconstruction of a head section. *IEEE Transactions on Nuclear Science*, 21(3), 21–43, 1974 (conferir dados antes de citar).

### 11.3. Problemas inversos discretos, mínimos quadrados e norma mínima
- Hansen, P. C. *Discrete Inverse Problems: Insight and Algorithms*. SIAM, 2010. https://epubs.siam.org/doi/book/10.1137/1.9780898718836 (mal condicionamento, regularização e métodos iterativos).
- Boyd, S.; Vandenberghe, L. *Introduction to Applied Linear Algebra (VMLS)*. https://web.stanford.edu/~boyd/vmls/ (indicado nas Sugestões de Temas; mínimos quadrados e mínimos quadrados com restrições).
- Trefethen, L. N.; Bau, D. *Numerical Linear Algebra* (bibliografia da ementa; QR e mínimos quadrados). Sem link verificado.

### 11.4. Retas discretas, fantasmas e unicidade (apenas para a conjectura `núcleo = (N−s)²` e o critério de Katz)
- Katz, M. B. *Questions of Uniqueness and Resolution in Reconstruction from Projections*. Springer, 1978 (conferir dados antes de citar).
- Fast Mojette Transform for Discrete Tomography (enuncia o critério de Katz e a fórmula do número de bins `|p|(Q−1) + |q|(P−1) + 1`): https://arxiv.org/abs/1006.1965
- Performance evaluation of the Mojette erasure code for fault-tolerant distributed hot data storage (enuncia o critério de Katz): https://arxiv.org/abs/1504.07038

### 11.5. Software
- NumPy: https://numpy.org/doc/stable/ — SciPy: https://docs.scipy.org/doc/scipy/ — pytest: https://docs.pytest.org/ — Matplotlib: https://matplotlib.org/stable/
- scikit-image, `skimage.data.shepp_logan_phantom` (imagem 400×400 em tons de cinza, a redimensionar para 64×64): https://scikit-image.org/docs/stable/api/skimage.data.html

---

## 12. Prompt para a nova conversa

O estudante anexa: este arquivo; `Caderno_CoCADa_-_Juliana.pdf`; `Computação_Científica_e_Análise_de_Dados.pdf` (Pereira e Paixão); `Apostila_CoCADa_-_Marcello.pdf`; `Sugestões_de_Temas.pdf`; e, se quiser, `Historico_Conversa_CoCADa - Claude.md`. Mensagem sugerida:

> As instruções estão nos arquivos anexos. Leia o documento de contexto inteiro e continue o trabalho a partir dele.

Comportamento esperado da IA: (1) ler o documento por inteiro; (2) resumir brevemente o estado atual; (3) seguir a divisão de implementação aprovada na seção 10.3; (4) continuar do próximo marco pendente na seção 10.4; (5) orientar o estudante na criação e manutenção do portfólio conforme 10.8; (6) respeitar o escopo, a profundidade do Caderno e o prazo de 23h59 de 16 dez. 2026; (7) nunca reabrir decisões tomadas nem propor extensões. A cada resposta, produzir as próximas versões dos arquivos de contexto e histórico (`GPT (13)`, `GPT (3)` na próxima atualização), incrementando os contadores.

---

## 13. Resumo executivo

**Estado operacional em GPT (21):** M0–M5 validados pelo estudante. No Windows, Python 3.12.10, `21 passed in 11.42s` e EXP5 executado; os arquivos TXT/PNG do EXP5 aparecem modificados na cópia local e devem ser preservados separadamente. M6 foi preparado em pacote complementar com README PT/EN, deduções matemáticas bilíngues, referências, CITATION.cff e workflow de testes; ainda aguarda aplicação, revisão e validação integrada pelo estudante. M7 e o status da entrega acadêmica não foram confirmados.

Reconstruir uma imagem a partir de projeções por raios X leva, no modelo simplificado da disciplina, ao sistema `Ax = b`: cada pixel é uma incógnita, cada raio é uma equação com coeficientes 0/1. Com poucos raios há mais incógnitas que equações e `A` tem núcleo: existem imagens ("fantasmas") invisíveis a todas as medições, e o sistema tem infinitas soluções. No exemplo 2×2 do livro, `rank(A) = 3`, o núcleo é gerado por `(1,−1,−1,1)` e um raio diagonal restaura a unicidade; em geral, com direções de soma `s < N`, o núcleo tem dimensão `(N−s)²` (observado). Escolhe-se a solução de **norma mínima**, que se obtém por QR de `Aᵀ` (`x = Q(Rᵀ)⁻¹b`), e, com dados ruidosos, por **mínimos quadrados**. Como `A` é esparsa e grande, estudam-se métodos iterativos: o **gradiente descendente** `x^{k+1} = (I − αAᵀA)x^k + αAᵀb` converge, se `α < 2/λ_max`, para `x_min + P_N x⁰`, que é a solução de norma mínima quando `x⁰ = 0`, com taxa dada pelos autovalores de `AᵀA`; Gauss-Seidel sobre `AAᵀy = b` corresponde ao método de Kaczmarz (ART). O trabalho deve deixar claro o que a matemática permite afirmar (a parte invisível é inatingível sem hipóteses extras; norma mínima é um critério, não a verdade) e o que fica fora do modelo (física real, não negatividade, retroprojeção filtrada).

---

## 14. Registro da versão 11

- **Recebido do estudante:** entrega do vídeo via Google Classroom (preferência por link: YouTube não listado ou Drive); pedido de ferramentas fáceis de gravação/edição; pedido de referências com links e de fontes para problemas semelhantes; hora de início: 09h18 de 16 dez. 2026.
- **Adicionado:** estrutura do repositório (9.1), ferramentas e entrega (10.2), marcos com entregáveis e método aplicável por caso (10.4), plano de commits (10.6), plano do dia (10.7), referências com links (11), prompt para a nova conversa (12) e item de autossuficiência na seção 0.
- **Esclarecimento técnico derivado da tabela da seção 4.4:** em N = 64 com `k=3` as linhas de `A` são redundantes, então a norma mínima vem do gradiente descendente com `x⁰ = 0` (validado por `pinv`/`lstsq`); com `k=5` o posto é completo e vale QR de `A`.
- **Pendência restante:** divisão do trabalho de codificação.
- **Arquivo complementar:** `Historico_Conversa_CoCADa - Claude.md` (resumo cronológico da conversa que gerou este documento).


## 15. Registro da versão 12 (GPT)

- **Recebido do estudante:** aprovação da divisão de implementação proposta (GPT desenvolve/explica/revisa; estudante acompanha/executa/verifica e mantém Git/GitHub) e solicitação de orientação explícita sobre a construção do portfólio, incluindo arquivos e mensagens por commit.
- **Decisão registrada:** seção 10.3 deixa de ser pendência; a divisão foi aprovada.
- **Implementação realizada em GPT (13):** `src/tomo/rays.py`, `tests/test_e5.py` e `experiments/exp1_e5.py` para M1, acompanhados de estrutura inicial do projeto. O teste de referência passou (`1 passed`) e o script imprimiu a matriz e `b=(5,7,4,8)` esperados.
- **Verificação matemática no M1:** `A` tem posto 3; `(1,-1,-1,1)` pertence ao núcleo; `x_min=(1.5,3.5,2.5,4.5)` satisfaz `Ax=b` e é ortogonal ao gerador do núcleo, caracterizando a solução de norma mínima para este exemplo. A implementação do solucionador QR próprio continua em M4.
- **Portfólio:** adicionada a seção 10.8 e o arquivo `docs/portfolio_commits.md`, com etapas de commits, arquivos e mensagens. A sequência deve corresponder ao trabalho real e não deve usar datas retroativas.
- **Próximo passo:** M2 — implementar o phantom 5×5 e suas projeções conforme os parâmetros já aprovados.
- **Contadores para a próxima atualização:** contexto `GPT (13)` e histórico `GPT (3)`.


---

## Registro de atualização — GPT (13)

### Suporte ao ambiente virtual no Windows PowerShell

O estudante relatou que executou `.venv\Scripts\Activate.ps1` e recebeu erro de carregamento de módulo (`CouldNotAutoLoadModule`). A orientação correta é usar o prefixo de caminho relativo explícito do PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Antes disso, confirmar que o terminal está na raiz do projeto e que `.venv` existe. Verificação:

```powershell
Get-Location
Test-Path .\.venv\Scripts\Activate.ps1
```

Se o ambiente ainda não existir, criá-lo com `py -m venv .venv` (ou `python -m venv .venv`). Se a política de execução bloquear o script, usar apenas para a sessão atual `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` e então ativar novamente. Alternativa sem alterar política: executar diretamente ` .\.venv\Scripts\python.exe -m pip install -e ".[dev]" ` e ` .\.venv\Scripts\python.exe -m pytest `.

A ativação não é obrigatória; chamar o executável do ambiente diretamente garante que pip e pytest sejam executados no ambiente correto.


---

## Registro de atualização — GPT (14)

### Instalação do ambiente no Linux Mint

O estudante migrou para um computador com Linux Mint. A criação e ativação do ambiente virtual (`python -m venv .venv` e `source .venv/bin/activate`) funcionaram, mas `python -m pip install -e ".[dev]"` falhou ao resolver `numpy==2.3.5`.

Foi inspecionado o `pyproject.toml` do pacote inicial: o projeto declara `requires-python = ">=3.11"` e dependência `numpy==2.3.5`. A lista de versões ignoradas pelo pip, incluindo versões que exigem Python >=3.8, indica fortemente que o interpretador dentro do ambiente virtual é antigo demais (ou que o pip está associado a um interpretador diferente do esperado). Ainda é necessário confirmar a versão efetiva com `python --version` e `python -m pip --version`.

Orientação: não alterar a dependência nem o requisito do projeto antes do diagnóstico. Se houver Python 3.11 ou superior instalado, recriar `.venv` explicitamente com esse interpretador (`python3.11 -m venv .venv`, ou versão superior disponível), ativar e instalar novamente. Se não houver, identificar a versão do Linux Mint e instalar/selecionar um Python compatível.

Estado: M1 permanece entregue no pacote inicial; instalação no computador do estudante ainda pendente. Próxima ação depende da saída dos comandos de diagnóstico.


---

## Registro de atualização — GPT (15)

### Ambiente Linux Mint sem privilégios de administrador

O estudante informou que o sistema disponibiliza `python3.11` como `Python 3.11.0rc1`, sem Python 3.12/3.13. Essa versão é uma release candidate, anterior à versão estável 3.11; portanto, não deve ser tratada como Python 3.11 final para satisfazer `requires-python = ">=3.11"`. A tentativa de `python3.11 -m venv .venv` falhou porque o pacote `ensurepip`/`python3.11-venv` não está instalado no sistema. O estudante não possui privilégios de root, então não deve tentar `apt install` nem usar `sudo`.

Procedimento recomendado sem root: instalar o gerenciador `uv` no espaço do próprio usuário pelo instalador oficial; usar `uv python install 3.12` para obter um CPython 3.12 estável gerenciado em diretório do usuário; criar `.venv` com `uv venv --python 3.12 .venv`; instalar dependências com `uv pip install --python .venv/bin/python -e ".[dev]"`; executar `python -m pytest`. A instalação e o Python gerenciado não alteram o Python do sistema.

Observação de documentação: o README do ZIP inicial dizia Python 3.10+, mas o `pyproject.toml` declara `requires-python = ">=3.11"`. O requisito efetivo do pacote é o do `pyproject.toml`; corrigir o README para >=3.11 em atualização do pacote.

Estado: M1 segue implementado no ZIP inicial, mas a instalação/testes no Linux Mint ainda precisam ser confirmados. Não avançar M2 antes de confirmar a execução dos testes.


---

## Registro de atualização — GPT (16)

### Validação do ambiente, estado do GitHub e preparação de M2

1. **Ambiente confirmado pelo estudante:** `uv 0.13.16`, `Python 3.12.16`; `python -m pytest` concluiu com `1 passed`. M1 está validado na máquina Linux Mint, sem privilégios de administrador.
2. **GitHub:** o estudante criou e publicou `https://github.com/v-ambrizzi/tomografia-cocada`. O repositório foi inspecionado publicamente em 16 dez. 2026: é público, tem estrutura `src/tomo`, `tests`, `experiments`, `results` e `docs/context`, e o README informa M1 como estado. A página exibia oito commits na consulta. O usuário já havia incluído o contexto até GPT (12) e o histórico até GPT (2).
3. **Arquivos de contexto a incorporar:** o estudante pode adicionar as versões de arquivo já produzidas e ainda não publicadas: contextos GPT (13), GPT (14), GPT (15), e históricos GPT (3), GPT (4), GPT (5). Esta atualização cria também `Contexto_Trabalho_CoCADa - GPT (16).md` e `Historico_Conversa_CoCADa - GPT (6).md`; ambos devem acompanhar o arquivo de contexto/histórico no commit de atualização documental.
4. **Guia de commits:** por decisão do estudante, o guia não pertence ao repositório. A partir desta versão, o nome de arquivo externo é `portfolio_commits - GPT (n).md`, iniciando em `n=2`. Instruções de arquivos e mensagens de commit permanecem explícitas nas respostas.
5. **Conferência do phantom:** foi inspecionada a página 18 do Caderno CoCADa. A transcrição binária correta, em ordem de cima para baixo, é `00000 / 00100 / 01110 / 00100 / 01010`; portanto, a leitura que antes estava marcada como provisória foi confirmada.
6. **Correção da ordem de implementação:** o plano antigo associava “projeções e reconstruções” do phantom 5×5 a M2, embora `solvers.py` só esteja planejado para M4. Para não antecipar métodos nem quebrar o escopo, M2 fica limitado à imagem binária 5×5, à geração das direções `k=1` e `k=2`, às matrizes e projeções correspondentes e à conferência dos postos. A reconstrução do phantom passa para M4, quando os solucionadores forem implementados. EXP2 e EXP3 mantêm as definições originais e ficam em M3.
7. **Implementação M2 preparada:** `stick_figure_5x5()` em `src/tomo/phantoms.py`; `directions_for_order(k)` em `src/tomo/rays.py`; exportações em `src/tomo/__init__.py`; teste `tests/test_phantom_5x5.py`; script `experiments/exp_m2_phantom_5x5.py`; saída `results/m2_phantom_5x5.txt`; atualização de `.gitignore` e README. A função de direções gera `(1,0)` mais os pares coprimos com `|p|<=k`, `1<=q<=k`, em ordem determinística.
8. **Referências numéricas de M2:** para N=5, `k=1` são 4 direções, `A.shape=(28,25)`, `rank(A)=21`; para `k=2`, 8 direções, `A.shape=(80,25)`, `rank(A)=25`. Os postos são calculados apenas no teste com NumPy como oráculo. O script calcula `b=A x_true` sem chamar rotinas de posto. Os testes do pacote passaram no ambiente de desenvolvimento (`3 passed`: E5 e dois testes novos de M2).
9. **Estado e commits:** M0 e M1 estão concluídos; M1 já está no repositório público. A próxima ação do estudante é (a) adicionar os documentos GPT13–GPT16 e Históricos GPT3–GPT6 em commit documental; (b) aplicar os arquivos M2, executar testes/experimento e criar um commit M2; (c) publicar com `git push origin main`. O guia atualizado permanece fora do repositório. M2 só será marcado concluído após validação pelo estudante.
10. **Próximo estado:** depois da validação/commit M2, seguir para M3 (Shepp-Logan 64×64, matriz esparsa, EXP2/EXP3 e tabela de postos) e depois M4 (solucionadores e reconstruções).

**Próximas versões:** `Contexto_Trabalho_CoCADa - GPT (17).md` e `Historico_Conversa_CoCADa - GPT (7).md`.


---

## Registro de atualização — GPT (17)

### Validação de M2 e implementação de M3

1. **M2 validado pelo estudante:** após aplicar a atualização M2 ao repositório, o estudante executou `python -m pytest -q` e informou `3 passed in 0.04s`. M2 cobre a imagem binária 5×5 do Caderno, direções k=1/k=2 e projeções; reconstrução permanece reservada ao M4.
2. **M3 — phantom Shepp–Logan:** foi adicionada `shepp_logan_64()` em `src/tomo/phantoms.py`, usando `skimage.data.shepp_logan_phantom` e redimensionamento anti-aliasing para 64×64. A função retorna matriz `float64`.
3. **Matriz esparsa:** `build_sparse_ray_matrix(size, directions)` foi adicionada a `src/tomo/rays.py`. Ela constrói diretamente uma matriz CSR, sem materializar uma matriz densa intermediária; a regra de associação de pixels aos raios continua sendo implementada pelo projeto. A ordem das linhas segue a mesma convenção da função densa.
4. **Certificação modular do posto:** `src/tomo/diagnostics.py` introduz `rank_lower_bound_mod2`, que realiza eliminação em GF(2) usando linhas como bitsets inteiros. O posto sobre GF(2) é um limite inferior para o posto real. Para k=5, atingir 4096 prova posto-coluna completo sobre R; para k=3, o limite inferior 2727 coincide com a referência numérica prévia, mas não é, isoladamente, prova de que o posto real seja exatamente 2727.
5. **EXP2:** com N=64 e raios horizontais/verticais, A tem dimensão 128×4096 e 8192 elementos não nulos. A eliminação em GF(2) retorna 127; como as somas totais nas famílias horizontal e vertical são iguais, há uma dependência real e o posto real é exatamente `2N−1=127`. A nulidade é 3969. O padrão quadriculado alternado (+1/−1) pertence ao núcleo e `A @ ghost = 0`.
6. **EXP3:** N=64, k=3 tem 16 direções, A=(3410,4096), nnz=65.536, limite inferior GF(2)=2727, posto numérico de referência 2727 e nulidade de referência 1369. N=64, k=5 tem 40 direções, A=(13898,4096), nnz=163.840 e limite inferior GF(2)=4096, provando posto-coluna completo e nulidade zero. Para o phantom Shepp–Logan, `||b||₂` foi 196.3694824189 (k=3) e 250.3080696505 (k=5).
7. **Arquivos M3:** `src/tomo/diagnostics.py`; funções e exportações em `src/tomo/rays.py`, `src/tomo/phantoms.py` e `src/tomo/__init__.py`; `tests/test_rank_table.py`; `experiments/exp2_axis_projections.py`; `experiments/exp3_shepp_logan_projections.py`; `results/exp2_axis_projections.txt/.png`; `results/exp3_rank_table.txt` e `results/exp3_shepp_logan_projections.png`; atualizações de `pyproject.toml`, `.gitignore` e `README.md`.
8. **Dependências:** `scipy==1.17.1`, `scikit-image==0.26.0` e `matplotlib==3.11.2` foram adicionadas às dependências, mantendo NumPy e Python >=3.11. O SciPy 1.17.x preserva suporte a Python 3.11–3.14; scikit-image documenta Python >=3.11.
9. **Validação no ambiente de desenvolvimento:** `python -m pytest -q` resultou em `6 passed in 5.03s`; os scripts EXP2 e EXP3 foram executados e geraram os relatórios e figuras registrados. Essa validação ainda precisa ser repetida pelo estudante no ambiente Linux Mint com as versões fixadas em `pyproject.toml`.
10. **Portfólio:** o guia de commits permanece externo e passa a chamar-se `portfolio_commits - GPT (3).md`. O M3 deve ser registrado em um commit documental separado e um commit de implementação. Não incluir o guia no GitHub.
11. **Próximo passo:** o estudante extrai o ZIP complementar do M3 sobre a raiz do repositório, atualiza as dependências com `uv pip install -e ".[dev]"`, executa os seis testes e EXP2/EXP3, revisa os relatórios e figuras, e então cria os commits orientados. Após validar o M3, avançar para M4 (solucionadores e reconstruções).

**Próximas versões:** `Contexto_Trabalho_CoCADa - GPT (18).md` e `Historico_Conversa_CoCADa - GPT (8).md`.


---

## Registro de atualização — GPT (18)

### M3 validado e M4 implementado para validação

Data: 16 dez. 2026, 18h32 (horário de Brasília).

1. **M3 validado pelo estudante:** o estudante informou que os seis testes passaram no Linux Mint e que todos os experimentos M1–M3 executaram com os resultados esperados. M3 passa a constar como concluído.
2. **Checagem do repositório remoto:** a leitura pública das versões raw de `README.md` e `pyproject.toml` no branch `main` retornou conteúdo que ainda identifica M2 e contém somente NumPy nas dependências. Isso conflita com a informação de atualização do GitHub. Antes do push de M4, comparar o repositório local com `origin/main` após `git fetch origin`; não sobrescrever nem forçar histórico.
3. **QR próprio:** `src/tomo/solvers.py` implementa Gram-Schmidt modificado com uma segunda passagem de ortogonalização, seleção determinística de linhas independentes, substituição triangular direta para `A_ind.T = Q R` e substituição retroativa para mínimos quadrados com posto-coluna completo. A solução mínima é conferida no sistema original para rejeitar dados inconsistentes.
4. **Gradiente descendente:** a rotina minimiza `1/2 ||Ax-b||²`, aceita matrizes densas e CSR e recebe `alpha`, chute inicial, tolerância e limite de iterações. Retorna solução, convergência, resíduos e, opcionalmente, iteradas. O ponto inicial nulo seleciona a solução de mínimos quadrados de norma mínima.
5. **Gauss-Seidel/Kaczmarz:** implementadas as atualizações de Gauss-Seidel em `AAᵀy=b` e as projeções cíclicas de Kaczmarz. Para sistemas pequenos, exatos e consistentes, a derivação em `docs/m4_methods_pt.md` mostra que cada atualização de coordenada induz a atualização de Kaczmarz. A equivalência não é estendida a dados inconsistentes com ruído.
6. **EXP4:** reconstrução de norma mínima do phantom 5×5 com `k=1`. `A` tem dimensão 28×25, posto 21 e nulidade 4. O resíduo de `A x_min-b` foi aproximadamente `1.02e-14`; `A(x_true-x_min)` teve norma aproximadamente `1.05e-14`. A imagem reconstruída difere da verdadeira por um elemento do núcleo, e sua norma é menor.
7. **EXP6:** no E5, os autovalores de referência de `AᵀA` são `(0,2,2,4)`. Com `alpha=0.4`, abaixo de `2/lambda_max=0.5`, a taxa prevista sobre componentes não nulos é `0.6`; o código convergiu em 55 iterações para a solução mínima, com erro de aproximadamente `3.77e-12`. Com `alpha=0.6`, a iteração não convergiu em 30 passos e o erro cresceu para aproximadamente `1.45e5`.
8. **EXP7:** comparação em N=5, k=1, no mesmo sistema exato. QR, gradiente descendente, Gauss-Seidel em `AAᵀ` e Kaczmarz produziram soluções compatíveis. No ambiente de desenvolvimento, GD encerrou em 1678 iterações com resíduo `3.19e-8`; GS e Kaczmarz em 24 varreduras com resíduos `3.73e-10`; a diferença entre GS e Kaczmarz foi `8.63e-16`. Tempos são dependentes da máquina e não devem ser tratados como benchmark universal.
9. **Validação interna M4:** a suíte combinada M1–M4 passou com `10 passed`; EXP1, M2, EXP2, EXP3, EXP4, EXP6 e EXP7 foram executados com sucesso no ambiente de desenvolvimento. Ainda falta o estudante reproduzir M4 no Linux Mint.
10. **Arquivos M4:** `src/tomo/solvers.py`, exportações em `src/tomo/__init__.py`, `tests/test_solvers.py`, `docs/m4_methods_pt.md`, `experiments/exp4_minimum_norm_5x5.py`, `experiments/exp6_gradient_descent_e5.py`, `experiments/exp7_method_comparison_5x5.py`, cinco arquivos de resultados/figuras, `.gitignore` e README.
11. **Portfólio:** o guia externo passa a `portfolio_commits - GPT (4).md`; continua fora do GitHub. O pacote de atualização M4 é complementar e deve ser extraído sobre a árvore M3 já validada. Os commits serão divididos entre documentação de contexto e implementação M4.
12. **Próximo passo:** aplicar o pacote M4, atualizar instalação editável se necessário, executar dez testes e os três experimentos. Depois de validar e reconciliar `origin/main`, publicar M4. O próximo marco é M5 (ruído gaussiano relativo).

**Próximas versões:** `Contexto_Trabalho_CoCADa - GPT (19).md` e `Historico_Conversa_CoCADa - GPT (9).md`.


---

## Registro de atualização — GPT (19)

### M4 validado pelo estudante e M5 implementado para validação

Data: 16 dez. 2026 (horário de Brasília).

1. **M4 validado pelo estudante:** o estudante confirmou que os dez testes integrados M1–M4 e os experimentos EXP4, EXP6 e EXP7 passaram em seu Linux Mint. Informou também que a divergência entre a branch local `main` e `origin/main` foi corrigida. M4 passa a ser considerado concluído e publicado, sem necessidade de repetir a etapa de reconciliação.
2. **Escopo M5:** implementar ruído gaussiano relativo nas medições, usando exatamente a especificação `epsilon = rho * ||b||_2 * z / ||z||_2`, com `z ~ N(0,I)` e `rho ∈ {0, 1%, 5%}`. A semente deve ser fixa e a mesma realização de ruído deve ser reutilizada ao comparar métodos.
3. **Escolha do caso EXP5:** usar o phantom binário 5×5 com `k=2`. Nesse caso, `A` tem dimensão 80×25, 200 elementos não nulos e posto-coluna completo 25. A escolha evita misturar o efeito do ruído com ambiguidade de núcleo: sem ruído, a imagem é unicamente determinada; com ruído, o sistema fica em geral inconsistente e o objetivo é mínimos quadrados.
4. **API de ruído:** `src/tomo/noise.py` define `NoiseSample` e `add_relative_gaussian_noise`. A função valida o vetor de medições, `rho` e a semente; devolve medições limpas, perturbação e medições ruidosas. A perturbação é gerada uma única vez e o objeto retornado é usado pelos dois métodos comparados. Para `rho=0`, a perturbação é exatamente zero. Se `b=0`, ela também é zero conforme a definição relativa.
5. **Métodos comparados:** EXP5 fornece o mesmo `b_noisy` a `gradient_descent` (matriz CSR) e `least_squares_qr` (matriz densa pequena). O QR é uma segunda implementação própria de referência; não se removem linhas nem se usa Gauss-Seidel/Kaczmarz em medições inconsistentes com ruído.
6. **Passo do gradiente:** como `A` tem entradas 0/1, `trace(AᵀA)=||A||_F²=nnz(A)=200`, e `lambda_max(AᵀA) <= trace(AᵀA)`. Foi escolhido `alpha=1/200=0.005`, que respeita a condição suficiente `0 < alpha < 2/lambda_max`.
7. **Parâmetros reproduzíveis:** níveis `rho=(0, 0.01, 0.05)` e semente `20261216`. A mesma direção aleatória normalizada é utilizada entre níveis (a semente é reiniciada para cada `rho`); apenas a amplitude muda. Dentro de cada nível, GD e QR recebem exatamente o mesmo vetor perturbado.
8. **Resultados EXP5 no ambiente de desenvolvimento:** `rho=0`: resíduo de mínimos quadrados `2.031443172895e-09`, erro relativo da imagem `3.689724607175e-10`, GD em 931 iterações. `rho=1%`: `||epsilon||/||b||=0.01`, resíduo `7.404463409129e-02`, erro relativo da imagem `9.248759453190e-03`, GD em 931 iterações. `rho=5%`: razão `0.05`, resíduo `3.702231704565e-01`, erro relativo `4.624379742413e-02`, GD em 932 iterações. A distância entre GD e QR ficou aproximadamente `9.8e-10` nos três casos. Os valores de erro de imagem não devem ser confundidos com o resíduo de medição.
9. **Testes:** `tests/test_noise.py` cobre norma relativa, reprodutibilidade, ruído zero, medições nulas e rejeição de entradas inválidas, além de uma verificação de reconstrução sem ruído e equivalência GD/QR com ruído. A suíte integrada M1–M5 passou internamente com `21 passed`.
10. **Regressão dos experimentos:** foram executados internamente EXP1, o script auxiliar de M2, EXP2, EXP3, EXP4, EXP5, EXP6 e EXP7; todos terminaram com sucesso. EXP5 produz `results/exp5_noise_robustness.txt` e `results/exp5_noise_robustness.png`.
11. **Documentação:** `docs/m5_noise_pt.md` explica a fórmula, reprodutibilidade, escolha de `N=5,k=2`, passo do gradiente, interpretação das métricas e limitações. `README.md`, `src/tomo/__init__.py` e `.gitignore` foram atualizados; o `.gitignore` libera os dois resultados selecionados do EXP5.
12. **Pacote e portfólio:** foi preparado `tomografia-cocada-m5-update.zip`, complementar à árvore M4 validada. O guia externo passa a `portfolio_commits - GPT (5).md` e não deve ser incluído no repositório. Os commits continuam separados entre documentos de contexto/histórico e implementação M5.
13. **Estado:** M0–M4 concluídos e validados pelo estudante; M5 implementado e validado apenas no ambiente de desenvolvimento, aguardando execução pelo estudante no Linux Mint e publicação. Depois disso, avançar para M6 (documentação final bilíngue, referências, figuras e reprodutibilidade) e M7 (slides/roteiro/vídeo).

**Próximas versões:** `Contexto_Trabalho_CoCADa - GPT (20).md` e `Historico_Conversa_CoCADa - GPT (10).md`.


---

## Registro de atualização — GPT (20)

### Reconfiguração do ambiente em Windows para revalidar M5

Data: 17 dez. 2026 (horário de Brasília).

1. O estudante confirmou que M5 já foi validado no ambiente anterior: 21 testes passaram, EXP5 foi executado corretamente e as alterações foram registradas no repositório. Antes de avançar para M6, deseja repetir a validação em um computador Windows.
2. O estudante informou que já instalou Python (versão mais recente disponível na máquina), Git e pip; `git config --global user.name` e `user.email` já foram configurados. Não repetir a configuração da identidade Git.
3. Orientação para o Windows: criar um ambiente virtual novo, pois `.venv` do Linux Mint não é portável. Recomenda-se Python 3.12 estável, comprovado no desenvolvimento anterior e adequado às versões fixadas no projeto. Verificar instalações com `py -0p` e `py -3.12 --version`; se 3.12 não estiver disponível, instalá-lo lado a lado com a versão mais nova, sem remover o Python já instalado.
4. Procedimento Windows/PowerShell: clonar `https://github.com/v-ambrizzi/tomografia-cocada.git`, atualizar `main` com `git pull --ff-only origin main`, criar `.venv` com `py -3.12 -m venv .venv`, ativar com `\.venv\Scripts\Activate.ps1`, opcionalmente usar `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` somente na sessão se a política impedir ativação, instalar `python -m pip install -e ".[dev]"`, executar `python -m pytest -q` e `python experiments/exp5_noise_robustness.py`.
5. A versão pública do README e do `pyproject.toml` recuperada nesta resposta indicou estado M2 e somente NumPy como dependência, apesar do estudante informar que M5 está publicado. Tratar isso como divergência a conferir no clone real (pode ser snapshot/cache de publicação); verificar presença de `src/tomo/noise.py`, `tests/test_noise.py`, `experiments/exp5_noise_robustness.py` e a lista de dependências antes de instalar. Se esses arquivos estiverem ausentes, não tentar validar M5 na cópia M2: interromper e reconciliar o remoto/arquivos antes de prosseguir. Não usar `push --force` ou `reset --hard`.
6. A validação integrada esperada é `21 passed`; o EXP5 deve produzir/atualizar `results/exp5_noise_robustness.txt` e `.png`, mantendo o experimento de N=5, k=2, matriz 80×25, nnz=200, posto-coluna completo 25, ruído relativo 0%, 1%, 5%, seed 20261216 e alpha 0.005. Os dois métodos (GD e QR) recebem a mesma medição ruidosa para cada nível.
7. A identidade Git global já está configurada; não pedir ao estudante que repita `git config --global user.name/email`. O objetivo imediato é apenas criar ambiente limpo no Windows e revalidar M5, sem commits de código adicionais caso o repositório já contenha a implementação validada. O M6 só começa após a confirmação do estudante.
8. Os documentos GPT (20), Histórico GPT (10) e o guia `portfolio_commits - GPT (6).md` registram este procedimento. O guia permanece externo, fora do repositório; os documentos de contexto podem ser incorporados ao commit documental de M6, não sendo necessário criar commit apenas por causa da troca de computador.

**Próximas versões:** `Contexto_Trabalho_CoCADa - GPT (21).md` e `Historico_Conversa_CoCADa - GPT (11).md`.


---

## 16. Registro da versão 21 — M5 revalidado no Windows e M6 preparado

Data: 17 dez. 2026 (horário de Brasília).

1. **Validação M5 no Windows confirmada pelo estudante:** `python --version` retornou `Python 3.12.10`; `python -m pytest -q` retornou `21 passed in 11.42s`; `python .\experiments\exp5_noise_robustness.py` terminou com a tabela registrada abaixo.
2. **Parâmetros do EXP5:** phantom binário do Caderno, grade 5×5, direções `k=2`, `A.shape=(80,25)`, `A.nnz=200`, posto-coluna completo 25, seed `20261216` e `alpha_GD=0.005`. A mesma direção gaussiana normalizada é usada para `rho = 0%, 1%, 5%`; em cada nível, GD e QR recebem exatamente o mesmo vetor `b_noisy`.
3. **Resultados reportados pelo estudante:** `rho=0%`: resíduo LS `2.031443172895e-09`, erro relativo da imagem `3.689724607175e-10`, GD 931 iterações, distância GD–QR `9.762095083251e-10`; `rho=1%`: resíduo `7.404463409129e-02`, erro relativo `9.248759453190e-03`, GD 931 iterações, distância `9.799942306865e-10`; `rho=5%`: resíduo `3.702231704565e-01`, erro relativo `4.624379742413e-02`, GD 932 iterações, distância `9.754308591724e-10`. As razões `||epsilon||/||b||` foram, respectivamente, 0, 0.01 e 0.05.
4. **Estado do Git local informado:** `git status --short` mostrou somente `M results/exp5_noise_robustness.png` e `M results/exp5_noise_robustness.txt`. Essas modificações são preservadas; não adicionar `git add .` e não misturá-las com M6 sem revisão do diff.
5. **Conferência pública do repositório:** em 17 dez. 2026, `https://github.com/v-ambrizzi/tomografia-cocada` estava público e mostrava 21 commits. O README remoto indicava M5 em validação; o `pyproject.toml` tinha `requires-python >=3.11` e dependências fixadas: NumPy 2.3.5, SciPy 1.17.1, scikit-image 0.26.0 e Matplotlib 3.11.2, com pytest 9.0.2 no extra `dev`. Uma captura anterior que parecia M2 é considerada desatualizada.
6. **Materiais consultados para M6:** Livro de Pereira & Paixão, seção 1.1.5/Figura F7 (páginas impressas 11–12) e Exercício E5 (p. 78); Caderno CoCADa, páginas 18–21; Apostila de Marcello Goulart Teixeira, capítulo 4, páginas 73–78. As fontes fundamentam o modelo 0/1, o exemplo 2×2, a solução de norma mínima por QR, os métodos iterativos e o gradiente descendente.
7. **M6 preparado:** `README.md` bilíngue, `docs/math_pt.md`, `docs/math_en.md`, `docs/references.md`, `CITATION.cff` e `.github/workflows/tests.yml`. A documentação inclui a distinção entre solução de norma mínima e imagem verdadeira, a dedução QR, equações normais, gradiente descendente/autovalores, equivalência das atualizações Gauss–Seidel/Kaczmarz no caso exato consistente e interpretação correta das métricas EXP5.
8. **Integração contínua:** o workflow está configurado para executar `python -m pytest -q` em pushes, pull requests e execução manual, usando Python 3.12. O workflow ainda não foi executado em GitHub Actions nesta atualização; sua aprovação só deve ser registrada após o push e o resultado verde no GitHub.
9. **Pacote e commits:** o ZIP `tomografia-cocada-m6-update.zip` contém os arquivos M6 e os novos documentos `Contexto_Trabalho_CoCADa - GPT (21).md` e `Historico_Conversa_CoCADa - GPT (11).md` sob `docs/context/`. O guia externo passa a `portfolio_commits - GPT (7).md` e não deve ser adicionado ao repositório. O commit sugerido para M6 é `docs: document the mathematical model and reproducible workflow`.
10. **Prazo e M7:** o prazo original de 23h59 de 16 dez. 2026 já transcorreu. O estudante não informou nesta conversa se o vídeo foi enviado; por isso M7 e a entrega acadêmica permanecem não confirmados, sem inferir atraso ou conclusão.

**Próximas versões:** `Contexto_Trabalho_CoCADa - GPT (22).md` e `Historico_Conversa_CoCADa - GPT (12).md`.

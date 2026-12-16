# Documento de contexto — Trabalho final de CoCADa
## Tema: Tomografia — reconstruir uma imagem a partir de projeções (Partes 1 e 3)

**Disciplina:** Computação Científica e Análise de Dados (CoCADa; código ICP248 no SIGA), UFRJ
**Entregável acadêmico:** vídeo de 15 a 20 minutos, referências incluídas
**Entregável paralelo:** artefato de portfólio profissional, documentado, reproduzível e referenciável
**Estado do projeto (dez. 2026):** tema, modelo, escopo, linguagem (Python) e arquitetura geral decididos (seção 10). Pendências na seção 10.3.

---

## 0. Instruções para a IA que receber este documento

1. Leia o documento inteiro antes de responder. Ele é a especificação atual do tema.
2. **Tema, modelo, escopo, linguagem e arquitetura geral estão decididos (seção 10).** Respeite-os. Resolva as pendências da seção 10.3 propondo e justificando, sem gerar código final nem tratar como aprovado o que o estudante ainda não confirmou.
3. O estudante quer **profundidade matemática** e clareza da ligação com o conteúdo de CoCADa. O núcleo é a modelagem `Ax = b`, o espaço nulo, a solução de norma mínima (via QR), mínimos quadrados e os métodos iterativos/gradiente descendente com análise de convergência por autovalores.
4. Distinga sempre três categorias: **(a)** o que está explicitamente nos materiais da disciplina, **(b)** extensões que exigem estudo adicional e **(c)** fatos que ainda precisam ser verificados. A seção 3 traz a proveniência; as seções 4 e 8 marcam as extensões com **[EXTERNO]**.
5. **Não afirme** que o método "recupera a imagem verdadeira". Com poucos raios o sistema tem infinitas soluções, e a solução de norma mínima é uma escolha (um critério), não uma recuperação. Veja a seção 7.
6. O estudante **não quer centrar o trabalho na Parte 2** (PCA, clusterização, K-means). SVD/pseudoinversa podem aparecer, no máximo, como observação.
7. Mantenha a intenção de portfólio: tudo deve poder ser verificado, reproduzido e documentado.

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

### 4.4. Grade N×N apenas com raios horizontais e verticais
Há `2N` raios. O posto é `2N − 1` (verificado numericamente para N = 3, 4, 5) e a dimensão do núcleo é `(N−1)²`. O núcleo é o conjunto das imagens com **todas as somas de linhas e de colunas nulas**; uma base natural é formada por padrões `+1 −1 / −1 +1` em blocos 2×2. Esboço da prova: as somas de linhas e colunas são `2N` funcionais lineares com uma única relação (a soma total comum), e o resto é independente.
**Conclusão:** quanto maior a grade, mais fantasmas, em proporção `(N−1)²` de `N²`. Raios em outros ângulos reduzem o núcleo (a dimensão exata para cada conjunto de ângulos deve ser **calculada**, não presumida).

**Direções adicionais (achados numéricos).** Considere quatro direções (horizontal, vertical e as duas diagonais), com raios como retas discretas. Posto observado: `N=2 → 4 (= n)`, `N=3 → 9 (= n)`, `N=5 → 21` (de 25), `N=8 → 39` (de 64), `N=16 → 87` (de 256). Para `N ≥ 3` o padrão observado é `rank = 6N − 9` (**conjectura a verificar e demonstrar**). Consequência: em `N = 64`, quatro direções dão posto ≈ 375 de 4096 incógnitas (núcleo de dimensão ≈ 3700), ou seja, a imagem seria quase inteiramente determinada pelo núcleo. Para reconstruir bem em `N = 64`, é preciso **muitas direções**. Com raios definidos pela regra `q·i − p·j = c` (direção `(p,q)`), observou-se posto completo em `N = 8` com direções de `|p|,q ≤ 2` e em `N = 16` com `|p|,q ≤ 3`; isso é compatível com o **critério de Katz** da transformada de Mojette **[EXTERNO, a verificar]**: unicidade se `Σ|pᵢ| ≥ N` ou `Σ qᵢ ≥ N`. Posto completo não implica bom condicionamento; isso deve ser medido.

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

**Cuidado com a hipótese (ponto técnico importante):** em tomografia, as linhas de `A` costumam ser **linearmente dependentes** (como no E5). O Gram-Schmidt clássico da disciplina assume vetores LI (caderno p. 12). Opções conceituais: (i) remover raios redundantes, caso em que `x_min` é o mesmo, se o sistema for consistente; (ii) tratar a redundância explicitamente (QR com pivoteamento ou pseudoinversa, **[EXTERNO]**). A escolha entre elas é decisão em aberto.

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
- Gauss-Seidel aplicado a `AAᵀy = b` é **equivalente ao algoritmo de Kaczmarz / ART** (cada passo projeta `x` sobre o hiperplano de um raio). **[EXTERNO]** É resultado conhecido; deve ser **derivado ou verificado** no trabalho, não só citado. Em teste no exemplo 2×2 (mesmo com `AAᵀ` singular, `b` consistente), a iteração convergiu para `x_min`.
- A convergência para matrizes definidas positivas é tema da apostila (cap. 4.4). Quando `AAᵀ` é só semidefinida (raios redundantes), a garantia usual não se aplica diretamente; a resposta correta é **questão em aberto** a investigar.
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
| EXP3 | Acrescentar direções de raios (diagonais, outros ângulos) | Posto crescendo, núcleo encolhendo; quantas direções bastam. | N/O |
| EXP4 | Reconstrução por norma mínima de um phantom com poucos ângulos | Artefatos/suavização: a imagem de norma mínima difere da verdadeira por um elemento do núcleo. | N |
| EXP5 | Ruído nas medições | Inconsistência, mínimos quadrados, erro vs. nível de ruído. | N |
| EXP6 | Gradiente descendente: verificar `lim x^k = x_min + P_N x⁰`, a taxa `max|1−αλᵢ|`, e divergência para `α > 2/λ_max` | Teoria prevendo o experimento (a "virada" matemática). | N |
| EXP7 | Gauss-Seidel/Kaczmarz vs. GD vs. QR direto | Custo, convergência, memória em `A` esparsa. | N/O |
| EXP8 | `x⁰ ≠ 0` | O limite desloca-se por `P_N x⁰`, ou seja, ilustra que a "solução" depende do chute inicial na direção do núcleo. | O |
| EXP9 | Comparar `x_min` vs. `x` de equações normais resolvidas literalmente (condicionamento) | `cond(AᵀA) = cond(A)²`; quando QR é preferível. | O |

**Fio condutor do experimento (provisório):** EXP1 → EXP2 → EXP4 → EXP5 → EXP6 → EXP7. Isso é um esboço de narrativa, não um plano de implementação nem a estrutura final do vídeo.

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
- Geometria de raios mais realista (comprimentos de interseção, feixes em leque).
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

### 9.1. Estrutura do repositório (esboço)

```
tomografia-cocada/
├── README.md              # português primeiro, inglês depois; resultados-chave e como reproduzir
├── docs/                  # dedução matemática e registro de decisões (PT principal, EN secundário)
├── src/tomo/              # matriz A, solvers próprios, phantoms
├── tests/                 # casos de referência (E5, rank 2N−1) e comparação com bibliotecas
├── experiments/           # um script por experimento (EXP1…EXP9), semente fixa
├── results/               # figuras e dados gerados
└── pyproject.toml         # dependências com versões fixadas
```


---

## 10. Requisitos e decisões do projeto

### 10.1. Tema, modelo e escopo

| Item | Requisito |
|---|---|
| Tema | Tomografia: reconstruir uma imagem a partir de projeções (Partes 1 e 3). |
| Modelo de `A` | `Aᵢⱼ ∈ {0,1}`, como no livro e no caderno. O trabalho **cita explicitamente** as alternativas **[EXTERNO]**: comprimentos de interseção raio-pixel e a medição como logaritmo da atenuação da intensidade (lei de Beer-Lambert), como justificativa da simplificação. |
| Imagens | Duas, sintéticas: o **boneco de palitos do caderno** (p. 18, grade 5×5, binário) e o **Shepp-Logan** (tons de cinza). |
| Grades | **N = 2** (exemplo exato do livro, seção 1.1.5 e exercício E5, p. impressa 78), **N = 5** (boneco) e **N = 64** (Shepp-Logan, `n = 4096` incógnitas), para mostrar como o aumento de `N` afeta a reconstrução. |
| Raios redundantes | No caso didático, **removidos** (mantém válido o Gram-Schmidt do caderno, que exige linhas LI). Tratamento explícito (QR com pivoteamento/pseudoinversa) só se sobrar tempo. Nos experimentos com ruído, equação normal e gradiente descendente não exigem posto completo. |
| Ruído e *inverse crime* | Dois regimes. Experimentos sobre núcleo e norma mínima: dados **sem ruído**, com o *inverse crime* declarado no vídeo (gerar e reconstruir com a mesma `A`). Experimentos de robustez: **ruído gaussiano aditivo em `b`**, em alguns níveis relativos. O *inverse crime* não será quebrado (falta um segundo modelo natural com 0/1); apenas discutido como limitação. |
| Métodos | **Núcleo:** QR para a norma mínima; gradiente descendente (caderno p. 46–48); Gauss-Seidel sobre `AAᵀy = b`, com **derivação** da equivalência com Kaczmarz. **Opcional:** Jacobi sobre `AᵀA`, como comparação curta. |
| Extensões | Praticamente nenhuma. Uma frase sobre o que vem depois (não negatividade, Tikhonov, retroprojeção filtrada) e no máximo **uma** extensão pequena **[EXTERNO]**: parada antecipada do gradiente descendente com ruído. |
| Formato | **Experimentos pré-definidos e reproduzíveis** (figuras e animações geradas por scripts, resultados registrados). Aplicação interativa só como bônus posterior. |

### 10.2. Tecnologia e organização

| Item | Requisito |
|---|---|
| Linguagem | **Python.** |
| Princípio 1 | **Núcleo próprio, bibliotecas como oráculo.** A construção de `A`, o Gram-Schmidt e a solução `x = Q(Rᵀ)⁻¹b`, o gradiente descendente e o Gauss-Seidel/Kaczmarz são implementados em NumPy pelo estudante. `numpy.linalg.qr`, `scipy.linalg.lstsq` e `numpy.linalg.pinv` entram apenas nos **testes**, para conferir o código próprio. |
| Bibliotecas | NumPy (núcleo), SciPy (`sparse`, para armazenar `A`), Matplotlib (figuras e animações), scikit-image (apenas para obter e redimensionar o Shepp-Logan), pytest (testes). Sem Jupyter, PyTorch ou frameworks de ML; notebooks só para visualização, se necessário. |
| Boneco de palitos | Definido **diretamente no código como uma matriz 5×5 de zeros e uns**, copiada do padrão do caderno (p. 18), sem biblioteca nem arquivo de imagem. |
| Custo em N = 64 | O Gram-Schmidt próprio é adequado para N = 2 e N = 5. Em N = 64 ele fica lento e perde ortogonalidade quando há raios quase dependentes; isso será tratado como **experimento** (Gram-Schmidt próprio vs. QR de biblioteca em estabilidade e tempo). A reconstrução em N = 64 usa o QR de biblioteca ou os métodos iterativos. |
| Idioma | Trabalho **bilíngue**, com o **português como língua principal** (aparece primeiro) e o **inglês como versão secundária**, em README e documentação. Objetivo primário: acadêmico; secundário: alcance de portfólio. |
| Idioma do código | Identificadores e docstrings em **inglês**; comentários explicativos em **português**. |
| Orçamento de tempo do vídeo | Total de ~19 min (limite 15–20), distribuído conforme a tabela abaixo. **Princípio:** o professor já domina o conteúdo, então as deduções entram como **recordação objetiva** dos passos essenciais (sem ensinar); o espaço do vídeo valoriza o **que foi produzido** (experimentos, resultados, análises). As deduções não podem faltar, porque a avaliação verifica a ligação com a disciplina. |

**Distribuição do vídeo:**

| Bloco | Min | Conteúdo |
|---|---|---|
| Abertura e problema | 1,5 | Tomografia, motivação, pergunta central |
| Modelo e exemplo 2×2 | 3,5 | `Ax = b`, posto, núcleo, imagem verdadeira vs. norma mínima (exercício E5 do livro) |
| Grade `N×N` | 2 | Posto e fantasmas como imagens; efeito das direções de raios |
| Norma mínima por QR | 3,5 | `x = Q(Rᵀ)⁻¹b` |
| Reconstruções | 2 | Boneco, Shepp-Logan, efeito de `N` (2 → 5 → 64) |
| Ruído e mínimos quadrados | 1,5 | Equação normal, robustez |
| Iterativos | 3,5 | Gradiente descendente, autovalores, Gauss-Seidel ≡ Kaczmarz |
| Conclusões e limites | 1 | O que se afirma e o que não |
| Referências | 0,5 | |

Se apertar, o primeiro corte é o Jacobi (já opcional) e a parada antecipada; as deduções de QR e de convergência não são reduzidas.
| Reprodutibilidade | Cada experimento roda com um comando, semente e parâmetros registrados; testes com valores conhecidos (por exemplo, o 2×2 do E5 com `x_min = (1.5, 3.5, 2.5, 4.5)` e `rank = 2N−1`); dependências com versões fixadas; integração contínua no GitHub rodando os testes; licença (por exemplo MIT) e `CITATION.cff`. |
| Estrutura do repositório (esboço) | Ver seção 9.1. |

### 10.3. Pendências

1. **Convenção do 0/1 para raios** (quais pixels cada raio "toca") e **conjunto de direções** a usar. Há uma proposta em avaliação (seção 4.4): raios como retas discretas `q·i − p·j = c`.
2. **Níveis de ruído** exatos (por exemplo, 0%, 1%, 5%).
3. **Ferramentas de hospedagem e de edição/gravação do vídeo.**

---

## 11. Referências e proveniência

### 11.1. Materiais da disciplina
- UFRJ/SIGA. *ICP248 — Computação Científica e Análise de Dados* (ementa). Consultada em 15 dez. 2026. https://www.siga.ufrj.br/sira/repositorio-curriculo/disciplinas/EB969EC3-0A2A-0890-4824-AA596BC30556.html
- PEREIRA, J. V. L.; PAIXÃO, J. A. R. *Computação Científica e Análise de Dados*. Rio de Janeiro, 14 out. 2026. Seção 1.1.5 (Tomografia), Figura F7, Exercício E5.
- *Caderno CoCADa — Juliana* (anotações manuscritas); páginas listadas na seção 3.
- TEIXEIRA, M. G. *Apostila de CoCADa*. Abr. 2026. Cap. 4 (Métodos iterativos).
- *Sugestões de Temas.pdf* (material informal do professor): itens 5(b), 7(f), 85.

### 11.2. Referências externas candidatas (**conferir os dados antes de citar**)
- Kaczmarz, S. (1937), método de projeções sucessivas (origem do que hoje se chama ART/Kaczmarz).
- Gordon, Bender & Herman (1970), "Algebraic Reconstruction Techniques (ART)…", *Journal of Theoretical Biology* (ART em tomografia).
- Kak & Slaney, *Principles of Computerized Tomographic Imaging* (SIAM).
- Hansen, P. C., *Discrete Inverse Problems: Insight and Algorithms* (SIAM) (regularização, semi-convergência).
- Trefethen & Bau, *Numerical Linear Algebra*; Boyd & Vandenberghe, *Introduction to Applied Linear Algebra*; Solomon, *Numerical Algorithms* (bibliografia da ementa; verificar quais capítulos tratam de norma mínima, QR e métodos iterativos).

---

## 12. Prompt de continuidade (copie como primeira mensagem de uma nova conversa, junto com este arquivo)

> Estou desenvolvendo o trabalho final de Computação Científica e Análise de Dados (CoCADa, UFRJ). Leia o documento de contexto anexado e trate-o como a especificação atual do tema: **tomografia — reconstruir uma imagem a partir de projeções**, ligando Parte 1 (sistemas lineares, núcleo, norma mínima, QR, mínimos quadrados) e Parte 3 (métodos iterativos, gradiente descendente, autovalores e convergência). O entregável é um vídeo de 15 a 20 minutos com referências, avaliado pela profundidade matemática e pela ligação clara com o conteúdo da disciplina; também quero que o resultado vire um artefato de portfólio profissional bem documentado e reproduzível. Não quero centrar o trabalho em PCA, clusterização ou K-means.
>
> **Importante: tema, modelo, escopo, linguagem (Python) e arquitetura geral estão decididos (seção 10). Resolva as pendências da seção 10.3 propondo e justificando, e não gere código final nem trate como aprovado o que eu ainda não confirmei.** Distinga sempre o que está nos materiais da disciplina do que é extensão, e verifique antes de afirmar qualquer equivalência ou resultado de convergência. Comece resumindo, com suas palavras, o problema, as decisões da seção 10 e as pendências.

---

## 13. Resumo executivo

Reconstruir uma imagem a partir de projeções por raios X leva, no modelo simplificado da disciplina, ao sistema `Ax = b`: cada pixel é uma incógnita, cada raio é uma equação com coeficientes 0/1. Com poucos raios há mais incógnitas que equações e `A` tem núcleo: existem imagens ("fantasmas") invisíveis a todas as medições, e o sistema tem infinitas soluções. No exemplo 2×2 do livro, `rank(A) = 3`, o núcleo é gerado por `(1,−1,−1,1)` e um raio diagonal restaura a unicidade. Escolhe-se a solução de **norma mínima**, que se obtém por QR de `Aᵀ` (`x = Q(Rᵀ)⁻¹b`), e, com dados ruidosos, por **mínimos quadrados**. Como `A` é esparsa e grande, estudam-se métodos iterativos: o **gradiente descendente** `x^{k+1} = (I − αAᵀA)x^k + αAᵀb` converge, se `α < 2/λ_max`, para `x_min + P_N x⁰`, que é a solução de norma mínima quando `x⁰ = 0`, com taxa dada pelos autovalores de `AᵀA`; Gauss-Seidel sobre `AAᵀy = b` corresponde ao método de Kaczmarz (ART). O trabalho deve deixar claro o que a matemática permite afirmar (a parte invisível é inatingível sem hipóteses extras; norma mínima é um critério, não a verdade) e o que fica fora do modelo (física real, não negatividade, retroprojeção filtrada).

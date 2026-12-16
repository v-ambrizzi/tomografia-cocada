# Métodos de reconstrução — M4

Este documento registra as deduções utilizadas pelos solucionadores do projeto. A fatoração QR, o gradiente descendente e os métodos de Gauss-Seidel pertencem aos conteúdos de CoCADa indicados no Caderno. A equivalência entre Gauss-Seidel em `A Aᵀ y = b` e as projeções cíclicas de Kaczmarz é uma derivação complementar, identificada como tal.

## 1. Solução de norma mínima por QR de `Aᵀ`

Considere um sistema exato e consistente `A x = b`, com `A` tendo `m` linhas e `n` colunas. Como algumas equações podem ser redundantes, selecionamos `r = rank(A)` linhas linearmente independentes. Denotamos por `B` a matriz formada por essas linhas e por `c` as componentes correspondentes de `b`. A consistência garante que resolver `B x = c` equivale a satisfazer o sistema original.

Fatoramos a transposta:

\[
B^T = Q R,
\]

onde as colunas de `Q` são ortonormais e `R` é triangular superior e inversível. Transpondo:

\[
B = R^T Q^T.
\]

Logo, `B x = c` equivale a

\[
R^T Q^T x = c.
\]

Defina `v` como a solução de `R^T v = c`, calculada por substituição direta. Então `Q^T x = v`. Como as colunas de `Q` são ortonormais, qualquer solução pode ser escrita como

\[
x = Qv + z,\qquad Q^T z=0.
\]

Os dois termos são ortogonais, portanto

\[
\|x\|_2^2=\|Qv\|_2^2+\|z\|_2^2
=\|v\|_2^2+\|z\|_2^2.
\]

O menor valor ocorre em `z=0`. Assim,

\[
\boxed{x_{\min}=Qv=Q(R^T)^{-1}c.}
\]

No código, `minimum_norm_solution_qr` seleciona um subconjunto máximo de linhas independentes por Gram-Schmidt modificado, fatoriza `B.T` com uma segunda passagem de ortogonalização e resolve o sistema triangular inferior sem chamar uma rotina pronta de QR ou de solução linear. Ao final, confere o resíduo no sistema original; uma entrada inconsistente é rejeitada.

## 2. QR para mínimos quadrados com posto-coluna completo

Quando `A` tem posto-coluna completo e `m >= n`, aplicamos Gram-Schmidt às colunas:

\[
A=QR,\qquad Q^TQ=I.
\]

O vetor que minimiza `\|Ax-b\|_2` satisfaz

\[
Rx=Q^Tb.
\]

Como `R` é triangular superior e inversível, obtemos a solução por substituição retroativa. Essa é a implementação de `least_squares_qr`. Ela é utilizada apenas nas matrizes pequenas definidas no projeto; não se aplica QR denso à matriz de `N=64`.

## 3. Gradiente descendente para `E(x)=½||Ax-b||²`

A função objetivo é

\[
E(x)=\frac12\|Ax-b\|_2^2,
\qquad \nabla E(x)=A^T(Ax-b).
\]

A iteração do gradiente descendente é

\[
x^{k+1}=x^k-\alpha A^T(Ax^k-b)
=(I-\alpha A^TA)x^k+\alpha A^Tb.
\]

Definindo `H=AᵀA`, temos uma matriz simétrica semidefinida positiva. Se `λᵢ` é um autovalor de `H`, a componente correspondente da iteração homogênea é multiplicada por

\[
\mu_i=1-\alpha\lambda_i.
\]

Para todo autovalor positivo, a contração exige

\[
|1-\alpha\lambda_i|<1
\quad\Longleftrightarrow\quad
0<\alpha<\frac{2}{\lambda_{\max}}.
\]

Os autovalores nulos correspondem ao núcleo de `A`; nessas direções `μᵢ=1`. Além disso, `Aᵀb` é ortogonal ao núcleo, pois `Av=0` implica `vᵀAᵀb=(Av)ᵀb=0`. Portanto, a componente inicial de `x⁰` no núcleo permanece constante, enquanto as componentes no espaço ortogonal ao núcleo convergem para a solução de mínimos quadrados de norma mínima:

\[
\lim_{k\to\infty}x^k=x_{\min}+P_{N(A)}x^0.
\]

Em particular, com `x⁰=0`, o limite é `x_min`. O fator de contração das componentes não nulas é governado por

\[
\max_{\lambda_i>0}|1-\alpha\lambda_i|.
\]

A rotina `gradient_descent` opera por produtos matriz-vetor e aceita matrizes densas ou esparsas. O passo `alpha` é fornecido pelo chamador, permitindo demonstrar tanto a convergência quanto a divergência quando o limite é ultrapassado.

## 4. Gauss-Seidel em `A Aᵀ y=b` e Kaczmarz — derivação complementar

Considere um sistema exato e consistente, e escreva a linha `i` de `A` como `a_i^T`. Defina

\[
G=AA^T,\qquad G_{ij}=a_i^Ta_j,
\qquad x=A^Ty.
\]

Uma atualização de coordenada do método de Gauss-Seidel para `G y=b`, ao atualizar a componente `i`, satisfaz

\[
y_i^{\mathrm{novo}}=
\frac{b_i-\sum_{j<i}G_{ij}y_j^{\mathrm{novo}}
-\sum_{j>i}G_{ij}y_j^{\mathrm{antigo}}}{G_{ii}}.
\]

Antes dessa atualização, denote por `x` o vetor `Aᵀy` formado com as componentes já atualizadas na varredura e as demais ainda antigas. Então

\[
a_i^Tx=\sum_jG_{ij}y_j.
\]

Como `G_{ii}=a_i^Ta_i=\|a_i\|_2^2`, isolando a variação `\delta_i=y_i^{\mathrm{novo}}-y_i^{\mathrm{antigo}}`, obtemos

\[
\delta_i=\frac{b_i-a_i^Tx}{\|a_i\|_2^2}.
\]

A atualização induzida em `x=Aᵀy` é

\[
x^{\mathrm{novo}}=x+\delta_i a_i
=x+\frac{b_i-a_i^Tx}{\|a_i\|_2^2}a_i,
\]

que é exatamente a projeção de Kaczmarz sobre a equação `a_iᵀx=b_i`. Portanto, com a mesma ordem de linhas e o mesmo chute inicial, cada atualização de coordenada em Gauss-Seidel corresponde à atualização de projeção de Kaczmarz.

**Hipóteses e limite:** a comparação do projeto usa o sistema exato e consistente. `AAᵀ` pode ser singular quando há linhas redundantes; não se afirma uma garantia geral de convergência de Gauss-Seidel para qualquer sistema semidefinido. Também não se aplica esse procedimento ao caso ruidoso inconsistente do M5. Nesse caso, o método previsto é gradiente descendente sobre a função de mínimos quadrados.

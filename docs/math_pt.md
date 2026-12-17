# Formulação matemática e métodos

Este documento apresenta as deduções centrais do projeto no nível de desenvolvimento do Caderno de CoCADa. A tomografia é usada como aplicação de sistemas lineares, posto, núcleo, QR, mínimos quadrados e métodos iterativos. A modelagem física completa de um tomógrafo não faz parte do escopo.

## 1. Discretização e sistema linear

Representamos um corte da imagem por uma grade de \(N\times N\) pixels. Cada pixel tem uma densidade desconhecida. Ao empilhar os pixels em ordem *row-major*, obtemos

\[
x\in\mathbb{R}^{n},\qquad n=N^2.
\]

Cada feixe fornece uma medição, e todas as medições formam \(b\in\mathbb{R}^{m}\). No modelo simplificado, um pixel contribui integralmente para um raio ou não contribui. Assim,

\[
b_i=\sum_{j=1}^{n}A_{ij}x_j,\qquad Ax=b,
\]

com \(A_{ij}\in\{0,1\}\). Uma linha de \(A\) representa um raio; uma coluna representa um pixel.

### 1.1. Construção das retas discretas

Os pixels são indexados por \((i,j)\), com \(0\leq i,j<N\). Uma direção primitiva é um par inteiro \((p,q)\), com \(q\geq0\); para \(q=0\), usa-se a convenção \(p=1\). O índice do raio que contém o pixel é

\[
c=qi-pj.
\]

Para cada direção, pixels com o mesmo valor de \(c\) pertencem ao mesmo raio. Cada classe não vazia gera uma linha de \(A\), preenchida com 1 nas posições dos pixels pertencentes a ela e 0 nas demais. A implementação usa apenas aritmética inteira para essa associação.

A rotina `directions_for_order(k)` inclui \((1,0)\) e os pares coprimos que satisfazem \(|p|\leq k\) e \(1\leq q\leq k\), em ordem determinística. A função `build_ray_matrix` produz a matriz densa; `build_sparse_ray_matrix` constrói a representação esparsa CSR diretamente.

## 2. Exemplo de referência: exercício E5 (grade 2×2)

Ordenando os pixels como \(x=(x_1,x_2,x_3,x_4)^T\), com os dois primeiros na linha superior, os feixes horizontais e verticais medem

\[
h_1=x_1+x_2,\quad h_2=x_3+x_4,\quad
v_1=x_1+x_3,\quad v_2=x_2+x_4.
\]

Na ordem \((h_1,h_2,v_1,v_2)\), o sistema é

\[
\underbrace{\begin{bmatrix}
1&1&0&0\\
0&0&1&1\\
1&0&1&0\\
0&1&0&1
\end{bmatrix}}_{A}
\begin{bmatrix}x_1\\x_2\\x_3\\x_4\end{bmatrix}
=
\underbrace{\begin{bmatrix}5\\7\\4\\8\end{bmatrix}}_{b}.
\]

As quatro linhas são linearmente dependentes, pois a massa total medida horizontalmente é igual à massa total medida verticalmente:

\[
h_1+h_2=v_1+v_2.
\]

Portanto, \(\det(A)=0\) e \(\operatorname{rank}(A)=3\). O núcleo tem dimensão 1 e é gerado por

\[
n=\begin{bmatrix}1&-1&-1&1\end{bmatrix}^{T},\qquad An=0.
\]

Uma solução particular é

\[
x_0=\begin{bmatrix}1.5&3.5&2.5&4.5\end{bmatrix}^{T}.
\]

Todas as soluções são

\[
x=x_0+t n,\qquad t\in\mathbb{R}.
\]

A imagem \(x_{true}=(2,3,2,5)^T\) corresponde a \(x_0+0.5n\) e produz exatamente as mesmas medições. Isso demonstra que as medições não distinguem essas imagens: a solução de norma mínima não deve ser apresentada como recuperação garantida da imagem verdadeira.

### 2.1. Por que a solução particular é a de norma mínima

Neste exemplo,

\[
x_0^Tn=1.5-3.5-2.5+4.5=0.
\]

Logo, para qualquer \(t\),

\[
\|x_0+tn\|_2^2
=\|x_0\|_2^2+2t x_0^Tn+t^2\|n\|_2^2
=\|x_0\|_2^2+t^2\|n\|_2^2.
\]

O mínimo ocorre em \(t=0\), portanto \(x_{min}=x_0\). A componente que pode ser adicionada sem alterar as medições é justamente a componente no núcleo.

Acrescentar o feixe diagonal \(x_1+x_4\) fornece uma medição que não anula o vetor \(n\). O posto passa a 4 e, para medições consistentes, a solução torna-se única.

## 3. Solução de norma mínima por QR

Considere o caso subdeterminado e exato em que \(A\in\mathbb{R}^{m\times n}\), \(m<n\), e as \(m\) linhas de \(A\) são linearmente independentes. A solução procurada é

\[
x_{min}=\underset{x}{\operatorname{argmin}}\;\|x\|_2^2
\quad\text{sujeito a}\quad Ax=b.
\]

Fatoramos a transposta:

\[
A^T=QR,
\]

em que \(Q\in\mathbb{R}^{n\times m}\) tem colunas ortonormais e \(R\in\mathbb{R}^{m\times m}\) é triangular superior e inversível. Transpondo,

\[
A=R^TQ^T.
\]

Assim, a restrição \(Ax=b\) equivale a

\[
R^TQ^Tx=b
\quad\Longleftrightarrow\quad
Q^Tx=v,
\]

em que \(v\) é obtido pela substituição direta no sistema triangular inferior

\[
R^Tv=b.
\]

Como as colunas de \(Q\) são ortonormais, podemos decompor qualquer solução como

\[
x=Qv+z,\qquad Q^Tz=0.
\]

Os vetores \(Qv\) e \(z\) são ortogonais. Portanto,

\[
\|x\|_2^2=\|Qv\|_2^2+\|z\|_2^2
=\|v\|_2^2+\|z\|_2^2.
\]

O menor valor ocorre quando \(z=0\), e obtemos

\[
\boxed{x_{min}=Qv=Q(R^T)^{-1}b.}
\]

Na implementação, não se calcula a inversa de \(R^T\) explicitamente: resolve-se o sistema triangular. Quando as linhas de \(A\) são dependentes, o Gram–Schmidt do Caderno não pode ser aplicado indistintamente a todas elas. No caso exato e consistente, `minimum_norm_solution_qr` seleciona linhas independentes antes de fatorar. No caso ruidoso, não se removem observações: utiliza-se o problema de mínimos quadrados com todas as linhas.

## 4. Mínimos quadrados para medições inconsistentes

Com ruído aditivo,

\[
b=A x_{true}+\varepsilon.
\]

Em geral, o vetor observado \(b\) não pertence ao espaço-coluna de \(A\), de modo que não existe \(x\) que satisfaça exatamente \(Ax=b\). Procuramos então minimizar o resíduo:

\[
E(x)=\frac12\|Ax-b\|_2^2.
\]

Anulando o gradiente,

\[
\nabla E(x)=A^T(Ax-b)=0,
\]

obtemos as equações normais

\[
\boxed{A^TAx=A^Tb.}
\]

Se \(A\) tem posto-coluna completo, a solução de mínimos quadrados é única e pode ser calculada por QR de \(A\):

\[
A=QR,\qquad Rx=Q^Tb.
\]

Se \(A\) tem núcleo não trivial, \(A^TA\) é singular e pode haver várias soluções de mínimos quadrados. O critério usado no projeto é selecionar, entre elas, a de menor norma.

## 5. Gradiente descendente e autovalores

Defina

\[
H=A^TA,\qquad E(x)=\frac12\|Ax-b\|_2^2.
\]

Então

\[
\nabla E(x)=A^T(Ax-b)=Hx-A^Tb.
\]

Com passo constante \(\alpha>0\), a atualização do gradiente descendente é

\[
\boxed{x^{(k+1)}=(I-\alpha H)x^{(k)}+\alpha A^Tb.}
\]

A matriz de iteração é \(M=I-\alpha H\). Como \(H\) é simétrica positiva semidefinida, seus autovalores são não negativos. Para um autovalor positivo \(\lambda_i\), o componente correspondente do erro é multiplicado por

\[
\mu_i=1-\alpha\lambda_i.
\]

Para que esse componente decaia, é necessário

\[
|1-\alpha\lambda_i|<1.
\]

Uma condição suficiente que vale simultaneamente para todos os autovalores positivos é

\[
\boxed{0<\alpha<\frac{2}{\lambda_{max}(A^TA)}.}
\]

Se \(A\) tem núcleo, existem autovalores nulos. Para eles, \(\mu_i=1\): a componente inicial nessa direção não é alterada. Além disso, \(A^Tb\) é ortogonal ao núcleo, pois, para \(v\in\mathcal{N}(A)\),

\[
v^TA^Tb=(Av)^Tb=0.
\]

Assim, os componentes associados a autovalores positivos convergem para a solução de mínimos quadrados, enquanto a componente inicial no núcleo permanece constante. O limite é

\[
\boxed{\lim_{k\to\infty}x^{(k)}=x_{LS,min}+P_{\mathcal{N}(A)}x^{(0)},}
\]

em que \(x_{LS,min}\) é a solução de mínimos quadrados de norma mínima e \(P_{\mathcal{N}(A)}\) é a projeção ortogonal no núcleo. No caso exato e consistente, \(x_{LS,min}=x_{min}\). Com \(x^{(0)}=0\), o limite é a solução de norma mínima.

A taxa de convergência nas direções observáveis depende do maior valor de \(|1-\alpha\lambda_i|\) para \(\lambda_i>0\). Um autovalor positivo muito pequeno em relação a \(\lambda_{max}\) torna a convergência lenta.

### 5.1. Passo usado no EXP5

No EXP5, \(A\) tem entradas 0/1 e 200 elementos não nulos. Portanto,

\[
\operatorname{tr}(A^TA)=\|A\|_F^2=200,
\qquad \lambda_{max}(A^TA)\leq\operatorname{tr}(A^TA).
\]

Foi escolhido \(\alpha=0.005=1/200\), que satisfaz a condição suficiente acima.

## 6. Gauss–Seidel em \(AA^T\) e Kaczmarz

Seja \(a_i^T\) a linha \(i\) de \(A\), interpretada como vetor-coluna \(a_i\) ao escrever atualizações. No sistema exato e consistente, considere

\[
AA^Ty=b,\qquad x=A^Ty.
\]

Defina \(G=AA^T\). Uma varredura de Gauss–Seidel em \(Gy=b\) atualiza a coordenada \(i\) por

\[
y_i^{new}=\frac{b_i-\sum_{j<i}G_{ij}y_j^{new}-\sum_{j>i}G_{ij}y_j^{old}}{G_{ii}}.
\]

Durante essa atualização, seja \(x^{(i-1)}=A^Ty^{mixed}\), em que as coordenadas anteriores já foram atualizadas e as posteriores ainda mantêm os valores antigos. Como \(G_{ij}=a_i^Ta_j\) e \(G_{ii}=\|a_i\|_2^2\), a expressão anterior equivale a

\[
y_i^{new}-y_i^{old}
=\frac{b_i-a_i^Tx^{(i-1)}}{\|a_i\|_2^2}.
\]

Como \(x=A^Ty\), a mudança em \(x\) é

\[
\begin{aligned}
x^{(i)}
&=x^{(i-1)}+(y_i^{new}-y_i^{old})a_i\\
&=x^{(i-1)}+
\frac{b_i-a_i^Tx^{(i-1)}}{\|a_i\|_2^2}a_i.
\end{aligned}
\]

Essa é exatamente a atualização cíclica de Kaczmarz: projeta-se a estimativa atual no hiperplano da equação \(a_i^Tx=b_i\). Portanto, as atualizações de Gauss–Seidel no sistema de Gram e as projeções de Kaczmarz coincidem, passo a passo, no arranjo exato e consistente considerado.

Essa identidade entre atualizações não autoriza utilizar esse procedimento como solver dos dados inconsistentes do EXP5. Além disso, quando as linhas são dependentes, \(AA^T\) é semidefinida e singular; não se deve invocar automaticamente um teorema de convergência que exige matriz definida positiva. O projeto limita a comparação ao caso exato e consistente definido nos experimentos.

## 7. Ruído relativo do EXP5

Para cada nível \(\rho\in\{0,0.01,0.05\}\), gere \(z\sim\mathcal{N}(0,I)\) e defina

\[
\varepsilon=\rho\|b\|_2\frac{z}{\|z\|_2},\qquad b_{noisy}=b+\varepsilon.
\]

A semente fixa `20261216` permite reproduzir a perturbação. Reiniciar a semente para cada nível preserva a mesma direção aleatória normalizada e altera apenas sua amplitude. Dentro de cada nível, gradiente descendente e QR recebem exatamente o mesmo vetor \(b_{noisy}\).

O EXP5 usa o phantom 5×5 com \(k=2\): \(A\) tem dimensão 80×25, 200 elementos não nulos e posto-coluna completo 25. Com \(\rho>0\), o sistema é geralmente inconsistente e os dois métodos resolvem o problema de mínimos quadrados. O relatório registra separadamente:

- a razão \(\|\varepsilon\|_2/\|b\|_2\);
- o resíduo das medições \(\|A\hat x-b_{noisy}\|_2\);
- o erro relativo conhecido da imagem \(\|\hat x-x_{true}\|_2/\|x_{true}\|_2\);
- a distância entre as soluções de gradiente descendente e QR.

Essas métricas não são intercambiáveis. Um resíduo maior com ruído não significa, por si só, que o algoritmo esteja errado: o modelo observado pode não admitir solução exata.

## 8. Resultados selecionados e limites

| Caso | Dimensão de \(A\) | Posto de referência | Nulidade |
|---|---:|---:|---:|
| E5, 2×2, apenas horizontal/vertical | 4×4 | 3 | 1 |
| N=5, \(k=1\) | 28×25 | 21 | 4 |
| N=5, \(k=2\) | 80×25 | 25 | 0 |
| N=64, \(k=3\) | 3410×4096 | 2727 (numérico) | 1369 (referência numérica) |
| N=64, \(k=5\) | 13898×4096 | 4096 (posto-coluna completo certificado por GF(2)) | 0 |

O posto modular em \(GF(2)\) é um limite inferior para o posto real. Quando esse limite alcança o número de colunas, como no caso N=64, \(k=5\), fica certificado que o posto-coluna é completo. Quando o posto modular é menor, ele não prova sozinho a igualdade com o posto real; por isso o valor 2727 em N=64, \(k=3\), é identificado como referência numérica.

O modelo assume pixels constantes, geometria discreta conhecida e medições lineares. A imagem verdadeira pode ter componentes no núcleo; a solução de norma mínima escolhe uma entre as soluções compatíveis, mas não recupera a informação que os raios não mediram. Densidades negativas, regularização, comprimentos reais de interseção, Beer–Lambert e algoritmos clínicos de reconstrução estão fora do escopo implementado.

## Proveniência didática

- **Livro de Pereira & Paixão:** seção 1.1.5, Figura F7, páginas impressas 11–12 (modelo 2×2) e Exercício E5, página impressa 78.
- **Caderno CoCADa:** página 18 (phantom 5×5, raios e infinitas soluções); páginas 19–20 (dedução da norma mínima por QR); páginas 20–21 (exemplo e projeção ortogonal).
- **Apostila de Marcello Goulart Teixeira:** capítulo 4, em especial páginas 73–78 (convergência de métodos iterativos, Gauss–Jacobi/Seidel e método dos gradientes).

Para a lista bibliográfica completa, consulte [`references.md`](references.md).

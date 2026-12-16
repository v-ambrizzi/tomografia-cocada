# M5 — Ruído gaussiano relativo nas medições

## 1. Modelo

No caso sem ruído, as medições são `b = A x_true`. Em M5, perturbamos o vetor de medições:

\[
 b_{\mathrm{ruidoso}} = b + \varepsilon.
\]

Para um nível relativo `rho >= 0`, geramos `z ~ N(0,I)` e normalizamos sua direção:

\[
\varepsilon = \rho\,\|b\|_2\,\frac{z}{\|z\|_2}.
\]

Assim, para `b != 0` e `rho > 0`, vale por construção:

\[
\frac{\|\varepsilon\|_2}{\|b\|_2}=\rho.
\]

O nível `rho` controla a norma do ruído, não o valor de cada componente. A normalização é importante porque torna comparáveis os níveis de perturbação independentemente da escala das medições.

## 2. Reprodutibilidade e comparação justa

A função `add_relative_gaussian_noise` em `src/tomo/noise.py` recebe uma semente inteira e devolve um objeto `NoiseSample` com:

- `clean_measurements`: vetor original;
- `perturbation`: vetor `epsilon` gerado;
- `noisy_measurements`: soma `b + epsilon`;
- `relative_noise`: nível `rho`;
- `seed`: semente informada.

A perturbação é gerada **uma única vez para cada nível** e o mesmo vetor `b_noisy` é fornecido aos métodos comparados. Isso evita comparar algoritmos em realizações de ruído diferentes. A mesma semente é usada para os três níveis; portanto, a direção aleatória `z/||z||` é mantida, variando apenas a magnitude de `epsilon`.

Para `rho=0`, a perturbação é exatamente zero. Se `b` for o vetor nulo, o ruído também será nulo, pois o nível relativo à norma de `b` não permite uma perturbação não nula nessa definição.

## 3. Experimento EXP5

O experimento utiliza o phantom binário 5×5 do Caderno CoCADa e as direções `k=2`. Nesse caso:

- `A` tem dimensão `80 x 25`;
- `A` tem posto-coluna completo 25;
- o sistema sem ruído determina unicamente a imagem verdadeira.

Essa escolha isola o efeito do ruído: não há ambiguidade de núcleo no caso 5×5 com `k=2`. O experimento considera `rho` em `{0, 0.01, 0.05}` e semente fixa `20261216`.

Para cada nível:

1. gera `epsilon` e `b_noisy` uma única vez;
2. resolve o problema de mínimos quadrados por gradiente descendente sobre `0.5 ||A x - b_noisy||^2`, usando a matriz CSR;
3. compara a solução iterativa com `least_squares_qr`, uma segunda implementação própria adequada ao pequeno caso denso;
4. mede o resíduo de mínimos quadrados e o erro relativo de reconstrução `||x_hat - x_true|| / ||x_true||`.

O passo do gradiente é `alpha = 1/nnz(A) = 1/200`. Como `A` tem entradas 0/1,

\[
\lambda_{\max}(A^T A)\leq \operatorname{tr}(A^T A)=\|A\|_F^2=\operatorname{nnz}(A)=200.
\]

Logo `alpha=0.005` satisfaz a condição suficiente `0 < alpha < 2/lambda_max`.

## 4. Como interpretar os resultados

Com `rho=0`, `b` é consistente e o gradiente converge para a imagem verdadeira, dentro da tolerância numérica. Para `rho>0`, em geral `b_noisy` não pertence ao espaço-coluna de `A`: não há `x` que satisfaça `A x = b_noisy` exatamente. O objetivo passa a ser minimizar o resíduo quadrático.

É importante distinguir:

- **resíduo de medição:** `||A x_hat - b_noisy||`, que mede a parte da perturbação que não pode ser explicada pelo modelo;
- **erro de reconstrução:** `||x_hat - x_true||`, que mede a diferença entre a imagem estimada e o phantom original.

Essas grandezas não são iguais. Parte do ruído pode ser absorvida pela solução como alteração da imagem, e a parte restante aparece como resíduo. Portanto, o erro de reconstrução tende a crescer com `rho`, mas não é correto afirmar que cresce exatamente na mesma proporção.

O trabalho mantém as linhas redundantes quando houver, pois removê-las de um sistema ruidoso pode alterar o peso relativo das observações. Em EXP5, o caso escolhido é de posto-coluna completo; o método de Gauss-Seidel/Kaczmarz de M4 não é aplicado aos dados ruidosos. O método iterativo apropriado aqui é o gradiente descendente para mínimos quadrados.

## 5. Limitações

O teste usa ruído gaussiano aditivo artificial em `b` e a mesma matriz `A` para gerar e reconstruir as medições. Isso permite controlar o nível de ruído e reproduzir o experimento, mas não modela todas as fontes físicas ou instrumentais de incerteza de um tomógrafo real. Não introduzimos não negatividade, regularização de Tikhonov ou parada antecipada como regularização; essas extensões permanecem fora do escopo definido.

# Documento de contexto — Trabalho final de Computação Científica e Análise de Dados

**Tema em desenvolvimento:** identificação e separação de componentes sinusoidais em sinais de áudio por meio de modelagem matricial e mínimos quadrados  
**Instituição:** Universidade Federal do Rio de Janeiro (UFRJ)  
**Disciplina:** Computação Científica e Análise de Dados (CoCADa; código ICP248 na página consultada do SIGA)  
**Formato de entrega acadêmica:** vídeo de 15 a 20 minutos, incluindo referências ao final  
**Estado do projeto:** tema escolhido; ainda não foram definidas arquitetura de software, linguagem, bibliotecas, interface, dataset definitivo ou plano de implementação.

---

## 1. Instrução para uma IA que receber este documento

Este documento deve ser tratado como o contexto de referência de uma nova conversa sobre o trabalho final de CoCADa. Leia-o integralmente antes de propor soluções.

O estudante já escolheu trabalhar com **identificação e separação de frequências em sinais de áudio**, utilizando a ideia de representar um sinal observado como combinação linear de funções sinusoidais e estimar os coeficientes dessa combinação por meio de sistemas lineares e, em situações realistas, mínimos quadrados.

O objetivo imediato é continuar o **alinhamento conceitual do tema**: esclarecer o problema, delimitar o que será demonstrado, identificar as perguntas matemáticas centrais, escolher um escopo acadêmico defensável e distinguir o conteúdo efetivamente apresentado na disciplina de eventuais extensões. **Não avance diretamente para arquitetura de implementação, estrutura de diretórios, código, escolha de framework ou interface**, a menos que o estudante peça explicitamente essa etapa em uma conversa posterior.

O trabalho precisa atender simultaneamente a dois objetivos:

1. Ser academicamente forte, com explicações matemáticas detalhadas, compreensíveis para outro aluno que tenha cursado CoCADa.
2. Resultar em um artefato que possa ser desenvolvido, documentado, mantido e apresentado posteriormente como parte de um portfólio profissional.

Não trate o tema como uma aplicação genérica de inteligência artificial. O núcleo do projeto é a **modelagem matemática do sinal como combinação linear de componentes conhecidas ou previamente selecionadas**, a construção da matriz de amostragem e a estimação dos coeficientes. Bibliotecas de processamento de áudio podem eventualmente ser utilizadas, mas não devem ocultar a matemática central.

Ao propor aprofundamentos, identifique claramente quais elementos vêm dos materiais da disciplina e quais constituem extensões que exigem estudo adicional. Evite prometer separação perfeita de instrumentos ou fontes sonoras em situações nas quais o modelo matemático não permite essa conclusão.

---

## 2. Contexto acadêmico e restrições do trabalho

O trabalho final da disciplina permite desenvolver uma aplicação, apresentação ou vídeo que demonstre uma aplicação possível de algum assunto estudado durante o semestre. A intenção pedagógica é promover troca entre os alunos: quem assiste deve conseguir reconhecer como o projeto emprega ideias estudadas em CoCADa para resolver um problema.

O estudante produzirá um **vídeo de 15 a 20 minutos**, com referências ao final. A avaliação deve valorizar o aprofundamento matemático e a relação explícita entre o artefato e os conteúdos da disciplina. Portanto, não basta demonstrar uma interface funcionando ou apresentar resultados sem derivar e explicar o método.

A disciplina foi organizada, no contexto informado pelo estudante, em três grandes partes:

- **Parte 1:** mínimos quadrados, regressão e ajuste de curvas.
- **Parte 2:** análise de componentes principais, clusterização e K-means.
- **Parte 3:** sistemas dinâmicos, equações diferenciais ordinárias, gradiente descendente e back-propagation.

O estudante deseja evitar a Parte 2, pois muitos trabalhos da turma já se concentraram nesses conteúdos. O tema escolhido se enquadra principalmente na **Parte 1**, especialmente sistemas lineares, combinação linear, interpolação senoidal e mínimos quadrados. Ele pode envolver conceitos auxiliares de sinais e amostragem, desde que o centro da explicação continue sendo a formulação matemática ensinada na disciplina.

### 2.1. Ementa oficial consultada

A página do SIGA fornecida pelo estudante identifica a disciplina como **ICP248 — Computação Científica e Análise de Dados**. O texto consultado inclui, entre outros tópicos:

- modelagem de sistemas lineares;
- métodos diretos, incluindo fatorações LU e QR;
- métodos iterativos, incluindo Gauss-Jacobi e Gauss-Seidel;
- ajuste de curvas, modelagem e método dos mínimos quadrados;
- curvas spline;
- SVD e autovalores;
- modelagem de sistemas lineares dinâmicos;
- método da potência e algoritmo QR;
- sistemas não lineares e método do gradiente descendente.

A ligação mais direta do tema escolhido com a ementa é **modelagem de sistemas lineares + ajuste de curvas + mínimos quadrados + fatoração QR**. O fato de o sinal ser sonoro não muda a natureza matemática do problema: as amostras são organizadas em vetores, as funções sinusoidais escolhidas formam as colunas de uma matriz e os coeficientes são estimados por um problema linear.

Fonte oficial consultada: [SIGA/UFRJ — ICP248, Computação Científica e Análise de Dados](https://www.siga.ufrj.br/sira/repositorio-curriculo/disciplinas/EB969EC3-0A2A-0890-4824-AA596BC30556.html). Consulta em 15 de dezembro de 2026.

---

## 3. Definição do tema escolhido

### 3.1. Título provisório

**Identificação e separação de componentes sinusoidais em sinais de áudio por mínimos quadrados**

O título é provisório. Ele descreve melhor o núcleo matemático do trabalho do que expressões muito amplas como “separação de áudio” ou “separação de instrumentos”.

### 3.2. Ideia central em uma frase

Investigar como um sinal de áudio observado pode ser aproximado por uma combinação linear de ondas sinusoidais e como os coeficientes dessa combinação podem ser recuperados a partir de amostras, usando sistemas lineares e mínimos quadrados, para reconstruir ou isolar componentes selecionadas do sinal.

### 3.3. Motivação narrativa

O material teórico da disciplina apresenta uma situação de estúdio musical: durante a gravação de instrumentos, uma placa de áudio captou uma interferência/chiado associada à microfonia de um microfone mal posicionado. Quando o problema foi percebido, os músicos já haviam deixado o estúdio, de modo que não seria possível simplesmente regravar as faixas. A proposta ilustrativa é tentar remover a interferência diretamente da gravação por meio de uma técnica de separação de ondas.

A hipótese de modelagem é que a gravação observada pode ser representada como a soma de ondas emitidas por diferentes componentes. Se as formas de onda de referência forem conhecidas, a tarefa passa a ser estimar quanto de cada uma participa do sinal observado.

Essa narrativa deve ser apresentada como **um cenário didático de modelagem**, não como uma afirmação de que mínimos quadrados, por si só, resolvem de maneira geral a separação de fontes musicais reais. O método proposto é adequado quando as componentes relevantes podem ser descritas pelas funções de referência adotadas e são identificáveis nas amostras disponíveis.

---

## 4. Modelo matemático fundamental

### 4.1. Sinal como combinação linear de componentes

Considere um sinal observado que seja formado pela soma de `p` componentes sinusoidais. No modelo mais simples:

\[
w(t)=c_1 n_1(t)+c_2 n_2(t)+\cdots+c_p n_p(t),
\]

em que:

- `w(t)` é o sinal observado;
- `n_j(t)` é a forma de onda de referência da componente `j`;
- `c_j` é o coeficiente que indica a contribuição/amplitude dessa componente no modelo;
- `p` é o número de componentes consideradas.

A ideia não é estimar necessariamente todas as frequências presentes em qualquer áudio. Na formulação inicial, as funções de referência são conhecidas ou escolhidas previamente, e o problema é descobrir seus coeficientes.

Se as funções são conhecidas em instantes `t_1, ..., t_m`, podemos avaliar cada função nesses instantes e montar um sistema linear.

### 4.2. Amostragem e representação matricial

Defina o vetor de observações:

\[
\mathbf{w}=
\begin{bmatrix}
w(t_1)\\
w(t_2)\\
\vdots\\
w(t_m)
\end{bmatrix}
\]

Defina o vetor dos coeficientes desconhecidos:

\[
\mathbf{c}=
\begin{bmatrix}
c_1\\c_2\\\vdots\\c_p
\end{bmatrix}
\]

E construa a matriz de amostragem — também chamada aqui de matriz do modelo — cujas colunas são as funções de referência avaliadas nos instantes de amostragem:

\[
A=
\begin{bmatrix}
n_1(t_1)&n_2(t_1)&\cdots&n_p(t_1)\\
n_1(t_2)&n_2(t_2)&\cdots&n_p(t_2)\\
\vdots&\vdots&\ddots&\vdots\\
n_1(t_m)&n_2(t_m)&\cdots&n_p(t_m)
\end{bmatrix}.
\]

A relação entre o sinal e as suas componentes passa a ser:

\[
\boxed{A\mathbf{c}=\mathbf{w}.}
\]

Cada coluna de `A` representa uma forma de onda de referência amostrada. O vetor `c` informa o peso de cada coluna na combinação que representa o vetor de observações `w`.

Essa interpretação é o vínculo mais importante com a disciplina: resolver o sistema significa descobrir a combinação linear das colunas de `A` que reproduz as observações.

### 4.3. Caso exatamente determinado

Se `m = p`, temos tantas equações quanto coeficientes desconhecidos. Caso `A` seja quadrada e inversível, a solução é única:

\[
\mathbf{c}=A^{-1}\mathbf{w}.
\]

Equivalentemente, podemos resolver o sistema por um método direto apropriado, sem necessariamente calcular a inversa explicitamente.

Entretanto, a igualdade entre o número de amostras e o número de componentes não garante, por si só, que os coeficientes possam ser recuperados. A matriz precisa ter posto completo. Se as colunas forem linearmente dependentes, diferentes combinações de coeficientes podem produzir as mesmas observações.

### 4.4. Caso sobredeterminado e mínimos quadrados

Em uma aplicação com ruído, imperfeições de medição ou mais amostras que componentes, é comum que não exista um vetor `c` que satisfaça todas as equações exatamente. Nesse caso, usamos:

\[
A\mathbf{c}\approx\mathbf{w}.
\]

Uma escolha natural é encontrar os coeficientes que minimizam a soma dos quadrados dos resíduos:

\[
\boxed{
\widehat{\mathbf{c}}
=\underset{\mathbf{c}}{\operatorname{argmin}}
\;\|A\mathbf{c}-\mathbf{w}\|_2^2.
}
\]

O vetor de resíduos é:

\[
\mathbf{r}=\mathbf{w}-A\widehat{\mathbf{c}}.
\]

A função objetivo pode ser escrita como:

\[
E(\mathbf{c})=\|A\mathbf{c}-\mathbf{w}\|_2^2.
\]

O significado geométrico é que `A c` pertence ao espaço gerado pelas colunas de `A`, e a solução de mínimos quadrados escolhe, nesse espaço, a aproximação de menor distância euclidiana ao vetor observado `w`. O resíduo da solução ótima é ortogonal ao espaço das colunas de `A`, quando a solução satisfaz as condições usuais do problema.

Se as colunas de `A` forem linearmente independentes, o minimizador é único e satisfaz as equações normais:

\[
\boxed{A^T A\widehat{\mathbf{c}}=A^T\mathbf{w}.}
\]

O método também pode ser resolvido por fatoração QR. Se `A = QR`, com `Q` de colunas ortonormais e `R` triangular superior, então o problema se reduz a resolver:

\[
R\widehat{\mathbf{c}}=Q^T\mathbf{w}.
\]

A fatoração QR é especialmente pertinente porque aparece no caderno de aula e no material teórico da disciplina como ferramenta para resolver mínimos quadrados.

**Atenção conceitual:** as equações normais são importantes para a derivação matemática, mas a implementação não precisa necessariamente resolvê-las literalmente. Em computação numérica, QR costuma ser preferível por razões de estabilidade numérica. Essa decisão pertence a uma etapa posterior de desenvolvimento.

---

## 5. Como representar as componentes sinusoidais

### 5.1. Frequências e funções de referência

Uma onda sinusoidal de frequência `f` pode ser escrita, no caso de fase conhecida, como:

\[
n(t)=\sin(2\pi f t+\varphi),
\]

em que:

- `f` é a frequência, medida em hertz (Hz);
- `t` é o tempo, em segundos;
- `\varphi` é a fase inicial, em radianos.

Para o modelo linear em coeficientes, as funções de referência `n_j(t)` devem ser especificadas antes da estimação. Com frequências e fases fixadas, os coeficientes desconhecidos multiplicam funções conhecidas, preservando a linearidade em `c_j`.

Uma forma introdutória ainda mais simples é considerar funções seno com fases fixadas, por exemplo:

\[
n_1(t)=\sin(2\pi f_1t),\qquad
n_2(t)=\sin(2\pi f_2t).
\]

Nesse caso:

\[
w(t)=c_1\sin(2\pi f_1t)+c_2\sin(2\pi f_2t).
\]

A matriz `A` é construída avaliando cada seno em cada instante de amostragem.

### 5.2. Fase desconhecida: extensão matemática possível

Em sinais reais, a fase de uma componente pode não ser conhecida. Uma extensão natural consiste em representar cada frequência por duas funções-base:

\[
\sin(2\pi f t+\varphi)
=\sin(2\pi f t)\cos\varphi
+\cos(2\pi f t)\sin\varphi.
\]

Assim, em vez de estimar diretamente uma amplitude e uma fase — o que introduziria uma parametrização não linear — podemos estimar coeficientes lineares `a` e `b` em:

\[
x_f(t)=a\sin(2\pi f t)+b\cos(2\pi f t).
\]

Depois, amplitude e fase podem ser recuperadas por:

\[
R=\sqrt{a^2+b^2},
\qquad
\varphi=\operatorname{atan2}(b,a),
\]

com a convenção de sinal coerente com a identidade trigonométrica adotada.

Essa representação mantém o problema linear nos coeficientes. É uma **possível extensão**, não algo que deve ser presumido como conteúdo explicitamente desenvolvido na seção de separação de ondas do livro. Deve ser adotada somente se contribuir para o escopo e se houver tempo para explicá-la adequadamente.

---

## 6. O exemplo específico dos materiais da disciplina

O livro *Computação Científica e Análise de Dados* apresenta, na seção **1.1.7 — Separação de Ondas (Interpolação Senoidal)**, a história do produtor musical que deseja remover uma interferência de uma gravação. A exposição considera o sinal observado como combinação linear de ondas de referência e interpreta a recuperação das intensidades como a determinação dos coeficientes da combinação linear.

O texto usa uma combinação de duas notas, com coeficientes exemplificativos `1,2` e `0,4`, para ilustrar a soma de ondas. A ideia apresentada é que, se cada coluna da matriz representar uma frequência de onda seno, a separação se reduz a encontrar os coeficientes que reproduzem o sinal observado.

Essa seção estabelece uma conexão direta e explícita entre o projeto e o material didático da disciplina. O trabalho proposto deve partir dessa modelagem, aprofundá-la matematicamente e explorar suas condições de sucesso e suas limitações.

### 6.1. O exercício sobre aliasing

O mesmo livro apresenta o exercício **E7**, associado à seção 1.1.7. Ele considera duas ondas:

\[
f_1(t)=\sin(2\pi t),
\qquad
f_2(t)=\sin(10\pi t),
\]

correspondentes a frequências de 1 Hz e 5 Hz, respectivamente. O sinal é modelado por:

\[
w(t)=x_1f_1(t)+x_2f_2(t).
\]

O exercício propõe medições nos instantes:

\[
t_1=\frac14\;s,
\qquad
 t_2=\frac34\;s.
\]

Calculando as funções nesses instantes:

\[
\begin{aligned}
f_1(1/4)&=\sin(\pi/2)=1,\\
f_1(3/4)&=\sin(3\pi/2)=-1,\\
f_2(1/4)&=\sin(5\pi/2)=1,\\
f_2(3/4)&=\sin(15\pi/2)=-1.
\end{aligned}
\]

Portanto, a matriz do sistema é:

\[
A=
\begin{bmatrix}
1&1\\
-1&-1
\end{bmatrix}.
\]

Seu determinante é zero:

\[
\det(A)=1(-1)-1(-1)=0.
\]

As duas colunas são iguais, logo são linearmente dependentes. O sistema não permite identificar separadamente `x_1` e `x_2`: as observações revelam somente a combinação `x_1+x_2`.

A razão é que, para instantes `t_k=k/4`, com `k` inteiro:

\[
\begin{aligned}
f_2(t_k)
&=\sin\left(10\pi\frac{k}{4}\right)\\
&=\sin\left(\frac{5\pi k}{2}\right)\\
&=\sin\left(\frac{\pi k}{2}+2\pi k\right)\\
&=\sin\left(\frac{\pi k}{2}\right)\\
&=f_1(t_k).
\end{aligned}
\]

Assim, embora as ondas tenham frequências distintas no tempo contínuo, elas produzem exatamente os mesmos valores nos instantes de amostragem escolhidos. Esse é o fenômeno de **aliasing** ilustrado pelo exercício.

Esse exemplo é valioso para o trabalho porque mostra que a recuperação dos coeficientes depende não apenas do algoritmo de resolução, mas também da escolha das funções de referência e dos instantes de amostragem. Um sistema pode ser impossível de identificar de maneira única mesmo que o modelo conceitual esteja correto.

**Ponto didático central:** não basta ter uma matriz e aplicar um método de solução. É necessário verificar se os dados amostrados contêm informação suficiente para distinguir as componentes.

---

## 7. O que exatamente significa “separar” o áudio

É importante definir cuidadosamente a palavra “separação”. Neste projeto, ela deve significar a separação **dentro do modelo matemático escolhido**.

Uma vez estimados os coeficientes, podemos reconstruir a contribuição de cada componente:

\[
\widehat{w}_j(t)=\widehat{c}_j n_j(t).
\]

A reconstrução conjunta é:

\[
\widehat{w}(t)=\sum_{j=1}^{p}\widehat{c}_j n_j(t).
\]

Se uma das componentes tiver sido identificada como interferência, podemos formar uma estimativa do sinal sem essa componente subtraindo sua contribuição estimada da reconstrução total, ou somando apenas as componentes que desejamos preservar.

Para amostras discretas, a mesma operação é feita nos instantes `t_i`.

Entretanto, isso **não equivale a resolver genericamente o problema de separar instrumentos musicais completos**. Dois instrumentos diferentes podem emitir frequências sobrepostas, ter harmônicos, variar de frequência e apresentar características temporais que não são representadas por um conjunto pequeno de senos fixos. Uma componente musical real também não é necessariamente uma única senoide pura.

O projeto deve, portanto, ser descrito como uma demonstração de **decomposição/identificação de componentes sinusoidais conhecidas ou selecionadas**, e não como um separador universal de fontes musicais.

---

## 8. Hipóteses, limitações e condições de sucesso

O projeto deve explicitar as hipóteses necessárias para que a interpretação dos coeficientes seja válida.

### 8.1. Hipóteses básicas

1. O sinal observado pode ser aproximado pela soma das componentes de referência selecionadas.
2. As funções de referência são conhecidas ou foram previamente especificadas.
3. As amostras são obtidas em instantes conhecidos.
4. As componentes são suficientemente distinguíveis nos instantes amostrados, isto é, a matriz do modelo tem posto adequado.
5. Eventuais diferenças entre o sinal observado e a combinação modelada são representadas pelos resíduos.

### 8.2. Limitações matemáticas

- **Dependência linear:** se duas colunas da matriz forem iguais ou linearmente dependentes, os coeficientes não poderão ser identificados de forma única.
- **Aliasing:** a amostragem inadequada pode fazer frequências diferentes parecerem iguais nas amostras. O exercício E7 demonstra um caso específico.
- **Número de amostras:** amostras insuficientes podem deixar o sistema subdeterminado. Mais amostras ajudam somente se trouxerem informação independente; repetir observações equivalentes não resolve a falta de posto.
- **Ruído:** o sinal medido pode conter ruído e componentes não incluídas no modelo. Mínimos quadrados fornece uma aproximação, mas não garante recuperação perfeita.
- **Modelo incompleto:** se as funções escolhidas não representam adequadamente o sinal real, os coeficientes podem compensar incorretamente essa diferença.
- **Frequências próximas:** funções muito semelhantes no intervalo e nos instantes observados podem gerar uma matriz mal condicionada, fazendo a estimativa ser sensível a pequenas perturbações.
- **Variação temporal:** se a frequência, amplitude ou fase de uma componente variar durante a janela analisada, um modelo de parâmetros constantes pode não ser adequado para toda a gravação.

### 8.3. Amostragem e Nyquist como possível aprofundamento

A seção e o exercício do livro abordam aliasing em um exemplo específico. Como aprofundamento de processamento de sinais, pode-se explicar que, para um sinal limitado a frequências até `f_max`, a frequência de amostragem precisa ser superior a duas vezes `f_max` para evitar aliasing sob as hipóteses do teorema de Nyquist-Shannon e com filtragem adequada antes da amostragem.

Esse princípio é conhecimento complementar de processamento de sinais. Não deve ser apresentado como se sua derivação completa estivesse necessariamente contida nas anotações da disciplina. A demonstração matricial do caso E7, por sua vez, está explicitamente no material teórico.

---

## 9. Escopo conceitual recomendado

Para manter o trabalho viável, matematicamente transparente e coerente com a disciplina, recomenda-se que o núcleo do projeto seja:

1. Formular um sinal observado como combinação linear de algumas funções sinusoidais conhecidas.
2. Amostrar as funções de referência e o sinal observado.
3. Construir a matriz `A` e os vetores de coeficientes e observações.
4. Explicar o caso de sistema linear exatamente determinado.
5. Generalizar para mais amostras e/ou dados ruidosos por mínimos quadrados.
6. Explicar a função de erro, o resíduo e a interpretação geométrica da solução.
7. Apresentar as equações normais e a relação com a fatoração QR.
8. Reconstruir o sinal e as contribuições individuais estimadas.
9. Investigar como a escolha dos instantes de amostragem afeta a possibilidade de separar as componentes.
10. Demonstrar o exemplo de aliasing do exercício E7 e explicar por que a solução única deixa de existir.

Esse escopo já permite um trabalho completo. Não é necessário adicionar uma rede neural, PCA, K-means, aprendizado profundo ou um algoritmo sofisticado de processamento de áudio para que a aplicação tenha mérito acadêmico.

### 9.1. Extensões possíveis, mas não obrigatórias

As opções seguintes podem ser consideradas depois que o núcleo estiver bem definido:

- incluir mais de duas componentes sinusoidais;
- introduzir ruído controlado e comparar a estimação antes e depois do ruído;
- comparar sistema quadrado e sistema sobredeterminado;
- investigar diferentes conjuntos de instantes de amostragem;
- comparar soluções obtidas por equações normais e por QR;
- incluir fase desconhecida pela representação seno/cosseno;
- estudar condicionamento da matriz quando duas frequências são próximas;
- testar sinais com mais componentes do que as consideradas no modelo.

A escolha de extensões deve ser criteriosa. É preferível aprofundar dois ou três experimentos com análise matemática cuidadosa a reunir muitos recursos superficialmente.

### 9.2. O que não deve ser presumido neste momento

Ainda não foram decididos:

- se a entrada será um áudio real, um sinal sintético ou ambos;
- se haverá carregamento de arquivos de áudio;
- se o sinal será mono ou estéreo;
- se as frequências serão informadas pelo usuário, predefinidas ou estimadas por outro método;
- se as fases serão conhecidas;
- qual método numérico será efetivamente usado na versão final;
- qual linguagem, biblioteca, interface ou plataforma será escolhida;
- se haverá uma aplicação interativa ou se a demonstração será inteiramente reproduzível por experimentos pré-definidos.

Essas decisões pertencem à fase posterior de concepção e implementação. Não as transforme em requisitos já aprovados.

---

## 10. Perguntas de pesquisa que podem orientar o projeto

As perguntas abaixo ajudam a organizar o raciocínio e a transformar uma demonstração algorítmica em uma investigação aplicada.

1. **Sob quais condições é possível recuperar os coeficientes de componentes sinusoidais a partir de amostras de um sinal composto?**
2. **Como a quantidade e a localização dos instantes de amostragem influenciam a unicidade da solução?**
3. **Como o ruído afeta os coeficientes estimados e o erro de reconstrução?**
4. **Qual é a relação entre a independência linear das funções amostradas e a capacidade de separar as componentes?**
5. **Por que mínimos quadrados é uma formulação adequada quando há mais observações do que componentes e o sistema não pode ser satisfeito exatamente?**
6. **Como o caso de aliasing do exercício E7 demonstra uma impossibilidade de identificação, em vez de uma falha de um algoritmo específico?**

Uma pergunta central possível é: **“Como a modelagem de um sinal de áudio como combinação linear de funções sinusoidais permite estimar suas componentes por mínimos quadrados, e quais condições de amostragem limitam essa identificação?”**

---

## 11. Relação explícita com o conteúdo de CoCADa

| Conteúdo da disciplina | Papel no tema |
|---|---|
| Vetores e matrizes | Representar observações, funções de referência e coeficientes. |
| Combinação linear | Interpretar o sinal como soma ponderada de componentes sinusoidais. |
| Sistemas lineares | Escrever `A c = w` e discutir existência e unicidade. |
| Independência linear e posto | Determinar se as componentes podem ser distinguidas nas amostras. |
| Determinante | Verificar singularidade no exemplo quadrado de duas componentes. |
| Mínimos quadrados | Estimar coeficientes quando não há solução exata ou há mais amostras que incógnitas. |
| Norma euclidiana | Interpretar o erro como distância entre o sinal observado e a reconstrução. |
| Projeção ortogonal | Interpretar geometricamente a melhor aproximação no espaço das colunas de `A`. |
| Equações normais | Derivar a condição de otimalidade para os coeficientes. |
| Decomposição QR | Resolver mínimos quadrados usando colunas ortonormais e sistema triangular. |
| Amostragem e aliasing | Mostrar que frequências distintas podem se tornar indistinguíveis nos instantes escolhidos. |

A relação com mínimos quadrados, sistemas lineares e QR deve ser central na apresentação. A parte de processamento de sinais serve para contextualizar o problema e interpretar as funções de referência, não para deslocar o foco para um curso completo de acústica ou engenharia de áudio.

---

## 12. O que tornaria o trabalho academicamente convincente

Para atender à exigência de aprofundamento matemático, a apresentação final deve ser capaz de explicar, sem saltos importantes:

- de onde vem o modelo de combinação linear;
- como as funções de referência se transformam em colunas da matriz;
- o que cada entrada da matriz representa;
- por que o sistema pode ter solução única, múltiplas soluções ou nenhuma solução exata;
- por que o caso sobredeterminado conduz à minimização do erro quadrático;
- como as equações normais são obtidas;
- qual é a interpretação geométrica da solução;
- por que a dependência linear impossibilita recuperar os coeficientes separadamente;
- como a escolha da amostragem pode provocar aliasing;
- como avaliar se a reconstrução é satisfatória e quais limitações permanecem.

A demonstração não deve se limitar a mostrar uma curva reconstruída. Deve mostrar como os valores numéricos decorrem do modelo e o que podemos — e não podemos — concluir a partir deles.

Também é desejável separar claramente:

- **resultado matemático:** o que o modelo e as condições de posto permitem afirmar;
- **resultado experimental:** o que foi observado em uma simulação ou em um conjunto de amostras específico;
- **interpretação:** o que isso significa para o cenário de áudio;
- **limitação:** quais fenômenos reais não estão contemplados pelo modelo.

---

## 13. Direção para o futuro artefato de portfólio

O estudante deseja que o trabalho final continue disponível após a disciplina e possa ser citado como evidência de competência profissional. O resultado deverá ser suficientemente documentado para que outra pessoa consiga compreender o problema, reproduzir experimentos, conferir os métodos e avaliar os resultados.

Isso sugere, em uma fase futura, dar atenção a:

- documentação da modelagem matemática;
- explicação da correspondência entre equações e cálculos;
- registro dos experimentos e dos parâmetros utilizados;
- resultados reproduzíveis;
- validação dos cálculos por casos conhecidos;
- testes de casos-limite, especialmente matrizes singulares ou mal condicionadas;
- referências bibliográficas completas;
- histórico de desenvolvimento e decisões técnicas.

Entretanto, **não há ainda decisão sobre como isso será implementado**. O requisito neste estágio é apenas preservar a intenção de construir algo reproduzível, bem explicado e apresentável profissionalmente.

---

## 14. Referências e proveniência do conteúdo

### 14.1. Material oficial da disciplina

**Universidade Federal do Rio de Janeiro — Sistema Integrado de Gestão Acadêmica (SIGA).** ICP248 — Computação Científica e Análise de Dados. Ementa consultada em 15 dez. 2026.  
<https://www.siga.ufrj.br/sira/repositorio-curriculo/disciplinas/EB969EC3-0A2A-0890-4824-AA596BC30556.html>

### 14.2. Material teórico principal

**PEREIRA, João Victor Lopez; PAIXÃO, João Antonio Recio.** *Computação Científica e Análise de Dados*. Rio de Janeiro, 14 out. 2026. Material fornecido à disciplina.

Seções especialmente relevantes:

- Seção 1.1.7, “Separação de Ondas (Interpolação Senoidal)”, páginas impressas 13–15. Apresenta o cenário do produtor musical, a combinação linear de ondas e a interpretação matricial dos coeficientes.
- Exercício E7, página impressa 79 e continuação na página seguinte. Discute duas frequências (1 Hz e 5 Hz), a escolha de instantes de amostragem e a impossibilidade de identificação provocada por aliasing.
- Capítulo 2.6, “Mínimos Quadrados”. Desenvolve a função de erro quadrático, a interpretação por norma, a solução de mínimos quadrados e a fatoração QR.

### 14.3. Anotações de aula

**Caderno CoCADa — Juliana.** Anotações manuscritas disponibilizadas pelo estudante.

Páginas especialmente relevantes para a relação curricular:

- Páginas 1–2: motivação para minimizar a soma dos erros quadráticos e interpretação como distância entre vetores.
- Páginas 3–8: regressão/ajuste de curvas, formulação matricial, equações normais, projeção e QR/Gram-Schmidt.

As páginas são manuscritas e devem ser consultadas visualmente caso seja necessário conferir uma notação específica.

### 14.4. Apostila complementar

**TEIXEIRA, Marcello Goulart.** *Apostila de CoCADa*. April 2026. Material complementar fornecido pelo estudante. A apostila é útil para contexto geral da disciplina, mas o vínculo mais direto do tema de separação senoidal foi localizado no livro de João Victor Lopez Pereira e João Antonio Recio Paixão.

### 14.5. Material informal de sugestões

**Sugestões de Temas.pdf.** Documento informal disponibilizado pelo professor. Contém uma lista ampla de tipos de dados, operações de álgebra linear, problemas e aplicações. O tema de separação de ondas aparece de maneira diretamente desenvolvida no livro teórico; o documento de sugestões reforça a orientação geral de transformar dados de diferentes tipos em representações matemáticas e operações lineares.

---

## 15. Prompt de continuidade para uma nova conversa

O texto abaixo pode ser copiado como primeira mensagem de uma conversa nova, junto com este arquivo:

> Estou desenvolvendo o trabalho final da disciplina Computação Científica e Análise de Dados (CoCADa), da UFRJ. Leia o documento de contexto anexado e considere-o como a especificação atual do tema escolhido.
>
> O tema é “Identificação e separação de componentes sinusoidais em sinais de áudio por mínimos quadrados”. A ideia central é modelar um sinal observado como combinação linear de funções sinusoidais de referência, construir uma matriz com essas funções avaliadas nos instantes de amostragem e estimar os coeficientes por sistemas lineares e mínimos quadrados. O trabalho deve explorar a relação com combinação linear, posto e independência linear, existência e unicidade, norma euclidiana, projeção, equações normais e fatoração QR. O exemplo de aliasing do exercício E7 do livro da disciplina é uma referência importante.
>
> O entregável será um vídeo acadêmico de 15 a 20 minutos, com referências, mas o artefato também deverá se tornar um projeto de portfólio profissional, bem documentado e reproduzível. Quero priorizar profundidade matemática e clareza da ligação com CoCADa. Não quero trabalhar com PCA, clusterização ou K-means.
>
> **Importante: ainda estamos alinhando o tema e seu escopo. Não defina agora a arquitetura da aplicação, a estrutura de diretórios, a linguagem, as bibliotecas ou o código.** Primeiro ajude a consolidar a pergunta central, o problema matemático, as hipóteses, o que será efetivamente demonstrado, os experimentos conceitualmente relevantes e as limitações do modelo. Diferencie o que está explicitamente nos materiais da disciplina de possíveis extensões de processamento de sinais. Não afirme que mínimos quadrados separa genericamente instrumentos musicais: o escopo é a identificação de componentes sinusoidais representadas pelas funções de referência escolhidas.
>
> Ao propor decisões, apresente justificativas matemáticas e preserve a possibilidade de transformar o trabalho em um artefato de portfólio de alta qualidade.

---

## 16. Resumo executivo

O projeto pretende demonstrar como uma gravação de áudio pode ser tratada como um vetor de observações que se deseja representar por uma combinação linear de ondas sinusoidais. Cada onda de referência amostrada forma uma coluna de uma matriz `A`; os coeficientes desconhecidos formam um vetor `c`; e as observações formam um vetor `w`. O problema básico é `A c = w`. Quando as observações não podem ser reproduzidas exatamente, estima-se `c` por mínimos quadrados, minimizando `||A c - w||²`.

A aplicação permite tornar concretos conteúdos centrais de CoCADa: sistemas lineares, combinação linear, independência de colunas, posto, mínimos quadrados, projeção ortogonal, equações normais e fatoração QR. O exercício E7 do material teórico oferece um caso particularmente didático: duas ondas de frequências diferentes se tornam indistinguíveis nos instantes de amostragem escolhidos, produzindo uma matriz singular e impedindo a identificação única de seus coeficientes.

O projeto deve deixar claro que esse método demonstra a separação de componentes sinusoidais dentro de um modelo especificado; ele não é, sem hipóteses adicionais e técnicas mais avançadas, um separador universal de instrumentos musicais. O tema está escolhido, mas a solução técnica ainda não foi projetada.

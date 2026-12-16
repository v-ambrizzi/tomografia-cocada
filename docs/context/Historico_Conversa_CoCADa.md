# Histórico da conversa — Trabalho final de CoCADa (resumo cronológico)

> Histórico resumido, não transcrição literal. Esta versão incorpora a atualização GPT (2), de 16 dez. 2026, 14h32 (horário de Brasília). A especificação vigente é `Contexto_Trabalho_CoCADa - GPT (12).md`; este arquivo registra decisões e ações realizadas.

## 1. Pedido inicial
O estudante precisa produzir o trabalho final da disciplina **Computação Científica e Análise de Dados** (UFRJ): uma aplicação, apresentação ou vídeo (15 a 20 min, com referências) que mostre uma aplicação de qualquer assunto da disciplina, avaliado pela profundidade matemática e pela ligação com o conteúdo. Também quer transformar o trabalho em portfólio profissional (repositório documentado). Quer evitar a Parte 2 (PCA, clusterização, K-means). Materiais enviados: Caderno CoCADa (Juliana, manuscrito), Apostila (Marcello), livro de Pereira e Paixão e Sugestões de Temas do professor.

## 2. Escolha do tema
- Foram sugeridos seis temas (tomografia; calor/placa de temperaturas; ranking do Brasileirão; micrograd com análise de convergência; dinâmica populacional por faixas etárias; ajuste de curvas com splines).
- O estudante trouxe um primeiro documento de contexto sobre separação de ondas senoidais em áudio; o Claude comentou pontos fortes e riscos, mas o estudante acabou escolhendo a **tomografia** e descartou o tema de áudio.

## 3. Decisões tomadas, em ordem
1. **Tema:** tomografia — reconstruir imagem a partir de projeções (Partes 1 e 3).
2. **Modelo:** `Ax = b`, `Aᵢⱼ ∈ {0,1}`; citar como alternativas os comprimentos de interseção e o logaritmo da atenuação (Beer-Lambert).
3. **Imagens:** boneco de palitos do caderno (5×5) e Shepp-Logan. **Grades:** N = 2 (livro, exercício E5), N = 5, N = 64.
4. **Raios redundantes:** removidos no caso didático; em mínimos quadrados com ruído não se removem linhas.
5. **Ruído:** sem ruído nos experimentos de núcleo/norma mínima (com o *inverse crime* declarado); ruído gaussiano relativo (0%, 1%, 5%; 10% opcional) nos de robustez.
6. **Métodos:** QR de `Aᵀ` para a norma mínima; gradiente descendente; Gauss-Seidel sobre `AAᵀy = b` apenas no caso exato consistente, com derivação da equivalência com Kaczmarz.
7. **Formato:** experimentos pré-definidos e reproduzíveis. **Linguagem:** Python. **Princípio 1:** núcleo próprio, bibliotecas só como oráculo nos testes.
8. **Idioma:** trabalho bilíngue (português primeiro); identificadores/docstrings em inglês, comentários em português.
9. **Vídeo:** ~19 min, deduções objetivas e destaque para os experimentos produzidos.
10. **Regra dos raios:** retas discretas `c = q·i − p·j`, em aritmética inteira (proposta do Claude, aceita pelo estudante).
11. **Direções:** N = 2 com `(0,1),(1,0)` e depois `k=1`; N = 5 com `k=1` e `k=2`; N = 64 com `k=3` e `k=5`.
12. **Escopo e prazo (regra do estudante):** tudo entregue até 23h59 de 16 dez. 2026; atenção estrita ao que foi determinado; profundidade do Caderno; sem casos de teste ou extensões novos. Itens opcionais passaram para fora do escopo mínimo.
13. **Entrega:** Google Classroom, preferencialmente por link (YouTube não listado ou Drive).

## 4. Achados numéricos que sustentam o trabalho
- Exemplo 2×2 do livro (E5): `rank(A) = 3`, núcleo gerado por `(1,−1,−1,1)`, para `b = (5,7,4,8)` a norma mínima é `(1.5, 3.5, 2.5, 4.5)`; a imagem `(2,3,2,5)` gera as mesmas medições, logo norma mínima não é a imagem verdadeira.
- Com a regra de retas discretas, o núcleo parece ter dimensão `(N − s)²` com `s = Σ|pᵢ|` (conjectura; compatível com o critério de Katz). Tabela de postos/núcleos para N = 2, 5 e 64 está na seção 4.4 do documento de contexto. Em N = 64, `k=5` dá posto completo e bom condicionamento; `k=3` e `k=4` são muito mal condicionados.
- Gradiente descendente com `x⁰ = 0` converge para a solução de norma mínima (liga a Parte 3 à Parte 1); verificado no exemplo 2×2.

## 5. Comparação com a versão alternativa do GPT (arquivo `GPT (8)`)
- **Incorporado após verificação:** restrição de Gauss-Seidel/Kaczmarz ao caso exato consistente; não remover linhas redundantes com ruído; protocolo de ruído `ε = ρ‖b‖ z/‖z‖`; certificação de posto por `GF(2)` como limite inferior; distinção entre unicidade algébrica e estabilidade; marcos M0 a M7.
- **Não incorporado:** a regra de bins por ângulos reais com `floor(s + 1/2)`, porque empates em 90° dependem de ponto flutuante: a reprodução deu 642 e 4538 raios (e `GF(2)` = 4092 para 56 ângulos), diferente dos 643, 4539 e posto completo relatados.

## 6. Versões dos arquivos de contexto
`GPT (1)` inicial; `Claude (2)` a `(7)`; `Claude (8)` incompleto (escrita interrompida pelo limite de uso); `GPT (8)` gerado depois pelo ChatGPT a partir do histórico; `Claude (9)` (regra dos raios confirmada); `Claude (10)` (escopo e prazo); `Claude (11)` (autossuficiente, com repositório, marcos, plano de commits, plano do dia e referências). Plano de commits na seção 10.6 do documento de contexto.

## 7. Estado ao final desta conversa (09h18, 16 dez. 2026)
Todas as decisões tomadas; próximo passo é o marco **M1** (matriz `A` e teste do exercício E5). Pendência única: divisão do trabalho de codificação.


## 8. Atualização GPT (2) — divisão de implementação, portfólio e M1

Data: 16 dez. 2026, 14h32 (horário de Brasília).

1. O estudante aprovou a divisão de implementação: GPT fica responsável por propor arquitetura, desenvolver os módulos dentro do escopo, explicar decisões matemáticas e revisar código/resultados; o estudante acompanha e compreende a implementação, executa no próprio ambiente, verifica resultados e administra Git/GitHub e commits.
2. Ficou estabelecido que o repositório GitHub será desenvolvido por etapas reais e verificáveis. Cada commit deve representar uma unidade de trabalho com propósito claro; não serão retroagidas datas nem fabricado histórico.
3. Foi especificada uma sequência de commits desde a estrutura inicial, arquivo de contexto/histórico, matriz de raios, teste E5 e EXP1 até os marcos M2–M7. O roteiro detalhado está em `docs/portfolio_commits.md` e na seção 10.8 do contexto GPT (12).
4. Foi criado o esqueleto do projeto Python `tomografia-cocada-m1`, com `.gitignore`, `LICENSE`, `pyproject.toml`, `README.md`, pacote `src/tomo/`, testes e experimento.
5. M1 foi implementado: construção da matriz `A` por retas discretas `c=q*i-p*j`, com índices row-major e ordenação dos raios pela primeira ocorrência. Para N=2 e direções `(0,1),(1,0)`, a matriz reproduz as linhas horizontais e verticais do exercício E5.
6. O teste `tests/test_e5.py` passou (`1 passed`). Ele verifica a matriz de referência, `b=(5,7,4,8)`, posto 3 (usando rotina numérica apenas no teste), vetor do núcleo `(1,-1,-1,1)`, consistência de `x_min=(1.5,3.5,2.5,4.5)` e ortogonalidade da solução ao núcleo.
7. O script `experiments/exp1_e5.py` foi executado e imprimiu a matriz e medições previstas. O resultado textual foi registrado em `results/exp1_e5.txt`.
8. O estado foi atualizado: M0 e M1 concluídos; M2 é o próximo marco. O prazo permanece 23h59 de 16 dez. 2026.
9. Os arquivos sucessores desta atualização são `Contexto_Trabalho_CoCADa - GPT (12).md` e `Historico_Conversa_CoCADa - GPT (2).md`. Na próxima atualização, os contadores devem avançar para GPT (13) e GPT (3).

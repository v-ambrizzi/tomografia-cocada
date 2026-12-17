# Histórico da conversa — Trabalho final de CoCADa (resumo cronológico)

> Histórico resumido, não transcrição literal. Esta versão incorpora a atualização GPT (11), de 17 dez. 2026. A especificação vigente é `Contexto_Trabalho_CoCADa - GPT (21).md`; este arquivo registra decisões e ações realizadas.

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


## 8. Atualização GPT (3) — divisão de implementação, portfólio e M1

Data: 16 dez. 2026, 14h32 (horário de Brasília).

1. O estudante aprovou a divisão de implementação: GPT fica responsável por propor arquitetura, desenvolver os módulos dentro do escopo, explicar decisões matemáticas e revisar código/resultados; o estudante acompanha e compreende a implementação, executa no próprio ambiente, verifica resultados e administra Git/GitHub e commits.
2. Ficou estabelecido que o repositório GitHub será desenvolvido por etapas reais e verificáveis. Cada commit deve representar uma unidade de trabalho com propósito claro; não serão retroagidas datas nem fabricado histórico.
3. Foi especificada uma sequência de commits desde a estrutura inicial, arquivo de contexto/histórico, matriz de raios, teste E5 e EXP1 até os marcos M2–M7. O roteiro detalhado está em `docs/portfolio_commits.md` e na seção 10.8 do contexto GPT (12).
4. Foi criado o esqueleto do projeto Python `tomografia-cocada-m1`, com `.gitignore`, `LICENSE`, `pyproject.toml`, `README.md`, pacote `src/tomo/`, testes e experimento.
5. M1 foi implementado: construção da matriz `A` por retas discretas `c=q*i-p*j`, com índices row-major e ordenação dos raios pela primeira ocorrência. Para N=2 e direções `(0,1),(1,0)`, a matriz reproduz as linhas horizontais e verticais do exercício E5.
6. O teste `tests/test_e5.py` passou (`1 passed`). Ele verifica a matriz de referência, `b=(5,7,4,8)`, posto 3 (usando rotina numérica apenas no teste), vetor do núcleo `(1,-1,-1,1)`, consistência de `x_min=(1.5,3.5,2.5,4.5)` e ortogonalidade da solução ao núcleo.
7. O script `experiments/exp1_e5.py` foi executado e imprimiu a matriz e medições previstas. O resultado textual foi registrado em `results/exp1_e5.txt`.
8. O estado foi atualizado: M0 e M1 concluídos; M2 é o próximo marco. O prazo permanece 23h59 de 16 dez. 2026.
9. Os arquivos sucessores desta atualização são `Contexto_Trabalho_CoCADa - GPT (12).md` e `Historico_Conversa_CoCADa - GPT (3).md`. Na próxima atualização, os contadores devem avançar para GPT (13) e GPT (3).


## 8. Continuação — GPT (3)

### 8.1 Divisão do trabalho e portfólio
O estudante aprovou a divisão: GPT estrutura a arquitetura, propõe e revisa implementações e explica as decisões; o estudante executa no próprio ambiente, acompanha o código e mantém o repositório e os commits. Foi reforçada a intenção de transformar o projeto em portfólio, com GitHub, documentação reproduzível e commits por etapas reais, sem datas retroativas nem commits artificiais.

### 8.2 M1 e pacote inicial
Foi apresentado um pacote inicial `tomografia-cocada-m1.zip`, contendo a implementação inicial da matriz de raios, teste do E5, experimento e roteiro de commits. O caso 2×2 reproduz as medições `b=(5,7,4,8)`, posto 3, núcleo gerado por `(1,-1,-1,1)` e solução de norma mínima `(1.5,3.5,2.5,4.5)`.

### 8.3 Suporte ao PowerShell
O estudante relatou erro ao executar `.venv\Scripts\Activate.ps1`, pois o PowerShell interpretou `.venv` como módulo/comando. Causa provável: ausência do prefixo `.` de caminho relativo. Orientação: usar ` .\.venv\Scripts\Activate.ps1 `. Antes, confirmar raiz do projeto com `Get-Location` e existência do script com `Test-Path .\.venv\Scripts\Activate.ps1`. Se a pasta não existir, criar com `py -m venv .venv`. Se houver bloqueio de política de execução, usar `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` apenas na sessão. Alternativamente, não ativar e chamar diretamente ` .\.venv\Scripts\python.exe -m pip install -e ".[dev]" ` e ` .\.venv\Scripts\python.exe -m pytest `.

Estado: aguardando confirmação de ativação/instalação do ambiente para prosseguir com M2.


## 9. Atualização GPT (4) — ambiente Python no Linux Mint

Data: 16 dez. 2026.

1. O estudante informou que migrou para Linux Mint. A criação do ambiente virtual (`python -m venv .venv`) e sua ativação (`source .venv/bin/activate`) funcionaram, mas a instalação editável com `python -m pip install -e ".[dev]"` falhou ao tentar resolver `numpy==2.3.5`.
2. Foi conferido o `pyproject.toml` do pacote inicial: `requires-python = ">=3.11"` e `dependencies = ["numpy==2.3.5"]`. A saída do pip sugere fortemente um interpretador Python antigo demais para essa dependência, mas a versão exata ainda não foi informada.
3. A recomendação é diagnosticar o interpretador ativo antes de mudar dependências: `python --version`, `python -m pip --version`, `which python` e `which pip`. Se houver Python >=3.11 instalado, recriar o ambiente com esse executável, ativar e instalar novamente.
4. M1 não foi alterado; M2 ainda não começou. Aguardando a saída dos comandos de diagnóstico e a confirmação da instalação.


## 10. Atualização GPT (5) — Linux Mint em máquina compartilhada sem root

1. O estudante informou que `python3.11 --version` retorna `Python 3.11.0rc1`; `python3.12` e `python3.13` não estão instalados.
2. A criação do ambiente com `python3.11 -m venv .venv` falhou porque `ensurepip` não está disponível. A mensagem do sistema recomenda instalar `python3.11-venv`, mas isso exigiria privilégios administrativos, que o estudante não possui.
3. Diagnóstico: `3.11.0rc1` é uma versão pré-lançamento (release candidate), não a versão estável 3.11, e não satisfaz com segurança o requisito `>=3.11` do pacote; a dependência `numpy==2.3.5` também requer Python estável compatível. A ausência de `ensurepip` é um segundo problema independente, relacionado ao empacotamento do Python no sistema Debian/Ubuntu.
4. Procedimento recomendado sem root: instalar `uv` pelo instalador standalone oficial no diretório do usuário; instalar Python 3.12 gerenciado pelo `uv`; criar `.venv` com esse interpretador; instalar o projeto com `uv pip`; executar os testes. Não executar `apt install`/`sudo` nem modificar o Python global.
5. Foi identificada uma inconsistência no pacote inicial: `README.md` menciona Python 3.10+, enquanto `pyproject.toml` exige Python >=3.11. Para instalação, prevalece `pyproject.toml`; corrigir o README numa revisão do pacote.
6. M1 continua sendo o marco atual. M2 só deve começar após o estudante confirmar que o ambiente instala e `python -m pytest` passa.


## 11. Atualização GPT (6) — M1 validado, GitHub e preparação de M2

1. O estudante confirmou que instalou o ambiente sem root no Linux Mint usando `uv 0.13.16`, Python `3.12.16`; o teste do E5 passou (`1 passed`).
2. O estudante criou o repositório público https://github.com/v-ambrizzi/tomografia-cocada. O repositório foi inspecionado: contém a estrutura e os arquivos principais do M1; o README ainda identifica M1 como estado atual. A página mostrava oito commits na consulta. O usuário informou que adicionou documentação até contexto GPT (12) e histórico GPT (2).
3. Foi decidido que `portfolio_commits - GPT (n).md` é um guia externo, não integrante do repositório; esta versão é GPT (2). As instruções de arquivos e mensagens de commit serão dadas em cada etapa.
4. Foram preparados para inclusão documental os contextos GPT (13), GPT (14), GPT (15), GPT (16) e os históricos GPT (3), GPT (4), GPT (5), GPT (6). Devem ser adicionados em um commit de documentação, preservando os documentos antigos já publicados.
5. A página 18 do Caderno CoCADa foi inspecionada visualmente. A imagem 5×5 é `00000 / 00100 / 01110 / 00100 / 01010`.
6. O plano de M2 foi ajustado: M2 implementa o phantom, direções `k=1` e `k=2`, matrizes e projeções; reconstrução fica para M4, pois os solucionadores ainda não existem. EXP2/EXP3 preservam a definição original e permanecem em M3.
7. M2 foi preparado com `stick_figure_5x5()` em `phantoms.py`, `directions_for_order(k)` em `rays.py`, teste e script de experimento. Para N=5, `k=1`: 4 direções, `A` 28×25, posto 21; `k=2`: 8 direções, `A` 80×25, posto 25. Os postos são verificados em testes por NumPy como oráculo, não no núcleo do código.
8. A suíte passou no ambiente de desenvolvimento com `3 passed`. O estudante ainda precisa aplicar os arquivos, repetir os testes no Linux Mint e criar os commits; por isso M2 está preparado, mas não deve ser dado como concluído até essa validação.
9. O próximo passo é adicionar o arquivo de contexto/histórico e então fazer o commit M2, seguindo o guia externo `portfolio_commits - GPT (2).md`.

Próximos arquivos: `Contexto_Trabalho_CoCADa - GPT (17).md` e `Historico_Conversa_CoCADa - GPT (7).md`.


## 11. Atualização GPT (7) — M2 validado e M3 preparado

1. O estudante aplicou a atualização M2 ao seu repositório e informou que `python -m pytest -q` retornou `3 passed in 0.04s`. Com isso, os testes M1/M2 estão validados pelo estudante.
2. A sequência prossegue para M3: phantom Shepp–Logan 64×64, construção de matriz de raios esparsa em CSR, EXP2 (raios horizontais/verticais e fantasma quadriculado invisível) e EXP3 (k=3 e k=5).
3. A implementação adiciona `build_sparse_ray_matrix`, `shepp_logan_64` e `rank_lower_bound_mod2`; este último calcula o posto sobre GF(2), que é limite inferior do posto real. k=5 atinge 4096 e, por isso, prova posto-coluna completo; em k=3, o limite inferior 2727 coincide com a referência de posto numérico, mas a certificação modular isolada não exclui posto real maior.
4. Resultados de referência: EXP2 N=64, A=(128,4096), nnz=8192, rank=127, nulidade=3969. EXP3 N=64, k=3: A=(3410,4096), nnz=65536, posto numérico de referência 2727, nulidade 1369; k=5: A=(13898,4096), nnz=163840, posto completo 4096, nulidade 0.
5. No ambiente de desenvolvimento, os seis testes passaram; EXP2 e EXP3 foram executados e produziram dois relatórios textuais e duas figuras PNG. O estudante ainda precisa repetir a instalação/testes/experimentos na máquina Linux Mint, com as versões fixadas no `pyproject.toml`, antes de considerar M3 concluído.
6. Foi criado o pacote de atualização M3 e o guia externo `portfolio_commits - GPT (3).md`. O guia não deve ser incluído no repositório. A orientação é registrar primeiro o commit documental (Contexto GPT17 e Histórico GPT7) e depois o commit de implementação M3.
7. Depois da validação e publicação do M3, o próximo marco será M4: solucionadores QR, gradiente descendente, Gauss-Seidel/Kaczmarz e reconstruções dos phantoms.


## 12. Atualização GPT (8) — M3 validado e preparação de M4

Data: 16 dez. 2026, 18h32 (horário de Brasília).

1. O estudante informou que os seis testes integrados de M1–M3 passaram no Linux Mint e que todos os experimentos foram executados com os resultados esperados. M3 passa a ser considerado validado pelo estudante.
2. Foi inspecionado o branch `main` do repositório público. As URLs raw recuperadas para `README.md` e `pyproject.toml` ainda mostraram estado M2 e apenas NumPy como dependência, apesar do relato do estudante de que M3 já estava publicado. A divergência deve ser verificada com `git fetch origin`, comparação de `main`/`origin/main` e `git show`; não usar push forçado.
3. M4 foi implementado em ambiente de desenvolvimento: QR próprio por Gram-Schmidt modificado para solução de norma mínima e mínimos quadrados em casos pequenos; gradiente descendente para `1/2 ||Ax-b||²`; Gauss-Seidel em `AAᵀy=b`; Kaczmarz cíclico; e derivação da equivalência das atualizações no caso exato e consistente.
4. EXP4 reconstrói o phantom 5×5 com `k=1` pela norma mínima. A diferença para a imagem verdadeira está no núcleo: `||A(x_true-x_min)||₂` é aproximadamente `1.05e-14`.
5. EXP6, no E5, confirma os autovalores `(0,2,2,4)`, a taxa prevista 0.6 com `alpha=0.4`, convergência em 55 iterações e divergência com `alpha=0.6 > 0.5`.
6. EXP7 compara QR, gradiente descendente, Gauss-Seidel e Kaczmarz no caso N=5, `k=1`. GS e Kaczmarz convergiram em 24 varreduras e diferiram por aproximadamente `8.63e-16`; GD convergiu em 1678 iterações com o passo conservador `alpha=0.01`. Tempos de execução são dependentes da máquina.
7. A suíte integrada M1–M4 passou internamente com `10 passed`; os três novos experimentos foram executados e produziram relatórios/figuras. M4 ainda aguarda execução pelo estudante no Linux Mint.
8. Foram preparados `tomografia-cocada-m4-update.zip` e `portfolio_commits - GPT (4).md`. O guia é externo e não deve ser adicionado ao repositório. O ZIP é complemento sobre a versão M3 existente.
9. Próxima etapa: o estudante aplica M4, executa dez testes e EXP4/EXP6/EXP7, confere o repositório remoto e faz os commits; depois avançar a M5 (ruído).

Próximos arquivos: `Contexto_Trabalho_CoCADa - GPT (18).md` e `Historico_Conversa_CoCADa - GPT (8).md`.


## 13. Atualização GPT (9) — M4 validado e M5 preparado

1. O estudante confirmou que os dez testes integrados M1–M4 e os três experimentos do M4 passaram no Linux Mint. Também informou que a divergência entre `main` e `origin/main` foi corrigida. M4 fica concluído.
2. M5 implementa perturbação gaussiana relativa `epsilon = rho * ||b|| * z / ||z||`, com `z ~ N(0,I)` e níveis `rho = 0%, 1%, 5%`. O parâmetro controla a norma total do vetor de ruído em relação à norma das medições.
3. EXP5 utiliza o phantom 5×5 com `k=2`, `A` de dimensão 80×25, 200 elementos não nulos e posto-coluna completo 25. Assim, o caso limpo tem solução única e a comparação evidencia o impacto do ruído sem ambiguidade de núcleo.
4. `add_relative_gaussian_noise` em `src/tomo/noise.py` retorna `NoiseSample` contendo vetor limpo, perturbação e vetor ruidoso. Semente fixa `20261216`; a mesma realização por nível é compartilhada entre gradiente descendente e QR.
5. EXP5 compara `gradient_descent` sobre CSR e `least_squares_qr` em forma densa pequena; ambos resolvem o mesmo problema de mínimos quadrados com o mesmo `b_noisy`. Gauss-Seidel/Kaczmarz não são utilizados em medições ruidosas inconsistentes.
6. Passo GD: `alpha=0.005`, usando `lambda_max(A.T A) <= trace(A.T A)=nnz(A)=200`, portanto satisfaz a condição suficiente de convergência.
7. Resultados internos: `rho=0`: erro relativo da imagem `3.6897e-10`; `rho=1%`: `9.2488e-3`; `rho=5%`: `4.6244e-2`. Os resíduos LS para 1%/5% são `7.4045e-2` e `3.7022e-1`. GD e QR diferem por cerca de `9.8e-10`; GD convergiu em 931/931/932 iterações para 0/1/5%.
8. Foram adicionados `tests/test_noise.py`, `experiments/exp5_noise_robustness.py`, `docs/m5_noise_pt.md`, saídas em `results/`, exportações em `src/tomo/__init__.py` e atualização do README e `.gitignore`.
9. A suíte M1–M5 passou internamente com `21 passed`; todos os experimentos EXP1–EXP7 e o script auxiliar de M2 foram executados. O M5 ainda aguarda validação local do estudante.
10. O pacote complementar é `tomografia-cocada-m5-update.zip`; o guia externo é `portfolio_commits - GPT (5).md`, que permanece fora do GitHub. Os commits recomendados são um documental (Contexto GPT19 e Histórico GPT9) e outro de implementação M5.
11. Após o estudante validar/publicar M5, o próximo marco é M6 (documentação final) e depois M7 (apresentação e vídeo).


## 14. Atualização GPT (10) — troca para Windows e revalidação de M5

1. O estudante informou que M5 já havia sido validado no Linux Mint: 21 testes passaram, EXP5 executou corretamente e o repositório foi atualizado. Antes do M6, decidiu trocar para um computador Windows e repetir a validação neste ambiente.
2. O estudante já instalou Python (versão mais recente disponível na máquina), Git e pip, e configurou nome e e-mail global do Git. As orientações devem partir desses fatos, sem repetir instalação de Git nem configuração de identidade.
3. O ambiente virtual Linux não pode ser reutilizado no Windows. Deve-se clonar o repositório e criar um `.venv` Windows novo.
4. Recomenda-se usar Python 3.12 estável (`py -3.12`) para reproduzir o ambiente previamente validado. `py -0p` lista os interpretadores instalados. Caso Python 3.12 não esteja instalado, instalá-lo lado a lado com a versão mais recente existente, sem desinstalar esta última.
5. Sequência PowerShell: `git clone https://github.com/v-ambrizzi/tomografia-cocada.git`; `cd tomografia-cocada`; `git switch main`; `git pull --ff-only origin main`; conferir arquivos do M5; `py -3.12 -m venv .venv`; ativar com `\.venv\Scripts\Activate.ps1`; se bloqueado por ExecutionPolicy, usar `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` apenas na sessão; `python -m pip install --upgrade pip`; `python -m pip install -e ".[dev]"`; `python -m pytest -q`; `python experiments/exp5_noise_robustness.py`.
6. O check público da URL no turno mostrou README informando M2 e `pyproject.toml` com apenas NumPy, divergindo do estado M5 informado pelo estudante. Após o clone, conferir `src/tomo/noise.py`, `tests/test_noise.py` e `experiments/exp5_noise_robustness.py`, além das dependências `numpy`, `scipy`, `scikit-image`, `matplotlib`, e então decidir se a cópia está realmente em M5. Se arquivos estiverem ausentes, parar em vez de executar testes de M5 numa árvore incompleta; solicitar saída dos checks para reconciliar sem sobrescrever histórico.
7. Resultado esperado: suíte integrada com 21 testes passando e EXP5 gerando relatório TXT e figura PNG. Repetir apenas os testes integrados e EXP5 é suficiente para revalidar M5; reexecutar os experimentos antigos é opcional.
8. A documentação GPT (20) e Histórico GPT (10) e o guia externo `portfolio_commits - GPT (6).md` foram atualizados. Guia fora do GitHub; os documentos contextuais poderão ser incluídos no commit documental de M6. Não criar commits de código durante a configuração se o código M5 já estiver publicado.

Próximos arquivos: `Contexto_Trabalho_CoCADa - GPT (21).md` e `Historico_Conversa_CoCADa - GPT (11).md`.


## 15. Atualização GPT (11) — M5 revalidado no Windows e preparação de M6

Data: 17 dez. 2026 (horário de Brasília).

1. O estudante confirmou a revalidação de M5 em Windows: `python --version` → `Python 3.12.10`; `python -m pytest -q` → `21 passed in 11.42s`; `python .\experiments\exp5_noise_robustness.py` executou e produziu os resultados esperados.
2. EXP5 usa o phantom 5×5 com `k=2`, `A.shape=(80,25)`, `A.nnz=200`, posto-coluna completo 25, seed `20261216` e `alpha_GD=0.005`. O mesmo vetor de medições perturbadas foi usado por GD e QR em cada nível de ruído.
3. Valores informados: `rho=0%`: razão de ruído 0, resíduo LS `2.031443172895e-09`, erro relativo da imagem `3.689724607175e-10`, 931 iterações GD, distância GD–QR `9.762095083251e-10`; `rho=1%`: razão 0.01, resíduo `7.404463409129e-02`, erro `9.248759453190e-03`, 931 iterações, distância `9.799942306865e-10`; `rho=5%`: razão 0.05, resíduo `3.702231704565e-01`, erro `4.624379742413e-02`, 932 iterações, distância `9.754308591724e-10`.
4. `git status --short` mostrou `M results/exp5_noise_robustness.png` e `M results/exp5_noise_robustness.txt`. Essas alterações locais foram mantidas fora do pacote M6 e não devem ser descartadas ou incluídas acidentalmente.
5. A consulta pública de 17 dez. mostrou o repositório com 21 commits; o README remoto ainda indicava M5 em validação, mas o `pyproject.toml` já publicava as dependências NumPy, SciPy, scikit-image e Matplotlib em versões fixadas. A checagem anterior que mostrava M2 foi tratada como captura desatualizada.
6. As fontes bibliográficas foram revisitadas: livro de Pereira & Paixão, seção 1.1.5/Figura F7 (pp. impressas 11–12) e Exercício E5 (p. 78); Caderno CoCADa, pp. 18–21; Apostila de Teixeira, cap. 4, pp. 73–78.
7. O conteúdo M6 foi preparado: README em português e inglês; deduções matemáticas PT/EN; referências; `CITATION.cff`; workflow do GitHub Actions para executar pytest com Python 3.12. O workflow está configurado, mas não foi executado pelo GitHub nesta conversa.
8. O pacote complementar preserva a estrutura do repositório e contém também os novos documentos de contexto/histórico. O guia de commits atualizado é externo e deve permanecer fora do repositório.
9. O próximo passo é aplicar e revisar o pacote M6, executar novamente `python -m pytest -q`, fazer o commit documental M6 e confirmar a execução verde do workflow após o push. Não usar `git add .`, pois os arquivos de resultado M5 permanecem modificados na cópia local.
10. O prazo original do vídeo (16 dez. 2026) já passou. O estudante ainda não informou se a entrega foi feita; M7 permanece sem confirmação.

**Próximos arquivos:** `Contexto_Trabalho_CoCADa - GPT (22).md` e `Historico_Conversa_CoCADa - GPT (12).md`.

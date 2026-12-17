# Referências e proveniência

Esta lista separa os materiais efetivamente usados como base curricular das referências complementares de contexto e das ferramentas de software. O desenvolvimento matemático obrigatório do projeto segue o Caderno CoCADa; o livro de Pereira & Paixão é usado na modelagem da seção de tomografia e no Exercício E5; a Apostila de Teixeira reforça a parte de métodos iterativos.

## Materiais da disciplina

1. **PEREIRA, João Victor Lopez; PAIXÃO, João Antonio Recio.** *Computação Científica e Análise de Dados*. Rio de Janeiro, 14 out. 2026. Material da disciplina CoCADa, UFRJ. Seção 1.1.5, “Tomografia”, Figura F7, páginas impressas 11–12; Exercício E5, página impressa 78. A versão fornecida aos estudantes informa uso restrito a estudo pessoal e acadêmico; o PDF integral não deve ser redistribuído neste repositório.
2. **JULIANA.** *Caderno CoCADa — Computação Científica e Análise de Dados*. Anotações manuscritas de aula, UFRJ, s.d. Páginas 18–21: problema da tomografia em grade 5×5, núcleo e infinitas soluções, dedução da solução de norma mínima por QR e projeção ortogonal. Referência identificada pelo nome usado no arquivo fornecido.
3. **TEIXEIRA, Marcello Goulart.** *Apostila de CoCADa*. Abril de 2026. Capítulo 4, “Métodos iterativos”, especialmente seções 4.1–4.4 e páginas impressas 73–78: convergência, Gauss–Jacobi, Gauss–Seidel e método dos gradientes.
4. **UFRJ — SIGA.** *ICP248 — Computação Científica e Análise de Dados*. Ementa da disciplina. <https://www.siga.ufrj.br/sira/repositorio-curriculo/disciplinas/EB969EC3-0A2A-0890-4824-AA596BC30556.html>.

## Referências complementares de contexto

Estas referências situam a tomografia algébrica, ART/Kaczmarz e o phantom de Shepp–Logan. São leituras complementares; não ampliam o escopo matemático exigido pelos materiais da disciplina.

5. **KAK, Avinash C.; SLANEY, Malcolm.** *Principles of Computerized Tomographic Imaging*. SIAM, 2001. Classics in Applied Mathematics, vol. 33. DOI: <https://doi.org/10.1137/1.9780898719277>. Página editorial: <https://epubs.siam.org/doi/book/10.1137/1.9780898719277>.
6. **GORDON, Richard; BENDER, Robert; HERMAN, Gábor T.** Algebraic reconstruction techniques (ART) for three-dimensional electron microscopy and X-ray photography. *Journal of Theoretical Biology*, v. 29, n. 3, p. 471–481, dez. 1970. DOI: <https://doi.org/10.1016/0022-5193(70)90109-8>.
7. **KACZMARZ, Stefan.** Angenäherte Auflösung von Systemen linearer Gleichungen. *Bulletin International de l’Académie Polonaise des Sciences et des Lettres, Classe des Sciences Mathématiques et Naturelles, Série A*, p. 355–357, 1937. Tradução inglesa: *Approximate solution of systems of linear equations*, *International Journal of Control*, v. 57, n. 6, p. 1269–1271, 1993.
8. **SHEPP, Lawrence A.; LOGAN, Benjamin F.** The Fourier reconstruction of a head section. *IEEE Transactions on Nuclear Science*, v. 21, n. 3, p. 21–43, jun. 1974. DOI: <https://doi.org/10.1109/TNS.1974.6499235>.

## Software e ferramentas

As versões de dependências usadas na reprodução estão fixadas em `pyproject.toml`.

- **Python.** <https://www.python.org/>.
- **NumPy.** Operações com vetores e matrizes: <https://numpy.org/doc/stable/>.
- **SciPy.** Estruturas e operações esparsas: <https://docs.scipy.org/doc/scipy/>.
- **scikit-image.** Fonte do phantom Shepp–Logan (`skimage.data.shepp_logan_phantom`): <https://scikit-image.org/docs/stable/api/skimage.data.html>.
- **Matplotlib.** Geração de figuras: <https://matplotlib.org/stable/>.
- **pytest.** Execução dos testes: <https://docs.pytest.org/>.
- **GitHub Actions.** Integração contínua: <https://docs.github.com/actions>.

## Proveniência por componente

| Componente do projeto | Fonte / justificativa |
|---|---|
| Modelo 2×2 e sistema \(Ax=b\) com coeficientes 0/1 | Pereira & Paixão, seção 1.1.5 e Figura F7, pp. 11–12. |
| Matriz, posto, núcleo e raio diagonal do caso 2×2 | Pereira & Paixão, Exercício E5, p. 78. |
| Phantom binário 5×5 e motivação da norma mínima | Caderno CoCADa, p. 18. |
| Fatoração QR e solução de norma mínima | Caderno CoCADa, pp. 19–20. |
| Exemplo de norma mínima e projeção ortogonal | Caderno CoCADa, pp. 20–21. |
| Iterações, autovalores e gradiente descendente | Caderno CoCADa, pp. 37–48; Apostila, cap. 4, pp. 73–78. |
| Phantom Shepp–Logan | `skimage.data.shepp_logan_phantom`, documentado pelo scikit-image. |
| Experimento de ruído relativo | Definição algorítmica registrada no projeto em `docs/m5_noise_pt.md`; seed e parâmetros no script EXP5. |

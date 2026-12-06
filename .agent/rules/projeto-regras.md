---
trigger: always_on
description: Regras permanentes de documentação acadêmica contínua e versionamento Git incremental para o Trabalho Prático 2 (COM11081 - UFES).
---

# Regras Permanentes do Projeto — Trabalho Prático 2 (COM11081 / UFES)

Estas diretrizes são obrigatórias para **todas** as sessões de implementação, experimentação e documentação neste repositório.

## 1. Documentação Contínua em `docs/Documentacao.docx`

- **Atualização incremental obrigatória:** A cada avanço técnico relevante (escolha e caracterização do corpus, pré-processamento, implementação do modelo de trigramas e backoff, casos de teste, seleção de modelos *Instruct*, versões de *prompts*, métricas obtidas, análises comparativas e descobertas), atualizar o arquivo `docs/Documentacao.docx` utilizando `src/doc_builder.py` (`python-docx`).
- **Padrão visual obrigatório do `.docx`:**
  - Usar **sempre fonte Arial** em todo o documento (títulos, subtítulos, corpo de texto, listas, exemplos e eventuais tabelas), sem exceções.
  - Usar **sempre texto preto** (`#000000`), sem títulos coloridos, texto colorido ou sombreamentos coloridos.
  - **Não usar tabelas desnecessariamente:** preferir texto corrido, listas com marcadores e blocos recuados simples para metadados e exemplos; utilizar tabelas (apenas em preto e branco) somente quando estritamente necessário para comparações quantitativas densas.
- **Qualidade acadêmica:** Manter linguagem técnica clara em Português, coerente e pronta para entrega institucional (UFES/CCENS — Departamento de Computação).
- **EXCEÇÃO OBRIGATÓRIA (Regra de Conteúdo):** **NUNCA** registrar em `docs/Documentacao.docx` ações operacionais de Git ou de infraestrutura de repositório (ex.: commits, pushes, criação de branches, ajustes de `.gitignore`, criação de `.env.example`, organização de pastas de controle). O documento deve conter **exclusivamente** conteúdo técnico e científico do trabalho.

## 2. Acesso aos Corpora e Pacote Final de Entrega

- **Resolução portável de caminhos dos corpora:** Os notebooks (`notebooks/N_gramas.ipynb` e `notebooks/Parte2_Instruct_FewShot.ipynb`) devem localizar os arquivos de corpus automaticamente em três cenários:
  1. Diretório local do notebook (`./<arquivo>`), garantindo execução direta na pasta final baixada para entrega;
  2. Estrutura do repositório (`data/raw/<arquivo>`);
  3. Ambiente Google Colab (`/content/<arquivo>`).
- **Conteúdo da pasta final de entrega:** A pasta final baixada/compactada para envio deverá reunir:
  - `Documentacao.docx` (relatório final);
  - Os arquivos de notebook (`.ipynb` da Parte 1 e Parte 2);
  - Os arquivos de corpus adicionados ao projeto (corpus de treino da Parte 1 e `Decisoes-Anotadas-Para-Comparacao.xml`).

## 3. Versionamento Incremental (Git)

- **Ciclo por unidade lógica:** Ao concluir cada unidade lógica de implementação, experimento ou atualização de relatório, executar:
  1. `git status` e `git diff --stat` para revisar o que será versionado;
  2. Verificação de segurança para garantir que nenhum segredo ou arquivo pesado esteja incluído;
  3. Commit com mensagem clara em Português seguindo **Conventional Commits** (`feat:`, `docs:`, `chore:`, `experiment:`, `fix:`, `refactor:`);
  4. `git push` para o repositório remoto.
- **Proteção contra vazamentos e arquivos pesados:** **NUNCA** commitar `.env`, tokens do Hugging Face (`HF_TOKEN`, prefixos `hf_`), pesos/caches de modelos (`*.bin`, `*.safetensors`, `*.pt`, `*.pth`, `*.gguf`), `.venv/` ou arquivos `.zip` de entrega.

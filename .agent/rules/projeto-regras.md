---
trigger: always_on
description: Regras permanentes de documentação acadêmica contínua e versionamento Git incremental para o Trabalho Prático 2 (COM11081 - UFES).
---

# Regras Permanentes do Projeto — Trabalho Prático 2 (COM11081 / UFES)

Estas diretrizes são obrigatórias para **todas** as sessões de implementação, experimentação e documentação neste repositório.

## 1. Documentação Contínua em `docs/Documentacao.docx`

- **Atualização incremental obrigatória:** A cada avanço técnico relevante (escolha e caracterização do corpus, pré-processamento, implementação do modelo de trigramas e backoff, casos de teste, seleção de modelos *Instruct*, versões de *prompts*, métricas obtidas, análises comparativas e descobertas), atualizar o arquivo `docs/Documentacao.docx` utilizando `src/doc_builder.py` (`python-docx`).
- **Qualidade acadêmica:** Manter formatação limpa, coerente e pronta para entrega institucional (UFES/CCENS — Departamento de Computação), com tabelas bem formatadas, exemplos de interação legíveis e linguagem técnica clara em Português.
- **EXCEÇÃO OBRIGATÓRIA (Regra de Conteúdo):** **NUNCA** registrar em `docs/Documentacao.docx` ações operacionais de Git ou de infraestrutura de repositório (ex.: commits, pushes, criação de branches, ajustes de `.gitignore`, criação de `.env.example`, organização de pastas de controle). O documento deve conter **exclusivamente** conteúdo técnico e científico do trabalho.

## 2. Versionamento Incremental (Git)

- **Ciclo por unidade lógica:** Ao concluir cada unidade lógica de implementação, experimento ou atualização de relatório, executar:
  1. `git status` e `git diff --stat` para revisar o que será versionado;
  2. Verificação de segurança para garantir que nenhum segredo ou arquivo pesado esteja incluído;
  3. Commit com mensagem clara em Português seguindo **Conventional Commits** (`feat:`, `docs:`, `chore:`, `experiment:`, `fix:`, `refactor:`);
  4. `git push` para o repositório remoto.
- **Proteção contra vazamentos e arquivos pesados:** **NUNCA** commitar `.env`, tokens do Hugging Face (`HF_TOKEN`, prefixos `hf_`), pesos/caches de modelos (`*.bin`, `*.safetensors`, `*.pt`, `*.pth`, `*.gguf`), `.venv/` ou arquivos `.zip` de entrega.

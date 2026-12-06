---
name: documentacao-academica-docx
description: >-
  Use this skill whenever creating, updating, or reviewing docs/Documentacao.docx
  via python-docx and src/doc_builder.py to document technical progress, metrics,
  prompt evolution, or findings for Trabalho Prático 2.
---

# Documentação Acadêmica Contínua (`docs/Documentacao.docx`)

Esta skill padroniza a construção e atualização do relatório final `docs/Documentacao.docx` através de `src/doc_builder.py` com `python-docx`.

## Princípios Obrigatórios

1. **Conteúdo estritamente técnico e científico:**
   - Documentar apenas metodologia, decisões de pré-processamento, arquitetura/implementação, testes, *prompts*, métricas, comparações e descobertas científicas.
   - **Proibição absoluta:** Nunca mencionar commits, `git push`, branches, `.gitignore`, `.env` ou operações de controle de versão dentro de `Documentacao.docx`.
2. **Atualização via código reproduzível:**
   - Manter `src/doc_builder.py` como fonte estruturada da geração do `.docx`, usando os helpers modulares (`add_institutional_header`, `add_section_heading`, `add_subsection_heading`, `add_body_paragraph`, `add_styled_table`, `add_monospace_block`).

## Padrão de Formatação Acadêmica

- **Cabeçalho Institucional:**
  - `UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO`
  - `CENTRO DE CIÊNCIAS EXATAS, NATURAIS E DA SAÚDE – CCENS/UFES`
  - `Departamento de Computação`
  - Disciplina (`Tópicos Especiais em Informática II — COM11081`), Título do trabalho, Dupla e Data de entrega (`08/12/2026`).
- **Tipografia e Hierarquia:**
  - Texto corrido: fonte `Calibri` ou `Arial` 11 pt, espaçamento após parágrafo (6 pt), entrelinha confortável (`1.15`).
  - Títulos de seção (`Heading 1`): negrito, cor institucional azul escuro (`#1B365D`), com numeração sequencial (`1.`, `2.`, `3.`, `4.`).
  - Subtítulos (`Heading 2`): negrito, azul médio (`#2C5282`), numeração (`2.1`, `2.2`, etc.).
- **Tabelas Estilizadas:**
  - Utilizar tabelas com cabeçalho sombreado em azul escuro e texto branco em negrito, bordas sutis e preenchimento zebrado suave nas linhas para:
    - Estatísticas do corpus e vocabulário (Parte 1);
    - Evolução das versões de *prompts* (Parte 2);
    - Métricas por entidade (`NUM-PROCESSO`, `NOME-REU`, `PENA-DEFINITIVA-ANOS`, `PENA-DEFINITIVA-MESES`, `PENA-DEFINITIVA-DIAS`) e comparação entre modelos.
- **Blocos de Exemplo e Interação:**
  - Exemplos de execução do preditor N-grama e exemplos de *prompts*/respostas JSON devem usar fonte monoespaçada (`Consolas` ou `Courier New`, 9,5 pt) dentro de bloco delimitado com fundo cinza claro (`#F4F6F8`).

## Validação Após Gerar

1. Executar `.venv\Scripts\python.exe src/doc_builder.py`.
2. Confirmar que `docs/Documentacao.docx` foi salvo sem erros (e não há processo Word travando o arquivo).
3. Inspecionar programaticamente os títulos e tabelas gerados para verificar integridade e ausência de menções operacionais de Git.

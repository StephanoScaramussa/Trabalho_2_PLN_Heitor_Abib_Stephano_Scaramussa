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
   - Manter `src/doc_builder.py` como fonte estruturada da geração do `.docx`, usando os helpers modulares (`add_institutional_header`, `add_section_heading`, `add_subsection_heading`, `add_body_paragraph`, `add_bullet_items`, `add_example_block` e, somente quando indispensável, `add_styled_table`).

## Padrão de Formatação Acadêmica (Obrigatório)

- **Fonte única:** Utilizar **sempre `Arial`** em todo o documento (`Normal`, `Heading 1`, `Heading 2`, `List Bullet`, exemplos e eventuais tabelas). Não usar `Calibri`, `Consolas` ou outras fontes.
- **Cor única:** Utilizar **sempre texto preto (`#000000` / `RGBColor(0x00, 0x00, 0x00)`)** em todo o documento, inclusive em títulos, subtítulos e cabeçalhos. Não usar texto colorido nem preenchimentos coloridos.
- **Não usar tabelas desnecessariamente:**
  - Não usar tabelas para metadados de capa/cabeçalho, nem para caixas de código/exemplos de interação (utilizar parágrafos simples e `add_example_block` com recuo esquerdo).
  - Preferir texto corrido e listas com marcadores (`add_bullet_items`) para descrever resultados, prompts e descobertas.
  - Só utilizar tabela (`add_styled_table`, em preto e branco) quando houver comparação quantitativa densa que realmente exija formato tabular.
- **Cabeçalho Institucional:**
  - `UNIVERSIDADE FEDERAL DO ESPÍRITO SANTO`
  - `CENTRO DE CIÊNCIAS EXATAS, NATURAIS E DA SAÚDE – CCENS/UFES`
  - `Departamento de Computação`
  - Disciplina (`Tópicos Especiais em Informática II — COM11081`), Título do trabalho, Dupla e Data de entrega (`08/12/2026`).
- **Sumário e Hierarquia de Títulos:**
  - Incluir um **Sumário** (`add_table_of_contents`) antes da seção `Introdução e Objetivos`, espelhando todos os títulos de nível 1 e 2.
  - **Não utilizar números em `Heading 1` (Título 1)** (nem prefixos numéricos órfãos em `Heading 2`).
  - Texto corrido: `Arial` 11 pt, preto, espaçamento após parágrafo (6 pt), entrelinha `1.15`.
  - Títulos de seção (`Heading 1`): `Arial` 13 pt, negrito, preto, sem numeração.
  - Subtítulos (`Heading 2`): `Arial` 11.5 pt, negrito, preto, sem numeração.
  - Exemplos de interação/prompts (`add_example_block`): `Arial` 10 pt, preto, com recuo à esquerda (`1.0 cm`) e sem tabela.

## Validação Após Gerar

1. Executar `.venv\Scripts\python.exe src/doc_builder.py`.
2. Confirmar que `docs/Documentacao.docx` foi salvo sem erros.
3. Verificar programaticamente que todos os estilos e runs usam `Arial` e cor `#000000`, que não há tabelas desnecessárias e que não existem menções operacionais de Git.

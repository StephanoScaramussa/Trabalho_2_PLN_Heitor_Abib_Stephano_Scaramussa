---
name: nlp-avaliacao-trabalho2
description: >-
  Use this skill when designing tests, parsing Decisoes-Anotadas-Para-Comparacao.xml,
  validating Part 1 N-gram prediction output formatting, or computing entity
  extraction metrics and prompt evolution comparisons for Part 2.
---

# Diretrizes de Avaliação — Trabalho Prático 2 (COM11081)

Esta skill define os critérios técnicos de validação e avaliação para ambas as partes do trabalho.

## Parte 1 — Modelo de Trigramas com Suavização de Laplace e Backoff

1. **Pré-processamento (NLTK):**
   - Segmentação de sentenças com `nltk.sent_tokenize(..., language="portuguese")` e tokenização com `nltk.word_tokenize(..., language="portuguese")`.
   - Documentar e justificar decisões de normalização (minúsculas, tratamento de pontuação, números, `<DES>` para *hapax legomena* ou tokens desconhecidos, marcadores `<s>` e `</s>`).
   - Atenção ao início de sentença para trigramas: avaliar uso de dois tokens iniciais (`<s> <s>`) ou estratégia explícita documentada para possibilitar previsão após uma única palavra inicial.

2. **Validação da Suavização de Laplace e Backoff:**
   - Probabilidade trigrama:
     `P(w_i | w_{i-2}, w_{i-1}) = (C(w_{i-2}, w_{i-1}, w_i) + 1) / (C(w_{i-2}, w_{i-1}) + |V|)`
   - Probabilidade bigrama (backoff):
     `P(w_i | w_{i-1}) = (C(w_{i-1}, w_i) + 1) / (C(w_{i-1}) + |V|)`
   - **Regra de backoff do enunciado:** Se não houver previsão com o modelo de trigrama (nenhum trigrama observado no treino para o contexto de 2 palavras), recorrer ao modelo de bigrama usando a última palavra. Se ainda assim não houver previsão, retornar `"Não há previsão"`.

3. **Contrato Exato de Interação e Formatação de Saída:**
   - Prompt de entrada semelhante ao exemplo do enunciado:
     `Digite palavras para predição (para finalizar, digite #):`
   - Top-3 palavras mais prováveis separadas por ` | `:
     `palavra1 | palavra2 | palavra3` (se houver menos de 3 candidatas observadas, exibir as disponíveis separadas por ` | `, como `eletrônica | e`).
   - Caso não haja previsão nem em trigrama nem em bigrama:
     `Não há previsão`
   - Excluir tokens especiais (`</s>`, `<s>`, `<DES>`) das sugestões exibidas ao usuário, a menos que explicitamente tratado e justificado.

---

## Parte 2 — Extração de Entidades Jurídicas com Modelos *Instruct*

1. **Parsing do XML de Referência (`Decisoes-Anotadas-Para-Comparacao.xml`):**
   - Extrair o texto limpo de cada decisão e o gabarito (*ground truth*) das 5 categorias obrigatórias:
     - `NUM-PROCESSO`
     - `NOME-REU`
     - `PENA-DEFINITIVA-ANOS`
     - `PENA-DEFINITIVA-MESES`
     - `PENA-DEFINITIVA-DIAS`
   - Tratar adequadamente decisões onde uma entidade pode estar ausente (`None` / `""`) ou aparecer com múltiplas ocorrências.

2. **Padronização da Saída dos LLMs (JSON):**
   - Instruir os modelos no prompt (e nos exemplos *few-shot*) a responder exclusivamente em JSON válido com as 5 chaves exatas:
     ```json
     {
       "NUM-PROCESSO": "...",
       "NOME-REU": "...",
       "PENA-DEFINITIVA-ANOS": "...",
       "PENA-DEFINITIVA-MESES": "...",
       "PENA-DEFINITIVA-DIAS": "..."
     }
     ```
   - Implementar parser tolerante para extrair o bloco JSON mesmo quando o modelo incluir cercas Markdown (```` ```json ````) ou texto extra, registrando a **taxa de JSON válido** como métrica auxiliar importante.

3. **Normalização e Métricas de Avaliação:**
   - Comparar predição vs. referência em dois níveis:
     - **Exact Match (EM) Bruto:** correspondência exata após `.strip()`.
     - **Exact Match Normalizado:** após padronização de caixa, espaços múltiplos, acentuação/pontuação quando aplicável e conversão numérica de penas (ex.: `"2 anos"` ou `"02"` → `"2"`), documentando a regra aplicada.
   - Calcular **Precisão, Recall e F1-Score por entidade** e **Macro-F1 / Micro-F1** global para cada par `(modelo, versão_de_prompt)`.

4. **Registro da Evolução dos Prompts:**
   - Salvar os resultados completos em `data/processed/` (JSON/CSV) com `prompt_version`, `model_name`, `doc_id`, `raw_output`, `parsed_json` e métricas.
   - Documentar na Seção 3 de `docs/Documentacao.docx` o que mudou entre `v1`, `v2`, `v3`... (ex.: inclusão de formato JSON estrito, seleção de exemplos *few-shot* representativos, instruções negativas para evitar confusão entre pena-base e pena definitiva) e o impacto quantitativo nas métricas.

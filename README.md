# Trabalho Prático 2 — Tópicos Especiais em Informática II (COM11081)

Repositório oficial do **Trabalho Prático 2** da disciplina **Tópicos Especiais em Informática II (COM11081)** — Departamento de Computação, **CCENS / UFES**.

- **Prazo de entrega:** `08/12/2026`
- **Dupla:**
  - **Heitor Abib** — Matrícula: `__________`
  - **Stephano Scaramussa** — Matrícula: `__________`
- **Professora:** Juliana Campos (`juliana.campos@ufes.br`)

---

## Resumo do Trabalho

### Parte 1 — Modelo de N-Gramas (Trigramas com Suavização de Laplace)
Evolução do notebook base construído em sala ([`notebooks/N_gramas.ipynb`](notebooks/N_gramas.ipynb)):
- Seleção de um corpus de treino em Língua Portuguesa.
- Segmentação em sentenças, tokenização e pré-processamento utilizando **NLTK**.
- Implementação de um modelo de **trigramas com suavização de Laplace**.
- Nova função de predição que retorna as **3 palavras mais prováveis** (`palavra1 | palavra2 | palavra3`).
- Estratégia de **backoff para bigrama** quando não houver previsão no modelo de trigrama (e mensagem `Não há previsão` caso ainda assim não exista previsão).

### Parte 2 — Extração de Entidades com Modelos *Instruct* e *Few-Shot Learning*
Utilização de Modelos de Linguagem Grandes (*LLMs*) do tipo **Instruct** compatíveis com Português no Google Colab (GPU) no notebook [`notebooks/Parte2_Instruct_FewShot.ipynb`](notebooks/Parte2_Instruct_FewShot.ipynb):
- Seleção e comparação de pelo menos **2 modelos Instruct** (ex.: `Polygl0t/Tucano2-qwen-0.5B-Instruct`, `google/gemma-3-4b-it`).
- Aplicação de **few-shot learning** sobre decisões judiciais anotadas (`data/raw/Decisoes-Anotadas-Para-Comparacao.xml`).
- Extração das 5 entidades do Trabalho 1:
  - `NUM-PROCESSO`
  - `NOME-REU`
  - `PENA-DEFINITIVA-ANOS`
  - `PENA-DEFINITIVA-MESES`
  - `PENA-DEFINITIVA-DIAS`
- Teste iterativo de diferentes versões de *prompts*, análise comparativa e documentação da evolução das extrações.

---

## Estrutura de Diretórios

```text
.
├── .agent/
│   ├── rules/
│   │   └── projeto-regras.md                # Regras permanentes do agente no repositório
│   └── skills/
│       ├── colab-gpu-instruct/SKILL.md      # Boas práticas de GPU T4 e modelos Instruct no Colab
│       ├── documentacao-academica-docx/SKILL.md
│       ├── git-commit-push-workflow/SKILL.md
│       └── nlp-avaliacao-trabalho2/SKILL.md
├── data/
│   ├── raw/                                 # Corpus da Parte 1 e Decisoes-Anotadas-Para-Comparacao.xml
│   └── processed/                           # Textos pré-processados, saídas e métricas (JSON/CSV)
├── docs/
│   └── Documentacao.docx                    # Relatório acadêmico final do trabalho
├── enunciado/
│   └── TrabalhoPratico2.pdf                 # Especificação oficial do Trabalho Prático 2
├── notebooks/
│   ├── N_gramas.ipynb                       # Notebook da Parte 1 (N-Gramas)
│   └── Parte2_Instruct_FewShot.ipynb        # Notebook da Parte 2 (Instruct + Few-Shot)
├── src/
│   └── doc_builder.py                       # Script gerador/atualizador de docs/Documentacao.docx
├── .env.example                             # Modelo de variáveis de ambiente (HF_TOKEN)
├── .gitignore
├── README.md
└── requirements.txt                         # Dependências Python para ambiente local e Colab
```

---

## Integração com Google Colab (Passo a Passo)

1. **Conectar o notebook via IDE (VS Code / Antigravity):**
   - Instale a extensão oficial **Google Colab** na IDE e faça login com sua conta Google.
   - Abra `notebooks/N_gramas.ipynb` ou `notebooks/Parte2_Instruct_FewShot.ipynb` e clique em **Select Kernel → Colab** (ou abra diretamente no Google Colab via navegador/GitHub).
2. **Selecionar Runtime com GPU T4 (Parte 2):**
   - No menu de runtime do Colab, selecione **T4 GPU** (`Runtime → Change runtime type → T4 GPU`).
   - Confirme o dispositivo disponível executando `!nvidia-smi`.
3. **Subir / mapear os arquivos de corpus:**
   - Os notebooks localizam os arquivos de corpus automaticamente tanto no diretório local do notebook (`./`) quanto em `data/raw/` (estrutura do repositório) e `/content/` (Google Colab).
   - No Colab, envie o corpus de treino da Parte 1 e `Decisoes-Anotadas-Para-Comparacao.xml` para `/content/` (ou monte o Google Drive / clone o repositório em `/content/`).
4. **Configurar `HF_TOKEN` com segurança:**
   - **No Colab:** utilize **Colab Secrets** (ícone de chave na barra lateral) criando o segredo `HF_TOKEN` para autenticar modelos restritos como `google/gemma-3-4b-it`.
   - **Localmente:** copie `.env.example` para `.env` e preencha `HF_TOKEN=...` (o arquivo `.env` é ignorado pelo `.gitignore` e nunca deve ser versionado).

---

## Checklist de Entrega Final

- [ ] Parte 1 validada em `notebooks/N_gramas.ipynb` (corpus escolhido, NLTK, trigramas com Laplace, Top-3, backoff para bigrama).
- [ ] Parte 2 validada em `notebooks/Parte2_Instruct_FewShot.ipynb` (pelo menos 2 modelos *Instruct* em Português, *few-shot learning*, comparação de prompts e métricas das 5 entidades).
- [ ] Relatório `docs/Documentacao.docx` completo, revisado (fonte Arial, texto preto, sem tabelas desnecessárias) e atualizado com todas as análises e descobertas.
- [ ] Pasta final montada e compactada em arquivo `.zip` com o **nome do aluno**, contendo obrigatoriamente:
  - `Documentacao.docx`
  - Os arquivos de notebook (`N_gramas.ipynb` e `Parte2_Instruct_FewShot.ipynb`)
  - Os arquivos de corpus adicionados ao trabalho (corpus da Parte 1 e `Decisoes-Anotadas-Para-Comparacao.xml`)
- [ ] Envio do arquivo compactado para `juliana.campos@ufes.br` até **08/12/2026**.

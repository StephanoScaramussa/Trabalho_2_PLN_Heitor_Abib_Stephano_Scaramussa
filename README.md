# PLN em Português: Modelagem com N-Gramas e Extração Jurídica via *Few-Shot Learning*

Projeto prático de **Processamento de Linguagem Natural (PLN)** em Língua Portuguesa que explora e contrasta duas abordagens clássicas e modernas:

1. **Modelagem Estatística de Linguagem (N-Gramas):** predição das próximas palavras mais prováveis usando modelos de **trigramas com suavização de Laplace** e *backoff* para bigramas sobre sentenças em Português do Brasil.
2. **Extração Estruturada de Entidades Jurídicas com LLMs *Instruct*:** extração de informações penais (`NUM-PROCESSO`, `NOME-REU` e penas definitivas em anos, meses e dias) a partir de sentenças judiciais reais utilizando *few-shot learning* em modelos compactos (`0,5B` a `2,3B` parâmetros).

---

## Visão Geral dos Experimentos

### 1. Predição de Próxima Palavra com Trigramas ([`notebooks/N_gramas.ipynb`](notebooks/N_gramas.ipynb))
- **Corpus:** [ASSIN 2 (`nilc-nlp/assin2`)](https://huggingface.co/datasets/nilc-nlp/assin2) — sentenças naturais em Português do Brasil.
- **Pré-processamento:** segmentação de sentenças e tokenização com **NLTK**, normalização lexical, marcadores de fronteira (`<s>`, `</s>`) e tratamento de palavras raras (*hapax legomena*) com token `<DES>`.
- **Modelagem e Predição:** probabilidades condicionais com **suavização de Laplace** (*add-one*), sugestão **Top-3** (`palavra1 | palavra2 | palavra3`), mecanismo automático de **backoff para bigrama** em contextos inéditos e modo interativo de teste.

### 2. Extração de Entidades em Sentenças Penais ([`notebooks/Parte2_Instruct_FewShot.ipynb`](notebooks/Parte2_Instruct_FewShot.ipynb))
- **Domínio:** decisões judiciais criminais anotadas (`notebooks/final_anotado.txt`), contemplando cinco categorias:
  - `NUM-PROCESSO` — número CNJ do processo principal
  - `NOME-REU` — réus/acusados na ação penal
  - `PENA-DEFINITIVA-ANOS`, `PENA-DEFINITIVA-MESES`, `PENA-DEFINITIVA-DIAS` — dosimetria final privativa de liberdade
- **Engenharia de Prompts (*Few-Shot*):** avaliação da evolução das extrações ao longo de três versões progressivas de *prompts* (`v1_simples` → `v2_json_estrito` → `v3_juridico_detalhado`), analisando aderência ao esquema JSON e desambiguação jurídica (ex.: distinção entre pena definitiva, pena-base e dias-multa).
- **Modelos *Instruct* Comparados:**
  - [`Polygl0t/Tucano2-qwen-0.5B-Instruct`](https://huggingface.co/Polygl0t/Tucano2-qwen-0.5B-Instruct) (~0,5B parâmetros)
  - [`unsloth/Llama-3.2-1B-Instruct`](https://huggingface.co/unsloth/Llama-3.2-1B-Instruct) (~1B parâmetros)
  - [`microsoft/Aion-1.0-Instruct-2.3B`](https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B) (~2,3B parâmetros)

---

## Estrutura do Repositório

```text
.
├── data/
│   ├── raw/                                 # Diretório auxiliar para dados brutos
│   └── processed/                           # Resultados consolidados e métricas (JSON/CSV)
├── docs/
│   └── Documentacao.docx                    # Relatório técnico completo dos experimentos
├── notebooks/
│   ├── N_gramas.ipynb                       # Experimento 1: Trigramas, Laplace, Top-3 e Backoff
│   ├── Parte2_Instruct_FewShot.ipynb        # Experimento 2: Extração jurídica com LLMs Instruct
│   ├── assin2.csv                           # Dataset ASSIN 2 em Português
│   └── final_anotado.txt                    # Sentenças judiciais anotadas para avaliação
├── src/
│   └── doc_builder.py                       # Gerador automatizado da documentação em .docx
├── .env.example                             # Exemplo de configuração opcional (HF_TOKEN)
└── requirements.txt                         # Dependências Python do projeto
```

---

## Como Executar

### Ambiente Local (N-Gramas)
1. Crie um ambiente virtual e instale as dependências básicas:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate

   pip install nltk
   ```
2. Abra e execute [`notebooks/N_gramas.ipynb`](notebooks/N_gramas.ipynb). O notebook localiza `assin2.csv` automaticamente na própria pasta ou na estrutura do repositório.

### Google Colab com GPU (Modelos *Instruct*)
1. Abra [`notebooks/Parte2_Instruct_FewShot.ipynb`](notebooks/Parte2_Instruct_FewShot.ipynb) no **Google Colab** (via navegador ou extensão do Colab na IDE).
2. Selecione um runtime com acelerador de GPU (**Runtime → Change runtime type → T4 GPU**).
3. Caso o arquivo `final_anotado.txt` ainda não esteja em `/content/`, a célula de carregamento abrirá automaticamente o seletor de upload.
4. Os três modelos utilizados são públicos e abertos. Opcionalmente, você pode definir `HF_TOKEN` nos *Colab Secrets* (ou em um arquivo `.env` local a partir de `.env.example`) para evitar limites de taxa de download no Hugging Face.

---

## Autores

Desenvolvido por **Heitor Abib** e **Stephano Scaramussa** — Ciência da Computação (UFES).

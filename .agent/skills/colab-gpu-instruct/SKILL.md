---
name: colab-gpu-instruct
description: >-
  Use this skill when setting up, authenticating, loading, or running Portuguese
  Instruct language models in Google Colab (T4 GPU) for Part 2, especially when
  managing VRAM, quantization, Hugging Face tokens, and /content file paths.
---

# Execução de Modelos *Instruct* no Google Colab (GPU T4)

Diretrizes práticas para executar a Parte 2 (`notebooks/Parte2_Instruct_FewShot.ipynb`) no Google Colab com GPU T4 (15 GB VRAM) via extensão da IDE ou navegador.

## 1. Verificação de GPU e Ambiente

- Confirme que o runtime está em **T4 GPU** antes de carregar qualquer modelo:
  ```python
  !nvidia-smi
  import torch
  assert torch.cuda.is_available(), "Ative a GPU no Runtime do Colab!"
  print(torch.cuda.get_device_name(0))
  ```
- Caso ocorram conflitos após instalar `bitsandbytes`, `accelerate` ou `transformers`, reinicie a sessão do Colab conforme orientado no enunciado.

## 2. Autenticação Segura no Hugging Face (`HF_TOKEN`)

- **Nunca** escreva tokens diretamente no notebook.
- Priorize `google.colab.userdata` (Colab Secrets) com fallback para variável de ambiente `HF_TOKEN`:
  ```python
  import os
  from huggingface_hub import login

  try:
      from google.colab import userdata
      hf_token = userdata.get("HF_TOKEN")
  except Exception:
      hf_token = os.environ.get("HF_TOKEN")

  if hf_token:
      login(token=hf_token)
  ```
- Modelos restritos (*gated*), como `google/gemma-3-4b-it`, exigem aceite prévio dos termos na página do modelo no Hugging Face com a mesma conta do `HF_TOKEN`.

## 3. Gerenciamento de VRAM na GPU T4 (15 GB)

- **Modelos pequenos (~0.5B–1.5B, ex.: `Polygl0t/Tucano2-qwen-0.5B-Instruct`):**
  - Podem ser carregados em `torch.float16` diretamente na GPU (`device_map="auto"`).
- **Modelos médios (~3B–8B, ex.: `google/gemma-3-4b-it`):**
  - Prefira `torch.float16` (a T4 tem suporte nativo eficiente a FP16; `bfloat16` não tem aceleração nativa na arquitetura Turing/T4) ou quantização **4-bit NF4** via `BitsAndBytesConfig` para evitar `OutOfMemoryError` com prompts *few-shot* longos:
  ```python
  from transformers import BitsAndBytesConfig
  bnb_config = BitsAndBytesConfig(
      load_in_4bit=True,
      bnb_4bit_quant_type="nf4",
      bnb_4bit_compute_dtype=torch.float16,
      bnb_4bit_use_double_quant=True,
  )
  ```
- Use `max_new_tokens` controlado (ex.: 150–300 tokens para saída JSON) e `do_sample=False` (decodificação determinística/greedy) para reprodutibilidade na extração de entidades.

## 4. Limpeza de Memória GPU Entre Modelos

Sempre execute limpeza explícita antes de carregar o segundo modelo na mesma sessão:
```python
import gc, torch

del model
del tokenizer
gc.collect()
torch.cuda.empty_cache()
```
Se a fragmentação persistir, reinicie a sessão do Colab antes de avaliar o próximo modelo.

## 5. Mapeamento Portável de Arquivos (`/content`, `./` e `data/raw/`)

- Padronize a resolução de caminhos nos notebooks para localizar os arquivos de corpus automaticamente em qualquer um dos três ambientes:
  1. Pasta local junto ao notebook (`Path("./<arquivo>")`) — garante execução direta quando o usuário baixar a pasta final de entrega com notebooks, documentação e corpora juntos;
  2. Estrutura do repositório (`Path("data/raw/<arquivo>")` ou `Path("../data/raw/<arquivo>")`);
  3. Ambiente Google Colab (`Path("/content/<arquivo>")`).
- Salve os resultados intermediários (JSON/CSV) e copie-os de volta para `data/processed/` no repositório antes do commit.

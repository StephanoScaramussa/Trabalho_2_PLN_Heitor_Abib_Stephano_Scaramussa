---
name: conventional-commits
description: >-
  Padroniza mensagens de commit no formato Conventional Commits em Português com
  título conciso e breve descrição no corpo (body). Use sempre ao criar commits
  ou revisar o histórico Git do repositório.
---

# Padrão Conventional Commits (Título + Breve Descrição)

Todas as mensagens de commit neste repositório devem seguir o padrão **Conventional Commits** em Português, combinando um **título objetivo** e uma **breve descrição no corpo** explicando o que foi feito e o porquê.

## Formato Obrigatório

```text
<tipo>(<escopo-opcional>): <título conciso em minúsculas sem ponto final>

- <ponto curto descrevendo a principal alteração>
- <contexto ou motivação breve da mudança, quando relevante>
```

Como executar no terminal (PowerShell / Bash):
```powershell
git commit -m "<tipo>(<escopo>): <título>" -m "- <item 1>`n- <item 2>"
```

## Tipos Permitidos

- `feat`: nova funcionalidade ou implementação em notebooks/scripts (`feat(parte1): ...`, `feat(parte2): ...`).
- `fix`: correção de bug, *dtype*, parser ou cálculo de métrica.
- `experiment`: execução de rodadas de modelos, ajustes de *prompts* ou geração de resultados.
- `docs`: alterações em `README.md` ou `docs/Documentacao.docx`.
- `refactor`: melhoria de código sem alterar o comportamento externo.
- `chore`: configuração de ambiente, dependências, skills ou organização do repositório.

## Regras de Qualidade e Higiene

1. **Título (`subject`):** até 72 caracteres, claro, sem ponto final.
2. **Breve descrição (`body`):** 1 a 3 linhas diretas (ou tópicos curtos com `-`) resumindo o que mudou e o motivo técnico.
3. **Commits atômicos:** agrupar apenas arquivos pertencentes à mesma unidade lógica de trabalho.
4. **Segurança:** nunca incluir `.env`, tokens (`HF_TOKEN` / `hf_`), `.venv/`, pesos de modelos ou arquivos temporários (`~$*.docx`).
5. **Verificação:** conferir com `git status` antes e `git log -1 --stat` após o commit.

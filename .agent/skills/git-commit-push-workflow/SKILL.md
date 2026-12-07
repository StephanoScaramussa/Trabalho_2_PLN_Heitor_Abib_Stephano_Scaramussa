---
name: git-commit-push-workflow
description: >-
  Use this skill before every git commit and push to verify changed files,
  prevent secret or large binary leaks, format Portuguese Conventional Commits,
  and synchronize with the remote repository.
---

# Fluxo Padronizado de Commit e Push

Siga este procedimento ao concluir qualquer unidade lógica de trabalho neste repositório.

## Passo a Passo

1. **Inspecionar estado e mudanças:**
   - Execute `git status` e `git diff --stat`.
   - Verifique se os arquivos modificados/novos pertencem apenas à unidade lógica concluída.

2. **Varredura obrigatória de segurança e arquivos pesados:**
   - Confirme que **nenhum** destes itens está prestes a ser rastreado ou commitado:
     - `.env` ou qualquer arquivo com chaves/tokens reais (`HF_TOKEN`, padrões `hf_...`);
     - Ambientes virtuais (`.venv/`, `venv/`);
     - Pesos ou caches de modelos (`*.bin`, `*.safetensors`, `*.pt`, `*.pth`, `*.gguf`);
     - Arquivos temporários do Word (`~$*.docx`) ou pacotes `.zip` de entrega.
   - Caso algum apareça em `git status`, atualize `.gitignore` ou remova do stage (`git reset HEAD <arquivo>`) antes de prosseguir.

3. **Preparar e validar mensagem no padrão Conventional Commits (em Português):**
   - Prefixos permitidos:
     - `feat:` nova funcionalidade nos notebooks ou scripts em `src/`
     - `experiment:` novos testes de corpus, hiperparâmetros ou versões de *prompt*
     - `docs:` atualizações em `README.md` ou `docs/Documentacao.docx`
     - `fix:` correção de bug ou ajuste de parsing/métrica
     - `refactor:` melhoria estrutural sem mudança de comportamento
     - `chore:` configuração de repositório, dependências ou organização de arquivos
   - Exemplo: `feat: implementar modelo de trigramas com suavizacao de laplace e backoff`

4. **Executar Commit (com Título + Breve Descrição) e Push:**
   - Ative também as diretrizes da skill `conventional-commits`.
   - Adicione os arquivos desejados: `git add <arquivos>` (após validar `git status`).
   - Revise o stage: `git status --short`.
   - Crie o commit sempre com **título** e **breve descrição no corpo**:
     `git commit -m "<tipo>(<escopo>): <título conciso>" -m "- <breve descrição do que mudou e por quê>"`
   - Envie para o remoto: `git push`.

5. **Validação:**
   - Execute `git status` após o push e confirme `Your branch is up to date with 'origin/main'` e árvore limpa.

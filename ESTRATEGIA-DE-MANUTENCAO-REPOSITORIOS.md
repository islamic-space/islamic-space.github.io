![header](https://capsule-render.vercel.app/api?type=waving&color=gradient&height=200&section=header&text=Manutencao%20do%20Islamic%20Space&fontSize=36&fontAlignY=35&animation=twinkling)

![visitors](https://visitor-badge.laobi.icu/badge?page_id=RapportTecnologia.AgenticSpace.site_estrategia-manutencao)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC_BY--SA_4.0-blue.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
![Language: Portuguese](https://img.shields.io/badge/Language-Portuguese-brightgreen.svg)
![Status](https://img.shields.io/badge/Status-Ongoing-yellow)
[![GitHub Issues](https://img.shields.io/github/issues/islamic-space/islamic-space.github.io)](https://github.com/islamic-space/islamic-space.github.io/issues)

# Estratégia de manutenção do Islamic Space

## Propósito e escopo

Orientar alterações editoriais, manutenção de dependências e publicação deste site. Este repositório contém um site Jekyll, não os módulos backend, mobile, firmware ou smartcontracts do Islamic Passport. Não pressupõe branches `develop` e `release`, servidores próprios ou uma pipeline de testes inexistente.

## Estrutura e ambiente

- `_posts/`: artigos com frontmatter e datas de publicação.
- `_pages/`, `_layouts/` e `_includes/`: páginas e apresentação.
- `assets/`, `_sass/` e `js/`: recursos visuais e scripts públicos.
- `_config.yml`: configuração do site.
- `Gemfile` e `Gemfile.lock`: dependências Ruby e versões resolvidas.
- `tools/fihi-ma-fihi/`: ferramentas auxiliares; suas dependências são separadas das do site.
- `_site/`: saída gerada, ignorada pelo Git; não deve ser comitada.

Prepare Ruby e Bundler compatíveis com o lockfile antes de trabalhar. A partir da raiz, utilize os comandos locais já documentados no README:

```bash
bundle install
bundle exec jekyll serve
```

Falhas de ambiente ou resolução de dependências devem ser registradas e corrigidas em escopo próprio. Não atualize indiscriminadamente o lockfile nem enfraqueça controles de segurança para obter um build verde.

## Fluxo de trabalho e responsabilidades

1. O responsável pelo conteúdo define a demanda e os critérios de aceite em uma issue.
2. O colaborador parte da `main` atualizada e cria uma branch por demanda: `chore/issue-<numero>-<descricao>`, `fix/issue-<numero>-<descricao>` ou `feat/issue-<numero>-<descricao>`.
3. A alteração deve ser pequena, revisável e limitada ao objetivo da issue.
4. O colaborador registra validações e limitações no PR. O mantenedor revisa conteúdo, riscos e evidências antes do merge.
5. Depois do merge, a `main` local é atualizada somente por fast-forward.

**É proibido fazer push direto para `main`, inclusive force-push.** Publique apenas a branch de trabalho e integre por PR. Não use opções administrativas para ignorar revisões, checks ou outras proteções do repositório.

```bash
git switch main
git pull --ff-only origin main
git switch -c chore/issue-<numero>-<descricao>
```

Antes de trocar de branch, confira `git status` e preserve alterações locais. Se houver divergência na `main`, interrompa a sincronização automática: inspecione o histórico, crie uma branch de backup e obtenha autorização antes de qualquer reset. Não descarte trabalho nem publique merges locais para tentar corrigir a divergência.

## Commits e pull requests

- Use Conventional Commits, por exemplo `docs(site): alinha o fluxo de manutenção`, e referencie a issue.
- Confira o diff e procure dados sensíveis antes de adicionar arquivos ao índice; prefira adicionar caminhos explícitos.
- Não crie commits vazios para representar apenas troca ou realinhamento de branches.
- Faça push da branch explicitamente: `git push -u origin <branch-de-trabalho>`.
- Abra o PR para `main` com resumo, issue vinculada, comandos executados, resultados e limitações conhecidas.
- Exija sucesso dos checks obrigatórios e das revisões configuradas. Ausência de checks não equivale a validação automática.
- Após aprovação e atendimento dos requisitos do repositório, faça o merge pelo PR, sem bypass.

## Validação proporcional à alteração

Aplique Plan, Do, Check Logs: defina o resultado esperado, implemente e compare as evidências com os critérios de aceite.

### Documentação e conteúdo

- Execute `git diff --check` e revise também o conteúdo dos arquivos novos.
- Verifique caminhos, links relativos, frontmatter, datas, títulos e imagens quando afetados.
- Confira referências religiosas e bibliográficas; diferencie tradução, citação e interpretação.
- Nos documentos operacionais Markdown, mantenha cabeçalho, badges e rodapé conforme as regras do projeto. Não aplique automaticamente esses elementos aos artigos sem revisão editorial.
- Uma alteração exclusivamente operacional pode ser validada por inspeção e checks textuais; registre explicitamente se o build não foi executado.

### Apresentação, configuração e dependências

- Execute `bundle exec jekyll build` em um ambiente preparado e inspecione os logs.
- Para mudanças visuais ou editoriais relevantes, execute o servidor local e confira páginas afetadas, navegação, responsividade e agendamento dos artigos.
- Alterações em ferramentas devem executar os testes disponíveis da ferramenta e registrar os cenários exercitados.
- Não afirme cobertura mínima, testes automatizados ou CI verde sem evidência. Na inspeção de 2026-12-16, `.github/` continha apenas `FUNDING.yml`, sem workflows versionados.

## Publicação e acompanhamento

A configuração do GitHub Pages consultada em 2026-12-16 informou publicação do tipo `legacy`, usando a branch `main` e o caminho `/`. Reconfirme essa configuração antes de alterar o processo; o merge pode iniciar uma publicação, não sendo um ambiente de homologação.

Depois do merge:

```bash
git switch main
git pull --ff-only origin main
git status --short --branch
```

Confirme que a `main` local acompanha `origin/main`, verifique o resultado do build do Pages e inspecione as páginas afetadas quando houver impacto no site. Se a publicação falhar, registre o erro e proponha uma correção em nova branch e PR. Reversões também passam por revisão; não reescreva o histórico da `main`.

## Segurança e limites operacionais

- Todo conteúdo enviado ao navegador ou ao repositório público deve ser considerado público.
- Nunca inclua tokens, cookies, senhas ou chaves em Markdown, JavaScript, imagens, logs ou artefatos.
- Segredos de ferramentas locais devem ficar fora do versionamento; antes de criar um `.env`, confirme que o caminho está ignorado. Um `.env` não torna seguro incluir credenciais no JavaScript público.
- Caso uma credencial já tenha sido comitada, remova o literal, avise o responsável e solicite revogação/rotação. Não reescreva o histórico sem autorização específica.
- Não altere configurações Git globais ou locais como parte deste fluxo e não apague branches ou worktrees sem confirmação.

## Changelog

| Data | Versão | Descrição |
|---|---|---|
| 2026-12-16 | 1.0.0 | Estratégia adaptada ao site, com integração por PR, validação proporcional e publicação Pages verificada. |

![footer](https://capsule-render.vercel.app/api?type=waving&color=gradient&height=100&section=footer&animation=twinkling)

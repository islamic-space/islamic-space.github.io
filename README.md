![header](https://capsule-render.vercel.app/api?type=waving&color=gradient&height=200&section=header&text=Islamic%20Works&fontSize=36&fontAlignY=35&animation=twinkling)

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC_BY--SA_4.0-blue.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
![Language: Portuguese](https://img.shields.io/badge/Language-Portuguese-brightgreen.svg)
![Status](https://img.shields.io/badge/Status-Ongoing-yellow)
[![GitHub Issues](https://img.shields.io/github/issues/islamic-space/islamic-space.github.io)](https://github.com/islamic-space/islamic-space.github.io/issues)

# Islamic Works

## Propósito e escopo

Repositório do site Islamic Space, com artigos e páginas estáticas construídos com Jekyll e o tema Galada. Não contém os módulos backend, mobile, firmware ou smartcontracts do Islamic Passport.

## Ambiente local

Prepare Ruby e Bundler compatíveis com `Gemfile.lock`. Na raiz do repositório:

```bash
bundle install
bundle exec jekyll serve
```

Para verificar a geração do site:

```bash
bundle exec jekyll build
```

As dependências estão em `Gemfile` e `Gemfile.lock`. A saída `_site/` é gerada e ignorada pelo Git. As ferramentas em `tools/fihi-ma-fihi/` possuem dependências próprias.

## Manutenção e publicação

Consulte a [estratégia de manutenção do site](ESTRATEGIA-DE-MANUTENCAO-REPOSITORIOS.md) para o fluxo de issues, branches, validação, PRs e acompanhamento da publicação.

**Não faça push direto na `main`.** Publique uma branch de trabalho e integre por PR, respeitando as revisões e os checks exigidos. Depois do merge, atualize a `main` local com `git pull --ff-only origin main`.

A configuração GitHub Pages consultada em 2026-12-16 usa a raiz da `main`, com publicação do tipo `legacy`. Um merge pode iniciar a publicação; confirme a configuração antes de mudar o fluxo.

## Artigos e apresentação

Crie artigos em `_posts/` seguindo o padrão de nome e frontmatter dos artigos existentes:

```yaml
---
layout: post
title: Título do artigo
date: 2026-12-16 12:00:00 +0000
image: exemplo.jpg
tags: [estudos]
---
```

Revise datas, citações, links e o caminho de cada imagem antes de publicar. Os recursos de imagem ficam em `assets/images/`; siga as convenções dos layouts e artigos próximos. Para tags compostas, mantenha um padrão consistente, como `estudos-islamicos`.

A apresentação usa `_layouts/`, `_includes/`, `_sass/` e `js/`. A configuração geral fica em `_config.yml`. Mudanças visuais exigem inspeção local das páginas afetadas e da navegação.

## Segurança e integrações

O site e seus arquivos públicos não são um local seguro para armazenar credenciais. Nunca coloque tokens ou senhas no JavaScript, em exemplos de documentação ou em arquivos publicados. Um `.env` local não protege valores incorporados à saída estática.

O exemplo antigo de integração Instagram foi removido por conter um token literal. Se esse valor corresponder a uma credencial real, seu responsável deve revogá-la/rotacioná-la: removê-lo do documento não o elimina do histórico. Integrações que necessitem de segredos exigem uma arquitetura apropriada antes de serem habilitadas.

Antes de habilitar comentários, analytics ou outros serviços externos, revise a configuração, o tratamento de dados e a necessidade da integração. Não publique identificadores privados nem conteúdo sensível nos logs.

## Apoio ao projeto

Me ajude a manter este trabalho e melhorar os plugins. Com as doações, poderei dar mais suporte e atenção a um maior número de pessoas e desenvolver exemplos a pedidos.

[Apoie pelo Patreon](https://www.patreon.com/bePatron?u=12060988).

## Créditos e licença

Tema Galada, de Artem Sheludko. O README original credita Google Fonts (Nunito), Ionicons, FitVids.js, Instafeed.js, jQuery, Wait For Images e imagens de Unsplash e Pexels. Essa lista é uma atribuição histórica do tema, não uma garantia de integrações ativas.

Consulte `LICENSE.txt` para os termos de licença do código e do tema. Os badges de documentação não substituem os termos dos componentes e materiais de terceiros.

## Changelog

| Data | Descrição |
|---|---|
| 2026-12-16 | README alinhado ao site e ao fluxo por PR; removido exemplo com token literal. |

![footer](https://capsule-render.vercel.app/api?type=waving&color=gradient&height=100&section=footer&animation=twinkling)

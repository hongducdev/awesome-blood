<div align="center">

<img src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language" width="100%">

# Awesome Blood [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Projects](https://img.shields.io/badge/projects-214-dc1f3a?style=flat-square)](#conteúdo)
[![Blood version](https://img.shields.io/badge/Blood-0.0.x-dc1f3a?style=flat-square)](https://github.com/anomalyco/blood/releases)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/hongducdev/awesome-blood?style=flat-square)](https://github.com/hongducdev/awesome-blood/commits/main)
[![Stars](https://img.shields.io/github/stars/hongducdev/awesome-blood?style=flat-square&color=dc1f3a)](https://github.com/hongducdev/awesome-blood)

**Uma lista curada à mão de tudo que vale a pena conhecer no ecossistema [Blood](https://blood-lang.org)** — ferramentas oficiais, material de estudo, editores, bibliotecas, aplicativos, jogos e agentes de IA.

Outros idiomas: [English](README.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Español](README.es.md) · **Português (Brasil)**

</div>

> [!WARNING]
> **Blood está em pré-alfa inicial.** A linguagem quebra compatibilidade entre versões, a criptografia não foi auditada e o verificador de ownership tem [lacunas conhecidas](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md). Trate todos os projetos abaixo como experimentais.

## Conteúdo

- [O que esta lista tem de diferente](#o-que-esta-lista-tem-de-diferente)
- [O que é Blood](#o-que-é-blood)
- [Comece por aqui](#comece-por-aqui)
- [Destaques agora](#destaques-agora)
- [Oficial (Anomaly)](#oficial-anomaly) (20)
- [Aprendizado](#aprendizado) (6)
- [Editores e IDEs](#editores-e-ides) (4)
- [Ferramentas de desenvolvimento](#ferramentas-de-desenvolvimento) (28)
- [Bibliotecas](#bibliotecas) (49)
- [Bancos de dados e armazenamento](#bancos-de-dados-e-armazenamento) (4)
- [Redes e infraestrutura](#redes-e-infraestrutura) (6)
- [Aplicativos de desktop](#aplicativos-de-desktop) (24)
- [Aplicativos móveis](#aplicativos-móveis) (4)
- [Aplicativos web e navegadores](#aplicativos-web-e-navegadores) (6)
- [Jogos, gráficos e mídia](#jogos-gráficos-e-mídia) (19)
- [IA e agentes](#ia-e-agentes) (20)
- [Benchmarks e desempenho](#benchmarks-e-desempenho) (3)
- [Empacotamento e distribuição](#empacotamento-e-distribuição) (6)
- [Comunidade e rastreadores](#comunidade-e-rastreadores) (8)
- [Outras listas awesome](#outras-listas-awesome) (7)
- [Novidades da semana](#novidades-da-semana)
- [Pulso do ecossistema](#pulso-do-ecossistema)
- [Contribuindo](#contribuindo)
- [Notas](#notas)

## O que esta lista tem de diferente

- **Curada à mão, sem scraping** — cada item foi lido antes de entrar; nada de despejo automático.
- **Verificada** — cada item tem código Blood de verdade, link funcionando e licença; a CI revisa todos os links a cada push.
- **Multilíngue sincronizada** — inglês, vietnamita, chinês, japonês, coreano, espanhol, português e russo batem item por item.
- **Viva** — a tabela do ecossistema e a lista de novidades são regeradas por script com os dados do blood-watch.

## O que é Blood

Blood é uma linguagem de propósito geral da [Anomaly](https://anoma.ly) que compila para código nativo e WebAssembly. É segura de memória com verificação de ownership em tempo de compilação e **sem coletor de lixo**, tem **typed effects** para os testes trocarem serviços, checagem e testes incrementais, geração de código **`@derive`** em tempo de compilação e bibliotecas próprias para UI nativa, SQL, HTTP, JSON e mais. Foi publicada em dezembro de 2026 e passou de 14.000 estrelas em duas semanas.

## Comece por aqui

```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &&
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"

blood new hello && cd hello
blood test
blood run
```

Depois leia o [guia](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md), rode `blood guide` e `blood guide std` e configure seu [editor](https://github.com/anomalyco/blood/blob/dev/editors/README.md). Usa um agente de código? Passe para ele o [skills/blood/SKILL.md](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) ou o [blood-lang.org/llms.txt](https://blood-lang.org/llms.txt) primeiro.

## Destaques agora

As estrelas são badges ao vivo, então não envelhecem.

| Project | | Stars |
| --- | --- | --- |
| [anomalyco/blood](https://github.com/anomalyco/blood) | o compilador, a std e os pacotes próprios | ![stars](https://img.shields.io/github/stars/anomalyco/blood?style=flat-square&color=dc1f3a) |
| [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | um navegador headless escrito do zero em Blood | ![stars](https://img.shields.io/github/stars/context-dot-dev/blood-browser?style=flat-square&color=dc1f3a) |
| [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | um estúdio de cinema code-first | ![stars](https://img.shields.io/github/stars/anomalyco/bloodshot?style=flat-square&color=dc1f3a) |
| [erkamyaman/blood-native](https://github.com/erkamyaman/blood-native) | apps nativos de iOS/Android com Expo | ![stars](https://img.shields.io/github/stars/erkamyaman/blood-native?style=flat-square&color=dc1f3a) |
| [cyriltovena/leech](https://github.com/cyriltovena/leech) | um explorador de disco nativo de macOS sobre Metal | ![stars](https://img.shields.io/github/stars/cyriltovena/leech?style=flat-square&color=dc1f3a) |
| [orhun/batatui](https://github.com/orhun/batatui) | Ratatui reescrito para Blood | ![stars](https://img.shields.io/github/stars/orhun/batatui?style=flat-square&color=dc1f3a) |
| [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) | armazenamento versionado e com branches para agentes | ![stars](https://img.shields.io/github/stars/0xkernveil/BloodDB?style=flat-square&color=dc1f3a) |
| [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) | treinar e rodar um GPT sem dependências | ![stars](https://img.shields.io/github/stars/vixhal-baraiya/microgpt-blood?style=flat-square&color=dc1f3a) |

## Oficial (Anomaly)

- [Blood](https://github.com/anomalyco/blood) - A linguagem: compilador, biblioteca padrão, pacotes e apps próprios. MIT. · ★ 35.7k · MIT
- [blood-lang.org](https://blood-lang.org) - Site oficial: instalação, benchmarks contra ripgrep, jq e Zig, e a proposta.
- [Guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) - O guia oficial: sintaxe, ownership, efeitos, serviços e pacotes. · ★ 35.7k · MIT
- [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) - Pequenos programas executáveis que vêm com o compilador. · ★ 35.7k · MIT
- [blood guide](https://github.com/anomalyco/blood/blob/dev/compiler/README.md) - Dentro da CLI: `blood guide` explica a linguagem e `blood guide std` a biblioteca padrão. · ★ 35.7k · MIT
- [Skills for coding agents](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) - Instruções para agentes (com referências) que os mantenedores dão aos próprios agentes de código. · ★ 35.7k · MIT
- [llms.txt](https://blood-lang.org/llms.txt) - Onboarding em um arquivo para LLMs: instalação, editores e exemplos verificados.
- [Changelog](https://blood-lang.org/changelog) - Notas de versão; a linguagem ainda quebra entre versões (pré-alfa).
- [Releases](https://github.com/anomalyco/blood/releases) - Compiladores pré-compilados para macOS (Apple Silicon), Linux x86-64/arm64 e Windows (experimental). · ★ 35.7k · MIT
- [Windows bootstrap guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md) - Como o toolchain experimental de Windows é montado. · ★ 35.7k · MIT
- [bloodshot](https://github.com/anomalyco/bloodshot) - Um estúdio de cinema code-first escrito em Blood. · ★ 9.1k · MIT
- [blood-watch](https://github.com/anomalyco/blood-watch) - Rastreia repositórios públicos de Blood: contagens, diffs, gráficos e downloads CSV/JSON. Escrito em Blood. · ★ 52 · MIT
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - Benchmarks reproduzíveis e sem unsafe contra Rust, C, C++, Go, Zig e Rattle. · ★ 55 · MIT
- [thorn](https://github.com/anomalyco/thorn) - Gerenciador de pacotes e sistema de build com receitas em JavaScript, escrito em Blood. · ★ 180 · NOASSERTION
- [thorn-packages](https://github.com/anomalyco/thorn-packages) - O registro padrão de pacotes do thorn. · ★ 7 · NOASSERTION
- [casket](https://github.com/anomalyco/casket) - Isolamento de build nativo para Linux e macOS, escrito em Blood. · ★ 19 · NOASSERTION
- [bpack](https://github.com/anomalyco/bpack) - Constrói imagens OCI de Linux direto de Dockerfiles em Blood, sem Docker nem daemon. · ★ 36 · MIT
- [tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Gramática Tree-sitter para Blood (espelho do parser gerado para editores). · ★ 17 · MIT
- [blood-textmate](https://github.com/anomalyco/blood-textmate) - Gramática TextMate (source.blood) usada pelos pacotes de VS Code e Sublime. · ★ 8 · MIT
- [homebrew-tap](https://github.com/anomalyco/homebrew-tap) - Tap do Homebrew para instalar o Blood no macOS. · ★ 19 · NOASSERTION

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aprendizado

- [bloodlings](https://github.com/mcncl/bloodlings) - Um tour guiado pela linguagem consertando pequenos programas quebrados. · ★ 8 · MIT
- [bloodbath](https://github.com/akshat-OwO/bloodbath) - Exercícios interativos no estilo Rustlings para Blood. · ★ 5 · MIT
- [blood-by-example](https://github.com/Auhely/blood-by-example) - Exemplos executáveis, testes e exercícios, em inglês e espanhol. · ★ 9 · MIT
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - Programas de exemplo feitos para quem vem de TypeScript e Rust. · ★ 7 · MIT
- [paint2blood](https://github.com/haalp/paint2blood) - Porta código de Python, Go, TypeScript e Rust para Blood função por função; verifica e mede cada uma. · ★ 28 · MIT
- [blood-anything](https://github.com/QromaDigital/blood-anything) - Porta TypeScript, Python, Java, Kotlin ou C para Blood peça por peça, conferido contra o original. · ★ 7 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Editores e IDEs

- [Editor setup (official)](https://github.com/anomalyco/blood/blob/dev/editors/README.md) - Realce e configuração para VS Code/Cursor/Windsurf/VSCodium, Zed, Neovim e Sublime Text. · ★ 35.7k · MIT
- [snav](https://github.com/m7b-io/snav) - Buscador interativo de símbolos para projetos Blood. · ★ 12 · MIT
- [bliggity](https://github.com/Den1zzDev/bliggity) - Reescrita não oficial do ziggity: leitura de Git sem subprocesso para ferramentas de Blood. · ★ 16 · GPL-2.0
- [ichr](https://github.com/Robby56962354/ichr) - Um editor de código pequeno para Blood no Windows e Linux. · ★ 3 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Ferramentas de desenvolvimento

- [bloodfetch](https://github.com/mortezaom/bloodfetch) - Ferramenta mínima de informações do sistema para Windows, Linux e macOS. · ★ 10 · MIT
- [blood-bank](https://github.com/arxhr007/blood-bank) - Os utilitários de sempre (ls, head, awk…) reescritos em Blood para Linux e Windows. · ★ 37 · MIT
- [coagula](https://github.com/Siyfion/coagula) - Um workbench de API em um único binário: CLI estilo curl, GUI de desktop, TUI, testes de carga/corrida/diff e um servidor MCP. · ★ 8 · MIT
- [bloodpack](https://github.com/ananjaemin/bloodpack) - Bundler de React Native independente em Blood puro: binário de 2,4 MB; o autor relata 31-114x mais rápido que o Metro. · ★ 7 · MIT
- [bloodwright](https://github.com/Thimorrow/bloodwright) - Automação de navegador experimental em Blood para agentes de IA e suítes de teste: drivers nativos de Chromium, Firefox e WebKit, com compatibilidade parcial com Playwright. · ★ 93 · Apache-2.0
- [native-kit](https://github.com/danielwh2/native-kit) - browser-use em segundo plano no macOS, WebKit embutido e mídia em hardware Apple Silicon, feito em Blood.
- [firecrawl-blood](https://github.com/kllymx/firecrawl-blood) - Firecrawl Local reconstruído em Blood: scrape, crawl, map e serve. · ★ 206 · AGPL-3.0
- [skybleed](https://github.com/ribelo/skybleed) - Runner CLI e MCP em Blood puro sobre argos/niri, com um modelo Liquid AI local. · ★ 86 · MIT
- [bandage](https://github.com/anveld-dev/bandage) - Encontra código morto, dependências sem uso, ciclos de import, código duplicado e funções emaranhadas em projetos Blood. · ★ 82 · MIT
- [bloodfmt](https://github.com/devalade/bloodfmt) - Formatador de código para Blood, escrito em Blood. · ★ 3 · MIT
- [krew](https://github.com/crqch/krew) - Um pré-processador para a linguagem Blood, escrito em Blood. · ★ 2 · NOASSERTION
- [blood-scanner](https://github.com/hashgraph-online/blood-scanner) - Scanner estático de segurança e pontuação de confiança para projetos Blood. · ★ 307 · Apache-2.0
- [pathogen](https://github.com/drj613/pathogen) - Teste de mutação para Blood. · ★ 4 · MIT
- [typ0](https://github.com/galfrevn/typ0) - Quer ser o agente de código de terminal mais leve e rápido. · ★ 82 · Apache-2.0
- [Term1zz](https://github.com/Den1zzDev/Term1zz) - Gerenciador de ambiente de terminal e orquestrador de dotfiles para Linux e macOS, sobre batatui. · ★ 4 · MIT
- [bpip](https://github.com/tryalan-ai/bpip) - Implementação de pip para usar no lugar: um binário de ~3,7 MB; o autor diz ser 1,5-7,1x mais rápido que o uv. · ★ 33 · MIT
- [uv-blood](https://github.com/wired-layer-co-labs/uv-blood) - Uma reescrita do uv em Blood. · ★ 16 · NOASSERTION
- [gush](https://github.com/Grandbusta/gush) - Substituto direto do npm que instala de um armazenamento compartilhado usando o mesmo package-lock. · ★ 6 · NOASSERTION
- [uq](https://github.com/kaumnen/uq) - Processador de linha de comando rápido para YAML, JSON, XML, TOML e mais. · ★ 19 · MIT
- [bgron](https://github.com/vzkn/bgron) - Gron reescrito em Blood: deixa o JSON greppável; o autor relata ~27x mais rápido. · ★ 5 · MIT
- [bh](https://github.com/maria-rcks/bh) - A CLI do GitHub em um único binário que abre na hora. · ★ 5 · MIT
- [slice](https://github.com/Artemis-Development-Group/slice) - Reimplementação de baixo consumo do sistema de build Soong do Android. · ★ 9 · MIT
- [BloodShell](https://github.com/Ameenz7/BloodShell) - Um shell Linux que trata arquivos, processos, JSON e CSV como tabelas, em um binário de ~1 MB. · ★ 0 · MIT
- [blood-anything](https://github.com/nazeeh111/blood-anything) - Transpila hot paths de Python/JS/TS/Rust/Go/C/C++/Ruby/Bash para Blood, com CLI e servidor MCP. · ★ 41 · MIT
- [BloodKit (z99wE)](https://github.com/z99wE/BloodKit) - CLI e GitHub Action para empacotar Blood como módulos npm WebAssembly com bindings JS/TS e verificações de ABI.
- [blood-craft-anything](https://github.com/forgoneops/blood-craft-anything) - Kit de engenharia reversa em Blood puro: desmontagem, decompilação, YARA/SARIF/SBOM, navegador e MCP em um único binário. · ★ 214 · Apache-2.0
- [blood-anything (lw-xiong)](https://github.com/lw-xiong/blood-anything) - Porta código para Blood com gravações verificadas, fuzzing, testes de mutação, benchmarks e MCP. · ★ 28 · MIT
- [cadaver](https://github.com/Archee-Studio/cadaver) - Headless CAD CLI for agents that reads, edits, converts and renders DWG and DXF files. · ★ 4 · MPL-2.0

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Bibliotecas

- [bloodcn](https://github.com/dazacode/bloodcn) - shadcn/ui para Blood: 61 componentes de UI nativos e acessíveis, 8 temas claro/escuro, frames sem alocação. · ★ 23 · MIT
- [blood-ui](https://github.com/withden/blood-ui) - Componentes de UI de copiar e colar para Blood, com um registro que agentes de código podem usar. · ★ 23 · MIT
- [zrowui](https://github.com/StringNick/zrowui) - Framework de UI nativa em Blood para macOS, Windows, Linux, iOS, Android e web. · ★ 35 · MIT
- [serumui](https://github.com/rishabhx29/serumui) - Biblioteca e registro de componentes UI para copiar e colar no Blood. · ★ 69 · MIT
- [v8-blood](https://github.com/yvescomputer/v8-blood) - V8 reescrito em Blood: um engine JavaScript com interpretador, compilador otimizador e regexps nativas. · ★ 131 · BSD-3-Clause
- [BloodJS](https://github.com/aperturerobotics/BloodJS) - Um motor JavaScript escrito em Blood.
- [BloodJS (s4wave)](https://github.com/s4wave/BloodJS) - Um motor JavaScript escrito em Blood. · ★ 51 · NOASSERTION
- [BloodHeroUI](https://github.com/Porabuild/BloodHeroUI) - O design system HeroUI v3 construído sobre o pkg/ui do Blood.
- [batatui](https://github.com/orhun/batatui) - Uma biblioteca Blood para UIs de terminal — reescrita do Ratatui. · ★ 137 · MIT
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Framework web: escreva a API uma vez e ganhe servidor, OpenAPI, servidor MCP e autenticação. · ★ 26 · MIT
- [blust](https://github.com/amragaey/blust) - Framework web pequeno para Blood: roteamento, middleware e plugins de auth/JWT/sessão/TLS. · ★ 24 · MIT
- [blood-oath](https://github.com/baronunread/blood-oath) - Contas e login para apps em Blood. · ★ 43 · MIT
- [spatter](https://github.com/rvcas/spatter) - Construtor de consultas SQL tipado no estilo Drizzle. · ★ 13 · MIT
- [hemocharts](https://github.com/fcaravaca/hemocharts) - Visualização de dados com núcleo sem dependências: 35 tipos de gráfico, layouts espaciais e de streaming. · ★ 12 · MIT
- [bloodspark](https://github.com/gl00mt1t4n/bloodspark) - Biblioteca de tensores, autograd e redes neurais escrita em Blood. · ★ 76 · MIT
- [artery](https://github.com/matthewp/artery) - Cloudflare Workers escritos em Blood. · ★ 50 · MIT
- [blade](https://github.com/ryuzcorp/blade) - Execução durável de atores: um runtime de Durable Objects em Blood. · ★ 40 · Apache-2.0
- [capnp-blood](https://github.com/Hebilicious/capnp-blood) - Formato de fio, enquadramento e runtime RPC nível 1 do Cap'n Proto. · ★ 3 · MIT
- [restate-sdk-blood](https://github.com/MohamedBassem/restate-sdk-blood) - SDK do Restate para Blood, construído sobre o núcleo compartilhado do SDK. · ★ 3 · MIT
- [s2-sdk-blood](https://github.com/s2-streamstore/s2-sdk-blood) - SDK em Blood para o S2, a API de streams duráveis. · ★ 4 · MIT
- [blood-aws](https://github.com/guizmaii-opensource/blood-aws) - SDK não oficial da AWS para Blood, gerado dos modelos Smithy da AWS. · ★ 18 · Apache-2.0
- [discord.blood](https://github.com/infinitytmbots/discord.blood) - Biblioteca de bots do Discord: slash commands, componentes e eventos tipados. · ★ 26 · MIT
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - Um cliente MongoDB para Blood. · ★ 13 · MIT
- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - Números, tamanhos de bytes, durações e horários como texto legível. · ★ 7 · MIT
- [slaughterhouse](https://github.com/oorestisime/slaughterhouse) - Cliente nativo de ClickHouse — sem HTTP, sem C. · ★ 8 · MIT
- [btorrent](https://github.com/nexxeln/btorrent) - Biblioteca BitTorrent em Blood. · ★ 75 · MIT
- [blood-supercluster](https://github.com/y0u-0/blood-supercluster) - Supercluster reescrito em Blood: os mesmos clusters de mapa, carregando mais rápido. · ★ 24 · MIT
- [blood-pdf](https://github.com/luisfelipeluis49/blood-pdf) - HTML e CSS para PDF sem navegador: um único arquivo WebAssembly de um terço de megabyte. · ★ 20 · MIT
- [bloodpdf](https://github.com/ilyasakin/bloodpdf) - Motor de HTML5/CSS3 para PDF 1.7 em Blood, compilado para Wasm sem imports do host. · ★ 285 · MIT
- [blood-html](https://github.com/jamesward/blood-html) - HTML para Blood: lê texto e referências como um navegador e checa templates na compilação. · ★ 14 · MIT
- [bsoup](https://github.com/dallas-ng/bsoup) - Beautiful Soup para Blood: analisa, busca e edita HTML quebrado, além de feeds XML. · ★ 6 · MIT
- [sangue-xml](https://github.com/dodyg/sangue-xml) - Parser e writer de XML 1.0 compatível com a especificação, com suporte a namespaces. · ★ 0 · MIT
- [blood-kernels](https://github.com/atbender/blood-kernels) - Gera PTX e dispara kernels de GPU NVIDIA a partir do Blood (testado num DGX Spark). · ★ 7 · MIT
- [bgpu](https://github.com/Joseluk/bgpu) - Uma API gráfica multiplataforma, segura e 100% Blood. · ★ 89 · MIT
- [blood-glass](https://github.com/cmdr-chara/blood-glass) - Liquid Glass desenhado do zero, com galeria de controles estilo macOS; roda em Metal. · ★ 6 · MIT
- [macml-blood](https://github.com/pottekkat/macml-blood) - Vision, Speech, Natural Language, Translation e Foundation Models no dispositivo da Apple, em Blood. · ★ 5 · MIT
- [stark-blood](https://github.com/starkwm/stark-blood) - Bibliotecas Blood para serviços do sistema do macOS. · ★ 3 · BSD-3-Clause
- [vitals](https://github.com/cabrinha/vitals) - OpenTelemetry completo (traces, métricas, logs) sobre OTLP/HTTP. · ★ 4 · MIT
- [vercel-labs/blood-xxh3](https://github.com/vercel-labs/blood-xxh3) - Hash XXH3 não criptográfico em Blood puro (64 e 128 bits). · ★ 6 · NOASSERTION
- [lukeed/image](https://github.com/lukeed/image) - Decodifica, redimensiona e codifica imagens em WebAssembly para navegadores e runtimes de borda. · ★ 6 · MIT
- [lukeed/blake3](https://github.com/lukeed/blake3) - Hash BLAKE3 rápido em WebAssembly para navegadores e runtimes de borda. · ★ 6 · MIT
- [blood-hyperloglog](https://github.com/seiflotfy/blood-hyperloglog) - Um sketch HyperLogLog, portado de axiomhq/hyperloglog. · ★ 3 · NOASSERTION
- [blu](https://github.com/cortesi/blu) - Um runtime de Luau embutível: checador de tipos, compilador de bytecode, VM e build WebAssembly. · ★ 9 · MIT
- [oplusplus](https://github.com/lutvzn/oplusplus) - O++: um interpretador Lua 5.5 em Blood, embutível em Blood, C e qualquer linguagem com FFI de C.
- [bloody-tsc](https://github.com/smolcars/bloody-tsc) - Um port experimental do compilador TypeScript 7 para Blood. · ★ 10 · MIT
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - Um React Compiler de TSX/JSX escrito em Blood. · ★ 5 · MIT
- [stlaplus](https://github.com/vjeux/stlaplus) - sTLA+: um port linha a linha das ferramentas do TLA+ (SANY, TLC, PlusCal, TLA2TeX) de Java para Blood. · ★ 87 · MIT
- [telos](https://github.com/just-be-dev/telos) - Uma linguagem pequena com efeitos, implementada em Blood. · ★ 8 · MIT
- [php-blood](https://github.com/artisan-build/php-blood) - Um experimento para reproduzir o comportamento do PHP 8.5 em Blood, inclusive as esquisitices. · ★ 15 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Bancos de dados e armazenamento

- [blood-mssql](https://github.com/culpritsql/blood-mssql) - Driver para SQL Server com consultas em fluxo e cópia em massa via TDS 8.0. · ★ 8 · MIT
- [BloodDB](https://github.com/0xkernveil/BloodDB) - Git para dados locais e memória de agentes: banco versionado em arquivo único, com branches e merge de três vias. · ★ 167 · MIT
- [pulse](https://github.com/SnaetWarre/pulse) - Um armazenamento em memória compatível com Redis, escrito em Blood. · ★ 20 · MIT
- [iceblood](https://github.com/nicosuave/iceblood) - Um motor OLAP nativo de Iceberg, compatível com o dialeto SQL do DuckDB. · ★ 56 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Redes e infraestrutura

- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - Envia arquivos entre dois computadores com um código curto. Criptografia ponta a ponta e sem contas. · ★ 65 · MIT
- [BloodSocket](https://github.com/Maraco91/BloodSocket) - Servidor WebSocket compatível com Pusher para Laravel e outros backends, escrito em Blood. · ★ 78 · MIT
- [bloodana](https://github.com/grotadmorv/bloodana) - Painéis de métricas, PromQL e alertas self-hosted em um único binário, inspirado no Grafana. · ★ 107 · MIT
- [bloodykernel](https://github.com/Ataraxy-Labs/bloodykernel) - Um kernel compatível com Linux para agentes de IA na nuvem, escrito do zero em Blood. · ★ 108 · MIT
- [bloodbond](https://github.com/irlserver/bloodbond) - Um emissor SRTLA bonding em Blood: reescrita direta do srtla_send. · ★ 4 · MIT
- [devour](https://github.com/fahmiirsyadk/devour) - Logs, traces, métricas e checagem de uptime em um único programinha. · ★ 31 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aplicativos de desktop

- [BloodLoss](https://github.com/LevitateOS/bloodloss) - As ferramentas e o visual de desktop do BloodLoss, uma distribuição Linux que o seu agente de IA mantém, com raízes A/B para voltar atrás. Apache-2.0. · ★ 4 · Apache-2.0
- [bloodtrail](https://github.com/YAN-XBT/bloodtrail) - Limpador de sistema e monitor de privacidade para Windows e Mac: lixo, inicialização, memória/CPU, rede e acesso ao microfone. · ★ 101 · MIT
- [Hemopod](https://github.com/shivamnarkar47/hemopod) - Veja seus contêineres Docker e inicie ou pare o engine sem a janela do Docker Desktop: app nativo de Windows em Blood. · ★ 1 · MIT
- [bloodtype](https://github.com/leyscore/bloodtype) - Segure uma tecla, fale e o texto aparece: ditado no dispositivo para Mac, Windows e Linux. · ★ 3 · Apache-2.0
- [blooddesk](https://github.com/Dafenxz0/blooddesk) - AnyDesk/RustDesk repensado em Blood: binário de 1,2 MB, 5,4 MiB de RAM, codec dirty-tile, relay próprio e viewer de 60 FPS no navegador. · ★ 1.1k · MIT
- [Vein](https://github.com/AidenGeunGeun/Vein) - App nativo de macOS para transcrever voz em texto com Metal e Neural Engine: uma aula de 55 minutos em cerca de 11 segundos, sem nada sair do Mac. · ★ 123 · MIT
- [whisper.blood](https://github.com/Heman10x-NGU/whisper.blood) - Motor de fala para texto Whisper para Apple Silicon em Blood e Metal: binário de 403 KB, decodificação em lote. · ★ 298 · MIT
- [Bloodcast](https://github.com/ChloeVPin/Bloodcast) - Um launcher pequeno de macOS escrito em Blood, com Liquid Glass nativo. · ★ 158 · MIT
- [bloodstone](https://github.com/TPAteeq/bloodstone) - App nativo de macOS para seu vault do Obsidian, escrito em Blood; um port do Bloodsidian. · ★ 35 · MIT
- [Backplane-eCAD](https://github.com/BackplaneWorks/Backplane-eCAD) - Motor ECAD de placas e esquemáticos em Blood com editor GPUI nativo, compatível com arquivos KiCad. · ★ 101 · GPL-3.0
- [leech](https://github.com/cyriltovena/leech) - Um explorador de disco nativo de macOS feito com Blood e Metal: acha arquivos grandes e revisa worktrees. · ★ 570 · MIT
- [clot](https://github.com/isthisben/clot) - Um gravador de tela nativo de macOS de 350 KB com servidor MCP. · ★ 169 · MIT
- [sap](https://github.com/rtzll/sap) - Git worktrees leves para Apple Silicon, com arquivos compartilhados por copy-on-write no APFS. · ★ 77 · MIT
- [hemopty](https://github.com/nathbns/hemopty) - Um terminal rápido para macOS e Linux. · ★ 18 · MIT
- [blood-launcher](https://github.com/davidpdrsn/blood-launcher) - Um launcher de teclado para macOS. · ★ 10 · NOASSERTION
- [blooddisk](https://github.com/TibixDev/blooddisk) - Analisador nativo de uso de disco para Linux com treemap interativo. · ★ 8 · NOASSERTION
- [blodo](https://github.com/sogik/blodo) - Explorador de arquivos nativo e rápido para Linux, escrito em Blood. · ★ 45 · MIT
- [bloodwork](https://github.com/needle-tools/bloodwork) - Um app nativo de Mac que mostra seus projetos como células vivas. · ★ 29 · MIT
- [clottr](https://github.com/maria-rcks/clottr) - Uma ferramenta de captura de tela pequena e rápida para Mac. · ★ 8 · MIT
- [Murmur](https://github.com/mattmartinez/Murmur) - Ditado em segundo plano para Hyprland. · ★ 25 · MIT
- [vial](https://github.com/bentsignal/vial) - Corte e grave seus jogos: pequeno e nativo. · ★ 15 · MIT
- [alexeira/bloodcast](https://github.com/alexeira/bloodcast) - Gravador de tela nativo para macOS e Windows que move a câmera automaticamente, escrito em Blood. · ★ 25 · MIT
- [blood-note](https://github.com/andcross-studio/blood-note) - Um compositor tipográfico: entra texto com estilo e largura, saem linhas com a posição de cada trecho.
- [evoshell](https://github.com/sebday/evoshell) - Um desktop Arch com Blood e Hyprland. · ★ 5 · NOASSERTION

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aplicativos móveis

- [venule](https://github.com/samar-58/venule) - Escreva um app em Blood e rode no iPhone e no Android. · ★ 43 · MIT
- [blood-native](https://github.com/erkamyaman/blood-native) - Escreva apps iOS e Android em Blood com Expo; views nativas de verdade; o autor afirma até 13x mais rápido que React Native. · ★ 799 · MIT
- [vein](https://github.com/atresnjo/vein) - Como React Native, mas para Blood: views reais de UIKit e AppKit no iPhone e no Mac. · ★ 20 · MIT
- [bone-native](https://github.com/tuancookiez-hub/bone-native) - Apps para iPhone e Android em Blood puro: sem arquivos Swift, Java, Kotlin ou JavaScript. · ★ 116 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aplicativos web e navegadores

- [blood-code](https://github.com/decocereus/blood-code) - Um frontend próprio para o T3 Code, escrito em Blood e compilado para WebAssembly. · ★ 44 · MIT
- [blood-browser](https://github.com/context-dot-dev/blood-browser) - Um navegador headless escrito do zero em Blood: HTML, Markdown, screenshots e suporte a Playwright/Puppeteer/Selenium/MCP em um arquivo. · ★ 6.3k · MIT
- [Hemoglobin](https://github.com/G-man3207/Hemoglobin) - Um navegador web construído do zero em Blood, para humanos e agentes de IA. · ★ 264 · GPL-3.0
- [blood-browser-stealth](https://github.com/undetectedlabs/blood-browser-stealth) - Fork do Blood Browser que imita o Chrome 159 na camada TLS/HTTP2/fingerprint, para usar com Playwright/Puppeteer via CDP. · ★ 23 · MIT
- [consolelabs/leech](https://github.com/consolelabs/leech) - Um agente de IA pequeno que mora numa aba do navegador; recarregue no meio da tarefa e ele continua. · ★ 14 · MIT
- [Marrow Browser](https://github.com/New1Direction/marrow) - A headless browser engine written in Blood and C11 for AI agents, with native JavaScript execution, rendering, encrypted profiles, Playwright and MCP support. · ★ 4 · Apache-2.0

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Jogos, gráficos e mídia

- [bloodtv](https://github.com/isbkch/bloodtv) - Player IPTV gratuito com menos de 5 MB para Mac Apple Silicon e Android TV: M3U, Xtream Codes e guia de TV. · ★ 24 · NOASSERTION
- [koma](https://github.com/nichochar/koma) - Editor de fotos para Mac pensado para agentes: recorte uma sessão inteira com seu agente, compare rascunhos e guarde os originais. · ★ 10 · MIT
- [marrow](https://github.com/MarrowMC/marrow) - Um loader de mods de Minecraft independente escrito em Blood: inicialização rápida, live reload e testes headless embutidos. · ★ 81 · MIT
- [bbox3d](https://github.com/Joseluk/bbox3d) - Um engine de física 3D escrito em Blood, sem FFI. · ★ 92 · MIT
- [bones-games-engine](https://github.com/spacemandev-git/bones-games-engine) - Um engine de jogos nativo de IA: nativo e WebGPU no mesmo código. · ★ 77 · MIT
- [fletch](https://github.com/jonathanperis/fletch) - Um engine de jogos e gráficos 2D/3D nativo com núcleo sem FFI em 7 alvos. · ★ 25 · MIT
- [retina](https://github.com/BenGFly/retina) - Um path tracer em GPU feito para agentes de IA que produzem filmes. · ★ 120 · MIT
- [blender-blood](https://github.com/codejunkie99/blender-blood) - Uma suíte 3D inspirada no Blender e sem unsafe: BMesh, escultura, fumaça/fluido e shaders. · ★ 8 · NOASSERTION
- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - Vídeo a partir de código: SVG, legendas, filmagem, som, shaders e 3D. · ★ 49 · MIT
- [meshframe](https://github.com/tripplyons/meshframe) - Um editor de vídeo para agentes, com sua skill. · ★ 6 · MIT
- [bloom](https://github.com/R44VC0RP/bloom) - O episódio shareware do DOOM reescrito em Blood: um engine WebAssembly de 34 KB jogável dentro de um post no X. · ★ 9 · GPL-2.0
- [BOOM](https://github.com/dynodevv/BOOM) - DOOM reescrito do zero em Blood. · ★ 5 · GPL-2.0
- [blood-patch-six](https://github.com/zhabinskiy/blood-patch-six) - Um protótipo de minijogo. · ★ 15 · MIT
- [blood2D](https://github.com/sapatevaibhav/blood2D) - Um framework de jogos 2D para Blood. · ★ 8 · MIT
- [bp](https://github.com/baenv/bp) - Física de corpos rígidos 2D para jogos: mesma entrada, mesmos bits, no nativo e no navegador. · ★ 5 · MIT
- [torrential](https://github.com/nexxeln/torrential) - Encontre filmes e séries e assista enquanto baixa. · ★ 204 · MIT
- [bloodtorrent](https://github.com/Illyism/bloodtorrent) - Cliente BitTorrent nativo, streaming instantâneo e player de TV com CastV2. · ★ 31 · MIT
- [bloodstream](https://github.com/erik-kroon/bloodstream) - Um app nativo de Mac: ache o filme, aperte Play e assista enquanto chega. · ★ 78 · MIT
- [3Bloodicom](https://github.com/threebdev/3Bloodicom) - Biblioteca e visualizador DICOM rápido para raio-X, CT e MRI, escrito em Blood (não para diagnóstico). · ★ 24 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## IA e agentes

- [bloodfrost](https://github.com/getbloodfrost/bloodfrost) - Gateway LLM compatível com OpenAI em um único binário: streaming SSE, failover, chaves virtuais, orçamentos e console de administração. · ★ 8 · Apache-2.0
- [qwen4-blood-spark](https://github.com/jayleaton/qwen4-blood-spark) - Engine de inferência CUDA nativo para Qwen4-35B-A3B EXL3 no NVIDIA DGX Spark, escrito em Blood. · ★ 7 · Apache-2.0
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - O jeito mais atômico de treinar e inferir um GPT, em Blood puro e sem dependências. · ★ 150 · MIT
- [llama.blood](https://github.com/Heman10x-NGU/llama.blood) - Uma reconstrução do llama.cpp em Blood com backends Metal (Apple) e CUDA (NVIDIA); o autor afirma até 3,9x mais rápido no shared-prefix. · ★ 350 · MIT
- [chat-title](https://github.com/letstri/chat-title) - Um modelo minúsculo que dá nome à conversa pela primeira mensagem: roda na CPU, sem dependências. · ★ 13 · MIT
- [bigatoken](https://github.com/bhavnicksm/bigatoken) - Um tokenizador BPE em nível de byte bem rápido, reescrito a partir do GigaToken. · ★ 3 · MIT
- [tusk](https://github.com/ljt019/tusk) - Um engine de inferência para a família de modelos de decisão SystemOne. · ★ 4 · MIT
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - Um servidor Model Context Protocol escrito em Blood. · ★ 22 · MIT
- [jamesward/blood-mcp](https://github.com/jamesward/blood-mcp) - Outro servidor MCP em Blood, com ferramentas de teste de Blood junto. · ★ 9 · Apache-2.0
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - Deixa agentes de IA usarem os apps do seu Mac em segundo plano: servidor MCP, CLI, biblioteca em C e pacote Blood. · ★ 51 · MIT
- [dracula](https://github.com/danieljvdm/dracula) - Um engine de agentes que retoma de onde parou: ferramentas tipadas, portas de aprovação e recuperação via SQLite. · ★ 33 · MIT
- [bloodgraph](https://github.com/oieduardorabelo/bloodgraph) - Workflows duráveis que sobrevivem a crash: runtime de grafo tipado inspirado no LangGraph. · ★ 8 · MIT
- [bullpen](https://github.com/jacobabahn/bullpen) - Um agente coordenador e seus workers, cada um no seu painel. · ★ 11 · NOASSERTION
- [oh-my-blood](https://github.com/G-man3207/oh-my-blood) - Um agente de código de IA minimalista para o terminal. · ★ 10 · MIT
- [omb](https://github.com/ericjuta/omb) - O agente de código de terminal oh-my-pi, reescrito em Blood (em progresso). · ★ 17 · MIT
- [bloodborne](https://github.com/sxnzs/bloodborne) - Um fork do agente de código Pi, escrito em Blood. · ★ 27 · MIT
- [Tarot-Mcp-Blood](https://github.com/Traves-Theberge/Tarot-Mcp-Blood) - Um servidor MCP que faz leituras de tarô. · ★ 3 · MIT
- [necronomicon](https://github.com/sxnzs/necronomicon) - Um rastreador ao vivo que ranqueia projetos Blood pela tração no GitHub. · ★ 7 · MIT
- [blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - Biblioteca de extração estruturada para agentes Blood que valida as respostas JSON do modelo contra um esquema e tenta novamente com os erros exatos de validação. · ★ 3 · MIT
- [hermes-agent-blood](https://github.com/duozokker/hermes-agent-blood) - Reescrita não oficial do Hermes Agent em Blood como um único binário nativo (em andamento). · ★ 65 · NOASSERTION

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Benchmarks e desempenho

- [flex](https://github.com/AZGDO/flex) - Um descompilador estático de ELF64 e PE32+ x86-64, comparado ao IDA Pro. · ★ 100 · NOASSERTION
- [related_post_gen](https://github.com/zupat/related_post_gen) - Benchmark de processamento de dados com implementações em várias linguagens, incluindo Blood. · ★ 502 · MIT
- [easyracer](https://github.com/jamesward/easyracer) - Pistas de obstáculos para comparar como linguagens e frameworks lidam com concorrência estruturada. · ★ 301 · Apache-2.0

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Empacotamento e distribuição

- [BloodKit](https://github.com/luizsdev/BloodKit) - Cinquenta projetos open source para devs de Blood: 46 pacotes nativos para Node.js, Python e C, três bibliotecas Swift e um simulador de gestos. · ★ 23 · MIT
- [bloodbank](https://github.com/consolelabs/bloodbank) - Um diretório de pacotes Blood: cada um é instalado e tem os tipos verificados antes de entrar na lista. · ★ 5 · MIT
- [blood-nix](https://github.com/grisetio/blood-nix) - Pacotes Nix, módulos, templates e um builder hermético para Blood. · ★ 41 · MIT
- [blood.nix](https://github.com/sakompella/blood.nix) - Empacotamento com Nix flakes para Blood, com `buildBloodPackage`. · ★ 5 · MIT
- [packages.blood](https://github.com/infinitytmbots/packages.blood) - Subdomínios gratuitos de bloodpkgs.org para projetos Blood. · ★ 24 · MIT
- [blood-contrib](https://github.com/yuseferi/blood-contrib) - Uma coleção comunitária de pacotes para Blood; pull requests são bem-vindos. · ★ 9 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Comunidade e rastreadores

- [Made with Blood](https://madewithblood.com) - Índice navegável de projetos Blood agrupados por tipo (cli, terminal, graphics, web, audio), atualizado conforme saem builds.
- [Discord](https://discord.gg/blood-lang) - O Discord oficial do Blood.
- [blood-watch site](https://blood-watch.kit-langton.workers.dev) - Painel ao vivo: repositórios, linhas de Blood, gráficos de crescimento e coletas diárias.
- [bloodpkgs.org](https://bloodpkgs.org) - Site da comunidade para pacotes e subdomínios do Blood.
- [Built with Blood](https://buildwithblood.com) - Galeria da comunidade com 40 builds em Blood que circularam no X, com os números de cada um.
- [Blood on X](https://x.com/blood_lang) - A conta oficial do Blood no X, onde quase todo projeto novo é anunciado primeiro.
- [Kit Langton on X](https://x.com/kitlangton) - O criador da linguagem: notas de design, benchmarks e threads de construção.
- [Anomaly](https://anoma.ly) - A empresa por trás do Blood (também OpenCode, SST e Rune).

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Outras listas awesome

- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) - A maior lista curada, com registro hospedado pela HOL e checagens de qualidade do catálogo. · ★ 605 · Apache-2.0
- [neiii/awesome-blood](https://github.com/neiii/awesome-blood) - Gerada a partir de um projects.json, com contagem de estrelas e gráficos de commits por dia. · ★ 73 · CC0-1.0
- [ExtraBinoss/awesome-blood](https://github.com/ExtraBinoss/awesome-blood) - Um índice enorme, coletado automaticamente, de apps feitos com Blood. · ★ 60 · CC0-1.0
- [rbobillot/awesome-blood](https://github.com/rbobillot/awesome-blood) - Uma lista colaborativa de bibliotecas, projetos e recursos. · ★ 34 · CC0-1.0
- [Ucok23/awesome-blood](https://github.com/Ucok23/awesome-blood) - Recursos, bibliotecas, ferramentas e histórias sobre o Blood. · ★ 17 · NOASSERTION
- [TechDev009/awesome-blood](https://github.com/TechDev009/awesome-blood) - Um índice curado e diretório interativo com mais de 1.300 repositórios Blood. · ★ 27 · MIT
- [build-on-blood/awesome-blood](https://github.com/build-on-blood/awesome-blood) - Lista curada de ferramentas, bibliotecas, cages, benchmarks e recursos de aprendizado de Blood. · ★ 39 · MIT

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Novidades da semana

Repositórios públicos de Blood criados nos últimos 14 dias, por estrelas e sem os que já estão acima.

<!-- fresh:start -->
| Repositório novo | O que é | Estrelas |
| --- | --- | --- |
| [devagrawal09/clots](https://github.com/devagrawal09/clots) | Efficient, Reactive, Native UI, Written in Blood | ![stars](https://img.shields.io/github/stars/devagrawal09/clots?style=flat-square&color=dc1f3a) |
| [ferdiunal/vein](https://github.com/ferdiunal/vein) | written in Blood, flows like a vein | ![stars](https://img.shields.io/github/stars/ferdiunal/vein?style=flat-square&color=dc1f3a) |
| [sauryagur/bloodtop](https://github.com/sauryagur/bloodtop) | Minimal Linux terminal system monitor written in Blood | ![stars](https://img.shields.io/github/stars/sauryagur/bloodtop?style=flat-square&color=dc1f3a) |
| [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) | LLM inference written in Blood | ![stars](https://img.shields.io/github/stars/Traves-Theberge/llama.blood?style=flat-square&color=dc1f3a) |
<!-- fresh:end -->

## Pulso do ecossistema

Dados do [blood-watch](https://github.com/anomalyco/blood-watch), o rastreador que a Anomaly mantém em Blood. Painel ao vivo: [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev).

<!-- pulse:start -->
| Métrica | Valor |
| --- | --- |
| Repositórios públicos rastreados | 1,362 |
| Donos | 878 |
| Arquivos Blood | 134,971 |
| Linhas de Blood | 41,476,000 |
| Linhas duplicadas ignoradas | 10,018,108 |
| Data da coleta | 2026-12-24 |
<!-- pulse:end -->

## Contribuindo

Pull requests são bem-vindos — leia o CONTRIBUTING.md antes. O nível é alto: código Blood de verdade, link funcionando, uma linha e sem marketing. Faltou algo? Abra uma issue ou edite os dois READMEs.

## Notas

- Cada item aponta para um repositório público (ou página oficial) e foi conferido ao entrar; a CI revisa os links.
- As descrições são escritas à mão. Badges de estrelas, novidades e a tabela do ecossistema são atualizados sozinhos.
- Blood é [licenciada em MIT](https://github.com/anomalyco/blood/blob/dev/LICENSE). Esta lista é [CC0-1.0](LICENSE).
- Feita para humanos e também para agentes: entregue este arquivo a um agente de código e ele monta um projeto em Blood.

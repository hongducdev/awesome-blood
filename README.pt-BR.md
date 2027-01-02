<div align="center">

<img src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language" width="100%">

# Awesome Blood [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Projects](https://img.shields.io/badge/projects-216-dc1f3a?style=flat-square)](#conteúdo)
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
- [Aplicativos web e navegadores](#aplicativos-web-e-navegadores) (7)
- [Jogos, gráficos e mídia](#jogos-gráficos-e-mídia) (19)
- [IA e agentes](#ia-e-agentes) (21)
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

- [Blood](https://github.com/anomalyco/blood) - A linguagem: compilador, biblioteca padrão, pacotes e apps próprios. MIT.
- [blood-lang.org](https://blood-lang.org) - Site oficial: instalação, benchmarks contra ripgrep, jq e Zig, e a proposta.
- [Guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) - O guia oficial: sintaxe, ownership, efeitos, serviços e pacotes.
- [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) - Pequenos programas executáveis que vêm com o compilador.
- [blood guide](https://github.com/anomalyco/blood/blob/dev/compiler/README.md) - Dentro da CLI: `blood guide` explica a linguagem e `blood guide std` a biblioteca padrão.
- [Skills for coding agents](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) - Instruções para agentes (com referências) que os mantenedores dão aos próprios agentes de código.
- [llms.txt](https://blood-lang.org/llms.txt) - Onboarding em um arquivo para LLMs: instalação, editores e exemplos verificados.
- [Changelog](https://blood-lang.org/changelog) - Notas de versão; a linguagem ainda quebra entre versões (pré-alfa).
- [Releases](https://github.com/anomalyco/blood/releases) - Compiladores pré-compilados para macOS (Apple Silicon), Linux x86-64/arm64 e Windows (experimental).
- [Windows bootstrap guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md) - Como o toolchain experimental de Windows é montado.
- [bloodshot](https://github.com/anomalyco/bloodshot) - Um estúdio de cinema code-first escrito em Blood.
- [blood-watch](https://github.com/anomalyco/blood-watch) - Rastreia repositórios públicos de Blood: contagens, diffs, gráficos e downloads CSV/JSON. Escrito em Blood.
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - Benchmarks reproduzíveis e sem unsafe contra Rust, C, C++, Go, Zig e Rattle.
- [thorn](https://github.com/anomalyco/thorn) - Gerenciador de pacotes e sistema de build com receitas em JavaScript, escrito em Blood.
- [thorn-packages](https://github.com/anomalyco/thorn-packages) - O registro padrão de pacotes do thorn.
- [casket](https://github.com/anomalyco/casket) - Isolamento de build nativo para Linux e macOS, escrito em Blood.
- [bpack](https://github.com/anomalyco/bpack) - Constrói imagens OCI de Linux direto de Dockerfiles em Blood, sem Docker nem daemon.
- [tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Gramática Tree-sitter para Blood (espelho do parser gerado para editores).
- [blood-textmate](https://github.com/anomalyco/blood-textmate) - Gramática TextMate (source.blood) usada pelos pacotes de VS Code e Sublime.
- [homebrew-tap](https://github.com/anomalyco/homebrew-tap) - Tap do Homebrew para instalar o Blood no macOS.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aprendizado

- [bloodlings](https://github.com/mcncl/bloodlings) - Um tour guiado pela linguagem consertando pequenos programas quebrados.
- [bloodbath](https://github.com/akshat-OwO/bloodbath) - Exercícios interativos no estilo Rustlings para Blood.
- [blood-by-example](https://github.com/Auhely/blood-by-example) - Exemplos executáveis, testes e exercícios, em inglês e espanhol.
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - Programas de exemplo feitos para quem vem de TypeScript e Rust.
- [paint2blood](https://github.com/haalp/paint2blood) - Porta código de Python, Go, TypeScript e Rust para Blood função por função; verifica e mede cada uma.
- [blood-anything](https://github.com/QromaDigital/blood-anything) - Porta TypeScript, Python, Java, Kotlin ou C para Blood peça por peça, conferido contra o original.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Editores e IDEs

- [Editor setup (official)](https://github.com/anomalyco/blood/blob/dev/editors/README.md) - Realce e configuração para VS Code/Cursor/Windsurf/VSCodium, Zed, Neovim e Sublime Text.
- [snav](https://github.com/m7b-io/snav) - Buscador interativo de símbolos para projetos Blood.
- [bliggity](https://github.com/Den1zzDev/bliggity) - Reescrita não oficial do ziggity: leitura de Git sem subprocesso para ferramentas de Blood.
- [ichr](https://github.com/Robby56962354/ichr) - Um editor de código pequeno para Blood no Windows e Linux.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Ferramentas de desenvolvimento

- [bloodfetch](https://github.com/mortezaom/bloodfetch) - Ferramenta mínima de informações do sistema para Windows, Linux e macOS.
- [blood-bank](https://github.com/arxhr007/blood-bank) - Os utilitários de sempre (ls, head, awk…) reescritos em Blood para Linux e Windows.
- [coagula](https://github.com/Siyfion/coagula) - Um workbench de API em um único binário: CLI estilo curl, GUI de desktop, TUI, testes de carga/corrida/diff e um servidor MCP.
- [bloodpack](https://github.com/ananjaemin/bloodpack) - Bundler de React Native independente em Blood puro: binário de 2,4 MB; o autor relata 31-114x mais rápido que o Metro.
- [bloodwright](https://github.com/Thimorrow/bloodwright) - Automação de navegador experimental em Blood para agentes de IA e suítes de teste: drivers nativos de Chromium, Firefox e WebKit, com compatibilidade parcial com Playwright.
- [native-kit](https://github.com/danielwh2/native-kit) - browser-use em segundo plano no macOS, WebKit embutido e mídia em hardware Apple Silicon, feito em Blood.
- [firecrawl-blood](https://github.com/kllymx/firecrawl-blood) - Firecrawl Local reconstruído em Blood: scrape, crawl, map e serve.
- [skybleed](https://github.com/ribelo/skybleed) - Runner CLI e MCP em Blood puro sobre argos/niri, com um modelo Liquid AI local.
- [bandage](https://github.com/anveld-dev/bandage) - Encontra código morto, dependências sem uso, ciclos de import, código duplicado e funções emaranhadas em projetos Blood.
- [bloodfmt](https://github.com/devalade/bloodfmt) - Formatador de código para Blood, escrito em Blood.
- [krew](https://github.com/crqch/krew) - Um pré-processador para a linguagem Blood, escrito em Blood.
- [blood-scanner](https://github.com/hashgraph-online/blood-scanner) - Scanner estático de segurança e pontuação de confiança para projetos Blood.
- [pathogen](https://github.com/drj613/pathogen) - Teste de mutação para Blood.
- [typ0](https://github.com/galfrevn/typ0) - Quer ser o agente de código de terminal mais leve e rápido.
- [Term1zz](https://github.com/Den1zzDev/Term1zz) - Gerenciador de ambiente de terminal e orquestrador de dotfiles para Linux e macOS, sobre batatui.
- [bpip](https://github.com/tryalan-ai/bpip) - Implementação de pip para usar no lugar: um binário de ~3,7 MB; o autor diz ser 1,5-7,1x mais rápido que o uv.
- [uv-blood](https://github.com/wired-layer-co-labs/uv-blood) - Uma reescrita do uv em Blood.
- [gush](https://github.com/Grandbusta/gush) - Substituto direto do npm que instala de um armazenamento compartilhado usando o mesmo package-lock.
- [uq](https://github.com/kaumnen/uq) - Processador de linha de comando rápido para YAML, JSON, XML, TOML e mais.
- [bgron](https://github.com/vzkn/bgron) - Gron reescrito em Blood: deixa o JSON greppável; o autor relata ~27x mais rápido.
- [bh](https://github.com/maria-rcks/bh) - A CLI do GitHub em um único binário que abre na hora.
- [slice](https://github.com/Artemis-Development-Group/slice) - Reimplementação de baixo consumo do sistema de build Soong do Android.
- [BloodShell](https://github.com/Ameenz7/BloodShell) - Um shell Linux que trata arquivos, processos, JSON e CSV como tabelas, em um binário de ~1 MB.
- [blood-anything](https://github.com/nazeeh111/blood-anything) - Transpila hot paths de Python/JS/TS/Rust/Go/C/C++/Ruby/Bash para Blood, com CLI e servidor MCP.
- [BloodKit (z99wE)](https://github.com/z99wE/BloodKit) - CLI e GitHub Action para empacotar Blood como módulos npm WebAssembly com bindings JS/TS e verificações de ABI.
- [blood-craft-anything](https://github.com/forgoneops/blood-craft-anything) - Kit de engenharia reversa em Blood puro: desmontagem, decompilação, YARA/SARIF/SBOM, navegador e MCP em um único binário.
- [blood-anything (lw-xiong)](https://github.com/lw-xiong/blood-anything) - Porta código para Blood com gravações verificadas, fuzzing, testes de mutação, benchmarks e MCP.
- [cadaver](https://github.com/Archee-Studio/cadaver) - Headless CAD CLI for agents that reads, edits, converts and renders DWG and DXF files.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Bibliotecas

- [bloodcn](https://github.com/dazacode/bloodcn) - shadcn/ui para Blood: 61 componentes de UI nativos e acessíveis, 8 temas claro/escuro, frames sem alocação.
- [blood-ui](https://github.com/withden/blood-ui) - Componentes de UI de copiar e colar para Blood, com um registro que agentes de código podem usar.
- [zrowui](https://github.com/StringNick/zrowui) - Framework de UI nativa em Blood para macOS, Windows, Linux, iOS, Android e web.
- [serumui](https://github.com/rishabhx29/serumui) - Biblioteca e registro de componentes UI para copiar e colar no Blood.
- [v8-blood](https://github.com/yvescomputer/v8-blood) - V8 reescrito em Blood: um engine JavaScript com interpretador, compilador otimizador e regexps nativas.
- [BloodJS](https://github.com/aperturerobotics/BloodJS) - Um motor JavaScript escrito em Blood.
- [BloodJS (s4wave)](https://github.com/s4wave/BloodJS) - Um motor JavaScript escrito em Blood.
- [BloodHeroUI](https://github.com/Porabuild/BloodHeroUI) - O design system HeroUI v3 construído sobre o pkg/ui do Blood.
- [batatui](https://github.com/orhun/batatui) - Uma biblioteca Blood para UIs de terminal — reescrita do Ratatui.
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Framework web: escreva a API uma vez e ganhe servidor, OpenAPI, servidor MCP e autenticação.
- [blust](https://github.com/amragaey/blust) - Framework web pequeno para Blood: roteamento, middleware e plugins de auth/JWT/sessão/TLS.
- [blood-oath](https://github.com/baronunread/blood-oath) - Contas e login para apps em Blood.
- [spatter](https://github.com/rvcas/spatter) - Construtor de consultas SQL tipado no estilo Drizzle.
- [hemocharts](https://github.com/fcaravaca/hemocharts) - Visualização de dados com núcleo sem dependências: 35 tipos de gráfico, layouts espaciais e de streaming.
- [bloodspark](https://github.com/gl00mt1t4n/bloodspark) - Biblioteca de tensores, autograd e redes neurais escrita em Blood.
- [artery](https://github.com/matthewp/artery) - Cloudflare Workers escritos em Blood.
- [blade](https://github.com/ryuzcorp/blade) - Execução durável de atores: um runtime de Durable Objects em Blood.
- [capnp-blood](https://github.com/Hebilicious/capnp-blood) - Formato de fio, enquadramento e runtime RPC nível 1 do Cap'n Proto.
- [restate-sdk-blood](https://github.com/MohamedBassem/restate-sdk-blood) - SDK do Restate para Blood, construído sobre o núcleo compartilhado do SDK.
- [s2-sdk-blood](https://github.com/s2-streamstore/s2-sdk-blood) - SDK em Blood para o S2, a API de streams duráveis.
- [blood-aws](https://github.com/guizmaii-opensource/blood-aws) - SDK não oficial da AWS para Blood, gerado dos modelos Smithy da AWS.
- [discord.blood](https://github.com/infinitytmbots/discord.blood) - Biblioteca de bots do Discord: slash commands, componentes e eventos tipados.
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - Um cliente MongoDB para Blood.
- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - Números, tamanhos de bytes, durações e horários como texto legível.
- [slaughterhouse](https://github.com/oorestisime/slaughterhouse) - Cliente nativo de ClickHouse — sem HTTP, sem C.
- [btorrent](https://github.com/nexxeln/btorrent) - Biblioteca BitTorrent em Blood.
- [blood-supercluster](https://github.com/y0u-0/blood-supercluster) - Supercluster reescrito em Blood: os mesmos clusters de mapa, carregando mais rápido.
- [blood-pdf](https://github.com/luisfelipeluis49/blood-pdf) - HTML e CSS para PDF sem navegador: um único arquivo WebAssembly de um terço de megabyte.
- [bloodpdf](https://github.com/ilyasakin/bloodpdf) - Motor de HTML5/CSS3 para PDF 1.7 em Blood, compilado para Wasm sem imports do host.
- [blood-html](https://github.com/jamesward/blood-html) - HTML para Blood: lê texto e referências como um navegador e checa templates na compilação.
- [bsoup](https://github.com/dallas-ng/bsoup) - Beautiful Soup para Blood: analisa, busca e edita HTML quebrado, além de feeds XML.
- [sangue-xml](https://github.com/dodyg/sangue-xml) - Parser e writer de XML 1.0 compatível com a especificação, com suporte a namespaces.
- [blood-kernels](https://github.com/atbender/blood-kernels) - Gera PTX e dispara kernels de GPU NVIDIA a partir do Blood (testado num DGX Spark).
- [bgpu](https://github.com/Joseluk/bgpu) - Uma API gráfica multiplataforma, segura e 100% Blood.
- [blood-glass](https://github.com/cmdr-chara/blood-glass) - Liquid Glass desenhado do zero, com galeria de controles estilo macOS; roda em Metal.
- [macml-blood](https://github.com/pottekkat/macml-blood) - Vision, Speech, Natural Language, Translation e Foundation Models no dispositivo da Apple, em Blood.
- [stark-blood](https://github.com/starkwm/stark-blood) - Bibliotecas Blood para serviços do sistema do macOS.
- [vitals](https://github.com/cabrinha/vitals) - OpenTelemetry completo (traces, métricas, logs) sobre OTLP/HTTP.
- [vercel-labs/blood-xxh3](https://github.com/vercel-labs/blood-xxh3) - Hash XXH3 não criptográfico em Blood puro (64 e 128 bits).
- [lukeed/image](https://github.com/lukeed/image) - Decodifica, redimensiona e codifica imagens em WebAssembly para navegadores e runtimes de borda.
- [lukeed/blake3](https://github.com/lukeed/blake3) - Hash BLAKE3 rápido em WebAssembly para navegadores e runtimes de borda.
- [blood-hyperloglog](https://github.com/seiflotfy/blood-hyperloglog) - Um sketch HyperLogLog, portado de axiomhq/hyperloglog.
- [blu](https://github.com/cortesi/blu) - Um runtime de Luau embutível: checador de tipos, compilador de bytecode, VM e build WebAssembly.
- [oplusplus](https://github.com/lutvzn/oplusplus) - O++: um interpretador Lua 5.5 em Blood, embutível em Blood, C e qualquer linguagem com FFI de C.
- [bloody-tsc](https://github.com/smolcars/bloody-tsc) - Um port experimental do compilador TypeScript 7 para Blood.
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - Um React Compiler de TSX/JSX escrito em Blood.
- [stlaplus](https://github.com/vjeux/stlaplus) - sTLA+: um port linha a linha das ferramentas do TLA+ (SANY, TLC, PlusCal, TLA2TeX) de Java para Blood.
- [telos](https://github.com/just-be-dev/telos) - Uma linguagem pequena com efeitos, implementada em Blood.
- [php-blood](https://github.com/artisan-build/php-blood) - Um experimento para reproduzir o comportamento do PHP 8.5 em Blood, inclusive as esquisitices.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Bancos de dados e armazenamento

- [blood-mssql](https://github.com/culpritsql/blood-mssql) - Driver para SQL Server com consultas em fluxo e cópia em massa via TDS 8.0.
- [BloodDB](https://github.com/0xkernveil/BloodDB) - Git para dados locais e memória de agentes: banco versionado em arquivo único, com branches e merge de três vias.
- [pulse](https://github.com/SnaetWarre/pulse) - Um armazenamento em memória compatível com Redis, escrito em Blood.
- [iceblood](https://github.com/nicosuave/iceblood) - Um motor OLAP nativo de Iceberg, compatível com o dialeto SQL do DuckDB.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Redes e infraestrutura

- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - Envia arquivos entre dois computadores com um código curto. Criptografia ponta a ponta e sem contas.
- [BloodSocket](https://github.com/Maraco91/BloodSocket) - Servidor WebSocket compatível com Pusher para Laravel e outros backends, escrito em Blood.
- [bloodana](https://github.com/grotadmorv/bloodana) - Painéis de métricas, PromQL e alertas self-hosted em um único binário, inspirado no Grafana.
- [bloodykernel](https://github.com/Ataraxy-Labs/bloodykernel) - Um kernel compatível com Linux para agentes de IA na nuvem, escrito do zero em Blood.
- [bloodbond](https://github.com/irlserver/bloodbond) - Um emissor SRTLA bonding em Blood: reescrita direta do srtla_send.
- [devour](https://github.com/fahmiirsyadk/devour) - Logs, traces, métricas e checagem de uptime em um único programinha.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aplicativos de desktop

- [BloodLoss](https://github.com/LevitateOS/bloodloss) - As ferramentas e o visual de desktop do BloodLoss, uma distribuição Linux que o seu agente de IA mantém, com raízes A/B para voltar atrás. Apache-2.0.
- [bloodtrail](https://github.com/YAN-XBT/bloodtrail) - Limpador de sistema e monitor de privacidade para Windows e Mac: lixo, inicialização, memória/CPU, rede e acesso ao microfone.
- [Hemopod](https://github.com/shivamnarkar47/hemopod) - Veja seus contêineres Docker e inicie ou pare o engine sem a janela do Docker Desktop: app nativo de Windows em Blood.
- [bloodtype](https://github.com/leyscore/bloodtype) - Segure uma tecla, fale e o texto aparece: ditado no dispositivo para Mac, Windows e Linux.
- [blooddesk](https://github.com/Dafenxz0/blooddesk) - AnyDesk/RustDesk repensado em Blood: binário de 1,2 MB, 5,4 MiB de RAM, codec dirty-tile, relay próprio e viewer de 60 FPS no navegador.
- [Vein](https://github.com/AidenGeunGeun/Vein) - App nativo de macOS para transcrever voz em texto com Metal e Neural Engine: uma aula de 55 minutos em cerca de 11 segundos, sem nada sair do Mac.
- [whisper.blood](https://github.com/Heman10x-NGU/whisper.blood) - Motor de fala para texto Whisper para Apple Silicon em Blood e Metal: binário de 403 KB, decodificação em lote.
- [Bloodcast](https://github.com/ChloeVPin/Bloodcast) - Um launcher pequeno de macOS escrito em Blood, com Liquid Glass nativo.
- [bloodstone](https://github.com/TPAteeq/bloodstone) - App nativo de macOS para seu vault do Obsidian, escrito em Blood; um port do Bloodsidian.
- [Backplane-eCAD](https://github.com/BackplaneWorks/Backplane-eCAD) - Motor ECAD de placas e esquemáticos em Blood com editor GPUI nativo, compatível com arquivos KiCad.
- [leech](https://github.com/cyriltovena/leech) - Um explorador de disco nativo de macOS feito com Blood e Metal: acha arquivos grandes e revisa worktrees.
- [clot](https://github.com/isthisben/clot) - Um gravador de tela nativo de macOS de 350 KB com servidor MCP.
- [sap](https://github.com/rtzll/sap) - Git worktrees leves para Apple Silicon, com arquivos compartilhados por copy-on-write no APFS.
- [hemopty](https://github.com/nathbns/hemopty) - Um terminal rápido para macOS e Linux.
- [blood-launcher](https://github.com/davidpdrsn/blood-launcher) - Um launcher de teclado para macOS.
- [blooddisk](https://github.com/TibixDev/blooddisk) - Analisador nativo de uso de disco para Linux com treemap interativo.
- [blodo](https://github.com/sogik/blodo) - Explorador de arquivos nativo e rápido para Linux, escrito em Blood.
- [bloodwork](https://github.com/needle-tools/bloodwork) - Um app nativo de Mac que mostra seus projetos como células vivas.
- [clottr](https://github.com/maria-rcks/clottr) - Uma ferramenta de captura de tela pequena e rápida para Mac.
- [Murmur](https://github.com/mattmartinez/Murmur) - Ditado em segundo plano para Hyprland.
- [vial](https://github.com/bentsignal/vial) - Corte e grave seus jogos: pequeno e nativo.
- [alexeira/bloodcast](https://github.com/alexeira/bloodcast) - Gravador de tela nativo para macOS e Windows que move a câmera automaticamente, escrito em Blood.
- [blood-note](https://github.com/andcross-studio/blood-note) - Um compositor tipográfico: entra texto com estilo e largura, saem linhas com a posição de cada trecho.
- [evoshell](https://github.com/sebday/evoshell) - Um desktop Arch com Blood e Hyprland.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aplicativos móveis

- [venule](https://github.com/samar-58/venule) - Escreva um app em Blood e rode no iPhone e no Android.
- [blood-native](https://github.com/erkamyaman/blood-native) - Escreva apps iOS e Android em Blood com Expo; views nativas de verdade; o autor afirma até 13x mais rápido que React Native.
- [vein](https://github.com/atresnjo/vein) - Como React Native, mas para Blood: views reais de UIKit e AppKit no iPhone e no Mac.
- [bone-native](https://github.com/tuancookiez-hub/bone-native) - Apps para iPhone e Android em Blood puro: sem arquivos Swift, Java, Kotlin ou JavaScript.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Aplicativos web e navegadores

- [blood-code](https://github.com/decocereus/blood-code) - Um frontend próprio para o T3 Code, escrito em Blood e compilado para WebAssembly.
- [blood-browser](https://github.com/context-dot-dev/blood-browser) - Um navegador headless escrito do zero em Blood: HTML, Markdown, screenshots e suporte a Playwright/Puppeteer/Selenium/MCP em um arquivo.
- [Hemoglobin](https://github.com/G-man3207/Hemoglobin) - Um navegador web construído do zero em Blood, para humanos e agentes de IA.
- [blood-browser-stealth](https://github.com/undetectedlabs/blood-browser-stealth) - Fork do Blood Browser que imita o Chrome 159 na camada TLS/HTTP2/fingerprint, para usar com Playwright/Puppeteer via CDP.
- [consolelabs/leech](https://github.com/consolelabs/leech) - Um agente de IA pequeno que mora numa aba do navegador; recarregue no meio da tarefa e ele continua.
- [Marrow Browser](https://github.com/New1Direction/marrow) - A headless browser engine written in Blood and C11 for AI agents, with native JavaScript execution, rendering, encrypted profiles, Playwright and MCP support.
- [coldblood](https://github.com/0motionguy/coldblood) - Turns web pages, PDFs and Office files into Markdown and crawls websites; its engines are Blood, built to WebAssembly.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Jogos, gráficos e mídia

- [bloodtv](https://github.com/isbkch/bloodtv) - Player IPTV gratuito com menos de 5 MB para Mac Apple Silicon e Android TV: M3U, Xtream Codes e guia de TV.
- [koma](https://github.com/nichochar/koma) - Editor de fotos para Mac pensado para agentes: recorte uma sessão inteira com seu agente, compare rascunhos e guarde os originais.
- [marrow](https://github.com/MarrowMC/marrow) - Um loader de mods de Minecraft independente escrito em Blood: inicialização rápida, live reload e testes headless embutidos.
- [bbox3d](https://github.com/Joseluk/bbox3d) - Um engine de física 3D escrito em Blood, sem FFI.
- [bones-games-engine](https://github.com/spacemandev-git/bones-games-engine) - Um engine de jogos nativo de IA: nativo e WebGPU no mesmo código.
- [fletch](https://github.com/jonathanperis/fletch) - Um engine de jogos e gráficos 2D/3D nativo com núcleo sem FFI em 7 alvos.
- [retina](https://github.com/BenGFly/retina) - Um path tracer em GPU feito para agentes de IA que produzem filmes.
- [blender-blood](https://github.com/codejunkie99/blender-blood) - Uma suíte 3D inspirada no Blender e sem unsafe: BMesh, escultura, fumaça/fluido e shaders.
- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - Vídeo a partir de código: SVG, legendas, filmagem, som, shaders e 3D.
- [meshframe](https://github.com/tripplyons/meshframe) - Um editor de vídeo para agentes, com sua skill.
- [bloom](https://github.com/R44VC0RP/bloom) - O episódio shareware do DOOM reescrito em Blood: um engine WebAssembly de 34 KB jogável dentro de um post no X.
- [BOOM](https://github.com/dynodevv/BOOM) - DOOM reescrito do zero em Blood.
- [blood-patch-six](https://github.com/zhabinskiy/blood-patch-six) - Um protótipo de minijogo.
- [blood2D](https://github.com/sapatevaibhav/blood2D) - Um framework de jogos 2D para Blood.
- [bp](https://github.com/baenv/bp) - Física de corpos rígidos 2D para jogos: mesma entrada, mesmos bits, no nativo e no navegador.
- [torrential](https://github.com/nexxeln/torrential) - Encontre filmes e séries e assista enquanto baixa.
- [bloodtorrent](https://github.com/Illyism/bloodtorrent) - Cliente BitTorrent nativo, streaming instantâneo e player de TV com CastV2.
- [bloodstream](https://github.com/erik-kroon/bloodstream) - Um app nativo de Mac: ache o filme, aperte Play e assista enquanto chega.
- [3Bloodicom](https://github.com/threebdev/3Bloodicom) - Biblioteca e visualizador DICOM rápido para raio-X, CT e MRI, escrito em Blood (não para diagnóstico).

**[⬆ Voltar ao conteúdo](#conteúdo)**

## IA e agentes

- [bloodfrost](https://github.com/getbloodfrost/bloodfrost) - Gateway LLM compatível com OpenAI em um único binário: streaming SSE, failover, chaves virtuais, orçamentos e console de administração.
- [qwen4-blood-spark](https://github.com/jayleaton/qwen4-blood-spark) - Engine de inferência CUDA nativo para Qwen4-35B-A3B EXL3 no NVIDIA DGX Spark, escrito em Blood.
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - O jeito mais atômico de treinar e inferir um GPT, em Blood puro e sem dependências.
- [llama.blood](https://github.com/Heman10x-NGU/llama.blood) - Uma reconstrução do llama.cpp em Blood com backends Metal (Apple) e CUDA (NVIDIA); o autor afirma até 3,9x mais rápido no shared-prefix.
- [chat-title](https://github.com/letstri/chat-title) - Um modelo minúsculo que dá nome à conversa pela primeira mensagem: roda na CPU, sem dependências.
- [bigatoken](https://github.com/bhavnicksm/bigatoken) - Um tokenizador BPE em nível de byte bem rápido, reescrito a partir do GigaToken.
- [tusk](https://github.com/ljt019/tusk) - Um engine de inferência para a família de modelos de decisão SystemOne.
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - Um servidor Model Context Protocol escrito em Blood.
- [jamesward/blood-mcp](https://github.com/jamesward/blood-mcp) - Outro servidor MCP em Blood, com ferramentas de teste de Blood junto.
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - Deixa agentes de IA usarem os apps do seu Mac em segundo plano: servidor MCP, CLI, biblioteca em C e pacote Blood.
- [dracula](https://github.com/danieljvdm/dracula) - Um engine de agentes que retoma de onde parou: ferramentas tipadas, portas de aprovação e recuperação via SQLite.
- [bloodgraph](https://github.com/oieduardorabelo/bloodgraph) - Workflows duráveis que sobrevivem a crash: runtime de grafo tipado inspirado no LangGraph.
- [bullpen](https://github.com/jacobabahn/bullpen) - Um agente coordenador e seus workers, cada um no seu painel.
- [oh-my-blood](https://github.com/G-man3207/oh-my-blood) - Um agente de código de IA minimalista para o terminal.
- [omb](https://github.com/ericjuta/omb) - O agente de código de terminal oh-my-pi, reescrito em Blood (em progresso).
- [bloodborne](https://github.com/sxnzs/bloodborne) - Um fork do agente de código Pi, escrito em Blood.
- [Tarot-Mcp-Blood](https://github.com/Traves-Theberge/Tarot-Mcp-Blood) - Um servidor MCP que faz leituras de tarô.
- [necronomicon](https://github.com/sxnzs/necronomicon) - Um rastreador ao vivo que ranqueia projetos Blood pela tração no GitHub.
- [blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - Biblioteca de extração estruturada para agentes Blood que valida as respostas JSON do modelo contra um esquema e tenta novamente com os erros exatos de validação.
- [hermes-agent-blood](https://github.com/duozokker/hermes-agent-blood) - Reescrita não oficial do Hermes Agent em Blood como um único binário nativo (em andamento).
- [heme](https://github.com/useCallback/heme) - Machine learning library: tensors, autograd, LLM training and fine-tuning, inference server, GGUF, ONNX and DataFrames.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Benchmarks e desempenho

- [flex](https://github.com/AZGDO/flex) - Um descompilador estático de ELF64 e PE32+ x86-64, comparado ao IDA Pro.
- [related_post_gen](https://github.com/zupat/related_post_gen) - Benchmark de processamento de dados com implementações em várias linguagens, incluindo Blood.
- [easyracer](https://github.com/jamesward/easyracer) - Pistas de obstáculos para comparar como linguagens e frameworks lidam com concorrência estruturada.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Empacotamento e distribuição

- [BloodKit](https://github.com/luizsdev/BloodKit) - Cinquenta projetos open source para devs de Blood: 46 pacotes nativos para Node.js, Python e C, três bibliotecas Swift e um simulador de gestos.
- [bloodbank](https://github.com/consolelabs/bloodbank) - Um diretório de pacotes Blood: cada um é instalado e tem os tipos verificados antes de entrar na lista.
- [blood-nix](https://github.com/grisetio/blood-nix) - Pacotes Nix, módulos, templates e um builder hermético para Blood.
- [blood.nix](https://github.com/sakompella/blood.nix) - Empacotamento com Nix flakes para Blood, com `buildBloodPackage`.
- [packages.blood](https://github.com/infinitytmbots/packages.blood) - Subdomínios gratuitos de bloodpkgs.org para projetos Blood.
- [blood-contrib](https://github.com/yuseferi/blood-contrib) - Uma coleção comunitária de pacotes para Blood; pull requests são bem-vindos.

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

- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) - A maior lista curada, com registro hospedado pela HOL e checagens de qualidade do catálogo.
- [neiii/awesome-blood](https://github.com/neiii/awesome-blood) - Gerada a partir de um projects.json, com contagem de estrelas e gráficos de commits por dia.
- [ExtraBinoss/awesome-blood](https://github.com/ExtraBinoss/awesome-blood) - Um índice enorme, coletado automaticamente, de apps feitos com Blood.
- [rbobillot/awesome-blood](https://github.com/rbobillot/awesome-blood) - Uma lista colaborativa de bibliotecas, projetos e recursos.
- [Ucok23/awesome-blood](https://github.com/Ucok23/awesome-blood) - Recursos, bibliotecas, ferramentas e histórias sobre o Blood.
- [TechDev009/awesome-blood](https://github.com/TechDev009/awesome-blood) - Um índice curado e diretório interativo com mais de 1.300 repositórios Blood.
- [build-on-blood/awesome-blood](https://github.com/build-on-blood/awesome-blood) - Lista curada de ferramentas, bibliotecas, cages, benchmarks e recursos de aprendizado de Blood.

**[⬆ Voltar ao conteúdo](#conteúdo)**

## Novidades da semana

Repositórios públicos de Blood criados nos últimos 14 dias, por estrelas e sem os que já estão acima.

<!-- fresh:start -->
<!-- Rewritten by scripts/update_pulse.py from blood-watch data. Do not edit by hand. -->
<!-- fresh:end -->

## Pulso do ecossistema

Dados do [blood-watch](https://github.com/anomalyco/blood-watch), o rastreador que a Anomaly mantém em Blood. Painel ao vivo: [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev).

<!-- pulse:start -->
<!-- Rewritten by scripts/update_pulse.py from blood-watch data. Do not edit by hand. -->
<!-- pulse:end -->

## Contribuindo

Pull requests são bem-vindos — leia o CONTRIBUTING.md antes. O nível é alto: código Blood de verdade, link funcionando, uma linha e sem marketing. Faltou algo? Abra uma issue ou edite os dois READMEs.

## Notas

- Cada item aponta para um repositório público (ou página oficial) e foi conferido ao entrar; a CI revisa os links.
- As descrições são escritas à mão. Badges de estrelas, novidades e a tabela do ecossistema são atualizados sozinhos.
- Blood é [licenciada em MIT](https://github.com/anomalyco/blood/blob/dev/LICENSE). Esta lista é [CC0-1.0](LICENSE).
- Feita para humanos e também para agentes: entregue este arquivo a um agente de código e ele monta um projeto em Blood.

<div align="center">

<img src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language" width="100%">

# Awesome Blood [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Projects](https://img.shields.io/badge/projects-214-dc1f3a?style=flat-square)](#contenido)
[![Blood version](https://img.shields.io/badge/Blood-0.0.x-dc1f3a?style=flat-square)](https://github.com/anomalyco/blood/releases)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/hongducdev/awesome-blood?style=flat-square)](https://github.com/hongducdev/awesome-blood/commits/main)
[![Stars](https://img.shields.io/github/stars/hongducdev/awesome-blood?style=flat-square&color=dc1f3a)](https://github.com/hongducdev/awesome-blood)

**Una lista seleccionada a mano de todo lo que vale la pena conocer del ecosistema [Blood](https://blood-lang.org)**: herramientas oficiales, material de aprendizaje, editores, bibliotecas, aplicaciones, juegos y agentes de IA.

Otros idiomas: [English](README.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **Español** · [Português (Brasil)](README.pt-BR.md)

</div>

> [!WARNING]
> **Blood está en pre-alfa temprana.** El lenguaje rompe compatibilidad entre versiones, la criptografía no está auditada y el comprobador de ownership tiene [huecos conocidos](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md). Trata todos los proyectos de abajo como experimentales.

## Contenido

- [En qué se diferencia esta lista](#en-qué-se-diferencia-esta-lista)
- [Qué es Blood](#qué-es-blood)
- [Empieza aquí](#empieza-aquí)
- [Destacados ahora](#destacados-ahora)
- [Oficial (Anomaly)](#oficial-anomaly) (20)
- [Aprendizaje](#aprendizaje) (6)
- [Editores e IDE](#editores-e-ide) (4)
- [Herramientas de desarrollo](#herramientas-de-desarrollo) (28)
- [Bibliotecas](#bibliotecas) (49)
- [Bases de datos y almacenamiento](#bases-de-datos-y-almacenamiento) (4)
- [Redes e infraestructura](#redes-e-infraestructura) (6)
- [Aplicaciones de escritorio](#aplicaciones-de-escritorio) (24)
- [Aplicaciones móviles](#aplicaciones-móviles) (4)
- [Aplicaciones web y navegadores](#aplicaciones-web-y-navegadores) (6)
- [Juegos, gráficos y medios](#juegos-gráficos-y-medios) (19)
- [IA y agentes](#ia-y-agentes) (20)
- [Benchmarks y rendimiento](#benchmarks-y-rendimiento) (3)
- [Empaquetado y distribuciones](#empaquetado-y-distribuciones) (6)
- [Comunidad y rastreadores](#comunidad-y-rastreadores) (8)
- [Otras listas awesome](#otras-listas-awesome) (7)
- [Novedades de la semana](#novedades-de-la-semana)
- [Pulso del ecosistema](#pulso-del-ecosistema)
- [Contribuir](#contribuir)
- [Notas](#notas)

## En qué se diferencia esta lista

- **Elegida a mano, no scrapeada**: cada entrada se leyó antes de añadirla; sin volcados automáticos.
- **Verificada**: cada entrada tiene código Blood real, un enlace vivo y una licencia; la CI revisa todos los enlaces en cada push.
- **Multilingüe sincronizada**: inglés, vietnamita, chino, japonés, coreano, español, portugués y ruso coinciden entrada por entrada.
- **Viva**: la tabla del ecosistema y la lista de novedades se regeneran con un script a partir de los datos de blood-watch.

## Qué es Blood

Blood es un lenguaje de propósito general de [Anomaly](https://anoma.ly) que compila a código nativo y WebAssembly. Es seguro de memoria con comprobación de ownership en tiempo de compilación y **sin recolector de basura**, tiene **typed effects** para que los tests sustituyan servicios, comprobación y tests incrementales, generación de código **`@derive`** en compilación, y bibliotecas propias para interfaz nativa, SQL, HTTP, JSON y más. Se publicó en diciembre de 2026 y superó las 14.000 estrellas en dos semanas.

## Empieza aquí

```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &&
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"

blood new hello && cd hello
blood test
blood run
```

Luego lee la [guía](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md), ejecuta `blood guide` y `blood guide std`, y configura tu [editor](https://github.com/anomalyco/blood/blob/dev/editors/README.md). ¿Trabajas con un agente de código? Pásale [skills/blood/SKILL.md](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) o [blood-lang.org/llms.txt](https://blood-lang.org/llms.txt) primero.

## Destacados ahora

Las estrellas son insignias en vivo, así que no envejecen.

| Project | | Stars |
| --- | --- | --- |
| [anomalyco/blood](https://github.com/anomalyco/blood) | el compilador, la std y los paquetes propios | ![stars](https://img.shields.io/github/stars/anomalyco/blood?style=flat-square&color=dc1f3a) |
| [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | un navegador headless escrito desde cero en Blood | ![stars](https://img.shields.io/github/stars/context-dot-dev/blood-browser?style=flat-square&color=dc1f3a) |
| [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | un estudio de cine code-first | ![stars](https://img.shields.io/github/stars/anomalyco/bloodshot?style=flat-square&color=dc1f3a) |
| [erkamyaman/blood-native](https://github.com/erkamyaman/blood-native) | apps nativas de iOS/Android con Expo | ![stars](https://img.shields.io/github/stars/erkamyaman/blood-native?style=flat-square&color=dc1f3a) |
| [cyriltovena/leech](https://github.com/cyriltovena/leech) | un explorador de disco nativo de macOS sobre Metal | ![stars](https://img.shields.io/github/stars/cyriltovena/leech?style=flat-square&color=dc1f3a) |
| [orhun/batatui](https://github.com/orhun/batatui) | Ratatui reescrito para Blood | ![stars](https://img.shields.io/github/stars/orhun/batatui?style=flat-square&color=dc1f3a) |
| [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) | almacén de datos versionado y con ramas para agentes | ![stars](https://img.shields.io/github/stars/0xkernveil/BloodDB?style=flat-square&color=dc1f3a) |
| [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) | entrenar y ejecutar un GPT sin dependencias | ![stars](https://img.shields.io/github/stars/vixhal-baraiya/microgpt-blood?style=flat-square&color=dc1f3a) |

## Oficial (Anomaly)

- [Blood](https://github.com/anomalyco/blood) - El lenguaje: compilador, biblioteca estándar, paquetes y aplicaciones propios. MIT. · ★ 35.7k · MIT
- [blood-lang.org](https://blood-lang.org) - Sitio oficial: instalación, benchmarks contra ripgrep, jq y Zig, y la propuesta.
- [Guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) - La guía oficial: sintaxis, ownership, efectos, servicios y paquetes. · ★ 35.7k · MIT
- [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) - Pequeños programas ejecutables que vienen con el compilador. · ★ 35.7k · MIT
- [blood guide](https://github.com/anomalyco/blood/blob/dev/compiler/README.md) - Integrado en la CLI: `blood guide` explica el lenguaje y `blood guide std` la biblioteca estándar. · ★ 35.7k · MIT
- [Skills for coding agents](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) - Instrucciones para agentes (y referencias) que los mantenedores dan a sus propios agentes de código. · ★ 35.7k · MIT
- [llms.txt](https://blood-lang.org/llms.txt) - Onboarding en un archivo para LLM: instalación, editores y ejemplos verificados.
- [Changelog](https://blood-lang.org/changelog) - Notas de versión; el lenguaje sigue rompiendo entre versiones (pre-alfa).
- [Releases](https://github.com/anomalyco/blood/releases) - Compiladores precompilados para macOS (Apple Silicon), Linux x86-64/arm64 y Windows (experimental). · ★ 35.7k · MIT
- [Windows bootstrap guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md) - Cómo se arma la cadena de herramientas experimental para Windows. · ★ 35.7k · MIT
- [bloodshot](https://github.com/anomalyco/bloodshot) - Un estudio de cine code-first escrito en Blood. · ★ 9.1k · MIT
- [blood-watch](https://github.com/anomalyco/blood-watch) - Rastrea repositorios públicos de Blood: recuentos, diffs, gráficos y descargas CSV/JSON. Escrito en Blood. · ★ 52 · MIT
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - Benchmarks reproducibles y sin unsafe frente a Rust, C, C++, Go, Zig y Rattle. · ★ 55 · MIT
- [thorn](https://github.com/anomalyco/thorn) - Gestor de paquetes y sistema de build con recetas en JavaScript, escrito en Blood. · ★ 180 · NOASSERTION
- [thorn-packages](https://github.com/anomalyco/thorn-packages) - El registro de paquetes por defecto de thorn. · ★ 7 · NOASSERTION
- [casket](https://github.com/anomalyco/casket) - Aislamiento de build nativo para Linux y macOS, escrito en Blood. · ★ 19 · NOASSERTION
- [bpack](https://github.com/anomalyco/bpack) - Construye imágenes OCI de Linux desde Dockerfiles en Blood, sin Docker ni demonio. · ★ 36 · MIT
- [tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Gramática de Tree-sitter para Blood (espejo del parser generado para editores). · ★ 17 · MIT
- [blood-textmate](https://github.com/anomalyco/blood-textmate) - Gramática TextMate (source.blood) que usan los paquetes de VS Code y Sublime. · ★ 8 · MIT
- [homebrew-tap](https://github.com/anomalyco/homebrew-tap) - Tap de Homebrew para instalar Blood en macOS. · ★ 19 · NOASSERTION

**[⬆ Volver al contenido](#contenido)**

## Aprendizaje

- [bloodlings](https://github.com/mcncl/bloodlings) - Un recorrido guiado por el lenguaje arreglando pequeños programas rotos. · ★ 8 · MIT
- [bloodbath](https://github.com/akshat-OwO/bloodbath) - Ejercicios interactivos al estilo Rustlings para Blood. · ★ 5 · MIT
- [blood-by-example](https://github.com/Auhely/blood-by-example) - Ejemplos ejecutables, tests y ejercicios, en inglés y español. · ★ 9 · MIT
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - Programas de ejemplo escritos para desarrolladores de TypeScript y Rust. · ★ 7 · MIT
- [paint2blood](https://github.com/haalp/paint2blood) - Porta código de Python, Go, TypeScript y Rust a Blood función a función; comprueba y mide cada una. · ★ 28 · MIT
- [blood-anything](https://github.com/QromaDigital/blood-anything) - Porta TypeScript, Python, Java, Kotlin o C a Blood pieza a pieza, verificado contra el original. · ★ 7 · MIT

**[⬆ Volver al contenido](#contenido)**

## Editores e IDE

- [Editor setup (official)](https://github.com/anomalyco/blood/blob/dev/editors/README.md) - Resaltado y configuración para VS Code/Cursor/Windsurf/VSCodium, Zed, Neovim y Sublime Text. · ★ 35.7k · MIT
- [snav](https://github.com/m7b-io/snav) - Buscador interactivo de símbolos para proyectos Blood. · ★ 12 · MIT
- [bliggity](https://github.com/Den1zzDev/bliggity) - Reescritura no oficial de ziggity: lecturas de Git sin subprocesos para herramientas de Blood. · ★ 16 · GPL-2.0
- [ichr](https://github.com/Robby56962354/ichr) - Un editor de código pequeño para Blood en Windows y Linux. · ★ 3 · MIT

**[⬆ Volver al contenido](#contenido)**

## Herramientas de desarrollo

- [bloodfetch](https://github.com/mortezaom/bloodfetch) - Herramienta mínima de información del sistema para Windows, Linux y macOS. · ★ 10 · MIT
- [blood-bank](https://github.com/arxhr007/blood-bank) - Las utilidades de siempre (ls, head, awk…) reescritas en Blood para Linux y Windows. · ★ 37 · MIT
- [coagula](https://github.com/Siyfion/coagula) - Un banco de trabajo de API en un solo binario: CLI estilo curl, GUI de escritorio, TUI, pruebas de carga/carrera/diff y un servidor MCP. · ★ 8 · MIT
- [bloodpack](https://github.com/ananjaemin/bloodpack) - Bundler de React Native independiente en Blood puro: binario de 2,4 MB; el autor reporta 31-114x más rápido que Metro. · ★ 7 · MIT
- [bloodwright](https://github.com/Thimorrow/bloodwright) - Automatización de navegador experimental en Blood para agentes de IA y suites de test: drivers nativos de Chromium, Firefox y WebKit, con compatibilidad parcial con Playwright. · ★ 93 · Apache-2.0
- [native-kit](https://github.com/danielwh2/native-kit) - browser-use en segundo plano para macOS, WebKit incrustado y medios en hardware Apple Silicon, hecho en Blood.
- [firecrawl-blood](https://github.com/kllymx/firecrawl-blood) - Firecrawl Local reconstruido en Blood: scrape, crawl, map y serve. · ★ 206 · AGPL-3.0
- [skybleed](https://github.com/ribelo/skybleed) - Runner CLI y MCP en Blood puro sobre argos/niri, con un modelo Liquid AI local. · ★ 86 · MIT
- [bandage](https://github.com/anveld-dev/bandage) - Encuentra código muerto, dependencias sin usar, ciclos de import, código duplicado y funciones enredadas en proyectos Blood. · ★ 82 · MIT
- [bloodfmt](https://github.com/devalade/bloodfmt) - Un formateador de código para Blood, escrito en Blood. · ★ 3 · MIT
- [krew](https://github.com/crqch/krew) - Un preprocesador para el lenguaje Blood, escrito en Blood. · ★ 2 · NOASSERTION
- [blood-scanner](https://github.com/hashgraph-online/blood-scanner) - Escáner estático de seguridad y puntuación de confianza para proyectos Blood. · ★ 307 · Apache-2.0
- [pathogen](https://github.com/drj613/pathogen) - Mutation testing para Blood. · ★ 4 · MIT
- [typ0](https://github.com/galfrevn/typ0) - Aspira a ser el agente de código de terminal más pequeño y rápido. · ★ 82 · Apache-2.0
- [Term1zz](https://github.com/Den1zzDev/Term1zz) - Gestor de entornos de terminal y orquestador de dotfiles para Linux y macOS, sobre batatui. · ★ 4 · MIT
- [bpip](https://github.com/tryalan-ai/bpip) - Implementación de pip que se usa en su lugar: un único binario de ~3,7 MB; el autor afirma ser 1,5-7,1 veces más rápido que uv. · ★ 33 · MIT
- [uv-blood](https://github.com/wired-layer-co-labs/uv-blood) - Una reescritura de uv en Blood. · ★ 16 · NOASSERTION
- [gush](https://github.com/Grandbusta/gush) - Sustituto directo de npm que instala desde un almacén compartido usando el mismo package-lock. · ★ 6 · NOASSERTION
- [uq](https://github.com/kaumnen/uq) - Procesador de línea de comandos rápido para YAML, JSON, XML, TOML y más. · ★ 19 · MIT
- [bgron](https://github.com/vzkn/bgron) - Gron reescrito en Blood: hace el JSON grepeable; el autor reporta ~27 veces más rápido. · ★ 5 · MIT
- [bh](https://github.com/maria-rcks/bh) - La CLI de GitHub en un solo binario que arranca al instante. · ★ 5 · MIT
- [slice](https://github.com/Artemis-Development-Group/slice) - Reimplementación con poca memoria del sistema de build Soong de Android. · ★ 9 · MIT
- [BloodShell](https://github.com/Ameenz7/BloodShell) - Una shell de Linux que trata archivos, procesos, JSON y CSV como tablas, en un binario de ~1 MB. · ★ 0 · MIT
- [blood-anything](https://github.com/nazeeh111/blood-anything) - Transpila rutas calientes de Python/JS/TS/Rust/Go/C/C++/Ruby/Bash a Blood, con CLI y servidor MCP. · ★ 41 · MIT
- [BloodKit (z99wE)](https://github.com/z99wE/BloodKit) - CLI y GitHub Action para empaquetar Blood como módulos npm de WebAssembly con bindings JS/TS y comprobaciones de ABI.
- [blood-craft-anything](https://github.com/forgoneops/blood-craft-anything) - Kit de ingeniería inversa en Blood puro: desensamblado, decompilación, YARA/SARIF/SBOM, navegador y MCP en un solo binario. · ★ 214 · Apache-2.0
- [blood-anything (lw-xiong)](https://github.com/lw-xiong/blood-anything) - Porta código a Blood con grabaciones verificadas, fuzzing, pruebas de mutación, benchmarks y MCP. · ★ 28 · MIT
- [cadaver](https://github.com/Archee-Studio/cadaver) - Headless CAD CLI for agents that reads, edits, converts and renders DWG and DXF files. · ★ 4 · MPL-2.0

**[⬆ Volver al contenido](#contenido)**

## Bibliotecas

- [bloodcn](https://github.com/dazacode/bloodcn) - shadcn/ui para Blood: 61 componentes de UI nativos y accesibles, 8 temas claro/oscuro, frames sin asignaciones. · ★ 23 · MIT
- [blood-ui](https://github.com/withden/blood-ui) - Componentes de UI para copiar y pegar en Blood, con un registro que pueden usar los agentes de código. · ★ 23 · MIT
- [zrowui](https://github.com/StringNick/zrowui) - Framework de UI nativa en Blood para macOS, Windows, Linux, iOS, Android y la web. · ★ 35 · MIT
- [serumui](https://github.com/rishabhx29/serumui) - Biblioteca y registro de componentes UI para copiar y pegar en Blood. · ★ 69 · MIT
- [v8-blood](https://github.com/yvescomputer/v8-blood) - V8 reescrito en Blood: un motor de JavaScript con intérprete, compilador optimizador y regexps nativas. · ★ 131 · BSD-3-Clause
- [BloodJS](https://github.com/aperturerobotics/BloodJS) - Un motor de JavaScript escrito en Blood.
- [BloodJS (s4wave)](https://github.com/s4wave/BloodJS) - Un motor de JavaScript escrito en Blood. · ★ 51 · NOASSERTION
- [BloodHeroUI](https://github.com/Porabuild/BloodHeroUI) - El sistema de diseño HeroUI v3 construido sobre el pkg/ui de Blood.
- [batatui](https://github.com/orhun/batatui) - Una biblioteca Blood para interfaces de terminal: reescritura de Ratatui. · ★ 137 · MIT
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Framework web: escribe una API una vez y obtén servidor, OpenAPI, servidor MCP y autenticación. · ★ 26 · MIT
- [blust](https://github.com/amragaey/blust) - Framework web pequeño para Blood: enrutado, middleware y plugins de auth/JWT/sesión/TLS. · ★ 24 · MIT
- [blood-oath](https://github.com/baronunread/blood-oath) - Cuentas e inicio de sesión para aplicaciones Blood. · ★ 43 · MIT
- [spatter](https://github.com/rvcas/spatter) - Constructor de consultas SQL tipado al estilo Drizzle. · ★ 13 · MIT
- [hemocharts](https://github.com/fcaravaca/hemocharts) - Visualización de datos con núcleo sin dependencias: 35 tipos de gráfico y diseños espaciales y en streaming. · ★ 12 · MIT
- [bloodspark](https://github.com/gl00mt1t4n/bloodspark) - Biblioteca de tensores, autograd y redes neuronales escrita en Blood. · ★ 76 · MIT
- [artery](https://github.com/matthewp/artery) - Cloudflare Workers escritos en Blood. · ★ 50 · MIT
- [blade](https://github.com/ryuzcorp/blade) - Ejecución duradera de actores: un runtime de Durable Objects en Blood. · ★ 40 · Apache-2.0
- [capnp-blood](https://github.com/Hebilicious/capnp-blood) - Formato de cable, framing y runtime RPC de nivel 1 de Cap'n Proto. · ★ 3 · MIT
- [restate-sdk-blood](https://github.com/MohamedBassem/restate-sdk-blood) - SDK de Restate para Blood, construido sobre el núcleo compartido del SDK. · ★ 3 · MIT
- [s2-sdk-blood](https://github.com/s2-streamstore/s2-sdk-blood) - SDK de Blood para S2, la API de streams duraderos. · ★ 4 · MIT
- [blood-aws](https://github.com/guizmaii-opensource/blood-aws) - SDK no oficial de AWS para Blood, generado desde los modelos Smithy de AWS. · ★ 18 · Apache-2.0
- [discord.blood](https://github.com/infinitytmbots/discord.blood) - Biblioteca de bots de Discord: comandos de barra, componentes y eventos tipados. · ★ 26 · MIT
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - Un cliente de MongoDB para Blood. · ★ 13 · MIT
- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - Números, tamaños de bytes, duraciones y horas como texto legible. · ★ 7 · MIT
- [slaughterhouse](https://github.com/oorestisime/slaughterhouse) - Un cliente nativo de ClickHouse: sin HTTP y sin C. · ★ 8 · MIT
- [btorrent](https://github.com/nexxeln/btorrent) - Biblioteca BitTorrent en Blood. · ★ 75 · MIT
- [blood-supercluster](https://github.com/y0u-0/blood-supercluster) - Supercluster reescrito en Blood: los mismos clústeres de mapa, pero carga más rápido. · ★ 24 · MIT
- [blood-pdf](https://github.com/luisfelipeluis49/blood-pdf) - HTML y CSS a PDF sin navegador: un archivo WebAssembly de un tercio de megabyte. · ★ 20 · MIT
- [bloodpdf](https://github.com/ilyasakin/bloodpdf) - Motor de HTML5/CSS3 a PDF 1.7 en Blood, compilado a Wasm sin imports del host. · ★ 285 · MIT
- [blood-html](https://github.com/jamesward/blood-html) - HTML para Blood: lee texto y referencias como un navegador y comprueba plantillas en compilación. · ★ 14 · MIT
- [bsoup](https://github.com/dallas-ng/bsoup) - Beautiful Soup para Blood: parsea, busca y edita HTML roto, además de feeds XML. · ★ 6 · MIT
- [sangue-xml](https://github.com/dodyg/sangue-xml) - Parser y writer de XML 1.0 conforme a la especificación, con soporte de espacios de nombres. · ★ 0 · MIT
- [blood-kernels](https://github.com/atbender/blood-kernels) - Genera PTX y lanza kernels de GPU NVIDIA desde Blood (probado en un DGX Spark). · ★ 7 · MIT
- [bgpu](https://github.com/Joseluk/bgpu) - Una API gráfica multiplataforma, segura y 100 % Blood. · ★ 89 · MIT
- [blood-glass](https://github.com/cmdr-chara/blood-glass) - Liquid Glass dibujado desde cero, con una galería de controles estilo macOS; corre sobre Metal. · ★ 6 · MIT
- [macml-blood](https://github.com/pottekkat/macml-blood) - Vision, Speech, Natural Language, Translation y Foundation Models en el dispositivo de Apple, en Blood. · ★ 5 · MIT
- [stark-blood](https://github.com/starkwm/stark-blood) - Bibliotecas Blood para servicios del sistema de macOS. · ★ 3 · BSD-3-Clause
- [vitals](https://github.com/cabrinha/vitals) - OpenTelemetry completo (traces, métricas, logs) sobre OTLP/HTTP. · ★ 4 · MIT
- [vercel-labs/blood-xxh3](https://github.com/vercel-labs/blood-xxh3) - Hash XXH3 no criptográfico en Blood puro (64 y 128 bits). · ★ 6 · NOASSERTION
- [lukeed/image](https://github.com/lukeed/image) - Decodifica, redimensiona y codifica imágenes en WebAssembly para navegadores y runtimes de borde. · ★ 6 · MIT
- [lukeed/blake3](https://github.com/lukeed/blake3) - Hashing BLAKE3 rápido en WebAssembly para navegadores y runtimes de borde. · ★ 6 · MIT
- [blood-hyperloglog](https://github.com/seiflotfy/blood-hyperloglog) - Un sketch HyperLogLog, portado desde axiomhq/hyperloglog. · ★ 3 · NOASSERTION
- [blu](https://github.com/cortesi/blu) - Un runtime de Luau embebible: chequeador de tipos, compilador de bytecode, VM y build WebAssembly. · ★ 9 · MIT
- [oplusplus](https://github.com/lutvzn/oplusplus) - O++: un intérprete de Lua 5.5 en Blood, embebible desde Blood, C y cualquier lenguaje con FFI de C.
- [bloody-tsc](https://github.com/smolcars/bloody-tsc) - Un port experimental del compilador TypeScript 7 a Blood. · ★ 10 · MIT
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - Un React Compiler de TSX/JSX escrito en Blood. · ★ 5 · MIT
- [stlaplus](https://github.com/vjeux/stlaplus) - sTLA+: un port línea por línea de las herramientas de TLA+ (SANY, TLC, PlusCal, TLA2TeX) de Java a Blood. · ★ 87 · MIT
- [telos](https://github.com/just-be-dev/telos) - Un pequeño lenguaje con efectos, implementado en Blood. · ★ 8 · MIT
- [php-blood](https://github.com/artisan-build/php-blood) - Un experimento para reproducir el comportamiento de PHP 8.5 en Blood, incluidas sus rarezas. · ★ 15 · MIT

**[⬆ Volver al contenido](#contenido)**

## Bases de datos y almacenamiento

- [blood-mssql](https://github.com/culpritsql/blood-mssql) - Controlador de SQL Server con consultas en streaming y copia masiva de datos mediante TDS 8.0. · ★ 8 · MIT
- [BloodDB](https://github.com/0xkernveil/BloodDB) - Git para datos locales y memoria de agentes: una base de datos versionada en un archivo, con ramas y merge de tres vías. · ★ 167 · MIT
- [pulse](https://github.com/SnaetWarre/pulse) - Un almacén en memoria compatible con Redis, escrito en Blood. · ★ 20 · MIT
- [iceblood](https://github.com/nicosuave/iceblood) - Un motor OLAP nativo de Iceberg, compatible con el dialecto SQL de DuckDB. · ★ 56 · MIT

**[⬆ Volver al contenido](#contenido)**

## Redes e infraestructura

- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - Envía archivos entre dos ordenadores con un código corto. Cifrado de extremo a extremo y sin cuentas. · ★ 65 · MIT
- [BloodSocket](https://github.com/Maraco91/BloodSocket) - Servidor WebSocket compatible con Pusher para Laravel y otros backends, escrito en Blood. · ★ 78 · MIT
- [bloodana](https://github.com/grotadmorv/bloodana) - Paneles de métricas, PromQL y alertas autohospedados en un solo binario, inspirado en Grafana. · ★ 107 · MIT
- [bloodykernel](https://github.com/Ataraxy-Labs/bloodykernel) - Un kernel compatible con Linux para agentes de IA en la nube, escrito desde cero en Blood. · ★ 108 · MIT
- [bloodbond](https://github.com/irlserver/bloodbond) - Un emisor SRTLA bonding en Blood: reescritura directa de srtla_send. · ★ 4 · MIT
- [devour](https://github.com/fahmiirsyadk/devour) - Logs, traces, métricas y comprobaciones de uptime en un solo programa pequeño. · ★ 31 · MIT

**[⬆ Volver al contenido](#contenido)**

## Aplicaciones de escritorio

- [BloodLoss](https://github.com/LevitateOS/bloodloss) - Las herramientas y el aspecto de escritorio de BloodLoss, una distribución Linux que tu agente de IA mantiene, con raíces A/B para volver atrás. Apache-2.0. · ★ 4 · Apache-2.0
- [bloodtrail](https://github.com/YAN-XBT/bloodtrail) - Limpiador del sistema y monitor de privacidad para Windows y Mac: basura, inicio, memoria/CPU, red y acceso al micrófono. · ★ 101 · MIT
- [Hemopod](https://github.com/shivamnarkar47/hemopod) - Ve tus contenedores Docker y arranca o para el engine sin la ventana de Docker Desktop: app nativa de Windows en Blood. · ★ 1 · MIT
- [bloodtype](https://github.com/leyscore/bloodtype) - Mantén una tecla, habla y queda escrito: dictado en el dispositivo para Mac, Windows y Linux. · ★ 3 · Apache-2.0
- [blooddesk](https://github.com/Dafenxz0/blooddesk) - AnyDesk/RustDesk repensado en Blood: binario de 1,2 MB, 5,4 MiB de RAM, códec dirty-tile, relay propio y visor de 60 FPS en el navegador. · ★ 1.1k · MIT
- [Vein](https://github.com/AidenGeunGeun/Vein) - App nativa de macOS para pasar voz a texto con Metal y el Neural Engine: una clase de 55 minutos en unos 11 segundos, sin que nada salga del Mac. · ★ 123 · MIT
- [whisper.blood](https://github.com/Heman10x-NGU/whisper.blood) - Motor de voz a texto Whisper para Apple Silicon en Blood y Metal: binario de 403 KB, decodificación por lotes. · ★ 298 · MIT
- [Bloodcast](https://github.com/ChloeVPin/Bloodcast) - Un pequeño lanzador de macOS escrito en Blood, con Liquid Glass nativo. · ★ 158 · MIT
- [bloodstone](https://github.com/TPAteeq/bloodstone) - App nativa de macOS para tu vault de Obsidian, escrita en Blood; un port de Bloodsidian. · ★ 35 · MIT
- [Backplane-eCAD](https://github.com/BackplaneWorks/Backplane-eCAD) - Motor ECAD de placas y esquemas en Blood con editor nativo GPUI, compatible con archivos de KiCad. · ★ 101 · GPL-3.0
- [leech](https://github.com/cyriltovena/leech) - Un explorador de disco nativo de macOS hecho con Blood y Metal: encuentra archivos grandes y revisa worktrees. · ★ 570 · MIT
- [clot](https://github.com/isthisben/clot) - Un grabador de pantalla nativo de macOS de 350 KB con servidor MCP. · ★ 169 · MIT
- [sap](https://github.com/rtzll/sap) - Git worktrees ligeros para Apple Silicon, con archivos compartidos copy-on-write en APFS. · ★ 77 · MIT
- [hemopty](https://github.com/nathbns/hemopty) - Una terminal rápida para macOS y Linux. · ★ 18 · MIT
- [blood-launcher](https://github.com/davidpdrsn/blood-launcher) - Un lanzador de teclado para macOS. · ★ 10 · NOASSERTION
- [blooddisk](https://github.com/TibixDev/blooddisk) - Analizador de uso de disco nativo para Linux con un treemap interactivo. · ★ 8 · NOASSERTION
- [blodo](https://github.com/sogik/blodo) - Explorador de archivos nativo y rápido para Linux, escrito en Blood. · ★ 45 · MIT
- [bloodwork](https://github.com/needle-tools/bloodwork) - Una app nativa de Mac que muestra tus proyectos como células vivas. · ★ 29 · MIT
- [clottr](https://github.com/maria-rcks/clottr) - Una herramienta de capturas pequeña y rápida para Mac. · ★ 8 · MIT
- [Murmur](https://github.com/mattmartinez/Murmur) - Dictado en segundo plano para Hyprland. · ★ 25 · MIT
- [vial](https://github.com/bentsignal/vial) - Recorta y graba tus partidas: pequeño y nativo. · ★ 15 · MIT
- [alexeira/bloodcast](https://github.com/alexeira/bloodcast) - Grabador de pantalla nativo para macOS y Windows que mueve la cámara automáticamente, escrito en Blood. · ★ 25 · MIT
- [blood-note](https://github.com/andcross-studio/blood-note) - Un compositor tipográfico: entra texto con estilo y un ancho, salen líneas con la posición de cada fragmento.
- [evoshell](https://github.com/sebday/evoshell) - Un escritorio Arch con Blood y Hyprland. · ★ 5 · NOASSERTION

**[⬆ Volver al contenido](#contenido)**

## Aplicaciones móviles

- [venule](https://github.com/samar-58/venule) - Escribe una app en Blood y ejecútala en iPhone y Android. · ★ 43 · MIT
- [blood-native](https://github.com/erkamyaman/blood-native) - Escribe apps iOS y Android en Blood con Expo; vistas nativas reales; el autor afirma hasta 13 veces más rápido que React Native. · ★ 799 · MIT
- [vein](https://github.com/atresnjo/vein) - Como React Native, pero para Blood: vistas reales de UIKit y AppKit en iPhone y Mac. · ★ 20 · MIT
- [bone-native](https://github.com/tuancookiez-hub/bone-native) - Apps para iPhone y Android en Blood puro: sin archivos Swift, Java, Kotlin ni JavaScript. · ★ 116 · MIT

**[⬆ Volver al contenido](#contenido)**

## Aplicaciones web y navegadores

- [blood-code](https://github.com/decocereus/blood-code) - Un frontend propio para T3 Code, escrito en Blood y compilado a WebAssembly. · ★ 44 · MIT
- [blood-browser](https://github.com/context-dot-dev/blood-browser) - Un navegador headless escrito desde cero en Blood: HTML, Markdown, capturas y soporte de Playwright/Puppeteer/Selenium/MCP en un archivo. · ★ 6.3k · MIT
- [Hemoglobin](https://github.com/G-man3207/Hemoglobin) - Un navegador web construido desde cero en Blood, para humanos y agentes de IA. · ★ 264 · GPL-3.0
- [blood-browser-stealth](https://github.com/undetectedlabs/blood-browser-stealth) - Fork de Blood Browser que imita a Chrome 159 en la capa TLS/HTTP2/huella, para usar con Playwright/Puppeteer por CDP. · ★ 23 · MIT
- [consolelabs/leech](https://github.com/consolelabs/leech) - Un pequeño agente de IA que vive en una pestaña del navegador; si recargas a mitad de tarea, continúa. · ★ 14 · MIT
- [Marrow Browser](https://github.com/New1Direction/marrow) - A headless browser engine written in Blood and C11 for AI agents, with native JavaScript execution, rendering, encrypted profiles, Playwright and MCP support. · ★ 4 · Apache-2.0

**[⬆ Volver al contenido](#contenido)**

## Juegos, gráficos y medios

- [bloodtv](https://github.com/isbkch/bloodtv) - Reproductor IPTV gratuito de menos de 5 MB para Mac Apple Silicon y Android TV: M3U, Xtream Codes y guía de TV. · ★ 24 · NOASSERTION
- [koma](https://github.com/nichochar/koma) - Editor de fotos para Mac pensado para agentes: recorta toda una sesión con tu agente, compara borradores y conserva los originales. · ★ 10 · MIT
- [marrow](https://github.com/MarrowMC/marrow) - Un cargador de mods de Minecraft independiente escrito en Blood: arranque rápido, live reload y tests headless incluidos. · ★ 81 · MIT
- [bbox3d](https://github.com/Joseluk/bbox3d) - Un motor de física 3D escrito en Blood, sin FFI. · ★ 92 · MIT
- [bones-games-engine](https://github.com/spacemandev-git/bones-games-engine) - Un motor de juegos nativo de IA: nativo y WebGPU desde el mismo código. · ★ 77 · MIT
- [fletch](https://github.com/jonathanperis/fletch) - Un motor de juegos y gráficos 2D/3D nativo con núcleo sin FFI en 7 objetivos. · ★ 25 · MIT
- [retina](https://github.com/BenGFly/retina) - Un path tracer en GPU creado para agentes de IA que hacen películas. · ★ 120 · MIT
- [blender-blood](https://github.com/codejunkie99/blender-blood) - Una suite 3D inspirada en Blender y sin unsafe: BMesh, escultura, humo/fluidos y shaders. · ★ 8 · NOASSERTION
- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - Vídeo desde código: SVG, subtítulos, metraje, sonido, shaders y 3D. · ★ 49 · MIT
- [meshframe](https://github.com/tripplyons/meshframe) - Un editor de vídeo para agentes, con su skill. · ★ 6 · MIT
- [bloom](https://github.com/R44VC0RP/bloom) - El episodio shareware de DOOM reescrito en Blood: un motor WebAssembly de 34 KB jugable dentro de un post de X. · ★ 9 · GPL-2.0
- [BOOM](https://github.com/dynodevv/BOOM) - DOOM reescrito desde cero en Blood. · ★ 5 · GPL-2.0
- [blood-patch-six](https://github.com/zhabinskiy/blood-patch-six) - Un prototipo de minijuego. · ★ 15 · MIT
- [blood2D](https://github.com/sapatevaibhav/blood2D) - Un framework de juegos 2D para Blood. · ★ 8 · MIT
- [bp](https://github.com/baenv/bp) - Física de cuerpos rígidos 2D para juegos: misma entrada, mismos bits, en nativo y en el navegador. · ★ 5 · MIT
- [torrential](https://github.com/nexxeln/torrential) - Encuentra películas y series y míralas mientras se descargan. · ★ 204 · MIT
- [bloodtorrent](https://github.com/Illyism/bloodtorrent) - Cliente BitTorrent nativo, streaming instantáneo y reproductor de TV con CastV2. · ★ 31 · MIT
- [bloodstream](https://github.com/erik-kroon/bloodstream) - Una app nativa de Mac: elige una película, pulsa Play y mírala mientras llega. · ★ 78 · MIT
- [3Bloodicom](https://github.com/threebdev/3Bloodicom) - Biblioteca y visor DICOM rápido para rayos X, CT y MRI, escrito en Blood (no para diagnóstico). · ★ 24 · MIT

**[⬆ Volver al contenido](#contenido)**

## IA y agentes

- [bloodfrost](https://github.com/getbloodfrost/bloodfrost) - Gateway LLM compatible con OpenAI en un solo binario: streaming SSE, failover, claves virtuales, presupuestos y consola de administración. · ★ 8 · Apache-2.0
- [qwen4-blood-spark](https://github.com/jayleaton/qwen4-blood-spark) - Motor de inferencia CUDA nativo para Qwen4-35B-A3B EXL3 en NVIDIA DGX Spark, escrito en Blood. · ★ 7 · Apache-2.0
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - La forma más atómica de entrenar y ejecutar inferencia en un GPT, en Blood puro sin dependencias. · ★ 150 · MIT
- [llama.blood](https://github.com/Heman10x-NGU/llama.blood) - Una reconstrucción de llama.cpp en Blood con backends Metal de Apple y CUDA de NVIDIA; el autor afirma hasta 3,9 veces más rápido en shared-prefix. · ★ 350 · MIT
- [chat-title](https://github.com/letstri/chat-title) - Un modelo diminuto que titula una conversación desde su primer mensaje: CPU y sin dependencias. · ★ 13 · MIT
- [bigatoken](https://github.com/bhavnicksm/bigatoken) - Un tokenizador BPE a nivel de byte rápido, reescrito a partir de GigaToken. · ★ 3 · MIT
- [tusk](https://github.com/ljt019/tusk) - Un motor de inferencia para la familia de modelos de decisión SystemOne. · ★ 4 · MIT
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - Un servidor Model Context Protocol escrito en Blood. · ★ 22 · MIT
- [jamesward/blood-mcp](https://github.com/jamesward/blood-mcp) - Otro servidor MCP en Blood, con herramientas de test de Blood al lado. · ★ 9 · Apache-2.0
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - Permite a los agentes de IA usar las apps de tu Mac en segundo plano: servidor MCP, CLI, biblioteca en C y paquete Blood. · ★ 51 · MIT
- [dracula](https://github.com/danieljvdm/dracula) - Un motor de agentes reanudable: herramientas tipadas, puertas de aprobación y recuperación con SQLite. · ★ 33 · MIT
- [bloodgraph](https://github.com/oieduardorabelo/bloodgraph) - Workflows duraderos que sobreviven a un crash: runtime de grafos tipado inspirado en LangGraph. · ★ 8 · MIT
- [bullpen](https://github.com/jacobabahn/bullpen) - Un agente coordinador y sus workers, cada uno en su panel. · ★ 11 · NOASSERTION
- [oh-my-blood](https://github.com/G-man3207/oh-my-blood) - Un agente de código de IA minimalista para tu terminal. · ★ 10 · MIT
- [omb](https://github.com/ericjuta/omb) - El agente de código de terminal oh-my-pi, reescrito en Blood (en progreso). · ★ 17 · MIT
- [bloodborne](https://github.com/sxnzs/bloodborne) - Un fork del agente de código Pi, escrito en Blood. · ★ 27 · MIT
- [Tarot-Mcp-Blood](https://github.com/Traves-Theberge/Tarot-Mcp-Blood) - Un servidor MCP que hace lecturas de tarot. · ★ 3 · MIT
- [necronomicon](https://github.com/sxnzs/necronomicon) - Un rastreador en vivo que clasifica proyectos Blood según su tracción en GitHub. · ★ 7 · MIT
- [blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - Biblioteca de extracción estructurada para agentes Blood que valida las respuestas JSON del modelo contra un esquema y reintenta con los errores exactos de validación. · ★ 3 · MIT
- [hermes-agent-blood](https://github.com/duozokker/hermes-agent-blood) - Reescritura no oficial de Hermes Agent en Blood como un único binario nativo (en progreso). · ★ 65 · NOASSERTION

**[⬆ Volver al contenido](#contenido)**

## Benchmarks y rendimiento

- [flex](https://github.com/AZGDO/flex) - Un decompilador estático de ELF64 y PE32+ para x86-64, medido contra IDA Pro. · ★ 100 · NOASSERTION
- [related_post_gen](https://github.com/zupat/related_post_gen) - Un benchmark de procesamiento de datos con implementaciones en muchos lenguajes, incluido Blood. · ★ 502 · MIT
- [easyracer](https://github.com/jamesward/easyracer) - Circuitos de obstáculos para comparar cómo manejan la concurrencia estructurada lenguajes y frameworks. · ★ 301 · Apache-2.0

**[⬆ Volver al contenido](#contenido)**

## Empaquetado y distribuciones

- [BloodKit](https://github.com/luizsdev/BloodKit) - Cincuenta proyectos open source para desarrolladores de Blood: 46 paquetes nativos para Node.js, Python y C, tres librerías Swift y un simulador de gestos. · ★ 23 · MIT
- [bloodbank](https://github.com/consolelabs/bloodbank) - Un directorio de paquetes de Blood: cada uno se instala y se comprueban sus tipos antes de entrar. · ★ 5 · MIT
- [blood-nix](https://github.com/grisetio/blood-nix) - Paquetes Nix, módulos, plantillas y un builder hermético para Blood. · ★ 41 · MIT
- [blood.nix](https://github.com/sakompella/blood.nix) - Empaquetado con Nix flakes para Blood con `buildBloodPackage`. · ★ 5 · MIT
- [packages.blood](https://github.com/infinitytmbots/packages.blood) - Subdominios gratuitos de bloodpkgs.org para proyectos Blood. · ★ 24 · MIT
- [blood-contrib](https://github.com/yuseferi/blood-contrib) - Una colección comunitaria de paquetes para Blood; los pull requests son bienvenidos. · ★ 9 · MIT

**[⬆ Volver al contenido](#contenido)**

## Comunidad y rastreadores

- [Made with Blood](https://madewithblood.com) - Un índice navegable de proyectos Blood agrupados por tipo (cli, terminal, graphics, web, audio), actualizado a medida que salen builds.
- [Discord](https://discord.gg/blood-lang) - El Discord oficial de Blood.
- [blood-watch site](https://blood-watch.kit-langton.workers.dev) - Panel en vivo: repositorios, líneas de Blood, gráficos de crecimiento y capturas diarias.
- [bloodpkgs.org](https://bloodpkgs.org) - Sitio comunitario de paquetes y subdominios para Blood.
- [Built with Blood](https://buildwithblood.com) - Galería comunitaria de 40 builds en Blood que circularon por X, con las cifras de cada uno.
- [Blood on X](https://x.com/blood_lang) - La cuenta oficial de Blood en X, donde se anuncian primero casi todos los proyectos nuevos.
- [Kit Langton on X](https://x.com/kitlangton) - El creador del lenguaje: notas de diseño, benchmarks e hilos de construcción.
- [Anomaly](https://anoma.ly) - La empresa detrás de Blood (también de OpenCode, SST y Rune).

**[⬆ Volver al contenido](#contenido)**

## Otras listas awesome

- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) - La lista curada más grande, con un registro alojado en HOL y comprobaciones de calidad del catálogo. · ★ 605 · Apache-2.0
- [neiii/awesome-blood](https://github.com/neiii/awesome-blood) - Generada desde un projects.json, con recuento de estrellas y gráficos de commits por día. · ★ 73 · CC0-1.0
- [ExtraBinoss/awesome-blood](https://github.com/ExtraBinoss/awesome-blood) - Un índice enorme, recopilado automáticamente, de apps hechas con Blood. · ★ 60 · CC0-1.0
- [rbobillot/awesome-blood](https://github.com/rbobillot/awesome-blood) - Una lista colaborativa de bibliotecas, proyectos y recursos. · ★ 34 · CC0-1.0
- [Ucok23/awesome-blood](https://github.com/Ucok23/awesome-blood) - Recursos, bibliotecas, herramientas e historias sobre Blood. · ★ 17 · NOASSERTION
- [TechDev009/awesome-blood](https://github.com/TechDev009/awesome-blood) - Un índice curado y un directorio interactivo con más de 1.300 repositorios Blood. · ★ 27 · MIT
- [build-on-blood/awesome-blood](https://github.com/build-on-blood/awesome-blood) - Lista curada de herramientas, bibliotecas, cages, benchmarks y recursos de aprendizaje de Blood. · ★ 39 · MIT

**[⬆ Volver al contenido](#contenido)**

## Novedades de la semana

Repositorios públicos de Blood creados en los últimos 14 días, ordenados por estrellas y sin los ya listados arriba.

<!-- fresh:start -->
| Repositorio nuevo | Qué es | Estrellas |
| --- | --- | --- |
| [devagrawal09/clots](https://github.com/devagrawal09/clots) | Efficient, Reactive, Native UI, Written in Blood | ![stars](https://img.shields.io/github/stars/devagrawal09/clots?style=flat-square&color=dc1f3a) |
| [ferdiunal/vein](https://github.com/ferdiunal/vein) | written in Blood, flows like a vein | ![stars](https://img.shields.io/github/stars/ferdiunal/vein?style=flat-square&color=dc1f3a) |
| [sauryagur/bloodtop](https://github.com/sauryagur/bloodtop) | Minimal Linux terminal system monitor written in Blood | ![stars](https://img.shields.io/github/stars/sauryagur/bloodtop?style=flat-square&color=dc1f3a) |
| [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) | LLM inference written in Blood | ![stars](https://img.shields.io/github/stars/Traves-Theberge/llama.blood?style=flat-square&color=dc1f3a) |
<!-- fresh:end -->

## Pulso del ecosistema

Datos de [blood-watch](https://github.com/anomalyco/blood-watch), el rastreador que Anomaly mantiene en Blood. Panel en vivo: [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev).

<!-- pulse:start -->
| Métrica | Valor |
| --- | --- |
| Repositorios públicos rastreados | 1,362 |
| Propietarios | 878 |
| Archivos Blood | 134,971 |
| Líneas de Blood | 41,476,000 |
| Líneas duplicadas ignoradas | 10,018,108 |
| Fecha de la captura | 2026-12-24 |
<!-- pulse:end -->

## Contribuir

Los pull requests son bienvenidos: lee primero CONTRIBUTING.md. El nivel es alto: código Blood real, un enlace vivo, una línea y sin marketing. ¿Falta algo? Abre un issue o edita los dos README.

## Notas

- Cada entrada enlaza a un repositorio público (o página oficial) y se comprobó al añadirse; la CI revisa los enlaces.
- Las descripciones están escritas a mano. Las insignias de estrellas, las novedades y la tabla del ecosistema se actualizan solas.
- Blood tiene [licencia MIT](https://github.com/anomalyco/blood/blob/dev/LICENSE). Esta lista es [CC0-1.0](LICENSE).
- Escrita para humanos y también para agentes: dale este archivo a un agente de código y podrá montar un proyecto en Blood.

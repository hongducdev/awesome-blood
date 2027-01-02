<div align="center">

<img src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language" width="100%">

# Awesome Blood [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Projects](https://img.shields.io/badge/projects-214-dc1f3a?style=flat-square)](#目录)
[![Blood version](https://img.shields.io/badge/Blood-0.0.x-dc1f3a?style=flat-square)](https://github.com/anomalyco/blood/releases)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/hongducdev/awesome-blood?style=flat-square)](https://github.com/hongducdev/awesome-blood/commits/main)
[![Stars](https://img.shields.io/github/stars/hongducdev/awesome-blood?style=flat-square&color=dc1f3a)](https://github.com/hongducdev/awesome-blood)

**精选清单：[Blood](https://blood-lang.org) 生态里值得了解的一切** —— 官方工具、学习资料、编辑器、库、应用、游戏与 AI agent。

其他语言： [English](README.md) · [Tiếng Việt](README.vi.md) · **简体中文** · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

</div>

> [!WARNING]
> **Blood 处于早期 pre-alpha。** 语言在不同版本之间会破坏兼容性，密码学部分未经审计，ownership 检查器还有[已知缺口](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md)。请把下面每个项目都当作实验品。

## 目录

- [这份清单有什么不同](#这份清单有什么不同)
- [Blood 是什么](#blood-是什么)
- [从这里开始](#从这里开始)
- [现在值得关注](#现在值得关注)
- [官方（Anomaly）](#官方anomaly) (20)
- [学习](#学习) (6)
- [编辑器与 IDE](#编辑器与-ide) (4)
- [开发者工具](#开发者工具) (28)
- [库](#库) (49)
- [数据库与存储](#数据库与存储) (4)
- [网络与基础设施](#网络与基础设施) (6)
- [桌面应用](#桌面应用) (24)
- [移动应用](#移动应用) (4)
- [Web 应用与浏览器](#web-应用与浏览器) (6)
- [游戏、图形与媒体](#游戏图形与媒体) (19)
- [AI 与 agent](#ai-与-agent) (20)
- [基准测试与性能](#基准测试与性能) (3)
- [打包与分发](#打包与分发) (6)
- [社区与追踪器](#社区与追踪器) (8)
- [其他 awesome 清单](#其他-awesome-清单) (7)
- [本周新增](#本周新增)
- [生态脉搏](#生态脉搏)
- [参与贡献](#参与贡献)
- [备注](#备注)

## 这份清单有什么不同

- **人工挑选，不是抓取** —— 每一条都先读过再收录，不堆砌自动采集的数据。
- **经过验证** —— 每条都有真实的 Blood 代码、可访问的链接和许可证；每次 push 都由 CI 复查全部链接。
- **多语言同步** —— 英语、越南语、中文、日语、韩语、西班牙语、葡萄牙语、俄语逐条对齐。
- **持续更新** —— 生态数据表和“本周新增”列表由脚本从 blood-watch 数据自动生成。

## Blood 是什么

Blood 是 [Anomaly](https://anoma.ly) 推出的通用编程语言，编译到原生代码和 WebAssembly：编译期 ownership 检查保证内存安全，**没有垃圾回收器**；有 **typed effects**，测试可替换服务；增量的检查和测试；编译期 **`@derive`** 生成代码；并自带原生 UI、SQL、HTTP、JSON 等库。2026 年 12 月开源，两周内超过 14,000 星。

## 从这里开始

```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &&
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"

blood new hello && cd hello
blood test
blood run
```

然后阅读[指南](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md)，运行 `blood guide` 和 `blood guide std`，并配置[编辑器](https://github.com/anomalyco/blood/blob/dev/editors/README.md)。用编码 agent？先把 [skills/blood/SKILL.md](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) 或 [blood-lang.org/llms.txt](https://blood-lang.org/llms.txt) 交给它。

## 现在值得关注

星数是动态徽章，不会过期。

| Project | | Stars |
| --- | --- | --- |
| [anomalyco/blood](https://github.com/anomalyco/blood) | 编译器、标准库与第一方包 | ![stars](https://img.shields.io/github/stars/anomalyco/blood?style=flat-square&color=dc1f3a) |
| [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | 用 Blood 从零写的 headless 浏览器 | ![stars](https://img.shields.io/github/stars/context-dot-dev/blood-browser?style=flat-square&color=dc1f3a) |
| [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | code-first 的电影工作室 | ![stars](https://img.shields.io/github/stars/anomalyco/bloodshot?style=flat-square&color=dc1f3a) |
| [erkamyaman/blood-native](https://github.com/erkamyaman/blood-native) | 用 Expo 写原生 iOS/Android 应用 | ![stars](https://img.shields.io/github/stars/erkamyaman/blood-native?style=flat-square&color=dc1f3a) |
| [cyriltovena/leech](https://github.com/cyriltovena/leech) | 基于 Metal 的原生 macOS 磁盘浏览器 | ![stars](https://img.shields.io/github/stars/cyriltovena/leech?style=flat-square&color=dc1f3a) |
| [orhun/batatui](https://github.com/orhun/batatui) | 为 Blood 重写的 Ratatui | ![stars](https://img.shields.io/github/stars/orhun/batatui?style=flat-square&color=dc1f3a) |
| [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) | 面向 agent 的版本化、可分支数据存储 | ![stars](https://img.shields.io/github/stars/0xkernveil/BloodDB?style=flat-square&color=dc1f3a) |
| [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) | 零依赖训练并运行 GPT | ![stars](https://img.shields.io/github/stars/vixhal-baraiya/microgpt-blood?style=flat-square&color=dc1f3a) |

## 官方（Anomaly）

- [Blood](https://github.com/anomalyco/blood) - 语言本体：编译器、标准库、第一方包和应用。MIT。 · ★ 35.7k · MIT
- [blood-lang.org](https://blood-lang.org) - 官方网站：安装、对比 ripgrep/jq/Zig 的基准测试，以及项目宣言。
- [Guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) - 官方指南：语法、ownership、effect、service 与包。 · ★ 35.7k · MIT
- [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) - 随编译器一起提供的小型可运行程序。 · ★ 35.7k · MIT
- [blood guide](https://github.com/anomalyco/blood/blob/dev/compiler/README.md) - 内置于 CLI：`blood guide` 讲语言，`blood guide std` 讲标准库。 · ★ 35.7k · MIT
- [Skills for coding agents](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) - 面向编码 agent 的说明（含参考资料），维护者给自己 agent 用的就是它。 · ★ 35.7k · MIT
- [llms.txt](https://blood-lang.org/llms.txt) - 给 LLM 的单文件入门：安装、编辑器、已校验示例。
- [Changelog](https://blood-lang.org/changelog) - 发布说明；语言在版本间仍会破坏兼容（pre-alpha）。
- [Releases](https://github.com/anomalyco/blood/releases) - 预编译编译器：macOS（Apple Silicon）、Linux x86-64/arm64、Windows（实验性）。 · ★ 35.7k · MIT
- [Windows bootstrap guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md) - 实验性 Windows 工具链是怎么搭起来的。 · ★ 35.7k · MIT
- [bloodshot](https://github.com/anomalyco/bloodshot) - 用 Blood 写的 code-first 电影工作室。 · ★ 9.1k · MIT
- [blood-watch](https://github.com/anomalyco/blood-watch) - 追踪公开的 Blood 仓库：数量、diff、图表、CSV/JSON 下载。用 Blood 编写。 · ★ 52 · MIT
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - 可复现、零 unsafe 的基准测试，对手是 Rust、C、C++、Go、Zig 与 Rattle。 · ★ 55 · MIT
- [thorn](https://github.com/anomalyco/thorn) - 用 JavaScript 写 recipe 的包管理器与构建系统，本体用 Blood 编写。 · ★ 180 · NOASSERTION
- [thorn-packages](https://github.com/anomalyco/thorn-packages) - thorn 的默认包仓库。 · ★ 7 · NOASSERTION
- [casket](https://github.com/anomalyco/casket) - Linux 与 macOS 上的原生构建隔离，用 Blood 编写。 · ★ 19 · NOASSERTION
- [bpack](https://github.com/anomalyco/bpack) - 用 Blood 直接从 Dockerfile 构建 Linux OCI 镜像，不需要 Docker 或守护进程。 · ★ 36 · MIT
- [tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Blood 的 Tree-sitter 语法（编辑器工具的生成解析器镜像）。 · ★ 17 · MIT
- [blood-textmate](https://github.com/anomalyco/blood-textmate) - VS Code 与 Sublime 包使用的 TextMate 语法（source.blood）。 · ★ 8 · MIT
- [homebrew-tap](https://github.com/anomalyco/homebrew-tap) - 在 macOS 上安装 Blood 的 Homebrew tap。 · ★ 19 · NOASSERTION

**[⬆ 返回目录](#目录)**

## 学习

- [bloodlings](https://github.com/mcncl/bloodlings) - 通过修好一个个小坏程序来系统学这门语言。 · ★ 8 · MIT
- [bloodbath](https://github.com/akshat-OwO/bloodbath) - Rustlings 风格的 Blood 互动练习。 · ★ 5 · MIT
- [blood-by-example](https://github.com/Auhely/blood-by-example) - 可运行的示例、测试与练习，英语和西班牙语双语。 · ★ 9 · MIT
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - 为 TypeScript 与 Rust 开发者写的示例程序。 · ★ 7 · MIT
- [paint2blood](https://github.com/haalp/paint2blood) - 把 Python、Go、TypeScript、Rust 代码逐函数移植到 Blood，并逐个校验与跑分。 · ★ 28 · MIT
- [blood-anything](https://github.com/QromaDigital/blood-anything) - 把 TypeScript、Python、Java、Kotlin 或 C 一块块移植到 Blood，并与原版对照验证。 · ★ 7 · MIT

**[⬆ 返回目录](#目录)**

## 编辑器与 IDE

- [Editor setup (official)](https://github.com/anomalyco/blood/blob/dev/editors/README.md) - 为 VS Code/Cursor/Windsurf/VSCodium、Zed、Neovim 与 Sublime Text 提供高亮与配置。 · ★ 35.7k · MIT
- [snav](https://github.com/m7b-io/snav) - Blood 项目的交互式符号查找器。 · ★ 12 · MIT
- [bliggity](https://github.com/Den1zzDev/bliggity) - ziggity 的非官方重写：为零 subprocess 的 Git 读取提供 Blood 工具。 · ★ 16 · GPL-2.0
- [ichr](https://github.com/Robby56962354/ichr) - 适用于 Windows 和 Linux 的小型 Blood 代码编辑器。 · ★ 3 · MIT

**[⬆ 返回目录](#目录)**

## 开发者工具

- [bloodfetch](https://github.com/mortezaom/bloodfetch) - 面向 Windows、Linux、macOS 的极简系统信息工具。 · ★ 10 · MIT
- [blood-bank](https://github.com/arxhr007/blood-bank) - 把 ls、head、awk 等常用命令行工具用 Blood 重写，支持 Linux 和 Windows。 · ★ 37 · MIT
- [coagula](https://github.com/Siyfion/coagula) - 一个二进制里的 API 工作台：curl 风格 CLI、桌面 GUI、TUI、负载/竞态/diff 测试，以及一个 MCP server。 · ★ 8 · MIT
- [bloodpack](https://github.com/ananjaemin/bloodpack) - 纯 Blood 写的独立 React Native bundler：2.4 MB 二进制，作者称比 Metro 快 31-114 倍。 · ★ 7 · MIT
- [bloodwright](https://github.com/Thimorrow/bloodwright) - 用 Blood 写的实验性浏览器自动化，面向 AI agent 与测试套件：原生 Chromium、Firefox、WebKit 驱动，兼容部分 Playwright。 · ★ 93 · Apache-2.0
- [native-kit](https://github.com/danielwh2/native-kit) - 零干扰的原生 macOS 后台 browser-use、内嵌 WebKit 与 Apple Silicon 硬件媒体，用 Blood 编写。
- [firecrawl-blood](https://github.com/kllymx/firecrawl-blood) - 用 Blood 重建的 Firecrawl Local：scrape、crawl、map 与 serve。 · ★ 206 · AGPL-3.0
- [skybleed](https://github.com/ribelo/skybleed) - 纯 Blood 的 CLI 与 MCP runner，跑在 argos/niri 上，内置本地 Liquid AI 模型。 · ★ 86 · MIT
- [bandage](https://github.com/anveld-dev/bandage) - 在 Blood 工作区里找出死代码、未用依赖、import 环、重复代码与纠缠函数。 · ★ 82 · MIT
- [bloodfmt](https://github.com/devalade/bloodfmt) - Blood 源码格式化工具，用 Blood 编写。 · ★ 3 · MIT
- [krew](https://github.com/crqch/krew) - Blood 语言的预处理器，用 Blood 编写。 · ★ 2 · NOASSERTION
- [blood-scanner](https://github.com/hashgraph-online/blood-scanner) - Blood 项目的静态安全扫描与信任评分。 · ★ 307 · Apache-2.0
- [pathogen](https://github.com/drj613/pathogen) - 面向 Blood 的变异测试。 · ★ 4 · MIT
- [typ0](https://github.com/galfrevn/typ0) - 目标是成为最小、最快的终端编码 agent。 · ★ 82 · Apache-2.0
- [Term1zz](https://github.com/Den1zzDev/Term1zz) - Linux 与 macOS 的终端环境管理与 dotfile 编排器，基于 batatui。 · ★ 4 · MIT
- [bpip](https://github.com/tryalan-ai/bpip) - 可直接替换 pip 的实现：单个约 3.7 MB 的二进制，作者称比 uv 快 1.5-7.1 倍。 · ★ 33 · MIT
- [uv-blood](https://github.com/wired-layer-co-labs/uv-blood) - 用 Blood 重写 uv。 · ★ 16 · NOASSERTION
- [gush](https://github.com/Grandbusta/gush) - 可直接替换 npm：沿用同一份 package-lock，从共享存储安装。 · ★ 6 · NOASSERTION
- [uq](https://github.com/kaumnen/uq) - 处理 YAML、JSON、XML、TOML 等格式的快速命令行工具。 · ★ 19 · MIT
- [bgron](https://github.com/vzkn/bgron) - 用 Blood 重写的 gron：让 JSON 可 grep，作者称快约 27 倍。 · ★ 5 · MIT
- [bh](https://github.com/maria-rcks/bh) - GitHub CLI，单个二进制，瞬间启动。 · ★ 5 · MIT
- [slice](https://github.com/Artemis-Development-Group/slice) - Android Soong 构建系统的低内存重实现。 · ★ 9 · MIT
- [BloodShell](https://github.com/Ameenz7/BloodShell) - 把文件、进程、JSON 和 CSV 当表处理的 Linux shell，单个约 1 MB 二进制。 · ★ 0 · MIT
- [blood-anything](https://github.com/nazeeh111/blood-anything) - 把 Python/JS/TS/Rust/Go/C/C++/Ruby/Bash 的热点路径转译为 Blood，带 CLI 和 MCP 服务器。 · ★ 41 · MIT
- [BloodKit (z99wE)](https://github.com/z99wE/BloodKit) - CLI 和 GitHub Action，将 Blood 打包为带 JS/TS 绑定和 ABI 检查的 WebAssembly npm 模块。
- [blood-craft-anything](https://github.com/forgoneops/blood-craft-anything) - 纯 Blood 逆向工程工具包：反汇编、反编译、YARA/SARIF/SBOM、浏览器和 MCP 集于一个二进制。 · ★ 214 · Apache-2.0
- [blood-anything (lw-xiong)](https://github.com/lw-xiong/blood-anything) - 将代码移植到 Blood，带验证录制、fuzzing、变异测试、基准测试和 MCP。 · ★ 28 · MIT
- [cadaver](https://github.com/Archee-Studio/cadaver) - Headless CAD CLI for agents that reads, edits, converts and renders DWG and DXF files. · ★ 4 · MPL-2.0

**[⬆ 返回目录](#目录)**

## 库

- [bloodcn](https://github.com/dazacode/bloodcn) - Blood 版 shadcn/ui：61 个原生无障碍 UI 组件、8 套明暗主题、零分配帧。 · ★ 23 · MIT
- [blood-ui](https://github.com/withden/blood-ui) - Blood 的复制粘贴式 UI 组件，带可供编码代理使用的注册表。 · ★ 23 · MIT
- [zrowui](https://github.com/StringNick/zrowui) - 用 Blood 编写的原生 UI 框架，支持 macOS、Windows、Linux、iOS、Android 和 Web。 · ★ 35 · MIT
- [serumui](https://github.com/rishabhx29/serumui) - Blood 的复制粘贴式 UI 组件库与注册表。 · ★ 69 · MIT
- [v8-blood](https://github.com/yvescomputer/v8-blood) - 用 Blood 重写的 V8：带解释器、优化编译器与原生正则的 JavaScript 引擎。 · ★ 131 · BSD-3-Clause
- [BloodJS](https://github.com/aperturerobotics/BloodJS) - 用 Blood 编写的 JavaScript 引擎。
- [BloodJS (s4wave)](https://github.com/s4wave/BloodJS) - 用 Blood 编写的 JavaScript 引擎。 · ★ 51 · NOASSERTION
- [BloodHeroUI](https://github.com/Porabuild/BloodHeroUI) - 构建在 Blood 自带 pkg/ui 之上的 HeroUI v3 设计系统。
- [batatui](https://github.com/orhun/batatui) - Blood 的终端 UI 库 —— Ratatui 的重写。 · ★ 137 · MIT
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Web 框架：写一次 API，得到服务器、OpenAPI、MCP server 与鉴权。 · ★ 26 · MIT
- [blust](https://github.com/amragaey/blust) - Blood 的小型 Web 框架：路由、中间件，以及 auth/JWT/session/TLS 插件。 · ★ 24 · MIT
- [blood-oath](https://github.com/baronunread/blood-oath) - Blood 应用的账号与登录。 · ★ 43 · MIT
- [spatter](https://github.com/rvcas/spatter) - Drizzle 风格的 类型安全 SQL 查询构建器。 · ★ 13 · MIT
- [hemocharts](https://github.com/fcaravaca/hemocharts) - 零依赖核心的数据可视化：35 种图表，支持空间与流式布局。 · ★ 12 · MIT
- [bloodspark](https://github.com/gl00mt1t4n/bloodspark) - 用 Blood 编写的张量、自动求导和神经网络库。 · ★ 76 · MIT
- [artery](https://github.com/matthewp/artery) - 用 Blood 写 Cloudflare Workers。 · ★ 50 · MIT
- [blade](https://github.com/ryuzcorp/blade) - Actor 持久执行：用 Blood 写的 Durable Objects 运行时。 · ★ 40 · Apache-2.0
- [capnp-blood](https://github.com/Hebilicious/capnp-blood) - Cap'n Proto 的线格式、分帧与 level-1 RPC 运行时。 · ★ 3 · MIT
- [restate-sdk-blood](https://github.com/MohamedBassem/restate-sdk-blood) - Blood 的 Restate SDK，构建在共享 SDK 核心之上。 · ★ 3 · MIT
- [s2-sdk-blood](https://github.com/s2-streamstore/s2-sdk-blood) - 持久流 API S2 的 Blood SDK。 · ★ 4 · MIT
- [blood-aws](https://github.com/guizmaii-opensource/blood-aws) - 非官方 AWS SDK for Blood，由 AWS 的 Smithy 模型生成。 · ★ 18 · Apache-2.0
- [discord.blood](https://github.com/infinitytmbots/discord.blood) - Discord 机器人库：斜杠命令、组件、带类型的事件。 · ★ 26 · MIT
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - Blood 的 MongoDB 客户端。 · ★ 13 · MIT
- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - 把数字、字节大小、时长与时间变成可读文本。 · ★ 7 · MIT
- [slaughterhouse](https://github.com/oorestisime/slaughterhouse) - 原生 ClickHouse 客户端 —— 不走 HTTP，不用 C。 · ★ 8 · MIT
- [btorrent](https://github.com/nexxeln/btorrent) - 用 Blood 写的 BitTorrent 库。 · ★ 75 · MIT
- [blood-supercluster](https://github.com/y0u-0/blood-supercluster) - 用 Blood 重写的 Supercluster：同样的地图聚合，加载更快。 · ★ 24 · MIT
- [blood-pdf](https://github.com/luisfelipeluis49/blood-pdf) - 不靠浏览器把 HTML 和 CSS 转成 PDF：单个约 1/3 MB 的 WebAssembly 文件。 · ★ 20 · MIT
- [bloodpdf](https://github.com/ilyasakin/bloodpdf) - 用 Blood 写的 HTML5/CSS3 到 PDF 1.7 引擎，编译为无宿主导入的 Wasm。 · ★ 285 · MIT
- [blood-html](https://github.com/jamesward/blood-html) - Blood 的 HTML 库：像浏览器那样读取文本与引用，模板在编译期检查。 · ★ 14 · MIT
- [bsoup](https://github.com/dallas-ng/bsoup) - Blood 的 Beautiful Soup：解析、搜索、修改坏 HTML，也支持 XML feed。 · ★ 6 · MIT
- [sangue-xml](https://github.com/dodyg/sangue-xml) - 符合规范的 XML 1.0 解析器和写入器，支持命名空间。 · ★ 0 · MIT
- [blood-kernels](https://github.com/atbender/blood-kernels) - 从 Blood 生成 PTX 并启动 NVIDIA GPU kernel（在 DGX Spark 上测试过）。 · ★ 7 · MIT
- [bgpu](https://github.com/Joseluk/bgpu) - 跨平台、安全、纯 Blood 的图形 API。 · ★ 89 · MIT
- [blood-glass](https://github.com/cmdr-chara/blood-glass) - 从零绘制的 Liquid Glass，附 macOS 风格控件画廊；跑在 Metal 上。 · ★ 6 · MIT
- [macml-blood](https://github.com/pottekkat/macml-blood) - Apple 端侧 Vision、Speech、Natural Language、Translation 与 Foundation Models 的 Blood 封装。 · ★ 5 · MIT
- [stark-blood](https://github.com/starkwm/stark-blood) - macOS 系统服务的 Blood 库。 · ★ 3 · BSD-3-Clause
- [vitals](https://github.com/cabrinha/vitals) - 完整的 OpenTelemetry（trace、metric、log），走 OTLP/HTTP。 · ★ 4 · MIT
- [vercel-labs/blood-xxh3](https://github.com/vercel-labs/blood-xxh3) - 纯 Blood 的 XXH3 非加密哈希（64 位与 128 位）。 · ★ 6 · NOASSERTION
- [lukeed/image](https://github.com/lukeed/image) - 在 WebAssembly 里解码、缩放、编码图片，供浏览器与边缘运行时使用。 · ★ 6 · MIT
- [lukeed/blake3](https://github.com/lukeed/blake3) - WebAssembly 里的快速 BLAKE3 哈希，供浏览器与边缘运行时使用。 · ★ 6 · MIT
- [blood-hyperloglog](https://github.com/seiflotfy/blood-hyperloglog) - HyperLogLog 草图，移植自 axiomhq/hyperloglog。 · ★ 3 · NOASSERTION
- [blu](https://github.com/cortesi/blu) - 可嵌入的 Luau 运行时：类型检查、字节码编译、VM 与 WebAssembly 构建。 · ★ 9 · MIT
- [oplusplus](https://github.com/lutvzn/oplusplus) - O++：用 Blood 写的 Lua 5.5 解释器，可从 Blood、C 及任何有 C FFI 的语言嵌入。
- [bloody-tsc](https://github.com/smolcars/bloody-tsc) - 把 TypeScript 7 编译器实验性移植到 Blood。 · ★ 10 · MIT
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - 用 Blood 写的 TSX/JSX React Compiler。 · ★ 5 · MIT
- [stlaplus](https://github.com/vjeux/stlaplus) - sTLA+：把 TLA+ 工具（SANY、TLC、PlusCal、TLA2TeX）从 Java 逐行移植到 Blood。 · ★ 87 · MIT
- [telos](https://github.com/just-be-dev/telos) - 一门带 effect 的小语言，用 Blood 实现。 · ★ 8 · MIT
- [php-blood](https://github.com/artisan-build/php-blood) - 在 Blood 里复刻 PHP 8.5 行为的实验，连怪癖一起复刻。 · ★ 15 · MIT

**[⬆ 返回目录](#目录)**

## 数据库与存储

- [blood-mssql](https://github.com/culpritsql/blood-mssql) - 基于 TDS 8.0 的 SQL Server 驱动程序，支持流式查询和大容量复制。 · ★ 8 · MIT
- [BloodDB](https://github.com/0xkernveil/BloodDB) - 为本地数据与 agent 记忆做的 Git：单文件版本化数据库，支持分支与三方合并。 · ★ 167 · MIT
- [pulse](https://github.com/SnaetWarre/pulse) - 兼容 Redis 的内存存储，用 Blood 编写。 · ★ 20 · MIT
- [iceblood](https://github.com/nicosuave/iceblood) - 原生 Iceberg 的 OLAP 引擎，兼容 DuckDB 的 SQL 方言。 · ★ 56 · MIT

**[⬆ 返回目录](#目录)**

## 网络与基础设施

- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - 用短码在两台电脑间传文件。端到端加密，无需账号。 · ★ 65 · MIT
- [BloodSocket](https://github.com/Maraco91/BloodSocket) - 兼容 Pusher 的 WebSocket 服务器，适用于 Laravel 和其他后端，用 Blood 编写。 · ★ 78 · MIT
- [bloodana](https://github.com/grotadmorv/bloodana) - 自托管指标仪表盘、PromQL 和告警，单一二进制，灵感来自 Grafana。 · ★ 107 · MIT
- [bloodykernel](https://github.com/Ataraxy-Labs/bloodykernel) - 面向云端 AI 代理的 Linux 兼容内核，用 Blood 从零编写。 · ★ 108 · MIT
- [bloodbond](https://github.com/irlserver/bloodbond) - 用 Blood 写的 SRTLA bonding 发送端：可直接替换 srtla_send。 · ★ 4 · MIT
- [devour](https://github.com/fahmiirsyadk/devour) - 日志、trace、metric 与 uptime 检查合于一个小程序。 · ★ 31 · MIT

**[⬆ 返回目录](#目录)**

## 桌面应用

- [BloodLoss](https://github.com/LevitateOS/bloodloss) - BloodLoss 的工具与桌面外观：一个由你自己的 AI agent 维护的 Linux 发行版，root 分区 A/B 可回滚。Apache-2.0。 · ★ 4 · Apache-2.0
- [bloodtrail](https://github.com/YAN-XBT/bloodtrail) - 适用于 Windows 和 Mac 的系统清理与隐私监控工具：垃圾、启动项、内存/CPU、网络和麦克风访问。 · ★ 101 · MIT
- [Hemopod](https://github.com/shivamnarkar47/hemopod) - 查看 Docker 容器、启停 engine 而不必打开 Docker Desktop 窗口：用 Blood 写的原生 Windows 应用。 · ★ 1 · MIT
- [bloodtype](https://github.com/leyscore/bloodtype) - 按住任意键说话即成文字：面向 Mac、Windows、Linux 的本地听写。 · ★ 3 · Apache-2.0
- [blooddesk](https://github.com/Dafenxz0/blooddesk) - 用 Blood 重做的 AnyDesk/RustDesk：1.2 MB 二进制、5.4 MiB 内存、dirty-tile 编解码、自建 relay 和 60 FPS 浏览器查看器。 · ★ 1.1k · MIT
- [Vein](https://github.com/AidenGeunGeun/Vein) - 原生 macOS 语音转文字应用，跑在 Metal 与 Neural Engine 上：55 分钟的课程约 11 秒出稿，数据不离开本机。 · ★ 123 · MIT
- [whisper.blood](https://github.com/Heman10x-NGU/whisper.blood) - 用 Blood 和 Metal 为 Apple Silicon 打造的 Whisper 语音转文字引擎：403 KB 二进制，批量解码。 · ★ 298 · MIT
- [Bloodcast](https://github.com/ChloeVPin/Bloodcast) - 用 Blood 写的小型 macOS 启动器，带原生 Liquid Glass。 · ★ 158 · MIT
- [bloodstone](https://github.com/TPAteeq/bloodstone) - 用 Blood 编写的 Obsidian 仓库原生 macOS 应用；Bloodsidian 的移植版。 · ★ 35 · MIT
- [Backplane-eCAD](https://github.com/BackplaneWorks/Backplane-eCAD) - 用 Blood 编写的板卡与原理图 ECAD 引擎，带原生 GPUI 编辑器，兼容 KiCad 文件。 · ★ 101 · GPL-3.0
- [leech](https://github.com/cyriltovena/leech) - 用 Blood 与 Metal 构建的原生 macOS 磁盘浏览器：找大文件、查看 worktree。 · ★ 570 · MIT
- [clot](https://github.com/isthisben/clot) - 350 KB 的原生 macOS 录屏工具，附带 MCP server。 · ★ 169 · MIT
- [sap](https://github.com/rtzll/sap) - 面向 Apple Silicon 的轻量 Git worktree，APFS 上写时复制共享文件。 · ★ 77 · MIT
- [hemopty](https://github.com/nathbns/hemopty) - 面向 macOS 与 Linux 的快速终端。 · ★ 18 · MIT
- [blood-launcher](https://github.com/davidpdrsn/blood-launcher) - macOS 的键盘启动器。 · ★ 10 · NOASSERTION
- [blooddisk](https://github.com/TibixDev/blooddisk) - Linux 原生磁盘占用分析器，带交互式矩形树图。 · ★ 8 · NOASSERTION
- [blodo](https://github.com/sogik/blodo) - 用 Blood 编写的快速原生 Linux 文件管理器。 · ★ 45 · MIT
- [bloodwork](https://github.com/needle-tools/bloodwork) - 把项目显示成活细胞的原生 Mac 应用。 · ★ 29 · MIT
- [clottr](https://github.com/maria-rcks/clottr) - 小巧快速的 Mac 截图工具。 · ★ 8 · MIT
- [Murmur](https://github.com/mattmartinez/Murmur) - Hyprland 的后台听写。 · ★ 25 · MIT
- [vial](https://github.com/bentsignal/vial) - 剪辑与录制你的游戏：小、原生。 · ★ 15 · MIT
- [alexeira/bloodcast](https://github.com/alexeira/bloodcast) - 适用于 macOS 和 Windows 的原生屏幕录制工具，可自动移动镜头，用 Blood 编写。 · ★ 25 · MIT
- [blood-note](https://github.com/andcross-studio/blood-note) - 排版器：输入带样式的文本与宽度，输出每一行及每段文字的位置。
- [evoshell](https://github.com/sebday/evoshell) - 一套 Blood 与 Hyprland 的 Arch 桌面配置。 · ★ 5 · NOASSERTION

**[⬆ 返回目录](#目录)**

## 移动应用

- [venule](https://github.com/samar-58/venule) - 用 Blood 写一次，iPhone 和 Android 都能跑。 · ★ 43 · MIT
- [blood-native](https://github.com/erkamyaman/blood-native) - 用 Blood + Expo 写 iOS 与 Android 应用；真实原生视图，作者称比 React Native 快最多 13 倍。 · ★ 799 · MIT
- [vein](https://github.com/atresnjo/vein) - 像 React Native，但为 Blood 而生：iPhone 与 Mac 上真实的 UIKit 与 AppKit 视图。 · ★ 20 · MIT
- [bone-native](https://github.com/tuancookiez-hub/bone-native) - 纯 Blood 的 iPhone 与 Android 应用：没有 Swift、Java、Kotlin 或 JavaScript 文件。 · ★ 116 · MIT

**[⬆ 返回目录](#目录)**

## Web 应用与浏览器

- [blood-code](https://github.com/decocereus/blood-code) - T3 Code 的自定义前端，用 Blood 编写并编译到 WebAssembly。 · ★ 44 · MIT
- [blood-browser](https://github.com/context-dot-dev/blood-browser) - 用 Blood 从零写的 headless 浏览器：HTML、Markdown、截图，以及一个文件里兼容 Playwright/Puppeteer/Selenium/MCP。 · ★ 6.3k · MIT
- [Hemoglobin](https://github.com/G-man3207/Hemoglobin) - 用 Blood 从零构建的网页浏览器，同时面向人和 AI agent。 · ★ 264 · GPL-3.0
- [blood-browser-stealth](https://github.com/undetectedlabs/blood-browser-stealth) - Blood Browser 的分支，在 TLS/HTTP2/指纹层伪装成 Chrome 159，可通过 CDP 接 Playwright/Puppeteer。 · ★ 23 · MIT
- [consolelabs/leech](https://github.com/consolelabs/leech) - 住在浏览器标签页里的小 AI agent；任务中途刷新，它还能接着做。 · ★ 14 · MIT
- [Marrow Browser](https://github.com/New1Direction/marrow) - A headless browser engine written in Blood and C11 for AI agents, with native JavaScript execution, rendering, encrypted profiles, Playwright and MCP support. · ★ 4 · Apache-2.0

**[⬆ 返回目录](#目录)**

## 游戏、图形与媒体

- [bloodtv](https://github.com/isbkch/bloodtv) - 不到 5 MB 的免费 IPTV 播放器，支持 Apple Silicon Mac 与 Android TV：M3U、Xtream Codes 和节目单。 · ★ 24 · NOASSERTION
- [koma](https://github.com/nichochar/koma) - 面向 agent 的 Mac 修图工具：让 agent 裁完整场拍摄、对比草稿、保留原图。 · ★ 10 · MIT
- [marrow](https://github.com/MarrowMC/marrow) - 用 Blood 写的独立 Minecraft mod 加载器：启动快、支持 live reload、内置无头测试。 · ★ 81 · MIT
- [bbox3d](https://github.com/Joseluk/bbox3d) - 用 Blood 写的 3D 物理引擎，不用 FFI。 · ★ 92 · MIT
- [bones-games-engine](https://github.com/spacemandev-git/bones-games-engine) - AI 原生的游戏引擎：同一份源码跑原生与 WebGPU。 · ★ 77 · MIT
- [fletch](https://github.com/jonathanperis/fletch) - 原生 2D/3D 游戏与图形引擎，零 FFI 核心，覆盖 7 个目标平台。 · ★ 25 · MIT
- [retina](https://github.com/BenGFly/retina) - 为做电影的 AI agent 打造的 GPU 路径追踪器。 · ★ 120 · MIT
- [blender-blood](https://github.com/codejunkie99/blender-blood) - 零 unsafe、受 Blender 启发的 3D 套件：BMesh、雕刻、烟雾/流体、着色器。 · ★ 8 · NOASSERTION
- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - 用代码生成视频：SVG、字幕、素材、声音、着色器与 3D。 · ★ 49 · MIT
- [meshframe](https://github.com/tripplyons/meshframe) - 面向 agent 的视频编辑器，附带 skill。 · ★ 6 · MIT
- [bloom](https://github.com/R44VC0RP/bloom) - 用 Blood 重写 DOOM 共享版：34 KB 的 WebAssembly 引擎，可在 X 帖子里直接玩。 · ★ 9 · GPL-2.0
- [BOOM](https://github.com/dynodevv/BOOM) - 用 Blood 从零重写 DOOM。 · ★ 5 · GPL-2.0
- [blood-patch-six](https://github.com/zhabinskiy/blood-patch-six) - 一个小游戏原型。 · ★ 15 · MIT
- [blood2D](https://github.com/sapatevaibhav/blood2D) - Blood 的 2D 游戏框架。 · ★ 8 · MIT
- [bp](https://github.com/baenv/bp) - 游戏的 2D 刚体物理：同样输入、同样比特，原生与浏览器通用。 · ★ 5 · MIT
- [torrential](https://github.com/nexxeln/torrential) - 找电影和剧集，边下边看。 · ★ 204 · MIT
- [bloodtorrent](https://github.com/Illyism/bloodtorrent) - 原生 BitTorrent 客户端、即时串流与 CastV2 电视播放器。 · ★ 31 · MIT
- [bloodstream](https://github.com/erik-kroon/bloodstream) - 原生 Mac 应用：找到电影，按下播放，边下边看。 · ★ 78 · MIT
- [3Bloodicom](https://github.com/threebdev/3Bloodicom) - 用 Blood 编写的快速 DICOM 库和查看器，支持 X 光、CT 和 MRI（不用于诊断）。 · ★ 24 · MIT

**[⬆ 返回目录](#目录)**

## AI 与 agent

- [bloodfrost](https://github.com/getbloodfrost/bloodfrost) - 单二进制的 OpenAI 兼容 LLM 网关：SSE 流式、故障转移、虚拟密钥、预算和管理后台。 · ★ 8 · Apache-2.0
- [qwen4-blood-spark](https://github.com/jayleaton/qwen4-blood-spark) - 在 NVIDIA DGX Spark 上跑 Qwen4-35B-A3B EXL3 的原生 CUDA 推理引擎，用 Blood 写成。 · ★ 7 · Apache-2.0
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - 训练与推理 GPT 的最精简方式，纯 Blood、零依赖。 · ★ 150 · MIT
- [llama.blood](https://github.com/Heman10x-NGU/llama.blood) - 用 Blood 重建的 llama.cpp，带 Apple Metal 与 NVIDIA CUDA 后端；作者称 shared-prefix 快最多 3.9 倍。 · ★ 350 · MIT
- [chat-title](https://github.com/letstri/chat-title) - 用首条消息给对话命名的小模型：跑在 CPU，无依赖。 · ★ 13 · MIT
- [bigatoken](https://github.com/bhavnicksm/bigatoken) - 快速的字节级 BPE 分词器，由 GigaToken 改写而来。 · ★ 3 · MIT
- [tusk](https://github.com/ljt019/tusk) - 面向 SystemOne 决策模型家族的推理引擎。 · ★ 4 · MIT
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - 用 Blood 写的 Model Context Protocol 服务器。 · ★ 22 · MIT
- [jamesward/blood-mcp](https://github.com/jamesward/blood-mcp) - 另一个用 Blood 写的 MCP server，旁边还带 Blood 测试工具。 · ★ 9 · Apache-2.0
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - 让 AI agent 在后台操作你 Mac 上的应用：MCP server、CLI、C 库与 Blood 包。 · ★ 51 · MIT
- [dracula](https://github.com/danieljvdm/dracula) - 可恢复运行的 agent 引擎：带类型的工具、审批闸门与 SQLite 恢复。 · ★ 33 · MIT
- [bloodgraph](https://github.com/oieduardorabelo/bloodgraph) - 崩溃后仍存活的持久工作流：受 LangGraph 启发的带类型图运行时。 · ★ 8 · MIT
- [bullpen](https://github.com/jacobabahn/bullpen) - 一个协调 agent 和它的 worker，各占一个面板。 · ★ 11 · NOASSERTION
- [oh-my-blood](https://github.com/G-man3207/oh-my-blood) - 最小化的终端 AI 编码 agent。 · ★ 10 · MIT
- [omb](https://github.com/ericjuta/omb) - 终端编码 agent oh-my-pi 的 Blood 重写版（进行中）。 · ★ 17 · MIT
- [bloodborne](https://github.com/sxnzs/bloodborne) - Pi 编码 agent 的 fork，用 Blood 编写。 · ★ 27 · MIT
- [Tarot-Mcp-Blood](https://github.com/Traves-Theberge/Tarot-Mcp-Blood) - 做塔罗牌解读的 MCP server。 · ★ 3 · MIT
- [necronomicon](https://github.com/sxnzs/necronomicon) - 按 GitHub 热度给 Blood 项目排名的实时追踪器。 · ★ 7 · MIT
- [blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - 面向 Blood 智能体的结构化提取库：按模式校验模型返回的 JSON，并带着确切的校验错误重试。 · ★ 3 · MIT
- [hermes-agent-blood](https://github.com/duozokker/hermes-agent-blood) - Hermes Agent 的非官方 Blood 重写版，单一原生二进制（进行中）。 · ★ 65 · NOASSERTION

**[⬆ 返回目录](#目录)**

## 基准测试与性能

- [flex](https://github.com/AZGDO/flex) - 静态 x86-64 ELF64/PE32+ 反编译器，对标 IDA Pro 做过基准测试。 · ★ 100 · NOASSERTION
- [related_post_gen](https://github.com/zupat/related_post_gen) - 数据处理基准测试，多种语言实现，其中包含 Blood。 · ★ 502 · MIT
- [easyracer](https://github.com/jamesward/easyracer) - 用来比较各语言与框架如何处理结构化并发的一系列关卡。 · ★ 301 · Apache-2.0

**[⬆ 返回目录](#目录)**

## 打包与分发

- [BloodKit](https://github.com/luizsdev/BloodKit) - 给 Blood 开发者的 50 个开源项目：46 个 Node.js、Python、C 原生包、三个 Swift 库和一个手势模拟器。 · ★ 23 · MIT
- [bloodbank](https://github.com/consolelabs/bloodbank) - Blood 包目录：每个包在收录前都经过安装与类型检查。 · ★ 5 · MIT
- [blood-nix](https://github.com/grisetio/blood-nix) - Blood 的 Nix 包、模块、模板与封闭式构建器。 · ★ 41 · MIT
- [blood.nix](https://github.com/sakompella/blood.nix) - Blood 的 Nix flake 打包，附 `buildBloodPackage`。 · ★ 5 · MIT
- [packages.blood](https://github.com/infinitytmbots/packages.blood) - 为 Blood 项目提供免费的 bloodpkgs.org 子域名。 · ★ 24 · MIT
- [blood-contrib](https://github.com/yuseferi/blood-contrib) - Blood 的社区包合集，欢迎 pull request。 · ★ 9 · MIT

**[⬆ 返回目录](#目录)**

## 社区与追踪器

- [Made with Blood](https://madewithblood.com) - 按类型（cli、terminal、graphics、web、audio）分类的 Blood 项目索引，新作品上线即更新。
- [Discord](https://discord.gg/blood-lang) - Blood 官方 Discord。
- [blood-watch site](https://blood-watch.kit-langton.workers.dev) - 实时面板：仓库数、Blood 行数、增长曲线、每日快照。
- [bloodpkgs.org](https://bloodpkgs.org) - Blood 包与子域名的社区站点。
- [Built with Blood](https://buildwithblood.com) - 社区画廊：40 个在 X 上流传的 Blood 作品，每个都附带上手数据。
- [Blood on X](https://x.com/blood_lang) - Blood 官方 X 账号 —— 大多数新的 Blood 项目都在这里首发。
- [Kit Langton on X](https://x.com/kitlangton) - 语言作者：设计笔记、性能基准和构建过程。
- [Anomaly](https://anoma.ly) - Blood 背后的公司（也是 OpenCode、SST、Rune 的东家）。

**[⬆ 返回目录](#目录)**

## 其他 awesome 清单

- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) - 最大的精选清单，带 HOL 托管的 registry 与目录质量检查。 · ★ 605 · Apache-2.0
- [neiii/awesome-blood](https://github.com/neiii/awesome-blood) - 由 projects.json 生成，带星数和每日提交图表。 · ★ 73 · CC0-1.0
- [ExtraBinoss/awesome-blood](https://github.com/ExtraBinoss/awesome-blood) - 非常大的自动汇总索引，收录用 Blood 做的应用。 · ★ 60 · CC0-1.0
- [rbobillot/awesome-blood](https://github.com/rbobillot/awesome-blood) - 协作维护的库、项目与资源清单。 · ★ 34 · CC0-1.0
- [Ucok23/awesome-blood](https://github.com/Ucok23/awesome-blood) - Blood 的资源、库、工具与故事。 · ★ 17 · NOASSERTION
- [TechDev009/awesome-blood](https://github.com/TechDev009/awesome-blood) - 精选索引与交互式目录，收录 1,300+ 个 Blood 仓库。 · ★ 27 · MIT
- [build-on-blood/awesome-blood](https://github.com/build-on-blood/awesome-blood) - 精选的 Blood 工具、库、cage、基准测试和学习资源列表。 · ★ 39 · MIT

**[⬆ 返回目录](#目录)**

## 本周新增

最近 14 天新建的公开 Blood 仓库，按星数排序，已排除上面列出的项目。

<!-- fresh:start -->
| 新仓库 | 是什么 | 星数 |
| --- | --- | --- |
| [devagrawal09/clots](https://github.com/devagrawal09/clots) | Efficient, Reactive, Native UI, Written in Blood | ![stars](https://img.shields.io/github/stars/devagrawal09/clots?style=flat-square&color=dc1f3a) |
| [ferdiunal/vein](https://github.com/ferdiunal/vein) | written in Blood, flows like a vein | ![stars](https://img.shields.io/github/stars/ferdiunal/vein?style=flat-square&color=dc1f3a) |
| [sauryagur/bloodtop](https://github.com/sauryagur/bloodtop) | Minimal Linux terminal system monitor written in Blood | ![stars](https://img.shields.io/github/stars/sauryagur/bloodtop?style=flat-square&color=dc1f3a) |
| [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) | LLM inference written in Blood | ![stars](https://img.shields.io/github/stars/Traves-Theberge/llama.blood?style=flat-square&color=dc1f3a) |
<!-- fresh:end -->

## 生态脉搏

数据来自 [blood-watch](https://github.com/anomalyco/blood-watch) —— Anomaly 用 Blood 自己写的追踪器。实时面板：[blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev)。

<!-- pulse:start -->
| 指标 | 数值 |
| --- | --- |
| 被追踪的公开仓库 | 1,362 |
| 作者/组织 | 878 |
| Blood 文件数 | 134,971 |
| Blood 代码行数 | 41,476,000 |
| 追踪器忽略的重复行 | 10,018,108 |
| 快照日期 | 2026-12-24 |
<!-- pulse:end -->

## 参与贡献

欢迎 pull request —— 请先读 CONTRIBUTING.md。标准要高：真实的 Blood 代码、可访问的链接、一行描述、不打广告。想补充项目？开 issue 或同时编辑两个 README 文件。

## 备注

- 每一条都指向公开仓库（或官方页面），收录时都检查过；CI 会复查链接。
- 描述由人工撰写。星数徽章、本周新增和生态表自动刷新。
- Blood 采用 [MIT 许可证](https://github.com/anomalyco/blood/blob/dev/LICENSE)。本清单采用 [CC0-1.0](LICENSE)。
- 既给人也给 agent 看：把这份文件交给编码 agent，它就能搭起 Blood 项目。

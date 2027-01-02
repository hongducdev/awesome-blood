<div align="center">

<img src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language" width="100%">

# Awesome Blood [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Projects](https://img.shields.io/badge/projects-214-dc1f3a?style=flat-square)](#mục-lục)
[![Blood version](https://img.shields.io/badge/Blood-0.0.x-dc1f3a?style=flat-square)](https://github.com/anomalyco/blood/releases)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/hongducdev/awesome-blood?style=flat-square)](https://github.com/hongducdev/awesome-blood/commits/main)
[![Stars](https://img.shields.io/github/stars/hongducdev/awesome-blood?style=flat-square&color=dc1f3a)](https://github.com/hongducdev/awesome-blood)

**Danh sách chọn lọc mọi thứ đáng biết trong hệ sinh thái [Blood](https://blood-lang.org)** — công cụ chính thức, tài liệu học, editor, thư viện, app, game và AI agent.

Đọc bằng: [English](README.md) · **Tiếng Việt** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

</div>

> [!WARNING]
> **Blood còn ở giai đoạn tiền-alpha rất sớm.** Ngôn ngữ thay đổi phá vỡ tương thích giữa các bản, phần mật mã chưa được kiểm toán, và ownership checker còn [lỗ hổng đã biết](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md). Hãy coi mọi project dưới đây là thử nghiệm.

## Mục lục

- [List này khác gì](#list-này-khác-gì)
- [Blood là gì](#blood-là-gì)
- [Bắt đầu từ đây](#bắt-đầu-từ-đây)
- [Đáng chú ý lúc này](#đáng-chú-ý-lúc-này)
- [Chính thức (Anomaly)](#chính-thức-anomaly) (20)
- [Học Blood](#học-blood) (6)
- [Editor và IDE](#editor-và-ide) (4)
- [Công cụ cho dev](#công-cụ-cho-dev) (28)
- [Thư viện](#thư-viện) (49)
- [Cơ sở dữ liệu và lưu trữ](#cơ-sở-dữ-liệu-và-lưu-trữ) (4)
- [Mạng và hạ tầng](#mạng-và-hạ-tầng) (6)
- [App desktop](#app-desktop) (24)
- [App mobile](#app-mobile) (4)
- [App web và trình duyệt](#app-web-và-trình-duyệt) (6)
- [Game, đồ hoạ và media](#game-đồ-hoạ-và-media) (19)
- [AI và agent](#ai-và-agent) (20)
- [Benchmark và hiệu năng](#benchmark-và-hiệu-năng) (3)
- [Đóng gói và phân phối](#đóng-gói-và-phân-phối) (6)
- [Cộng đồng và tracker](#cộng-đồng-và-tracker) (8)
- [Các list awesome khác](#các-list-awesome-khác) (7)
- [Mới trong tuần](#mới-trong-tuần)
- [Nhịp hệ sinh thái](#nhịp-hệ-sinh-thái)
- [Đóng góp](#đóng-góp)
- [Chú thích](#chú-thích)

## List này khác gì

- **Chọn tay, không crawl** — mỗi mục đều được đọc trước khi thêm; không có bãi rác gom tự động.
- **Có kiểm chứng** — mỗi mục có code Blood thật, link còn sống và có giấy phép; CI kiểm lại toàn bộ link mỗi lần push.
- **Song ngữ** — tiếng Anh và tiếng Việt khớp nhau từng mục.
- **Cập nhật liên tục** — bảng hệ sinh thái và danh sách "mới trong tuần" được sinh lại bằng script từ dữ liệu blood-watch.

## Blood là gì

Blood là ngôn ngữ lập trình đa dụng của [Anomaly](https://anoma.ly), biên dịch ra mã máy native và WebAssembly. An toàn bộ nhớ nhờ kiểm tra ownership lúc compile, **không có garbage collector**; có **typed effects** để test thay được service; **check và test tăng dần**; **`@derive`** sinh code lúc compile; và mang sẵn thư viện cho UI native, SQL, HTTP, JSON... Công khai từ tháng 12/2026 và vượt 14.000 sao trong hai tuần đầu.

## Bắt đầu từ đây

```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &&
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"

blood new hello && cd hello
blood test
blood run
```

Sau đó đọc [guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md), chạy `blood guide` và `blood guide std`, rồi cài [editor](https://github.com/anomalyco/blood/blob/dev/editors/README.md). Làm việc với coding agent? Đưa nó [skills/blood/SKILL.md](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) hoặc [blood-lang.org/llms.txt](https://blood-lang.org/llms.txt) trước.

## Đáng chú ý lúc này

Số sao là badge động nên không bị cũ.

| Project | | Stars |
| --- | --- | --- |
| [anomalyco/blood](https://github.com/anomalyco/blood) | compiler, std và các package first-party | ![stars](https://img.shields.io/github/stars/anomalyco/blood?style=flat-square&color=dc1f3a) |
| [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | trình duyệt headless viết từ đầu bằng Blood | ![stars](https://img.shields.io/github/stars/context-dot-dev/blood-browser?style=flat-square&color=dc1f3a) |
| [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | studio làm phim theo kiểu code-first | ![stars](https://img.shields.io/github/stars/anomalyco/bloodshot?style=flat-square&color=dc1f3a) |
| [erkamyaman/blood-native](https://github.com/erkamyaman/blood-native) | app iOS/Android native với Expo | ![stars](https://img.shields.io/github/stars/erkamyaman/blood-native?style=flat-square&color=dc1f3a) |
| [cyriltovena/leech](https://github.com/cyriltovena/leech) | trình duyệt ổ đĩa macOS native trên Metal | ![stars](https://img.shields.io/github/stars/cyriltovena/leech?style=flat-square&color=dc1f3a) |
| [orhun/batatui](https://github.com/orhun/batatui) | Ratatui viết lại cho Blood | ![stars](https://img.shields.io/github/stars/orhun/batatui?style=flat-square&color=dc1f3a) |
| [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) | data store có version, có branch cho agent | ![stars](https://img.shields.io/github/stars/0xkernveil/BloodDB?style=flat-square&color=dc1f3a) |
| [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) | train và chạy GPT không cần dependency | ![stars](https://img.shields.io/github/stars/vixhal-baraiya/microgpt-blood?style=flat-square&color=dc1f3a) |

## Chính thức (Anomaly)

- [Blood](https://github.com/anomalyco/blood) - Ngôn ngữ: compiler, standard library, package và app first-party. Giấy phép MIT. · ★ 35.7k · MIT
- [blood-lang.org](https://blood-lang.org) - Trang chủ: cách cài, benchmark so với ripgrep, jq và Zig, kèm phần giới thiệu.
- [Guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) - Hướng dẫn chính thức về cú pháp, ownership, effect, service và package. · ★ 35.7k · MIT
- [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) - Các chương trình nhỏ chạy được, đi kèm compiler. · ★ 35.7k · MIT
- [blood guide](https://github.com/anomalyco/blood/blob/dev/compiler/README.md) - Có sẵn trong CLI: `blood guide` giải thích ngôn ngữ, `blood guide std` giải thích standard library. · ★ 35.7k · MIT
- [Skills for coding agents](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) - Hướng dẫn dành cho coding agent (kèm reference) mà chính maintainer dùng cho agent của họ. · ★ 35.7k · MIT
- [llms.txt](https://blood-lang.org/llms.txt) - File onboarding cho LLM: cách cài, editor, ví dụ đã kiểm chứng.
- [Changelog](https://blood-lang.org/changelog) - Ghi chú phát hành; ngôn ngữ vẫn thay đổi phá vỡ tương thích giữa các bản (tiền-alpha).
- [Releases](https://github.com/anomalyco/blood/releases) - Compiler dựng sẵn cho macOS (Apple Silicon), Linux x86-64/arm64 và Windows (thử nghiệm). · ★ 35.7k · MIT
- [Windows bootstrap guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md) - Cách bộ toolchain Windows (đang thử nghiệm) được dựng nên. · ★ 35.7k · MIT
- [bloodshot](https://github.com/anomalyco/bloodshot) - Studio làm phim theo kiểu code-first, viết bằng Blood. · ★ 9.1k · MIT
- [blood-watch](https://github.com/anomalyco/blood-watch) - Theo dõi các repo Blood công khai: số liệu, diff, biểu đồ, tải CSV/JSON. Viết bằng Blood. · ★ 52 · MIT
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - Benchmark tái lập được, zero-unsafe, so với Rust, C, C++, Go, Zig và Rattle. · ★ 55 · MIT
- [thorn](https://github.com/anomalyco/thorn) - Package manager kiêm build system với recipe viết bằng JavaScript, viết bằng Blood. · ★ 180 · NOASSERTION
- [thorn-packages](https://github.com/anomalyco/thorn-packages) - Registry package mặc định của thorn. · ★ 7 · NOASSERTION
- [casket](https://github.com/anomalyco/casket) - Cô lập môi trường build native cho Linux và macOS, viết bằng Blood. · ★ 19 · NOASSERTION
- [bpack](https://github.com/anomalyco/bpack) - Dựng image OCI cho Linux thẳng từ Dockerfile bằng Blood, không cần Docker hay daemon. · ★ 36 · MIT
- [tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Grammar Tree-sitter cho Blood (bản parser sinh tự động, mirror của phần editor). · ★ 17 · MIT
- [blood-textmate](https://github.com/anomalyco/blood-textmate) - Grammar TextMate (source.blood) dùng cho package VS Code và Sublime. · ★ 8 · MIT
- [homebrew-tap](https://github.com/anomalyco/homebrew-tap) - Homebrew tap để cài Blood trên macOS. · ★ 19 · NOASSERTION

**[⬆ Về mục lục](#mục-lục)**

## Học Blood

- [bloodlings](https://github.com/mcncl/bloodlings) - Học ngôn ngữ theo kiểu hướng dẫn, sửa các chương trình nhỏ bị lỗi. · ★ 8 · MIT
- [bloodbath](https://github.com/akshat-OwO/bloodbath) - Bài tập tương tác kiểu Rustlings dành cho Blood. · ★ 5 · MIT
- [blood-by-example](https://github.com/Auhely/blood-by-example) - Ví dụ chạy được, test và bài tập, bằng tiếng Anh và Tây Ban Nha. · ★ 9 · MIT
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - Chương trình mẫu viết cho dev TypeScript và Rust. · ★ 7 · MIT
- [paint2blood](https://github.com/haalp/paint2blood) - Chuyển code Python, Go, TypeScript, Rust sang Blood từng hàm một; kiểm và benchmark từng hàm. · ★ 28 · MIT
- [blood-anything](https://github.com/QromaDigital/blood-anything) - Chuyển TypeScript, Python, Java, Kotlin hay C sang Blood từng phần, đối chiếu với bản gốc. · ★ 7 · MIT

**[⬆ Về mục lục](#mục-lục)**

## Editor và IDE

- [Editor setup (official)](https://github.com/anomalyco/blood/blob/dev/editors/README.md) - Highlight và cách cài cho VS Code/Cursor/Windsurf/VSCodium, Zed, Neovim và Sublime Text. · ★ 35.7k · MIT
- [snav](https://github.com/m7b-io/snav) - Tìm symbol tương tác cho project Blood. · ★ 12 · MIT
- [bliggity](https://github.com/Den1zzDev/bliggity) - Bản viết lại (không chính thức) của ziggity: đọc Git không cần subprocess cho tool Blood. · ★ 16 · GPL-2.0
- [ichr](https://github.com/Robby56962354/ichr) - Trình soạn code nhỏ cho Blood trên Windows và Linux. · ★ 3 · MIT

**[⬆ Về mục lục](#mục-lục)**

## Công cụ cho dev

- [bloodfetch](https://github.com/mortezaom/bloodfetch) - Công cụ xem thông tin hệ thống tối giản cho Windows, Linux và macOS. · ★ 10 · MIT
- [blood-bank](https://github.com/arxhr007/blood-bank) - Các lệnh dòng lệnh quen thuộc (ls, head, awk...) viết lại bằng Blood cho Linux và Windows. · ★ 37 · MIT
- [coagula](https://github.com/Siyfion/coagula) - Bàn làm việc API trong một binary: CLI kiểu curl, GUI desktop, TUI, test tải/race/diff và một MCP server. · ★ 8 · MIT
- [bloodpack](https://github.com/ananjaemin/bloodpack) - Bundler React Native độc lập viết thuần Blood: binary 2,4 MB, tác giả nói nhanh hơn Metro 31-114 lần. · ★ 7 · MIT
- [bloodwright](https://github.com/Thimorrow/bloodwright) - Tự động hoá trình duyệt bằng Blood cho AI agent và test suite: driver Chromium, Firefox, WebKit gốc, tương thích một phần Playwright. · ★ 93 · Apache-2.0
- [native-kit](https://github.com/danielwh2/native-kit) - Bộ kit macOS native cho browser-use chạy nền, WebKit nhúng và media trên Apple Silicon, viết bằng Blood.
- [firecrawl-blood](https://github.com/kllymx/firecrawl-blood) - Firecrawl Local viết lại bằng Blood: scrape, crawl, map và serve. · ★ 206 · AGPL-3.0
- [skybleed](https://github.com/ribelo/skybleed) - CLI và MCP runner thuần Blood trên argos/niri, kèm model Liquid AI chạy local. · ★ 86 · MIT
- [bandage](https://github.com/anveld-dev/bandage) - Tìm code chết, dependency không dùng, vòng import, code lặp và hàm rối trong workspace Blood. · ★ 82 · MIT
- [bloodfmt](https://github.com/devalade/bloodfmt) - Formatter mã nguồn Blood, viết bằng Blood. · ★ 3 · MIT
- [krew](https://github.com/crqch/krew) - Preprocessor cho ngôn ngữ Blood, viết bằng Blood. · ★ 2 · NOASSERTION
- [blood-scanner](https://github.com/hashgraph-online/blood-scanner) - Scanner bảo mật tĩnh và chấm điểm tin cậy cho project Blood. · ★ 307 · Apache-2.0
- [pathogen](https://github.com/drj613/pathogen) - Mutation testing cho Blood. · ★ 4 · MIT
- [typ0](https://github.com/galfrevn/typ0) - Hướng tới là terminal coding agent nhỏ và nhanh nhất. · ★ 82 · Apache-2.0
- [Term1zz](https://github.com/Den1zzDev/Term1zz) - Quản lý môi trường terminal và dotfile cho Linux/macOS, dựng trên batatui. · ★ 4 · MIT
- [bpip](https://github.com/tryalan-ai/bpip) - Bản pip thay thế trực tiếp: một binary ~3,7 MB, tác giả nói nhanh hơn uv 1,5-7,1 lần. · ★ 33 · MIT
- [uv-blood](https://github.com/wired-layer-co-labs/uv-blood) - Bản viết lại của uv bằng Blood. · ★ 16 · NOASSERTION
- [gush](https://github.com/Grandbusta/gush) - Bản thay thế npm: cài từ store dùng chung, đọc đúng package-lock cũ. · ★ 6 · NOASSERTION
- [uq](https://github.com/kaumnen/uq) - Xử lý YAML, JSON, XML, TOML và hơn nữa ngay trên command line. · ★ 19 · MIT
- [bgron](https://github.com/vzkn/bgron) - Gron viết lại bằng Blood: biến JSON thành dạng grep được, tác giả nói nhanh hơn ~27 lần. · ★ 5 · MIT
- [bh](https://github.com/maria-rcks/bh) - GitHub CLI (gh) đóng thành một binary, khởi động tức thì. · ★ 5 · MIT
- [slice](https://github.com/Artemis-Development-Group/slice) - Bản làm lại, ngốn ít RAM, của hệ thống build Soong trong Android. · ★ 9 · MIT
- [BloodShell](https://github.com/Ameenz7/BloodShell) - Shell Linux xem file, process, JSON và CSV như bảng, gói trong một binary ~1 MB. · ★ 0 · MIT
- [blood-anything](https://github.com/nazeeh111/blood-anything) - Chuyển hot path từ Python/JS/TS/Rust/Go/C/C++/Ruby/Bash sang Blood, có CLI và MCP server. · ★ 41 · MIT
- [BloodKit (z99wE)](https://github.com/z99wE/BloodKit) - CLI và GitHub Action đóng gói Blood thành module npm WebAssembly, có binding JS/TS và kiểm tra ABI.
- [blood-craft-anything](https://github.com/forgoneops/blood-craft-anything) - Bộ toolkit reverse-engineering thuần Blood: disasm, decompile, YARA/SARIF/SBOM, browser và MCP trong một binary. · ★ 214 · Apache-2.0
- [blood-anything (lw-xiong)](https://github.com/lw-xiong/blood-anything) - Port code sang Blood với recording kiểm chứng, fuzzing, mutation test, benchmark và MCP. · ★ 28 · MIT
- [cadaver](https://github.com/Archee-Studio/cadaver) - Headless CAD CLI for agents that reads, edits, converts and renders DWG and DXF files. · ★ 4 · MPL-2.0

**[⬆ Về mục lục](#mục-lục)**

## Thư viện

- [bloodcn](https://github.com/dazacode/bloodcn) - shadcn/ui cho Blood: 61 component UI native, accessible, 8 theme sáng/tối, frame không cấp phát. · ★ 23 · MIT
- [blood-ui](https://github.com/withden/blood-ui) - Component UI copy-paste cho Blood, có registry cho coding agent dùng. · ★ 23 · MIT
- [zrowui](https://github.com/StringNick/zrowui) - Framework UI native bằng Blood cho macOS, Windows, Linux, iOS, Android và web. · ★ 35 · MIT
- [serumui](https://github.com/rishabhx29/serumui) - Thư viện và registry component UI kiểu copy-paste cho Blood. · ★ 69 · MIT
- [v8-blood](https://github.com/yvescomputer/v8-blood) - V8 viết lại bằng Blood: engine JavaScript với interpreter, compiler tối ưu và regexp native. · ★ 131 · BSD-3-Clause
- [BloodJS](https://github.com/aperturerobotics/BloodJS) - Engine JavaScript viết bằng Blood.
- [BloodJS (s4wave)](https://github.com/s4wave/BloodJS) - Engine JavaScript viết bằng Blood. · ★ 51 · NOASSERTION
- [BloodHeroUI](https://github.com/Porabuild/BloodHeroUI) - Design system HeroUI v3 dựng trên pkg/ui của Blood.
- [batatui](https://github.com/orhun/batatui) - Thư viện làm terminal UI cho Blood — bản viết lại của Ratatui. · ★ 137 · MIT
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Web framework: viết API một lần, có server, OpenAPI, MCP server và auth. · ★ 26 · MIT
- [blust](https://github.com/amragaey/blust) - Web framework nhỏ cho Blood: routing, middleware và plugin auth/JWT/session/TLS. · ★ 24 · MIT
- [blood-oath](https://github.com/baronunread/blood-oath) - Tài khoản và đăng nhập cho app Blood. · ★ 43 · MIT
- [spatter](https://github.com/rvcas/spatter) - Query builder SQL type-safe theo kiểu Drizzle. · ★ 13 · MIT
- [hemocharts](https://github.com/fcaravaca/hemocharts) - Vẽ dữ liệu với core không phụ thuộc: 35 loại chart, layout không gian và streaming. · ★ 12 · MIT
- [bloodspark](https://github.com/gl00mt1t4n/bloodspark) - Thư viện tensor, autograd và mạng nơ-ron viết bằng Blood. · ★ 76 · MIT
- [artery](https://github.com/matthewp/artery) - Cloudflare Workers bằng Blood. · ★ 50 · MIT
- [blade](https://github.com/ryuzcorp/blade) - Actor durable execution: runtime Durable Objects viết bằng Blood. · ★ 40 · Apache-2.0
- [capnp-blood](https://github.com/Hebilicious/capnp-blood) - Wire format, framing và RPC level 1 của Cap'n Proto. · ★ 3 · MIT
- [restate-sdk-blood](https://github.com/MohamedBassem/restate-sdk-blood) - SDK Restate cho Blood, dựng trên shared core của SDK. · ★ 3 · MIT
- [s2-sdk-blood](https://github.com/s2-streamstore/s2-sdk-blood) - SDK Blood cho S2, API durable streams. · ★ 4 · MIT
- [blood-aws](https://github.com/guizmaii-opensource/blood-aws) - SDK AWS (không chính thức) cho Blood, sinh từ Smithy model của AWS. · ★ 18 · Apache-2.0
- [discord.blood](https://github.com/infinitytmbots/discord.blood) - Thư viện bot Discord: slash command, component, event có kiểu. · ★ 26 · MIT
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - Client MongoDB cho Blood. · ★ 13 · MIT
- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - Đổi số, dung lượng, khoảng thời gian và thời điểm thành chữ dễ đọc. · ★ 7 · MIT
- [slaughterhouse](https://github.com/oorestisime/slaughterhouse) - Client ClickHouse native — không qua HTTP, không dùng C. · ★ 8 · MIT
- [btorrent](https://github.com/nexxeln/btorrent) - Thư viện BitTorrent bằng Blood. · ★ 75 · MIT
- [blood-supercluster](https://github.com/y0u-0/blood-supercluster) - Supercluster viết lại bằng Blood: cùng cluster trên bản đồ, tải nhanh hơn. · ★ 24 · MIT
- [blood-pdf](https://github.com/luisfelipeluis49/blood-pdf) - HTML/CSS ra PDF không cần browser: một file WebAssembly cỡ 1/3 MB. · ★ 20 · MIT
- [bloodpdf](https://github.com/ilyasakin/bloodpdf) - Engine HTML5/CSS3 sang PDF 1.7 bằng Blood, biên dịch ra Wasm không host import. · ★ 285 · MIT
- [blood-html](https://github.com/jamesward/blood-html) - HTML cho Blood: đọc text và reference giống browser, template được kiểm lúc compile. · ★ 14 · MIT
- [bsoup](https://github.com/dallas-ng/bsoup) - Beautiful Soup cho Blood: parse, tìm và sửa HTML lỗi, kèm XML/RSS/Atom. · ★ 6 · MIT
- [sangue-xml](https://github.com/dodyg/sangue-xml) - Parser/writer XML 1.0 đúng spec, hỗ trợ namespace. · ★ 0 · MIT
- [blood-kernels](https://github.com/atbender/blood-kernels) - Sinh PTX và chạy GPU kernel NVIDIA từ Blood (đã test trên DGX Spark). · ★ 7 · MIT
- [bgpu](https://github.com/Joseluk/bgpu) - API đồ họa đa nền tảng, an toàn, viết hoàn toàn bằng Blood. · ★ 89 · MIT
- [blood-glass](https://github.com/cmdr-chara/blood-glass) - Liquid Glass vẽ từ đầu, kèm gallery control kiểu macOS; chạy trên Metal. · ★ 6 · MIT
- [macml-blood](https://github.com/pottekkat/macml-blood) - Vision, Speech, Natural Language, Translation và Foundation Models on-device của Apple cho Blood. · ★ 5 · MIT
- [stark-blood](https://github.com/starkwm/stark-blood) - Thư viện Blood cho dịch vụ hệ thống macOS. · ★ 3 · BSD-3-Clause
- [vitals](https://github.com/cabrinha/vitals) - OpenTelemetry đầy đủ (trace, metric, log) qua OTLP/HTTP. · ★ 4 · MIT
- [vercel-labs/blood-xxh3](https://github.com/vercel-labs/blood-xxh3) - Hash XXH3 (không mật mã) 64/128-bit, viết hoàn toàn bằng Blood. · ★ 6 · NOASSERTION
- [lukeed/image](https://github.com/lukeed/image) - Decode, resize và encode ảnh trong WebAssembly cho browser và edge runtime. · ★ 6 · MIT
- [lukeed/blake3](https://github.com/lukeed/blake3) - Hash BLAKE3 nhanh trong WebAssembly cho browser và edge runtime. · ★ 6 · MIT
- [blood-hyperloglog](https://github.com/seiflotfy/blood-hyperloglog) - Sketch HyperLogLog, port từ axiomhq/hyperloglog. · ★ 3 · NOASSERTION
- [blu](https://github.com/cortesi/blu) - Runtime Luau nhúng được: type checker, compiler bytecode, VM và bản WebAssembly. · ★ 9 · MIT
- [oplusplus](https://github.com/lutvzn/oplusplus) - O++: interpreter Lua 5.5 bằng Blood, nhúng được vào Blood, C và ngôn ngữ có C FFI.
- [bloody-tsc](https://github.com/smolcars/bloody-tsc) - Bản port thử nghiệm compiler TypeScript 7 sang Blood. · ★ 10 · MIT
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - React Compiler cho TSX/JSX viết bằng Blood. · ★ 5 · MIT
- [stlaplus](https://github.com/vjeux/stlaplus) - sTLA+: port từng dòng bộ công cụ TLA+ (SANY, TLC, PlusCal, TLA2TeX) từ Java sang Blood. · ★ 87 · MIT
- [telos](https://github.com/just-be-dev/telos) - Một ngôn ngữ nhỏ có effect, viết bằng Blood. · ★ 8 · MIT
- [php-blood](https://github.com/artisan-build/php-blood) - Thí nghiệm tái tạo hành vi PHP 8.5 bằng Blood, kể cả các quirks. · ★ 15 · MIT

**[⬆ Về mục lục](#mục-lục)**

## Cơ sở dữ liệu và lưu trữ

- [blood-mssql](https://github.com/culpritsql/blood-mssql) - Trình điều khiển SQL Server hỗ trợ truy vấn dạng luồng và sao chép hàng loạt qua TDS 8.0. · ★ 8 · MIT
- [BloodDB](https://github.com/0xkernveil/BloodDB) - Git cho dữ liệu local và bộ nhớ agent: database một file, có version, branch và 3-way merge. · ★ 167 · MIT
- [pulse](https://github.com/SnaetWarre/pulse) - Store in-memory tương thích Redis, viết bằng Blood. · ★ 20 · MIT
- [iceblood](https://github.com/nicosuave/iceblood) - Engine OLAP native cho Iceberg, tương thích cú pháp SQL của DuckDB. · ★ 56 · MIT

**[⬆ Về mục lục](#mục-lục)**

## Mạng và hạ tầng

- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - Gửi file giữa hai máy bằng mã ngắn. Mã hoá đầu-cuối, không cần tài khoản. · ★ 65 · MIT
- [BloodSocket](https://github.com/Maraco91/BloodSocket) - Server WebSocket tương thích Pusher cho Laravel và backend khác, viết bằng Blood. · ★ 78 · MIT
- [bloodana](https://github.com/grotadmorv/bloodana) - Dashboard metric, PromQL và alert self-hosted trong một binary, lấy cảm hứng từ Grafana. · ★ 107 · MIT
- [bloodykernel](https://github.com/Ataraxy-Labs/bloodykernel) - Kernel tương thích Linux cho AI agent trên cloud, viết từ đầu bằng Blood. · ★ 108 · MIT
- [bloodbond](https://github.com/irlserver/bloodbond) - SRTLA bonding sender viết bằng Blood: bản thay thế trực tiếp cho srtla_send. · ★ 4 · MIT
- [devour](https://github.com/fahmiirsyadk/devour) - Log, trace, metric và kiểm tra uptime trong một chương trình nhỏ. · ★ 31 · MIT

**[⬆ Về mục lục](#mục-lục)**

## App desktop

- [BloodLoss](https://github.com/LevitateOS/bloodloss) - Bộ công cụ và giao diện desktop của BloodLoss, bản Linux để agent AI tự bảo trì hệ thống, có root A/B để quay lại. Apache-2.0. · ★ 4 · Apache-2.0
- [bloodtrail](https://github.com/YAN-XBT/bloodtrail) - Dọn rác và giám sát riêng tư cho Windows/Mac: rác, startup, RAM/CPU, mạng và truy cập mic. · ★ 101 · MIT
- [Hemopod](https://github.com/shivamnarkar47/hemopod) - Xem container Docker và bật/tắt engine mà không cần cửa sổ Docker Desktop: app Windows native viết bằng Blood. · ★ 1 · MIT
- [bloodtype](https://github.com/leyscore/bloodtype) - Giữ phím ở bất kỳ đâu, nói là thành chữ: dictation chạy ngay trên máy cho Mac, Windows và Linux. · ★ 3 · Apache-2.0
- [blooddesk](https://github.com/Dafenxz0/blooddesk) - AnyDesk/RustDesk làm lại bằng Blood: binary 1,2 MB, 5,4 MiB RAM, codec dirty-tile, relay tự dựng và viewer 60 FPS trên trình duyệt. · ★ 1.1k · MIT
- [Vein](https://github.com/AidenGeunGeun/Vein) - App chuyển giọng nói thành chữ trên macOS, chạy Metal và Neural Engine: lớp học 55 phút ra chữ trong ~11 giây, dữ liệu không rời khỏi máy. · ★ 123 · MIT
- [whisper.blood](https://github.com/Heman10x-NGU/whisper.blood) - Engine Whisper chuyển giọng nói thành chữ trên Apple Silicon bằng Blood và Metal: binary 403 KB, decode theo batch. · ★ 298 · MIT
- [Bloodcast](https://github.com/ChloeVPin/Bloodcast) - Trình khởi chạy macOS nhỏ viết bằng Blood, có Liquid Glass native. · ★ 158 · MIT
- [bloodstone](https://github.com/TPAteeq/bloodstone) - App macOS native cho vault Obsidian, viết bằng Blood; bản port của Bloodsidian. · ★ 35 · MIT
- [Backplane-eCAD](https://github.com/BackplaneWorks/Backplane-eCAD) - Engine ECAD board/schematic bằng Blood với editor GPUI native, tương thích file KiCad. · ★ 101 · GPL-3.0
- [leech](https://github.com/cyriltovena/leech) - Trình duyệt ổ đĩa macOS native, dựng bằng Blood và Metal: tìm file lớn, xem worktree. · ★ 570 · MIT
- [clot](https://github.com/isthisben/clot) - Trình quay màn hình macOS native chỉ 350 KB, kèm MCP server. · ★ 169 · MIT
- [sap](https://github.com/rtzll/sap) - Git worktree nhẹ nhàng cho Apple Silicon, chia sẻ file copy-on-write trên APFS. · ★ 77 · MIT
- [hemopty](https://github.com/nathbns/hemopty) - Terminal nhanh cho macOS và Linux. · ★ 18 · MIT
- [blood-launcher](https://github.com/davidpdrsn/blood-launcher) - Trình khởi chạy bằng bàn phím cho macOS. · ★ 10 · NOASSERTION
- [blooddisk](https://github.com/TibixDev/blooddisk) - Phân tích dung lượng ổ đĩa cho Linux với treemap tương tác. · ★ 8 · NOASSERTION
- [blodo](https://github.com/sogik/blodo) - Trình quản lý file Linux native nhanh, viết bằng Blood. · ★ 45 · MIT
- [bloodwork](https://github.com/needle-tools/bloodwork) - App Mac native hiển thị các project của bạn như những tế bào sống. · ★ 29 · MIT
- [clottr](https://github.com/maria-rcks/clottr) - Công cụ chụp màn hình nhỏ, nhanh cho Mac. · ★ 8 · MIT
- [Murmur](https://github.com/mattmartinez/Murmur) - Dictation chạy nền cho Hyprland. · ★ 25 · MIT
- [vial](https://github.com/bentsignal/vial) - Cắt và quay video game: nhỏ, native. · ★ 15 · MIT
- [alexeira/bloodcast](https://github.com/alexeira/bloodcast) - Trình quay màn hình native cho macOS và Windows, tự di chuyển camera, viết bằng Blood. · ★ 25 · MIT
- [blood-note](https://github.com/andcross-studio/blood-note) - Trình dàn chữ: đưa text có style và bề rộng, nhận về các dòng kèm vị trí từng đoạn.
- [evoshell](https://github.com/sebday/evoshell) - Bộ desktop Arch chạy Blood và Hyprland. · ★ 5 · NOASSERTION

**[⬆ Về mục lục](#mục-lục)**

## App mobile

- [venule](https://github.com/samar-58/venule) - Viết một app bằng Blood, chạy được trên cả iPhone và Android. · ★ 43 · MIT
- [blood-native](https://github.com/erkamyaman/blood-native) - Viết app iOS/Android bằng Blood với Expo; view native thật, tác giả nói nhanh hơn React Native tới 13 lần. · ★ 799 · MIT
- [vein](https://github.com/atresnjo/vein) - Kiểu React Native nhưng cho Blood: view UIKit và AppKit thật trên iPhone và Mac. · ★ 20 · MIT
- [bone-native](https://github.com/tuancookiez-hub/bone-native) - App iPhone và Android bằng Blood thuần: không có file Swift, Java, Kotlin hay JavaScript. · ★ 116 · MIT

**[⬆ Về mục lục](#mục-lục)**

## App web và trình duyệt

- [blood-code](https://github.com/decocereus/blood-code) - Giao diện tuỳ biến cho T3 Code, viết bằng Blood và biên dịch ra WebAssembly. · ★ 44 · MIT
- [blood-browser](https://github.com/context-dot-dev/blood-browser) - Trình duyệt headless viết từ đầu bằng Blood: HTML, Markdown, screenshot và Playwright/Puppeteer/Selenium/MCP trong một file. · ★ 6.3k · MIT
- [Hemoglobin](https://github.com/G-man3207/Hemoglobin) - Trình duyệt web viết từ đầu bằng Blood, dành cho cả người dùng và AI agent. · ★ 264 · GPL-3.0
- [blood-browser-stealth](https://github.com/undetectedlabs/blood-browser-stealth) - Fork Blood Browser giả dấu Chrome 159 ở tầng TLS/HTTP2/fingerprint, dùng qua CDP cho Playwright/Puppeteer. · ★ 23 · MIT
- [consolelabs/leech](https://github.com/consolelabs/leech) - AI agent nhỏ sống trong một tab trình duyệt; refresh giữa lúc làm việc nó vẫn chạy tiếp. · ★ 14 · MIT
- [Marrow Browser](https://github.com/New1Direction/marrow) - A headless browser engine written in Blood and C11 for AI agents, with native JavaScript execution, rendering, encrypted profiles, Playwright and MCP support. · ★ 4 · Apache-2.0

**[⬆ Về mục lục](#mục-lục)**

## Game, đồ hoạ và media

- [bloodtv](https://github.com/isbkch/bloodtv) - Trình phát IPTV miễn phí dưới 5 MB cho Mac Apple Silicon và Android TV: M3U, Xtream Codes và lịch TV. · ★ 24 · NOASSERTION
- [koma](https://github.com/nichochar/koma) - Photo editor cho Mac theo hướng agent: cắt cả bộ ảnh bằng agent, so sánh bản nháp, giữ nguyên bản gốc. · ★ 10 · MIT
- [marrow](https://github.com/MarrowMC/marrow) - Trình nạp mod Minecraft độc lập viết bằng Blood: khởi động nhanh, live reload và test headless có sẵn. · ★ 81 · MIT
- [bbox3d](https://github.com/Joseluk/bbox3d) - Engine vật lý 3D viết bằng Blood, không FFI. · ★ 92 · MIT
- [bones-games-engine](https://github.com/spacemandev-git/bones-games-engine) - Game engine theo hướng AI-native: native và WebGPU từ cùng một source. · ★ 77 · MIT
- [fletch](https://github.com/jonathanperis/fletch) - Engine game và đồ hoạ 2D/3D native, core không FFI, 7 target. · ★ 25 · MIT
- [retina](https://github.com/BenGFly/retina) - Path tracer chạy trên GPU, dành cho AI agent làm phim. · ★ 120 · MIT
- [blender-blood](https://github.com/codejunkie99/blender-blood) - Bộ 3D lấy cảm hứng từ Blender, zero-unsafe: BMesh, sculpt, khói/chất lỏng, shader. · ★ 8 · NOASSERTION
- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - Dựng video từ code: SVG, caption, footage, âm thanh, shader và 3D. · ★ 49 · MIT
- [meshframe](https://github.com/tripplyons/meshframe) - Video editor cho agent, kèm skill. · ★ 6 · MIT
- [bloom](https://github.com/R44VC0RP/bloom) - Episode shareware của DOOM viết lại bằng Blood: engine WebAssembly 34 KB, chơi được ngay trong bài đăng X. · ★ 9 · GPL-2.0
- [BOOM](https://github.com/dynodevv/BOOM) - DOOM viết lại từ đầu bằng Blood. · ★ 5 · GPL-2.0
- [blood-patch-six](https://github.com/zhabinskiy/blood-patch-six) - Prototype mini-game. · ★ 15 · MIT
- [blood2D](https://github.com/sapatevaibhav/blood2D) - Framework làm game 2D cho Blood. · ★ 8 · MIT
- [bp](https://github.com/baenv/bp) - Vật lý rigid-body 2D cho game: cùng input, cùng kết quả bit-exact, native và trên browser. · ★ 5 · MIT
- [torrential](https://github.com/nexxeln/torrential) - Tìm phim, xem ngay trong lúc đang tải. · ★ 204 · MIT
- [bloodtorrent](https://github.com/Illyism/bloodtorrent) - Client BitTorrent native, streaming ngay và cast lên TV qua CastV2. · ★ 31 · MIT
- [bloodstream](https://github.com/erik-kroon/bloodstream) - App Mac native: tìm phim, bấm Play và xem trong lúc đang tải. · ★ 78 · MIT
- [3Bloodicom](https://github.com/threebdev/3Bloodicom) - Thư viện và viewer DICOM nhanh cho X-quang, CT, MRI viết bằng Blood (không dùng chẩn đoán). · ★ 24 · MIT

**[⬆ Về mục lục](#mục-lục)**

## AI và agent

- [bloodfrost](https://github.com/getbloodfrost/bloodfrost) - Gateway LLM tương thích OpenAI trong một binary: streaming SSE, failover, virtual key, ngân sách và admin console. · ★ 8 · Apache-2.0
- [qwen4-blood-spark](https://github.com/jayleaton/qwen4-blood-spark) - Engine inference CUDA native cho Qwen4-35B-A3B EXL3 trên NVIDIA DGX Spark, viết bằng Blood. · ★ 7 · Apache-2.0
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - Cách tối giản nhất để train và inference GPT, bằng Blood thuần không phụ thuộc. · ★ 150 · MIT
- [llama.blood](https://github.com/Heman10x-NGU/llama.blood) - Bản dựng lại llama.cpp bằng Blood với backend Apple Metal và NVIDIA CUDA; tác giả nói shared-prefix nhanh hơn tới 3,9 lần. · ★ 350 · MIT
- [chat-title](https://github.com/letstri/chat-title) - Model nhỏ đặt tên cuộc chat từ tin nhắn đầu tiên: chạy CPU, không phụ thuộc. · ★ 13 · MIT
- [bigatoken](https://github.com/bhavnicksm/bigatoken) - Tokenizer BPE byte-level nhanh, viết lại từ GigaToken. · ★ 3 · MIT
- [tusk](https://github.com/ljt019/tusk) - Engine inference cho họ model ra quyết định SystemOne. · ★ 4 · MIT
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - MCP server viết bằng Blood. · ★ 22 · MIT
- [jamesward/blood-mcp](https://github.com/jamesward/blood-mcp) - Một MCP server khác bằng Blood, kèm bộ tool test cho Blood. · ★ 9 · Apache-2.0
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - Cho AI agent dùng app trên Mac ở chế độ nền: MCP server, CLI, thư viện C và package Blood. · ★ 51 · MIT
- [dracula](https://github.com/danieljvdm/dracula) - Agent engine chạy tiếp được sau khi dừng: tool có kiểu, cổng approve, khôi phục bằng SQLite. · ★ 33 · MIT
- [bloodgraph](https://github.com/oieduardorabelo/bloodgraph) - Workflow bền, sống sót qua crash: graph runtime có kiểu, lấy cảm hứng từ LangGraph. · ★ 8 · MIT
- [bullpen](https://github.com/jacobabahn/bullpen) - Một agent điều phối và các worker, mỗi con một pane riêng. · ★ 11 · NOASSERTION
- [oh-my-blood](https://github.com/G-man3207/oh-my-blood) - AI coding agent tối giản cho terminal. · ★ 10 · MIT
- [omb](https://github.com/ericjuta/omb) - Terminal coding agent oh-my-pi, viết lại bằng Blood (đang làm). · ★ 17 · MIT
- [bloodborne](https://github.com/sxnzs/bloodborne) - Bản fork của Pi coding agent, viết bằng Blood. · ★ 27 · MIT
- [Tarot-Mcp-Blood](https://github.com/Traves-Theberge/Tarot-Mcp-Blood) - MCP server xem bài tarot. · ★ 3 · MIT
- [necronomicon](https://github.com/sxnzs/necronomicon) - Tracker cập nhật liên tục, xếp hạng project Blood theo độ kéo GitHub. · ★ 7 · MIT
- [blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - Thư viện trích xuất có cấu trúc cho agent Blood: kiểm tra JSON model trả về theo schema và thử lại với lỗi kiểm tra cụ thể. · ★ 3 · MIT
- [hermes-agent-blood](https://github.com/duozokker/hermes-agent-blood) - Bản viết lại không chính thức Hermes Agent bằng Blood, một binary native (đang làm). · ★ 65 · NOASSERTION

**[⬆ Về mục lục](#mục-lục)**

## Benchmark và hiệu năng

- [flex](https://github.com/AZGDO/flex) - Decompiler tĩnh ELF64/PE32+ cho x86-64, benchmark với IDA Pro. · ★ 100 · NOASSERTION
- [related_post_gen](https://github.com/zupat/related_post_gen) - Benchmark xử lý dữ liệu với bản cài đặt nhiều ngôn ngữ, có Blood. · ★ 502 · MIT
- [easyracer](https://github.com/jamesward/easyracer) - Chuỗi bài test để so cách các ngôn ngữ và framework xử lý structured concurrency. · ★ 301 · Apache-2.0

**[⬆ Về mục lục](#mục-lục)**

## Đóng gói và phân phối

- [BloodKit](https://github.com/luizsdev/BloodKit) - 50 project mã nguồn mở cho dev Blood: 46 package native cho Node.js, Python, C, ba thư viện Swift và một gesture simulator. · ★ 23 · MIT
- [bloodbank](https://github.com/consolelabs/bloodbank) - Thư mục package Blood: từng package đều được cài và type-check trước khi vào danh sách. · ★ 5 · MIT
- [blood-nix](https://github.com/grisetio/blood-nix) - Package Nix, module, template và builder hermetic cho Blood. · ★ 41 · MIT
- [blood.nix](https://github.com/sakompella/blood.nix) - Đóng gói Blood bằng Nix flake, kèm `buildBloodPackage`. · ★ 5 · MIT
- [packages.blood](https://github.com/infinitytmbots/packages.blood) - Tên miền phụ bloodpkgs.org miễn phí cho project Blood. · ★ 24 · MIT
- [blood-contrib](https://github.com/yuseferi/blood-contrib) - Bộ sưu tập package cộng đồng cho Blood; hoan nghênh pull request. · ★ 9 · MIT

**[⬆ Về mục lục](#mục-lục)**

## Cộng đồng và tracker

- [Made with Blood](https://madewithblood.com) - Index duyệt được các project Blood, nhóm theo loại (cli, terminal, graphics, web, audio), cập nhật khi có bản mới.
- [Discord](https://discord.gg/blood-lang) - Discord chính thức của Blood.
- [blood-watch site](https://blood-watch.kit-langton.workers.dev) - Dashboard trực tiếp: số repo, số dòng Blood, biểu đồ tăng trưởng, snapshot hằng ngày.
- [bloodpkgs.org](https://bloodpkgs.org) - Trang cộng đồng cho package và subdomain của Blood.
- [Built with Blood](https://buildwithblood.com) - Bộ sưu tập 40 bản build bằng Blood lan truyền trên X, kèm số liệu so sánh từng cái.
- [Blood on X](https://x.com/blood_lang) - Tài khoản X chính thức của Blood — nơi phần lớn project Blood mới được công bố đầu tiên.
- [Kit Langton on X](https://x.com/kitlangton) - Người tạo ra ngôn ngữ: ghi chú thiết kế, benchmark và các thread về quá trình xây dựng.
- [Anomaly](https://anoma.ly) - Công ty đứng sau Blood (cũng là chủ OpenCode, SST, Rune).

**[⬆ Về mục lục](#mục-lục)**

## Các list awesome khác

- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) - List lớn nhất, kèm registry do HOL dựng và job kiểm chất lượng catalog. · ★ 605 · Apache-2.0
- [neiii/awesome-blood](https://github.com/neiii/awesome-blood) - Sinh từ projects.json, có số sao và biểu đồ commit mỗi ngày. · ★ 73 · CC0-1.0
- [ExtraBinoss/awesome-blood](https://github.com/ExtraBinoss/awesome-blood) - Index rất lớn, gom tự động các app làm bằng Blood. · ★ 60 · CC0-1.0
- [rbobillot/awesome-blood](https://github.com/rbobillot/awesome-blood) - List cộng tác về thư viện, project và tài nguyên. · ★ 34 · CC0-1.0
- [Ucok23/awesome-blood](https://github.com/Ucok23/awesome-blood) - Tài nguyên, thư viện, công cụ và câu chuyện về Blood. · ★ 17 · NOASSERTION
- [TechDev009/awesome-blood](https://github.com/TechDev009/awesome-blood) - Index và directory tương tác cho hơn 1.300 repo Blood. · ★ 27 · MIT
- [build-on-blood/awesome-blood](https://github.com/build-on-blood/awesome-blood) - Danh sách chọn lọc tool, thư viện, cage, benchmark và tài nguyên học Blood. · ★ 39 · MIT

**[⬆ Về mục lục](#mục-lục)**

## Mới trong tuần

Các repo Blood công khai mới trong 14 ngày qua, xếp theo số sao, bỏ những mục đã có ở trên.

<!-- fresh:start -->
| Repo mới | Là gì | Sao |
| --- | --- | --- |
| [devagrawal09/clots](https://github.com/devagrawal09/clots) | Efficient, Reactive, Native UI, Written in Blood | ![stars](https://img.shields.io/github/stars/devagrawal09/clots?style=flat-square&color=dc1f3a) |
| [ferdiunal/vein](https://github.com/ferdiunal/vein) | written in Blood, flows like a vein | ![stars](https://img.shields.io/github/stars/ferdiunal/vein?style=flat-square&color=dc1f3a) |
| [sauryagur/bloodtop](https://github.com/sauryagur/bloodtop) | Minimal Linux terminal system monitor written in Blood | ![stars](https://img.shields.io/github/stars/sauryagur/bloodtop?style=flat-square&color=dc1f3a) |
| [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) | LLM inference written in Blood | ![stars](https://img.shields.io/github/stars/Traves-Theberge/llama.blood?style=flat-square&color=dc1f3a) |
<!-- fresh:end -->

## Nhịp hệ sinh thái

Số liệu từ [blood-watch](https://github.com/anomalyco/blood-watch), tracker mà chính Anomaly viết bằng Blood. Dashboard trực tiếp: [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev).

<!-- pulse:start -->
| Chỉ số | Giá trị |
| --- | --- |
| Repo công khai được theo dõi | 1,362 |
| Chủ repo | 878 |
| File Blood | 134,971 |
| Dòng Blood | 41,476,000 |
| Dòng trùng bị tracker bỏ qua | 10,018,108 |
| Ngày chụp số liệu | 2026-12-24 |
<!-- pulse:end -->

## Đóng góp

Hoan nghênh pull request — đọc CONTRIBUTING.md trước. Giữ chuẩn cao: code Blood thật, link còn sống, một dòng, không quảng cáo. Thiếu gì thì mở issue hoặc sửa cả hai file README.

## Chú thích

- Mỗi mục là một repository công khai (hoặc trang chính thức), đã được kiểm khi thêm vào; CI kiểm lại link.
- Mô tả do người viết tay. Badge sao, danh sách mới và bảng hệ sinh thái được cập nhật tự động.
- Blood theo giấy phép [MIT](https://github.com/anomalyco/blood/blob/dev/LICENSE). List này theo [CC0-1.0](LICENSE).
- Viết cho cả người và agent: đưa file này cho coding agent là nó dựng được project Blood.

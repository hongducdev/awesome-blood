<div align="center">

<img src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language" width="100%">

# Awesome Blood [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Projects](https://img.shields.io/badge/projects-214-dc1f3a?style=flat-square)](#目次)
[![Blood version](https://img.shields.io/badge/Blood-0.0.x-dc1f3a?style=flat-square)](https://github.com/anomalyco/blood/releases)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/hongducdev/awesome-blood?style=flat-square)](https://github.com/hongducdev/awesome-blood/commits/main)
[![Stars](https://img.shields.io/github/stars/hongducdev/awesome-blood?style=flat-square&color=dc1f3a)](https://github.com/hongducdev/awesome-blood)

**[Blood](https://blood-lang.org) エコシステムで知っておくべきものの厳選リスト** — 公式ツール、学習資料、エディタ、ライブラリ、アプリ、ゲーム、AI エージェント。

他の言語： [English](README.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-CN.md) · **日本語** · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

</div>

> [!WARNING]
> **Blood は早期プレアルファです。** リリース間で互換性が壊れ、暗号と TLS は未監査、owner チェックには[既知の抜け](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md)があります。以下のプロジェクトはすべて実験的とみなしてください。

## 目次

- [このリストの違い](#このリストの違い)
- [Blood とは](#blood-とは)
- [はじめに](#はじめに)
- [いま注目のプロジェクト](#いま注目のプロジェクト)
- [公式（Anomaly）](#公式anomaly) (20)
- [学習](#学習) (6)
- [エディタと IDE](#エディタと-ide) (4)
- [開発ツール](#開発ツール) (28)
- [ライブラリ](#ライブラリ) (49)
- [データベースとストレージ](#データベースとストレージ) (4)
- [ネットワークと基盤](#ネットワークと基盤) (6)
- [デスクトップアプリ](#デスクトップアプリ) (24)
- [モバイルアプリ](#モバイルアプリ) (4)
- [Web アプリとブラウザ](#web-アプリとブラウザ) (6)
- [ゲーム・グラフィックス・メディア](#ゲームグラフィックスメディア) (19)
- [AI とエージェント](#ai-とエージェント) (20)
- [ベンチマークと性能](#ベンチマークと性能) (3)
- [パッケージングと配布](#パッケージングと配布) (6)
- [コミュニティとトラッカー](#コミュニティとトラッカー) (8)
- [他の awesome リスト](#他の-awesome-リスト) (7)
- [今週の新着](#今週の新着)
- [エコシステムの鼓動](#エコシステムの鼓動)
- [コントリビュート](#コントリビュート)
- [注記](#注記)

## このリストの違い

- **手で厳選、スクレイピングなし** — 追加前に必ず読んでいます。自動収集の大量投下はありません。
- **検証済み** — すべて実際の Blood コード、生きているリンク、ライセンスがあります。push のたびに CI が全リンクを再確認。
- **多言語同期** — 英語・ベトナム語・中国語・日本語・韓国語・スペイン語・ポルトガル語・ロシア語が項目ごとに対応。
- **自動更新** — エコシステム表と「今週の新着」はスクリプトが blood-watch のデータから再生成します。

## Blood とは

Blood は [Anomaly](https://anoma.ly) による汎用言語で、ネイティブコードと WebAssembly にコンパイルされます。コンパイル時の owner チェックでメモリ安全、**ガベージコレクタなし**。**typed effects** によりテストでサービスを差し替え可能。チェックとテストは増分実行。コンパイル時の **`@derive`** コード生成。ネイティブ UI、SQL、HTTP、JSON などのライブラリを同梱。2026 年 12 月に公開し、2 週間で 14,000 スターを超えました。

## はじめに

```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &&
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"

blood new hello && cd hello
blood test
blood run
```

次に[ガイド](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md)を読み、`blood guide` と `blood guide std` を実行し、[エディタ](https://github.com/anomalyco/blood/blob/dev/editors/README.md)を設定します。コーディングエージェントを使うなら、先に [skills/blood/SKILL.md](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) または [blood-lang.org/llms.txt](https://blood-lang.org/llms.txt) を渡してください。

## いま注目のプロジェクト

スター数はライブバッジなので古くなりません。

| Project | | Stars |
| --- | --- | --- |
| [anomalyco/blood](https://github.com/anomalyco/blood) | コンパイラ、標準ライブラリ、ファーストパーティのパッケージ | ![stars](https://img.shields.io/github/stars/anomalyco/blood?style=flat-square&color=dc1f3a) |
| [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | Blood でゼロから書いたヘッドレスブラウザ | ![stars](https://img.shields.io/github/stars/context-dot-dev/blood-browser?style=flat-square&color=dc1f3a) |
| [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | コードファーストの映画スタジオ | ![stars](https://img.shields.io/github/stars/anomalyco/bloodshot?style=flat-square&color=dc1f3a) |
| [erkamyaman/blood-native](https://github.com/erkamyaman/blood-native) | Expo で作るネイティブ iOS/Android アプリ | ![stars](https://img.shields.io/github/stars/erkamyaman/blood-native?style=flat-square&color=dc1f3a) |
| [cyriltovena/leech](https://github.com/cyriltovena/leech) | Metal で作ったネイティブ macOS ディスクエクスプローラ | ![stars](https://img.shields.io/github/stars/cyriltovena/leech?style=flat-square&color=dc1f3a) |
| [orhun/batatui](https://github.com/orhun/batatui) | Blood 向けに書き直された Ratatui | ![stars](https://img.shields.io/github/stars/orhun/batatui?style=flat-square&color=dc1f3a) |
| [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) | エージェント向けのバージョン管理・ブランチ対応データストア | ![stars](https://img.shields.io/github/stars/0xkernveil/BloodDB?style=flat-square&color=dc1f3a) |
| [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) | 依存なしで GPT を学習・実行 | ![stars](https://img.shields.io/github/stars/vixhal-baraiya/microgpt-blood?style=flat-square&color=dc1f3a) |

## 公式（Anomaly）

- [Blood](https://github.com/anomalyco/blood) - 言語本体：コンパイラ、標準ライブラリ、ファーストパーティのパッケージとアプリ。MIT。 · ★ 35.7k · MIT
- [blood-lang.org](https://blood-lang.org) - 公式サイト：インストール、ripgrep・jq・Zig とのベンチマーク、そして宣言。
- [Guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) - 公式ガイド：構文、owner、effect、service、パッケージ。 · ★ 35.7k · MIT
- [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) - コンパイラに同梱されている小さな実行可能サンプル。 · ★ 35.7k · MIT
- [blood guide](https://github.com/anomalyco/blood/blob/dev/compiler/README.md) - CLI に内蔵：`blood guide` が言語を、`blood guide std` が標準ライブラリを説明。 · ★ 35.7k · MIT
- [Skills for coding agents](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) - エージェント向けの指示と参考資料。メンテナ自身が自分のコーディングエージェントに渡しているもの。 · ★ 35.7k · MIT
- [llms.txt](https://blood-lang.org/llms.txt) - LLM 向けの 1 ファイル入門：インストール、エディタ、検証済みサンプル。
- [Changelog](https://blood-lang.org/changelog) - リリースノート。バージョン間で互換性が壊れます（プレアルファ）。
- [Releases](https://github.com/anomalyco/blood/releases) - ビルド済みコンパイラ：macOS（Apple Silicon）、Linux x86-64/arm64、Windows（実験的）。 · ★ 35.7k · MIT
- [Windows bootstrap guide](https://github.com/anomalyco/blood/blob/dev/docs/windows-bootstrap.md) - 実験的な Windows ツールチェーンの組み立て方。 · ★ 35.7k · MIT
- [bloodshot](https://github.com/anomalyco/bloodshot) - Blood で書かれたコードファーストの映画スタジオ。 · ★ 9.1k · MIT
- [blood-watch](https://github.com/anomalyco/blood-watch) - 公開 Blood リポジトリを追跡：数、差分、グラフ、CSV/JSON ダウンロード。Blood 製。 · ★ 52 · MIT
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - 再現可能なゼロ unsafe ベンチマーク。Rust、C、C++、Go、Zig、Rattle と比較。 · ★ 55 · MIT
- [thorn](https://github.com/anomalyco/thorn) - JavaScript レシピのパッケージマネージャ兼ビルドシステム。本体は Blood。 · ★ 180 · NOASSERTION
- [thorn-packages](https://github.com/anomalyco/thorn-packages) - thorn のデフォルトパッケージレジストリ。 · ★ 7 · NOASSERTION
- [casket](https://github.com/anomalyco/casket) - Linux と macOS のネイティブなビルド分離。Blood 製。 · ★ 19 · NOASSERTION
- [bpack](https://github.com/anomalyco/bpack) - Dockerfile から Blood で直接 Linux OCI イメージを構築。Docker もデーモンも不要。 · ★ 36 · MIT
- [tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Blood の Tree-sitter 文法（エディタ用パーサの生成ミラー）。 · ★ 17 · MIT
- [blood-textmate](https://github.com/anomalyco/blood-textmate) - VS Code と Sublime のパッケージが使う TextMate 文法（source.blood）。 · ★ 8 · MIT
- [homebrew-tap](https://github.com/anomalyco/homebrew-tap) - macOS に Blood を入れる Homebrew tap。 · ★ 19 · NOASSERTION

**[⬆ 目次に戻る](#目次)**

## 学習

- [bloodlings](https://github.com/mcncl/bloodlings) - 小さく壊れたプログラムを直しながら言語をツアーする教材。 · ★ 8 · MIT
- [bloodbath](https://github.com/akshat-OwO/bloodbath) - Rustlings 風の Blood インタラクティブ演習。 · ★ 5 · MIT
- [blood-by-example](https://github.com/Auhely/blood-by-example) - 実行可能な例・テスト・演習。英語とスペイン語。 · ★ 9 · MIT
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - TypeScript と Rust の開発者向けサンプルプログラム。 · ★ 7 · MIT
- [paint2blood](https://github.com/haalp/paint2blood) - Python・Go・TypeScript・Rust のコードを関数ごとに Blood へ移植し、検証とベンチも行う。 · ★ 28 · MIT
- [blood-anything](https://github.com/QromaDigital/blood-anything) - TypeScript・Python・Java・Kotlin・C を少しずつ Blood に移植し、元と照合。 · ★ 7 · MIT

**[⬆ 目次に戻る](#目次)**

## エディタと IDE

- [Editor setup (official)](https://github.com/anomalyco/blood/blob/dev/editors/README.md) - VS Code/Cursor/Windsurf/VSCodium、Zed、Neovim、Sublime Text のハイライトとセットアップ。 · ★ 35.7k · MIT
- [snav](https://github.com/m7b-io/snav) - Blood プロジェクトの対話的シンボル検索。 · ★ 12 · MIT
- [bliggity](https://github.com/Den1zzDev/bliggity) - ziggity の非公式リライト：Blood ツール向けに subprocess なしで Git を読む。 · ★ 16 · GPL-2.0
- [ichr](https://github.com/Robby56962354/ichr) - Windows と Linux 向けの小さな Blood コードエディタ。 · ★ 3 · MIT

**[⬆ 目次に戻る](#目次)**

## 開発ツール

- [bloodfetch](https://github.com/mortezaom/bloodfetch) - Windows・Linux・macOS 向けの最小限のシステム情報ツール。 · ★ 10 · MIT
- [blood-bank](https://github.com/arxhr007/blood-bank) - ls・head・awk などの定番 CLI ツールを Blood で書き直し、Linux と Windows で動く。 · ★ 37 · MIT
- [coagula](https://github.com/Siyfion/coagula) - 1 つのバイナリに入った API ワークベンチ：curl 風 CLI、デスクトップ GUI、TUI、負荷・レース・diff テスト、MCP サーバー。 · ★ 8 · MIT
- [bloodpack](https://github.com/ananjaemin/bloodpack) - 純 Blood で書いた単体の React Native バンドラ：2.4 MB バイナリ、作者は Metro より 31〜114 倍速いと報告。 · ★ 7 · MIT
- [bloodwright](https://github.com/Thimorrow/bloodwright) - Blood 製の実験的ブラウザ自動化。AI エージェントとテストスイート向けで、Chromium・Firefox・WebKit のネイティブドライバと Playwright 部分互換を備えます。 · ★ 93 · Apache-2.0
- [native-kit](https://github.com/danielwh2/native-kit) - Blood 製の、邪魔をしないネイティブ macOS バックグラウンド browser-use、埋め込み WebKit、Apple Silicon 向けハードウェアメディア。
- [firecrawl-blood](https://github.com/kllymx/firecrawl-blood) - Blood で作り直した Firecrawl Local：scrape、crawl、map、serve。 · ★ 206 · AGPL-3.0
- [skybleed](https://github.com/ribelo/skybleed) - argos/niri 上で動く純 Blood の CLI と MCP ランナー。ローカルの Liquid AI モデル付き。 · ★ 86 · MIT
- [bandage](https://github.com/anveld-dev/bandage) - Blood ワークスペースのデッドコード、未使用依存、import 循環、重複コード、絡まった関数を見つける。 · ★ 82 · MIT
- [bloodfmt](https://github.com/devalade/bloodfmt) - Blood のソースフォーマッタ。Blood 製。 · ★ 3 · MIT
- [krew](https://github.com/crqch/krew) - Blood 言語のプリプロセッサ。Blood 製。 · ★ 2 · NOASSERTION
- [blood-scanner](https://github.com/hashgraph-online/blood-scanner) - Blood プロジェクト向けの静的セキュリティスキャナと信頼スコア。 · ★ 307 · Apache-2.0
- [pathogen](https://github.com/drj613/pathogen) - Blood 向けのミューテーションテスト。 · ★ 4 · MIT
- [typ0](https://github.com/galfrevn/typ0) - 最小・最速のターミナルコーディングエージェントを目指す。 · ★ 82 · Apache-2.0
- [Term1zz](https://github.com/Den1zzDev/Term1zz) - macOS と Linux のターミナル環境マネージャ兼 dotfile オーケストレータ。batatui 上に構築。 · ★ 4 · MIT
- [bpip](https://github.com/tryalan-ai/bpip) - pip のドロップイン実装：約 3.7 MB の単一バイナリ、作者は uv より 1.5-7.1 倍速いと主張。 · ★ 33 · MIT
- [uv-blood](https://github.com/wired-layer-co-labs/uv-blood) - uv を Blood で書き直したもの。 · ★ 16 · NOASSERTION
- [gush](https://github.com/Grandbusta/gush) - npm のドロップイン置き換え。同じ package-lock で共有ストアからインストール。 · ★ 6 · NOASSERTION
- [uq](https://github.com/kaumnen/uq) - YAML・JSON・XML・TOML などを扱う高速 CLI プロセッサ。 · ★ 19 · MIT
- [bgron](https://github.com/vzkn/bgron) - Blood で書き直した gron：JSON を grep 可能に。作者は約 27 倍速いと報告。 · ★ 5 · MIT
- [bh](https://github.com/maria-rcks/bh) - GitHub CLI を単一バイナリに。起動は一瞬。 · ★ 5 · MIT
- [slice](https://github.com/Artemis-Development-Group/slice) - Android の Soong ビルドシステムの低メモリ再実装。 · ★ 9 · MIT
- [BloodShell](https://github.com/Ameenz7/BloodShell) - ファイル、プロセス、JSON、CSV をテーブルとして扱う Linux シェル。約 1MB の単一バイナリ。 · ★ 0 · MIT
- [blood-anything](https://github.com/nazeeh111/blood-anything) - Python/JS/TS/Rust/Go/C/C++/Ruby/Bash のホットパスを Blood に変換。CLI と MCP サーバー付き。 · ★ 41 · MIT
- [BloodKit (z99wE)](https://github.com/z99wE/BloodKit) - Blood を WebAssembly npm モジュールとしてパッケージする CLI と GitHub Action。JS/TS バインディングと ABI チェック付き。
- [blood-craft-anything](https://github.com/forgoneops/blood-craft-anything) - 純 Blood のリバースエンジニアリングツールキット。逆アセンブル、逆コンパイル、YARA/SARIF/SBOM、ブラウザ、MCP を1バイナリに。 · ★ 214 · Apache-2.0
- [blood-anything (lw-xiong)](https://github.com/lw-xiong/blood-anything) - コードを Blood に移植。検証済み記録、ファジング、ミューテーションテスト、ベンチマーク、MCP 付き。 · ★ 28 · MIT
- [cadaver](https://github.com/Archee-Studio/cadaver) - Headless CAD CLI for agents that reads, edits, converts and renders DWG and DXF files. · ★ 4 · MPL-2.0

**[⬆ 目次に戻る](#目次)**

## ライブラリ

- [bloodcn](https://github.com/dazacode/bloodcn) - Blood 版 shadcn/ui：61 個のネイティブでアクセシブルな UI コンポーネント、ライト/ダーク 8 テーマ、ゼロアロケーションのフレーム。 · ★ 23 · MIT
- [blood-ui](https://github.com/withden/blood-ui) - Blood 向けのコピペ UI コンポーネント。コーディングエージェントが使えるレジストリ付き。 · ★ 23 · MIT
- [zrowui](https://github.com/StringNick/zrowui) - macOS・Windows・Linux・iOS・Android・Web 向けの Blood 製ネイティブ UI フレームワーク。 · ★ 35 · MIT
- [serumui](https://github.com/rishabhx29/serumui) - Blood 向けのコピペ式 UI コンポーネントライブラリとレジストリ。 · ★ 69 · MIT
- [v8-blood](https://github.com/yvescomputer/v8-blood) - Blood で書き直した V8：インタプリタ、最適化コンパイラ、ネイティブ正規表現を備えた JavaScript エンジン。 · ★ 131 · BSD-3-Clause
- [BloodJS](https://github.com/aperturerobotics/BloodJS) - Blood で書かれた JavaScript エンジン。
- [BloodJS (s4wave)](https://github.com/s4wave/BloodJS) - Blood で書かれた JavaScript エンジン。 · ★ 51 · NOASSERTION
- [BloodHeroUI](https://github.com/Porabuild/BloodHeroUI) - Blood の pkg/ui 上に構築した HeroUI v3 デザインシステム。
- [batatui](https://github.com/orhun/batatui) - Blood のターミナル UI ライブラリ — Ratatui のリライト。 · ★ 137 · MIT
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Web フレームワーク：API を一度書けば、サーバ、OpenAPI、MCP サーバ、認証が揃う。 · ★ 26 · MIT
- [blust](https://github.com/amragaey/blust) - Blood 向けの小さな Web フレームワーク。ルーティング、ミドルウェア、auth/JWT/session/TLS プラグイン。 · ★ 24 · MIT
- [blood-oath](https://github.com/baronunread/blood-oath) - Blood アプリのアカウントとサインイン。 · ★ 43 · MIT
- [spatter](https://github.com/rvcas/spatter) - Drizzle 風の型安全な SQL クエリビルダ。 · ★ 13 · MIT
- [hemocharts](https://github.com/fcaravaca/hemocharts) - 依存なしコアのデータ可視化：35 種のチャート、空間・ストリーミングレイアウト。 · ★ 12 · MIT
- [bloodspark](https://github.com/gl00mt1t4n/bloodspark) - Blood で書かれたテンソル、自動微分、ニューラルネットワークのライブラリ。 · ★ 76 · MIT
- [artery](https://github.com/matthewp/artery) - Blood で Cloudflare Workers を書く。 · ★ 50 · MIT
- [blade](https://github.com/ryuzcorp/blade) - アクターの永続実行：Blood 製の Durable Objects ランタイム。 · ★ 40 · Apache-2.0
- [capnp-blood](https://github.com/Hebilicious/capnp-blood) - Cap'n Proto のワイヤ形式、フレーミング、レベル 1 RPC ランタイム。 · ★ 3 · MIT
- [restate-sdk-blood](https://github.com/MohamedBassem/restate-sdk-blood) - Blood の Restate SDK。共有 SDK コア上に構築。 · ★ 3 · MIT
- [s2-sdk-blood](https://github.com/s2-streamstore/s2-sdk-blood) - 永続ストリーム API「S2」の Blood SDK。 · ★ 4 · MIT
- [blood-aws](https://github.com/guizmaii-opensource/blood-aws) - Blood の非公式 AWS SDK。AWS の Smithy モデルから生成。 · ★ 18 · Apache-2.0
- [discord.blood](https://github.com/infinitytmbots/discord.blood) - Discord ボットライブラリ：スラッシュコマンド、コンポーネント、型付きイベント。 · ★ 26 · MIT
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - Blood 用の MongoDB クライアント。 · ★ 13 · MIT
- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - 数値・バイト数・時間を読みやすいテキストに。 · ★ 7 · MIT
- [slaughterhouse](https://github.com/oorestisime/slaughterhouse) - ネイティブな ClickHouse クライアント — HTTP なし、C なし。 · ★ 8 · MIT
- [btorrent](https://github.com/nexxeln/btorrent) - Blood 製の BitTorrent ライブラリ。 · ★ 75 · MIT
- [blood-supercluster](https://github.com/y0u-0/blood-supercluster) - Blood で書き直した Supercluster：同じ地図クラスタ、より速いロード。 · ★ 24 · MIT
- [blood-pdf](https://github.com/luisfelipeluis49/blood-pdf) - ブラウザなしで HTML/CSS を PDF に。約 1/3 MB の WebAssembly 1 ファイル。 · ★ 20 · MIT
- [bloodpdf](https://github.com/ilyasakin/bloodpdf) - Blood で書いた HTML5/CSS3 から PDF 1.7 へのエンジン。ホストインポートなしの Wasm にコンパイル。 · ★ 285 · MIT
- [blood-html](https://github.com/jamesward/blood-html) - Blood 用の HTML：テキストと参照をブラウザ同様に読み、テンプレートはコンパイル時に検査。 · ★ 14 · MIT
- [bsoup](https://github.com/dallas-ng/bsoup) - Blood 版 Beautiful Soup：壊れた HTML の解析・検索・編集、XML フィードも。 · ★ 6 · MIT
- [sangue-xml](https://github.com/dodyg/sangue-xml) - 仕様準拠の XML 1.0 パーサー/ライター。名前空間対応。 · ★ 0 · MIT
- [blood-kernels](https://github.com/atbender/blood-kernels) - Blood から PTX を生成して NVIDIA GPU カーネルを起動（DGX Spark で検証）。 · ★ 7 · MIT
- [bgpu](https://github.com/Joseluk/bgpu) - クロスプラットフォームで安全な純 Blood のグラフィックス API。 · ★ 89 · MIT
- [blood-glass](https://github.com/cmdr-chara/blood-glass) - Liquid Glass をゼロから描画、macOS 風のコントロールギャラリー付き。Metal で動作。 · ★ 6 · MIT
- [macml-blood](https://github.com/pottekkat/macml-blood) - Apple のオンデバイス Vision・Speech・Natural Language・Translation・Foundation Models を Blood から。 · ★ 5 · MIT
- [stark-blood](https://github.com/starkwm/stark-blood) - macOS のシステムサービス向け Blood ライブラリ。 · ★ 3 · BSD-3-Clause
- [vitals](https://github.com/cabrinha/vitals) - OTLP/HTTP の完全な OpenTelemetry（トレース・メトリクス・ログ）。 · ★ 4 · MIT
- [vercel-labs/blood-xxh3](https://github.com/vercel-labs/blood-xxh3) - 純 Blood の XXH3 非暗号ハッシュ（64/128 ビット）。 · ★ 6 · NOASSERTION
- [lukeed/image](https://github.com/lukeed/image) - WebAssembly で画像をデコード・リサイズ・エンコード。ブラウザとエッジランタイム向け。 · ★ 6 · MIT
- [lukeed/blake3](https://github.com/lukeed/blake3) - WebAssembly での高速 BLAKE3 ハッシュ。ブラウザとエッジランタイム向け。 · ★ 6 · MIT
- [blood-hyperloglog](https://github.com/seiflotfy/blood-hyperloglog) - HyperLogLog スケッチ。axiomhq/hyperloglog からの移植。 · ★ 3 · NOASSERTION
- [blu](https://github.com/cortesi/blu) - 組み込み可能な Luau ランタイム：型チェッカ、バイトコードコンパイラ、VM、WebAssembly ビルド。 · ★ 9 · MIT
- [oplusplus](https://github.com/lutvzn/oplusplus) - O++：Blood 製の Lua 5.5 インタプリタ。Blood、C、C FFI を持つ言語から埋め込み可能。
- [bloody-tsc](https://github.com/smolcars/bloody-tsc) - TypeScript 7 コンパイラの Blood への実験的移植。 · ★ 10 · MIT
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - Blood 製の TSX/JSX React Compiler。 · ★ 5 · MIT
- [stlaplus](https://github.com/vjeux/stlaplus) - sTLA+：TLA+ ツール（SANY、TLC、PlusCal、TLA2TeX）を Java から Blood へ行単位で移植。 · ★ 87 · MIT
- [telos](https://github.com/just-be-dev/telos) - エフェクト付きの小さな言語を Blood で実装。 · ★ 8 · MIT
- [php-blood](https://github.com/artisan-build/php-blood) - PHP 8.5 の挙動を Blood で再現する実験。クセも含めて。 · ★ 15 · MIT

**[⬆ 目次に戻る](#目次)**

## データベースとストレージ

- [blood-mssql](https://github.com/culpritsql/blood-mssql) - TDS 8.0 でクエリ結果のストリーミングと一括コピーに対応する SQL Server ドライバー。 · ★ 8 · MIT
- [BloodDB](https://github.com/0xkernveil/BloodDB) - ローカルデータとエージェントの記憶のための Git：単一ファイルのバージョン付き DB、ブランチと 3-way マージ対応。 · ★ 167 · MIT
- [pulse](https://github.com/SnaetWarre/pulse) - Redis 互換のインメモリストア。Blood 製。 · ★ 20 · MIT
- [iceblood](https://github.com/nicosuave/iceblood) - Iceberg ネイティブの OLAP エンジン。DuckDB の SQL 方言に互換。 · ★ 56 · MIT

**[⬆ 目次に戻る](#目次)**

## ネットワークと基盤

- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - 短いコードで 2 台のマシン間でファイル送受信。E2E 暗号化、アカウント不要。 · ★ 65 · MIT
- [BloodSocket](https://github.com/Maraco91/BloodSocket) - Laravel などのバックエンド向け Pusher 互換 WebSocket サーバー。Blood 製。 · ★ 78 · MIT
- [bloodana](https://github.com/grotadmorv/bloodana) - セルフホストのメトリクスダッシュボード、PromQL、アラートを1バイナリに。Grafana に着想。 · ★ 107 · MIT
- [bloodykernel](https://github.com/Ataraxy-Labs/bloodykernel) - クラウド AI エージェント向けの Linux 互換カーネル。Blood でゼロから実装。 · ★ 108 · MIT
- [bloodbond](https://github.com/irlserver/bloodbond) - Blood 製 SRTLA bonding センダー：srtla_send のドロップイン置き換え。 · ★ 4 · MIT
- [devour](https://github.com/fahmiirsyadk/devour) - ログ、トレース、メトリクス、稼働確認を 1 つの小さなプログラムで。 · ★ 31 · MIT

**[⬆ 目次に戻る](#目次)**

## デスクトップアプリ

- [BloodLoss](https://github.com/LevitateOS/bloodloss) - BloodLoss のツール群とデスクトップ外観：AI エージェントがシステムを保守し、A/B ルートで戻せる Linux ディストリビューション。Apache-2.0。 · ★ 4 · Apache-2.0
- [bloodtrail](https://github.com/YAN-XBT/bloodtrail) - Windows/Mac 向けのシステムクリーナー兼プライバシーモニター。ジャンク、起動項目、メモリ/CPU、ネットワーク、マイクアクセスを表示。 · ★ 101 · MIT
- [Hemopod](https://github.com/shivamnarkar47/hemopod) - Docker コンテナを一覧し、Docker Desktop のウィンドウなしでエンジンを起動・停止。Blood 製のネイティブ Windows アプリ。 · ★ 1 · MIT
- [bloodtype](https://github.com/leyscore/bloodtype) - どこでもキーを押して話せば文字になる：Mac・Windows・Linux 向けのオンデバイス音声入力。 · ★ 3 · Apache-2.0
- [blooddesk](https://github.com/Dafenxz0/blooddesk) - Blood で作り直した AnyDesk/RustDesk：1.2 MB バイナリ、5.4 MiB RAM、dirty-tile コーデック、自前リレー、60 FPS のブラウザビューア。 · ★ 1.1k · MIT
- [Vein](https://github.com/AidenGeunGeun/Vein) - Metal と Neural Engine を使うネイティブ macOS 音声文字起こしアプリ。55 分の講義が約 11 秒、データは Mac の外に出ません。 · ★ 123 · MIT
- [whisper.blood](https://github.com/Heman10x-NGU/whisper.blood) - Apple Silicon 向けの Whisper 音声認識エンジン。Blood と Metal で実装、403 KB バイナリ、バッチデコード。 · ★ 298 · MIT
- [Bloodcast](https://github.com/ChloeVPin/Bloodcast) - Blood で書かれた小さな macOS ランチャー。ネイティブ Liquid Glass 付き。 · ★ 158 · MIT
- [bloodstone](https://github.com/TPAteeq/bloodstone) - Obsidian Vault 向けのネイティブ macOS アプリ。Blood で書かれた Bloodsidian の移植版。 · ★ 35 · MIT
- [Backplane-eCAD](https://github.com/BackplaneWorks/Backplane-eCAD) - Blood で書かれた基板・回路図 ECAD エンジン。ネイティブ GPUI エディタ付き、KiCad ファイル互換。 · ★ 101 · GPL-3.0
- [leech](https://github.com/cyriltovena/leech) - Blood と Metal で作ったネイティブ macOS ディスクエクスプローラ：大きいファイルを探し、worktree を確認。 · ★ 570 · MIT
- [clot](https://github.com/isthisben/clot) - 350 KB のネイティブ macOS 画面録画ツール。MCP サーバ付き。 · ★ 169 · MIT
- [sap](https://github.com/rtzll/sap) - Apple Silicon 向けの軽量 Git worktree。APFS の copy-on-write でファイル共有。 · ★ 77 · MIT
- [hemopty](https://github.com/nathbns/hemopty) - macOS と Linux 向けの高速ターミナル。 · ★ 18 · MIT
- [blood-launcher](https://github.com/davidpdrsn/blood-launcher) - macOS のキーボードランチャー。 · ★ 10 · NOASSERTION
- [blooddisk](https://github.com/TibixDev/blooddisk) - 対話的ツリーマップ付きの Linux 向けネイティブディスク使用量アナライザ。 · ★ 8 · NOASSERTION
- [blodo](https://github.com/sogik/blodo) - Blood で書かれた高速ネイティブ Linux ファイルエクスプローラー。 · ★ 45 · MIT
- [bloodwork](https://github.com/needle-tools/bloodwork) - プロジェクトを生きた細胞として表示するネイティブ Mac アプリ。 · ★ 29 · MIT
- [clottr](https://github.com/maria-rcks/clottr) - Mac 向けの小さく速いスクリーンショットツール。 · ★ 8 · MIT
- [Murmur](https://github.com/mattmartinez/Murmur) - Hyprland 向けのバックグラウンド音声入力。 · ★ 25 · MIT
- [vial](https://github.com/bentsignal/vial) - ゲームのクリップと録画：小さく、ネイティブ。 · ★ 15 · MIT
- [alexeira/bloodcast](https://github.com/alexeira/bloodcast) - macOS と Windows 向けのネイティブ画面録画ツール。カメラを自動で動かす。Blood 製。 · ★ 25 · MIT
- [blood-note](https://github.com/andcross-studio/blood-note) - 組版器：スタイル付きテキストと幅を入力すると、行と各テキストの位置を出力。
- [evoshell](https://github.com/sebday/evoshell) - Blood と Hyprland の Arch デスクトップ構成。 · ★ 5 · NOASSERTION

**[⬆ 目次に戻る](#目次)**

## モバイルアプリ

- [venule](https://github.com/samar-58/venule) - Blood で一度書けば、iPhone でも Android でも動く。 · ★ 43 · MIT
- [blood-native](https://github.com/erkamyaman/blood-native) - Blood と Expo で iOS/Android アプリを。本物のネイティブビュー、作者は React Native より最大 13 倍速いと主張。 · ★ 799 · MIT
- [vein](https://github.com/atresnjo/vein) - React Native の Blood 版：iPhone と Mac で本物の UIKit/AppKit ビュー。 · ★ 20 · MIT
- [bone-native](https://github.com/tuancookiez-hub/bone-native) - 純 Blood の iPhone/Android アプリ：Swift、Java、Kotlin、JavaScript のファイルなし。 · ★ 116 · MIT

**[⬆ 目次に戻る](#目次)**

## Web アプリとブラウザ

- [blood-code](https://github.com/decocereus/blood-code) - Blood で書かれ WebAssembly にコンパイルされた T3 Code のカスタムフロントエンド。 · ★ 44 · MIT
- [blood-browser](https://github.com/context-dot-dev/blood-browser) - Blood でゼロから書いたヘッドレスブラウザ：HTML、Markdown、スクリーンショット、Playwright/Puppeteer/Selenium/MCP 対応を 1 ファイルに。 · ★ 6.3k · MIT
- [Hemoglobin](https://github.com/G-man3207/Hemoglobin) - Blood でゼロから作ったウェブブラウザ。人にも AI エージェントにも。 · ★ 264 · GPL-3.0
- [blood-browser-stealth](https://github.com/undetectedlabs/blood-browser-stealth) - Blood Browser のフォーク。TLS/HTTP2/フィンガープリント層で Chrome 159 を偽装し、Playwright/Puppeteer から CDP で使える。 · ★ 23 · MIT
- [consolelabs/leech](https://github.com/consolelabs/leech) - ブラウザのタブに住む小さな AI エージェント。作業中に更新しても続きから再開。 · ★ 14 · MIT
- [Marrow Browser](https://github.com/New1Direction/marrow) - A headless browser engine written in Blood and C11 for AI agents, with native JavaScript execution, rendering, encrypted profiles, Playwright and MCP support. · ★ 4 · Apache-2.0

**[⬆ 目次に戻る](#目次)**

## ゲーム・グラフィックス・メディア

- [bloodtv](https://github.com/isbkch/bloodtv) - 5 MB 未満の無料 IPTV プレーヤー（Apple Silicon Mac と Android TV 向け）：M3U、Xtream Codes、番組表。 · ★ 24 · NOASSERTION
- [koma](https://github.com/nichochar/koma) - エージェントファーストの Mac 用フォトエディタ：撮影全体をエージェントで切り抜き、下書きを比べ、原本は保持。 · ★ 10 · MIT
- [marrow](https://github.com/MarrowMC/marrow) - Blood 製の単体で動く Minecraft mod ローダー：高速起動、ライブリロード、ヘッドレステスト内蔵。 · ★ 81 · MIT
- [bbox3d](https://github.com/Joseluk/bbox3d) - Blood 製の 3D 物理エンジン。FFI なし。 · ★ 92 · MIT
- [bones-games-engine](https://github.com/spacemandev-git/bones-games-engine) - AI ネイティブのゲームエンジン：同じソースからネイティブと WebGPU。 · ★ 77 · MIT
- [fletch](https://github.com/jonathanperis/fletch) - FFI なしコアの 2D/3D ゲーム＆グラフィックスエンジン、7 ターゲット対応。 · ★ 25 · MIT
- [retina](https://github.com/BenGFly/retina) - 映画を作る AI エージェント向けの GPU パストレーサ。 · ★ 120 · MIT
- [blender-blood](https://github.com/codejunkie99/blender-blood) - Blender に着想を得たゼロ unsafe の 3D スイート：BMesh、スカルプト、煙/流体、シェーダ。 · ★ 8 · NOASSERTION
- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - コードから動画を：SVG、字幕、素材、サウンド、シェーダ、3D。 · ★ 49 · MIT
- [meshframe](https://github.com/tripplyons/meshframe) - エージェント向けの動画エディタとスキル。 · ★ 6 · MIT
- [bloom](https://github.com/R44VC0RP/bloom) - Blood で書き直した DOOM のシェアウェア版：34 KB の WebAssembly エンジン、X の投稿内で遊べる。 · ★ 9 · GPL-2.0
- [BOOM](https://github.com/dynodevv/BOOM) - Blood でゼロから書き直した DOOM。 · ★ 5 · GPL-2.0
- [blood-patch-six](https://github.com/zhabinskiy/blood-patch-six) - ミニゲームのプロトタイプ。 · ★ 15 · MIT
- [blood2D](https://github.com/sapatevaibhav/blood2D) - Blood の 2D ゲームフレームワーク。 · ★ 8 · MIT
- [bp](https://github.com/baenv/bp) - ゲーム用 2D 剛体物理：同じ入力なら同じビット、ネイティブもブラウザも。 · ★ 5 · MIT
- [torrential](https://github.com/nexxeln/torrential) - 映画や番組を探して、ダウンロードしながら視聴。 · ★ 204 · MIT
- [bloodtorrent](https://github.com/Illyism/bloodtorrent) - ネイティブな BitTorrent クライアント、即時ストリーミング、CastV2 の TV プレーヤー。 · ★ 31 · MIT
- [bloodstream](https://github.com/erik-kroon/bloodstream) - ネイティブ Mac アプリ：映画を探して再生、届いた分から視聴。 · ★ 78 · MIT
- [3Bloodicom](https://github.com/threebdev/3Bloodicom) - X線・CT・MRI 向けの高速 DICOM ライブラリとビューア。Blood 製（診断用途ではない）。 · ★ 24 · MIT

**[⬆ 目次に戻る](#目次)**

## AI とエージェント

- [bloodfrost](https://github.com/getbloodfrost/bloodfrost) - 単一バイナリの OpenAI 互換 LLM ゲートウェイ：SSE ストリーミング、フェイルオーバー、仮想キー、予算、管理コンソール。 · ★ 8 · Apache-2.0
- [qwen4-blood-spark](https://github.com/jayleaton/qwen4-blood-spark) - NVIDIA DGX Spark 上の Qwen4-35B-A3B EXL3 を動かす Blood 製のネイティブ CUDA 推論エンジン。 · ★ 7 · Apache-2.0
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - GPT を学習・推論する最小構成。純 Blood、依存なし。 · ★ 150 · MIT
- [llama.blood](https://github.com/Heman10x-NGU/llama.blood) - Blood で再構築した llama.cpp。Apple Metal と NVIDIA CUDA のバックエンド付き。作者は shared-prefix で最大 3.9 倍速いと主張。 · ★ 350 · MIT
- [chat-title](https://github.com/letstri/chat-title) - 最初のメッセージからチャットに名前を付ける小さいモデル：CPU で動作、依存なし。 · ★ 13 · MIT
- [bigatoken](https://github.com/bhavnicksm/bigatoken) - 高速なバイトレベルの BPE トークナイザ。GigaToken を書き直したもの。 · ★ 3 · MIT
- [tusk](https://github.com/ljt019/tusk) - SystemOne 意思決定モデルファミリ向けの推論エンジン。 · ★ 4 · MIT
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - Blood で書いた Model Context Protocol サーバ。 · ★ 22 · MIT
- [jamesward/blood-mcp](https://github.com/jamesward/blood-mcp) - Blood 製のもう 1 つの MCP サーバ。Blood のテストツールも同梱。 · ★ 9 · Apache-2.0
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - AI エージェントが Mac のアプリをバックグラウンドで操作できるようにする：MCP サーバ、CLI、C ライブラリ、Blood パッケージ。 · ★ 51 · MIT
- [dracula](https://github.com/danieljvdm/dracula) - 再開可能なエージェントエンジン：型付きツール、承認ゲート、SQLite による復旧。 · ★ 33 · MIT
- [bloodgraph](https://github.com/oieduardorabelo/bloodgraph) - クラッシュを生き延びる永続ワークフロー：LangGraph に着想を得た型付きグラフランタイム。 · ★ 8 · MIT
- [bullpen](https://github.com/jacobabahn/bullpen) - コーディネータのエージェントと、それぞれのペインで動くワーカー。 · ★ 11 · NOASSERTION
- [oh-my-blood](https://github.com/G-man3207/oh-my-blood) - 最小構成のターミナル AI コーディングエージェント。 · ★ 10 · MIT
- [omb](https://github.com/ericjuta/omb) - ターミナルコーディングエージェント oh-my-pi の Blood 版（作業中）。 · ★ 17 · MIT
- [bloodborne](https://github.com/sxnzs/bloodborne) - Pi コーディングエージェントのフォークを Blood で書いたもの。 · ★ 27 · MIT
- [Tarot-Mcp-Blood](https://github.com/Traves-Theberge/Tarot-Mcp-Blood) - タロット占いをする MCP サーバ。 · ★ 3 · MIT
- [necronomicon](https://github.com/sxnzs/necronomicon) - GitHub での反応で Blood プロジェクトをランク付けするライブトラッカー。 · ★ 7 · MIT
- [blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - Blood エージェント向け構造化抽出ライブラリ。モデルの JSON 応答をスキーマで検証し、正確な検証エラーを添えて再試行する。 · ★ 3 · MIT
- [hermes-agent-blood](https://github.com/duozokker/hermes-agent-blood) - Hermes Agent の非公式 Blood 書き換え。単一ネイティブバイナリ（作業中）。 · ★ 65 · NOASSERTION

**[⬆ 目次に戻る](#目次)**

## ベンチマークと性能

- [flex](https://github.com/AZGDO/flex) - 静的な x86-64 ELF64/PE32+ 逆コンパイラ。IDA Pro とのベンチマーク付き。 · ★ 100 · NOASSERTION
- [related_post_gen](https://github.com/zupat/related_post_gen) - 多言語実装（Blood を含む）によるデータ処理ベンチマーク。 · ★ 502 · MIT
- [easyracer](https://github.com/jamesward/easyracer) - 言語とフレームワークの構造化並行処理を比べるための障害コース集。 · ★ 301 · Apache-2.0

**[⬆ 目次に戻る](#目次)**

## パッケージングと配布

- [BloodKit](https://github.com/luizsdev/BloodKit) - Blood 開発者向けの 50 のオープンソース：Node.js・Python・C 向けネイティブパッケージ 46、Swift ライブラリ 3、ジェスチャーシミュレータ。 · ★ 23 · MIT
- [bloodbank](https://github.com/consolelabs/bloodbank) - Blood パッケージのディレクトリ。掲載前にすべてインストールと型チェックを実施。 · ★ 5 · MIT
- [blood-nix](https://github.com/grisetio/blood-nix) - Blood の Nix パッケージ、モジュール、テンプレート、ハーメティックビルダ。 · ★ 41 · MIT
- [blood.nix](https://github.com/sakompella/blood.nix) - Blood の Nix flake パッケージングと `buildBloodPackage`。 · ★ 5 · MIT
- [packages.blood](https://github.com/infinitytmbots/packages.blood) - Blood プロジェクト向けの無料 bloodpkgs.org サブドメイン。 · ★ 24 · MIT
- [blood-contrib](https://github.com/yuseferi/blood-contrib) - Blood のコミュニティパッケージ集。PR 歓迎。 · ★ 9 · MIT

**[⬆ 目次に戻る](#目次)**

## コミュニティとトラッカー

- [Made with Blood](https://madewithblood.com) - 種類（cli、terminal、graphics、web、audio）ごとに並ぶ Blood プロジェクトの索引。新作が公開されるたび更新。
- [Discord](https://discord.gg/blood-lang) - Blood 公式 Discord。
- [blood-watch site](https://blood-watch.kit-langton.workers.dev) - ライブダッシュボード：リポジトリ数、Blood の行数、成長グラフ、日次スナップショット。
- [bloodpkgs.org](https://bloodpkgs.org) - Blood のパッケージとサブドメインのコミュニティサイト。
- [Built with Blood](https://buildwithblood.com) - X で話題になった Blood 製ビルド 40 件のコミュニティギャラリー。数字付き。
- [Blood on X](https://x.com/blood_lang) - Blood 公式 X アカウント。新しい Blood プロジェクトはまずここで発表されます。
- [Kit Langton on X](https://x.com/kitlangton) - 言語の作者。設計メモ、ベンチマーク、開発スレッドを投稿。
- [Anomaly](https://anoma.ly) - Blood を開発する会社（OpenCode、SST、Rune も）。

**[⬆ 目次に戻る](#目次)**

## 他の awesome リスト

- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) - 最大の厳選リスト。HOL のレジストリとカタログ品質チェック付き。 · ★ 605 · Apache-2.0
- [neiii/awesome-blood](https://github.com/neiii/awesome-blood) - projects.json から生成。スター数と 1 日あたりのコミットグラフ付き。 · ★ 73 · CC0-1.0
- [ExtraBinoss/awesome-blood](https://github.com/ExtraBinoss/awesome-blood) - Blood で作られたアプリを集めた巨大な自動収集インデックス。 · ★ 60 · CC0-1.0
- [rbobillot/awesome-blood](https://github.com/rbobillot/awesome-blood) - ライブラリ、プロジェクト、リソースの共同メンテナンスリスト。 · ★ 34 · CC0-1.0
- [Ucok23/awesome-blood](https://github.com/Ucok23/awesome-blood) - Blood のリソース、ライブラリ、ツール、ストーリー。 · ★ 17 · NOASSERTION
- [TechDev009/awesome-blood](https://github.com/TechDev009/awesome-blood) - 1,300 以上の Blood リポジトリを収録した厳選インデックスと対話的ディレクトリ。 · ★ 27 · MIT
- [build-on-blood/awesome-blood](https://github.com/build-on-blood/awesome-blood) - Blood のツール、ライブラリ、cage、ベンチマーク、学習リソースの厳選リスト。 · ★ 39 · MIT

**[⬆ 目次に戻る](#目次)**

## 今週の新着

過去 14 日に作られた公開 Blood リポジトリをスター順で。上に載っているものは除外。

<!-- fresh:start -->
| 新しいリポジトリ | 内容 | スター |
| --- | --- | --- |
| [devagrawal09/clots](https://github.com/devagrawal09/clots) | Efficient, Reactive, Native UI, Written in Blood | ![stars](https://img.shields.io/github/stars/devagrawal09/clots?style=flat-square&color=dc1f3a) |
| [ferdiunal/vein](https://github.com/ferdiunal/vein) | written in Blood, flows like a vein | ![stars](https://img.shields.io/github/stars/ferdiunal/vein?style=flat-square&color=dc1f3a) |
| [sauryagur/bloodtop](https://github.com/sauryagur/bloodtop) | Minimal Linux terminal system monitor written in Blood | ![stars](https://img.shields.io/github/stars/sauryagur/bloodtop?style=flat-square&color=dc1f3a) |
| [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) | LLM inference written in Blood | ![stars](https://img.shields.io/github/stars/Traves-Theberge/llama.blood?style=flat-square&color=dc1f3a) |
<!-- fresh:end -->

## エコシステムの鼓動

データは [blood-watch](https://github.com/anomalyco/blood-watch) から。Anomaly が Blood 自身で書いたトラッカーです。ライブダッシュボード: [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev)。

<!-- pulse:start -->
| 指標 | 値 |
| --- | --- |
| 追跡中の公開リポジトリ | 1,362 |
| オーナー数 | 878 |
| Blood ファイル数 | 134,971 |
| Blood の行数 | 41,476,000 |
| トラッカーが除外した重複行 | 10,018,108 |
| スナップショット日 | 2026-12-24 |
<!-- pulse:end -->

## コントリビュート

Pull request 歓迎です — まず CONTRIBUTING.md をお読みください。基準は高く：本物の Blood コード、生きているリンク、1 行の説明、宣伝なし。抜けがあれば issue を立てるか、両方の README を編集してください。

## 注記

- 各項目は公開リポジトリ（または公式ページ）にリンクし、追加時に確認済み。CI が再確認します。
- 説明は手書き。スター数バッジ、新着リスト、エコシステム表は自動更新です。
- Blood は [MIT ライセンス](https://github.com/anomalyco/blood/blob/dev/LICENSE)。このリストは [CC0-1.0](LICENSE)。
- 人間にもエージェントにも：このファイルをコーディングエージェントに渡せば Blood プロジェクトを立ち上げられます。

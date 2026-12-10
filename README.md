# Guardrail Lab サイト

AI駆動開発における多層ガードレール（L1〜L5）の研究を紹介する公開サイトのソースです。GitHub Pages で `main` ブランチをそのまま配信しています。

## 構成

| ファイル | 内容 |
|---|---|
| `index.html` | 研究の概要と主な検証結果 |
| `overview.html` | 経営者や非エンジニア向けの読み物 |
| `report.html` | 技術レポート（L3とL4の測定、設計、利用事例） |
| `mode-comparison.html` | 2つの検査方式の比較とSecurity Graph |
| `context-selection.html` | AIレビューに追加で渡すファイルの選定とSecurity Graphの連続試験 |
| `implementation-guide.md` | AIに渡せる導入ガイド |
| `versions/` | 過去に公開した資料の保存先 |
| `research.html` | 旧レポートからの転送ページ |
| `assets/style.css` | スタイル |

ビルド手順はありません。静的なHTMLとCSSだけで、外部のスクリプトは読み込みません。

## 公開した資料の保存先

通常のURLで、研究の方針、検証の過程、結果を通して読めます。`versions/v1/` には、公開コミット [`a937753`](https://github.com/guardrail-labo/guardrail-lab-site/commit/a93775334c5e828e2bc377c767b5edc01d4fa729) のファイルを保存しています。

## このリポジトリに含まれないもの

検査器、共通CLI、CIテンプレート、脆弱性情報DB、評価データと評価結果の原本は、非公開のリポジトリで管理しています。レポートの数値はそこから転記したものです。

## ライセンス

サイトの文章、導入ガイド、HTMLとCSSは [CC BY 4.0](LICENSE) で利用できます。出典として「Guardrail Lab」を示してください。

レポートが引用・参照している第三者の資料、データセット、名称や商標は、このライセンスの対象外です。それぞれの提供元の条件に従ってください。

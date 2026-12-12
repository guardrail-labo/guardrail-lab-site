# Guardrail labo

AIが書いたコードを、どう確かめてから取り込むか。Guardrail laboは、開発チームがAIにどこまで任せ、何を人が確かめるかを研究しています。実験の手順と結果を公開しています。

[公開サイト](https://guardrail-labo.github.io/guardrail-lab-site/) · [やさしい解説](https://guardrail-labo.github.io/guardrail-lab-site/overview.html) · [技術レポート](https://guardrail-labo.github.io/guardrail-lab-site/report.html) · [導入ガイド（Markdown）](https://guardrail-labo.github.io/guardrail-lab-site/implementation-guide.md)

## 何を調べているか

作業前にAIへの方針（L1）と実行権限（L2）を決めます。変更後は、コードを動かさずに調べる静的検査（L3）と、仕様や関連ファイルも読んで根拠を示すAIレビュー（L4）を組み合わせる設計です。最後に人がマージを承認します（L5）。

- **静的検査でどこまで見つかるか。** Java・Pythonの公開テスト1,181件で、対象の弱点がある550件のうち529件を検出しました。対象の弱点がない631件では61件に指摘が出ました。 [評価条件と結果](https://guardrail-labo.github.io/guardrail-lab-site/report.html#results)
- **AIにどんな情報を渡すと判断が変わるか。** 架空の変更のうち弱点を含む24件を、条件ごとに3回ずつレビューしました。対象の弱点を指摘したのは、変更ファイルだけで27/72回、人が選んだ関連ファイルも渡すと70/72回でした。実際の開発で修正を求めた事例も別に調べています。 [追加実験](https://guardrail-labo.github.io/guardrail-lab-site/report.html#l4-followup) · [開発での利用事例](https://guardrail-labo.github.io/guardrail-lab-site/report.html#l4-case)
- **どのファイルを調べるか。** 架空のアプリ6件では、CIで全体を調べる方法とGitHub APIで変更分を読む方法を模擬し、同じ変更ファイルに絞ると指摘が一致しました。公開12プロジェクトでの別の実験では、過去に一緒に編集された履歴が、次回も一緒に変わるファイルを探す手がかりになりました。今回編集されていない参照先を探す場合は、名前や場所から選ぶ方法との差は小さくなりました。 [検査方式の比較](https://guardrail-labo.github.io/guardrail-lab-site/mode-comparison.html) · [関連ファイルの選定実験](https://guardrail-labo.github.io/guardrail-lab-site/context-selection.html)

検出の数字は、各実験で使ったデータと条件に対する結果です。導入先では、対象言語や検査範囲、指摘の扱いを実際の開発に合わせて確認します。

## 自社の開発で試す

導入ガイドを普段使っているAIに渡すと、自社の言語・CI・情報共有の条件をもとに、最初の1リポジトリで試す設定案と、検査結果を誰が確認するかを整理できます。まずは通知だけで試し、マージの必須条件にするかはチームで判断します。 [導入ガイド](https://guardrail-labo.github.io/guardrail-lab-site/implementation-guide.md)

## このリポジトリについて

公開サイトの文章、導入ガイド、HTMLとCSSを管理しています。ビルド手順はなく、GitHub Pagesが `main` を配信します。検査器、共通CLI、CIテンプレート、脆弱性情報DB、評価データと結果の原本は研究用の非公開リポジトリで管理しています。

過去に公開した資料は `versions/` から読めます。初版 `versions/v1/` は公開コミット `a937753` の保存版です。`research.html` は旧レポートURLからの案内に使っています。 [過去の公開資料](https://guardrail-labo.github.io/guardrail-lab-site/versions/) · [初版時点のコミット](https://github.com/guardrail-labo/guardrail-lab-site/commit/a93775334c5e828e2bc377c767b5edc01d4fa729)

## ライセンス

サイトの文章、導入ガイド、HTMLとCSSは [CC BY 4.0](LICENSE) で利用できます。出典として「Guardrail labo」を示してください。

レポートで参照する第三者の資料、データセット、名称や商標には、それぞれの提供元の条件が適用されます。

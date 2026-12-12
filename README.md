# Guardrail Labo

AIが書いたコードを、どう確かめてから取り込むか。Guardrail Laboは、開発チームがAIにどこまで任せ、何を人が確かめるかを研究しています。実験の手順と結果を公開しています。

## プロジェクトの全体方針

Guardrail Laboでは、研究の記録、成果報告、メディア記事を次の3か所で管理します。ChatGPT・Claude・Museで作業を始めるときは、この節で目的を確かめ、作業先のREADMEで手順を確認してください。役割や読者が変わったときは、この節を更新します。

| リポジトリ | 役割 |
| --- | --- |
| ① [guardrail-labo](https://github.com/guardrail-labo/guardrail-labo)（非公開） | L1〜L5のガードレールを設計・実装し、実験で確かめる。研究の問い、条件、測定結果、未解決の点と次の検証を記録する。 |
| ② [guardrail-lab-site](https://github.com/guardrail-labo/guardrail-lab-site)（ここ） | ①の成果を公開する。何を試し、どこまで確かめられたかを、読者に合わせて伝える。 |
| ③ [guardrail-labo-media](https://github.com/guardrail-labo/guardrail-labo-media) | 研究で生まれた一つの問いを1本の記事で扱う。前半は非エンジニアが読める具体的な話、後半はエンジニアが方法と根拠を追える技術編とする。記事を通じて企業からの相談や問い合わせにつなげる。 |

**②の成果報告は、読者に合わせて3ページに書き分けます。**

- [プロジェクト概要](https://guardrail-labo.github.io/guardrail-lab-site/)は、初めて訪れた人が、取り組みの目的・5層の仕組み・いま分かっていることを見渡せるページです。
- [技術レポート](https://guardrail-labo.github.io/guardrail-lab-site/report.html)は、エンジニア向けに研究の問い、方法、結果、限界を論文形式で示します。専門用語や数値は、読んだ人が自分の言葉で説明できるように書きます。
- [やさしい解説](https://guardrail-labo.github.io/guardrail-lab-site/overview.html)は、経営者や非エンジニアが、身近な場面から取り組み全体の意味をつかめる読み物です。

3ページを横断する[研究成果一覧](https://guardrail-labo.github.io/guardrail-lab-site/findings.html)では、問いごとに今の見解と、最初の検証からの経緯を読めます。

**成果を伝えるときは、判断の根拠も伝えます。** 数値には対象・分母・測定条件を添えます。見逃し、誤検知、未採点の例や、期待した効果が出なかった条件も記録し、次に何を確かめるかを示します。原本を読めない場合は、②で公開済みの結果を根拠にします。③で研究結果を扱うときは、読者が確かめられる②の該当箇所にリンクします。実プロジェクトの事例は、顧客や個別機能を特定できない形で紹介します。

## 研究成果を更新するとき

1. `findings.html` では一つの問いを一つの `article` にまとめます。新しい問いには固有のIDを付け、目次にもリンクを追加します。
2. 最初の検証の要約を残し、追試のたびに `ol.finding-steps` の末尾に `li` を足します。見出しは「実在するコードでの検証」のように何を試したかが分かる言葉にします。各段階に固有のIDを付け、当時の条件・結果・その時点での解釈と、根拠を読める公開資料へのリンクを残します。測定日は技術レポートで管理します。
3. 追試で見方が変わったら、以前の要約を経緯に残したうえで、冒頭の見解と末尾の「次の問い」を更新します。誤りの訂正は該当箇所に明記します。既存のIDを維持すると、[最初の検証](https://guardrail-labo.github.io/guardrail-lab-site/findings.html#related-files-first)を後から直接参照できます。
4. トップの「検証を重ねて分かったこと」には代表的な問いを選び、最初の結果と今の見解を短く載せます。掲載中の問いに追試を足したら、トップの見解と一覧へのリンクも同じPRで確認します。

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

サイトの文章、導入ガイド、HTMLとCSSは [CC BY 4.0](LICENSE) で利用できます。出典として「Guardrail Labo」を示してください。

レポートで参照する第三者の資料、データセット、名称や商標には、それぞれの提供元の条件が適用されます。

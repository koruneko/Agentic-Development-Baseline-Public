# 人向けプロジェクト Read Model

Requirement level: **OPTIONAL**
Maturity: **EXPERIMENTAL**
Scope: **PROJECT**

このガイダンスは、正本となる知識が複数の場所に意図的に分散しているリポジトリで、現在のプロジェクト状態を人が短時間で把握するための、簡潔な人向け Read Model を定義します。

目的は、**人の認知負荷を下げつつ、第二の正本を作らないこと**です。

代表例として `docs/PROJECT_STATUS.md` を利用できますが、Baseline はこのファイル名や配置を必須にはしません。

## 解決したい問題

適切に設計されたリポジトリでは、次の情報が分離されていることがあります。

- 現在の挙動 / 利用方法
- normative architecture
- 将来計画
- Feature requirements
- durable decisions
- verification evidence

この分離はauthorityとAgent behaviorの観点では有効ですが、「今なにが実装済みか」「何が未完了か」を短時間で確認したい人にとっては、複数の文書を横断する負荷になります。

一方、それらを別の文書へ丸ごとコピーすると、document drift と dual authority のリスクが発生します。

Human-facing Read Model は、人向けステータス文書を **authoritative repository knowledge から導出したprojection** として扱うことで、この問題を解消します。

## 基本パターン

情報の流れは一方向にします。

```text
Authoritative project sources
  ├─ current behavior / usage
  ├─ normative architecture
  ├─ roadmap / backlog
  ├─ feature requirements
  ├─ decisions
  └─ verification evidence
             │
             ▼
Human-facing project read model
```

Read Model は要約やリンクを提供できますが、読みやすいことを理由にauthorityを持ちません。

Read Model とauthoritative sourceが矛盾した場合は、authoritative sourceを優先し、Read Model側を更新します。

## 含めると有用な内容

短時間で読める量に保ちます。例えば次のような構成が有用です。

- **概要** — プロジェクトの目的と現在のdelivery shape
- **現在の実装チェックリスト** — 実装済みcapability。ただし網羅的な品質保証を意味させない
- **Capability / quality snapshot** — 実装状態とverification、人による評価を分離
- **現在の開発フォーカス** — 現在対応中または合意済みfollow-upのみ
- **Verification snapshot** — 最近のdurable evidenceと重要な限界
- **既知の制約 / 未解決項目**
- **詳細の正本への導線**
- **Status language** — Implemented / Verified / Partially verified / Human Play / Planned / Backlog などの定義

Read Modelを自己完結させるためだけに、長いacceptance criteria、architecture rule、verification log、implementation descriptionをコピーしないでください。

## Authority rules

このパターンを採用する場合は、次の順序を守ります。

1. 先にauthoritative sourceを更新する
2. material changeに関係するcurrent authoritative sourcesを読み直す
3. Read Modelではmaterially変化したsummaryだけを更新する
4. 詳細を複製せず、authoritative sourceへリンクする
5. repository evidenceから確認できない事実は推測せず unknown / unverified とする
6. Read Modelと整合させるためだけにauthoritative requirement、architecture decision、verification resultを書き換えない

Read Modelは、authority migrationではなくdescriptive convenienceです。

## 承認判断に必要な情報の非欠落

要約・俯瞰・可視化（表や図を含む）によって認知負荷を下げる場合でも、人間が承認判断に要する要素を見えなくしてはなりません。

- 承認判断に影響する情報を省略する場合は、省略範囲と理由を明示し、件数が意味を持つ場合は件数も示して、根拠・未解決事項・承認対象へ直接辿れる導線を保つ
- 一次情報から確認できない関係や状態を、確定した事実のように描画・記載しない
- 承認時には、俯瞰表示だけで判断させず、承認対象・根拠・未解決事項・既知の重大な影響を確認でき、文書やコード変更が対象の場合は原文・全文・差分へ直接到達できる状態を保つ

関連するoptional guidance: 検証状態や残課題の記録先の一例は [project artifact layout](project-artifact-layout.md)（採用した場合のみ。権威ある記録先はプロジェクトが指定した場所であり、issue / 作業項目システム等でもよい）、verified scoped outcomeと未完了の区別の適用支援は [bounded agent autonomy](bounded-agent-autonomy.md) を参照します（検証の意味そのものはCOREの `verification.md` 等が持ちます）。Read Modelは、プロジェクトが権威として指定した情報源から導出する要約であり、その場所を問わず、置き換えではありません。

## Maintenance trigger

永続的なRead Modelを採用するProjectでは、更新責務をeffective agent guidanceから発見できるようにすることを推奨します。

有効だったtriggerの例:

> current product capability、delivery status、planning state、verification state のいずれかがmaterially変わった場合、authoritative sourcesを先に更新し、そのcurrent sourcesからHuman-facing Read Modelをrefreshする。

このtriggerは狭く保ちます。trivial changeのたびにrepository全体のdocumentation searchを必須にはしません。

Reviewやconvergenceでcurrent-state documentationの矛盾が見つかった場合は、その矛盾を解消するのに必要な範囲までsearch scopeを広げます。その際、正しいhistorical recordは保持します。

Historical evidenceは当時の時点を維持してください。後から実装された状態で過去を書き換えるのではなく、「このverification時点では...」のような時間軸を明示し、後続evidenceへリンクすることを推奨します。

## Agentによる保守または生成

日常的なMarkdown更新を人が担うより、Agentが保守するか、authoritative sourceから生成することを推奨します。

どちらの場合も、次を満たす必要があります。

- authoritative sourcesが明確である
- 生成 / 保守がauthorityを暗黙に変更しない
- 出力がreview可能である
- staleまたは矛盾したsummaryを検出・修正できる

完全生成型にするとdriftをさらに減らせる可能性がありますが、このガイダンスはgeneration infrastructureを必須にはしません。

## 採用しない方がよいケース

このoptional guidanceが存在するだけを理由に、Read Modelを追加しないでください。

例えば次の場合は不要な可能性があります。

- repositoryが小さく、current stateがすでに容易に把握できる
- 既存dashboardやwork-management viewが同じ役割を果たしている
- ほぼ1つのauthoritative sourceを複製するだけになる
- maintenance burdenがorientation benefitを上回る

## 評価

このパターンはEXPERIMENTALなので、benefitとburdenの両方を観測します。

有用な観測例:

- 人がcurrent delivery / verification / gapsをより短時間で把握できるか
- material change後にAgentがRead Modelを発見してrefreshするか
- Read Modelがstaleになる頻度
- reviewerがRead Modelをauthoritative sourceと誤認しないか
- maintenanceが不要なdocumentation churnを生まないか
- 別Projectや別Agent surfaceでも同様に機能するか

1回の成功だけから広い信頼性を推定しないでください。

## 評価の限界

初期試行では更新漏れがあり、読み手からは負担が軽くなったという感想も得られました。負担の変化は定量化していません。異なる環境で同じ効果が得られるかは未確認です。

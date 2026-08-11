# sci-feasibility-report-skill

## 中文

一个用于撰写或修订科研课题「可行性报告」（开题/立项/研究生课题）的 Codex
Skill，将**生物信息学筛查**与**湿实验规划**整合到同一份报告中。它内置标准
十二节结构（立项依据、生信验证全过程、新颖性与竞争力分析、湿实验设计与
可行性分析等）、PDF 排版工具与报告模板，强调「证据先于结论、诚实呈现
阴性结果、主动回应新意质疑」。

## English

A Codex skill for writing or revising scientific research feasibility reports
(proposals, thesis topics). It integrates **bioinformatics screening** with
**wet-lab experimental planning** into one document, with a standard 12-section
structure (literature foundation, full bioinformatics validation pipeline,
novelty & competitiveness analysis, wet-lab design and feasibility analysis),
a Markdown-to-PDF typesetting tool, and a report template. It emphasizes
evidence-before-conclusion, honest reporting of negative results, and proactive
responses to novelty challenges.

## 日本語

研究課題の「実現可能性報告書」（計画・申請・大学院テーマ）を作成・改訂する
ための Codex スキルです。**バイオインフォマティクス解析（スクリーニング）**
と**湿実験計画**を1つの報告書に統合します。標準12セクション構成
（文献根拠、生信検証の全過程、新規性・競争力分析、湿実験計画と実現可能性
分析など）、Markdown→PDF の組版ツール、報告書テンプレートを同梱。
「エビデンス先行・陰性結果の正直な記載・新規性の疑問への積極的対応」を
重視します。

## Structure

```
SKILL.md                                  # 触发描述 + 工作流程 + 质量规则
agents/openai.yaml                        # UI metadata
references/report-structure.md            # 分节撰写规范（逐节示例与常见错误）
scripts/md_to_pdf.py                      # Markdown -> 排版 PDF
assets/template-feasibility-report.md     # 报告骨架模板
```

## Usage

Ask Codex: “写一份可行性报告” / “把这个课题做成可行性报告” / "write a
feasibility report for this project". The skill will produce a Chinese
Markdown report plus a typeset PDF.

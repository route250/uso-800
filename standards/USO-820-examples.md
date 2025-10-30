# USO-820 使用例集

このドキュメントは、USO-820品質表示規格の実践的な使用例を示します。

---

## 例1: 個人ブログ記事

### ラベル: USO-820-A1X

```markdown
---
title: "AIとの付き合い方"
uso820:
  label: "USO-820-A1X"
  generation:
    level: "A"
    description: "AI主導生成"
  validation:
    level: "1"
    description: "軽微確認"
  warranty:
    level: "X"
    description: "無保証"
  created: "2025-10-30"
  ai_tool: "ChatGPT-4"
---

# AIとの付き合い方

[USO-820-A1X] 🤖 この記事はAIが生成し、軽く目を通しただけです。
参考程度にお読みください。

本文...
```

---

## 例2: 技術記事（Qiita/Zenn風）

### ラベル: USO-820-A2Y

```markdown
---
title: "PythonでUSO-800規格を実装する"
tags: ["Python", "AI", "USO-800"]
uso820:
  label: "USO-820-A2Y"
---

# PythonでUSO-800規格を実装する

┌─────────────────────────────────┐
│  USO-820 品質表示              │
├─────────────────────────────────┤
│  ラベル: USO-820-A2Y          │
│  🤖 AI主導生成                   │
│  ✓ 通常検証済み                 │
│  ⚠️ 部分保証                     │
│  生成日: 2025-10-30           │
│  検証者: @yamada                │
└─────────────────────────────────┘

**免責**: 本記事はAIが主に生成し、筆者が内容を確認・修正しています。
コード例は動作確認済みですが、本番環境での使用は自己責任でお願いします。

## はじめに

<!-- 人間が書いた部分 -->
この記事では、USO-800規格をPythonで実装する方法を解説します。

<!-- USO-820:AI-START -->
## 実装方法

以下のコードは、USO-801評価器の基本実装です：

\`\`\`python
class USO801Evaluator:
    def __init__(self):
        self.propositions = []
\`\`\`
<!-- USO-820:AI-END -->

## まとめ

<!-- 人間が書いた部分 -->
実際に使ってみて、フィードバックをいただけると嬉しいです。
```

---

## 例3: 企業の技術文書

### ラベル: USO-820-B3Z

```markdown
---
title: "API設計ガイドライン v2.0"
document_type: "公式ドキュメント"
uso820:
  label: "USO-820-B3Z"
  generation:
    level: "B"
    description: "AI・人間協働"
    percentage: 40  # AI 40%, Human 60%
  validation:
    level: "3"
    description: "厳密検証"
    validator: "技術部レビュー委員会"
  warranty:
    level: "Z"
    description: "全体保証"
  created: "2025-10-30"
  ai_tool: "GitHub Copilot"
  review_process: "3回の内部レビューと外部専門家レビュー"
---

# API設計ガイドライン v2.0

**文書品質**: USO-820-B3Z

┌─────────────────────────────────┐
│  USO-820 品質表示              │
├─────────────────────────────────┤
│  ラベル: USO-820-B3Z          │
│  🤝 AI・人間協働                  │
│  ✓✓ 厳密検証                     │
│  ✓ 全体保証                     │
│  生成日: 2025-10-30           │
│  検証者: 技術部レビュー委員会           │
└─────────────────────────────────┘

**品質保証宣言**:
本文書の内容はすべて検証済みであり、当社として内容の正確性を保証します。
誤りが発見された場合は速やかに訂正いたします。

## 概要
（人間とAIが協働して作成した内容）
```

---

## 例4: 学術論文での開示

### ラベル: USO-820-C3Z

```markdown
---
title: "Large Language Modelsの信頼性評価に関する研究"
authors: ["山田太郎", "佐藤花子"]
uso820:
  label: "USO-820-C3Z"
  generation:
    level: "C"
    description: "人間主導・AI補助"
    ai_contribution: "文献調査の補助、英文校正、図表の生成"
  validation:
    level: "3"
    description: "厳密検証"
    validator: "査読委員会および著者"
  warranty:
    level: "Z"
    description: "全体保証"
  created: "2025-10-30"
  ai_tools: ["ChatGPT-4", "Claude", "Grammarly"]
---

# Large Language Modelsの信頼性評価に関する研究

**AI使用開示**: USO-820-C3Z

本論文は著者が主に執筆し、AIツールを以下の用途で使用しました：
- 文献調査の補助（ChatGPT-4）
- 英文校正（Grammarly）
- 図表の生成（Claude）

すべての内容は著者が検証し、責任を持ちます。

## Abstract
（完全に人間が書いた内容）

## 1. Introduction
（人間が書き、AIが英文校正した内容）
```

---

## 例5: ソーシャルメディア投稿

### ラベル: USO-820-A0X

```markdown
🤖 [USO-820-A0X] AIが生成した投稿です（未検証）

USO-800規格について面白い発見をしました！
嘘を標準化するって、メタ的で面白いですよね...

#AI #USO800 #嘘八百

⚠️ この投稿は完全にAI生成で、内容の正確性は保証しません
```

---

## 例6: README.mdでの使用

### ラベル: USO-820-B2Y

```markdown
# My Awesome Project

[![USO-820](https://img.shields.io/badge/USO--820-B2Y-yellow)](https://github.com/route250/uso-800)

## About This Document

┌─────────────────────────────────┐
│  USO-820 品質表示              │
├─────────────────────────────────┤
│  ラベル: USO-820-B2Y          │
│  🤝 AI・人間協働                  │
│  ✓ 通常検証済み                 │
│  ⚠️ 部分保証                     │
└─────────────────────────────────┘

このREADMEは、著者とAIが協働で作成しました。
コード例は動作確認済みですが、AI生成部分については保証外です。

## Installation

<!-- 人間が書いた部分 -->
\`\`\`bash
pip install my-awesome-project
\`\`\`

## Usage

<!-- USO-820:AI-START -->
\`\`\`python
from my_awesome_project import Something

# 基本的な使い方
something = Something()
something.do_something()
\`\`\`
<!-- USO-820:AI-END -->
```

---

## 例7: APIドキュメント

### ラベル: USO-820-A2Y

```python
"""
USO-820評価器

[USO-820-A2Y] このドキュメントはAIが生成し、人間が検証しました。

Classes:
    USO820Label: 品質表示ラベルを表すクラス

Examples:
    >>> label = USO820Label(
    ...     generation=GenerationLevel.AI_DOMINANT,
    ...     validation=ValidationLevel.STANDARD,
    ...     warranty=WarrantyLevel.PARTIAL
    ... )
    >>> print(label.get_label())
    'USO-820-A2Y'

Note:
    このドキュメント自体のラベル: USO-820-A2Y
    AI生成部分: Examples, 一部の説明文
    人間検証: すべての公開APIの動作確認済み
"""
```

---

## 例8: GitHubリリースノート

### ラベル: USO-820-B2Y

```markdown
# Release v1.2.0

**品質表示**: USO-820-B2Y（AI・人間協働、通常検証、部分保証）

## What's New

<!-- 人間が書いた部分 -->
- 新機能: USO-820品質ラベル生成ツールを追加
- 改善: パフォーマンス向上（約30%高速化）

<!-- USO-820:AI-START -->
## Features

### USO-820 Labeler
新しい品質表示ラベル生成ツールを追加しました。以下のコマンドで使用できます：

\`\`\`bash
python3 tools/uso820_labeler.py --interactive
\`\`\`

このツールは以下の機能を提供します：
- 対話的なラベル生成
- バッジ形式の表示
- Markdown Front Matter出力
<!-- USO-820:AI-END -->

## Breaking Changes

<!-- 人間が書いた部分 -->
なし

**Note**: このリリースノートはAIと人間が協働で作成しました。
機能説明の一部はAIが生成していますが、すべて動作確認済みです。
```

---

## 推奨される使い分け

| コンテンツタイプ | 推奨ラベル | 理由 |
|----------------|-----------|------|
| 個人ブログ | A1X, A2X | 気軽に公開、免責明確 |
| 技術記事 | A2Y, B2Y | 信頼性とスピードのバランス |
| 公式ドキュメント | B3Z, C3Z | 組織の責任として保証 |
| 学術論文 | C3Z, D4Z | 最高レベルの検証と保証 |
| SNS投稿 | A0X, A1X | 実験的、エンタメ |
| OSS README | B2Y | コミュニティとの協働 |

---

*本文書自体のラベル: USO-820-A2Y*
*このドキュメントはAIが主に生成し、人間が構成と例を検証しました。*

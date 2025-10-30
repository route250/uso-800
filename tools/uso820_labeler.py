#!/usr/bin/env python3
"""
USO-820 品質表示ラベル生成ツール

AI生成文書に品質ラベルを付与するためのツール。
"""

from enum import Enum
from dataclasses import dataclass
from datetime import datetime


class GenerationLevel(Enum):
    """生成レベル"""
    AI_DOMINANT = ("A", "AI主導生成", "🤖", "AIが80%以上の内容を生成")
    COLLABORATIVE = ("B", "AI・人間協働", "🤝", "AIと人間が混在（20-80%）")
    HUMAN_DOMINANT = ("C", "人間主導・AI補助", "👤", "人間が80%以上作成")
    HUMAN_ONLY = ("D", "完全人間生成", "✍️", "100%人間による作成")

    def __init__(self, code, name, icon, description):
        self.code = code
        self.label_name = name
        self.icon = icon
        self.description = description


class ValidationLevel(Enum):
    """検証レベル"""
    NO_VALIDATION = ("0", "無検証", "⚠️", "生成物をそのまま公開（as-is）")
    LIGHT_REVIEW = ("1", "軽微確認", "👁️", "目視確認のみ、明らかな誤りのみ修正")
    STANDARD = ("2", "通常検証", "✓", "主要な事実確認と論理チェック")
    RIGOROUS = ("3", "厳密検証", "✓✓", "すべての事実検証と専門家レビュー")
    FULL_ASSURANCE = ("4", "完全保証", "✓✓✓", "複数専門家査読と組織保証")

    def __init__(self, code, name, icon, description):
        self.code = code
        self.label_name = name
        self.icon = icon
        self.description = description


class WarrantyLevel(Enum):
    """保証レベル"""
    NO_WARRANTY = ("X", "無保証", "❌", "内容について一切の責任を負わない")
    PARTIAL = ("Y", "部分保証", "⚠️", "人間作成部分のみ保証")
    FULL = ("Z", "全体保証", "✓", "すべての内容に責任を持つ")

    def __init__(self, code, name, icon, description):
        self.code = code
        self.label_name = name
        self.icon = icon
        self.description = description


@dataclass
class USO820Label:
    """USO-820品質表示ラベル"""
    generation: GenerationLevel
    validation: ValidationLevel
    warranty: WarrantyLevel
    created_date: datetime
    validator: str = ""
    ai_tool: str = ""
    notes: str = ""

    def get_label(self) -> str:
        """USO-820ラベル文字列を生成"""
        return f"USO-820-{self.generation.code}{self.validation.code}{self.warranty.code}"

    def get_full_description(self) -> str:
        """完全な説明文を生成"""
        return f"""{self.get_label()}

生成: {self.generation.icon} {self.generation.label_name}
    {self.generation.description}

検証: {self.validation.icon} {self.validation.label_name}
    {self.validation.description}

保証: {self.warranty.icon} {self.warranty.label_name}
    {self.warranty.description}

生成日: {self.created_date.strftime('%Y年%m月%d日')}
検証者: {self.validator if self.validator else '未記載'}
使用AI: {self.ai_tool if self.ai_tool else '未記載'}
"""

    def get_badge(self) -> str:
        """バッジ形式の表示を生成"""
        label_str = self.get_label()

        badge = f"""
┌─────────────────────────────────┐
│  USO-820 品質表示              │
├─────────────────────────────────┤
│  ラベル: {label_str:<21s}│
│  {self.generation.icon} {self.generation.label_name:<25s}│
│  {self.validation.icon} {self.validation.label_name:<25s}│
│  {self.warranty.icon} {self.warranty.label_name:<25s}│
│  生成日: {self.created_date.strftime('%Y-%m-%d'):<21s}│
"""
        if self.validator:
            badge += f"│  検証者: {self.validator:<21s}│\n"
        if self.ai_tool:
            badge += f"│  AI: {self.ai_tool:<25s}│\n"
        badge += "└─────────────────────────────────┘\n"

        return badge

    def get_simple_tag(self) -> str:
        """簡易タグを生成"""
        return f"[{self.get_label()}] {self.generation.icon} {self.validation.icon} {self.warranty.icon}"

    def get_disclaimer(self) -> str:
        """免責文を生成"""
        disclaimers = {
            WarrantyLevel.NO_WARRANTY:
                "本文書はAIにより生成され、内容の正確性について保証しません。"
                "利用は自己責任でお願いします。",
            WarrantyLevel.PARTIAL:
                "本文書は人間とAIの協働により作成されました。"
                "人間が作成・検証した部分については正確性を保証しますが、"
                "AI生成部分については保証外です。",
            WarrantyLevel.FULL:
                "本文書の内容はすべて検証済みであり、組織として内容の正確性を保証します。"
                "誤りが発見された場合は速やかに訂正いたします。"
        }
        return disclaimers[self.warranty]

    def get_markdown_frontmatter(self) -> str:
        """Markdown Front Matterを生成"""
        return f"""---
uso820:
  label: "{self.get_label()}"
  generation:
    level: "{self.generation.code}"
    description: "{self.generation.label_name}"
  validation:
    level: "{self.validation.code}"
    description: "{self.validation.label_name}"
    validator: "{self.validator}"
  warranty:
    level: "{self.warranty.code}"
    description: "{self.warranty.label_name}"
  created: "{self.created_date.strftime('%Y-%m-%d')}"
  ai_tool: "{self.ai_tool}"
---
"""

    def get_html_badge(self) -> str:
        """HTMLバッジを生成"""
        return f"""<div class="uso-820-badge" data-label="{self.get_label()}">
  <div class="uso-820-header">USO-820 品質表示</div>
  <div class="uso-820-row">
    <span class="uso-820-icon">{self.generation.icon}</span>
    <span class="uso-820-label">{self.generation.label_name}</span>
  </div>
  <div class="uso-820-row">
    <span class="uso-820-icon">{self.validation.icon}</span>
    <span class="uso-820-label">{self.validation.label_name}</span>
  </div>
  <div class="uso-820-row">
    <span class="uso-820-icon">{self.warranty.icon}</span>
    <span class="uso-820-label">{self.warranty.label_name}</span>
  </div>
  <div class="uso-820-footer">生成日: {self.created_date.strftime('%Y-%m-%d')}</div>
</div>"""


def create_label_interactive() -> USO820Label:
    """対話的にラベルを作成"""
    print("=" * 50)
    print("USO-820 品質表示ラベル生成ツール")
    print("=" * 50)
    print()

    # 生成レベルの選択
    print("【1】生成レベルを選択してください：")
    for i, level in enumerate(GenerationLevel, 1):
        print(f"  {i}. {level.icon} {level.label_name}")
        print(f"     {level.description}")
    gen_choice = int(input("選択 (1-4): ")) - 1
    generation = list(GenerationLevel)[gen_choice]
    print()

    # 検証レベルの選択
    print("【2】検証レベルを選択してください：")
    for i, level in enumerate(ValidationLevel, 1):
        print(f"  {i}. {level.icon} {level.label_name}")
        print(f"     {level.description}")
    val_choice = int(input("選択 (1-5): ")) - 1
    validation = list(ValidationLevel)[val_choice]
    print()

    # 保証レベルの選択
    print("【3】保証レベルを選択してください：")
    for i, level in enumerate(WarrantyLevel, 1):
        print(f"  {i}. {level.icon} {level.label_name}")
        print(f"     {level.description}")
    war_choice = int(input("選択 (1-3): ")) - 1
    warranty = list(WarrantyLevel)[war_choice]
    print()

    # 追加情報
    validator = input("検証者名（省略可）: ").strip()
    ai_tool = input("使用したAIツール（省略可）: ").strip()

    return USO820Label(
        generation=generation,
        validation=validation,
        warranty=warranty,
        created_date=datetime.now(),
        validator=validator,
        ai_tool=ai_tool
    )


def demo():
    """デモンストレーション"""
    print("\n" + "=" * 50)
    print("USO-820 デモ: 典型的なラベル例")
    print("=" * 50 + "\n")

    examples = [
        USO820Label(
            generation=GenerationLevel.AI_DOMINANT,
            validation=ValidationLevel.NO_VALIDATION,
            warranty=WarrantyLevel.NO_WARRANTY,
            created_date=datetime.now(),
            ai_tool="ChatGPT-4"
        ),
        USO820Label(
            generation=GenerationLevel.AI_DOMINANT,
            validation=ValidationLevel.STANDARD,
            warranty=WarrantyLevel.PARTIAL,
            created_date=datetime.now(),
            validator="山田太郎",
            ai_tool="Claude"
        ),
        USO820Label(
            generation=GenerationLevel.COLLABORATIVE,
            validation=ValidationLevel.RIGOROUS,
            warranty=WarrantyLevel.FULL,
            created_date=datetime.now(),
            validator="技術部レビュー委員会",
            ai_tool="GitHub Copilot"
        ),
    ]

    for i, example in enumerate(examples, 1):
        print(f"\n例{i}: {example.get_label()}")
        print("-" * 50)
        print(example.get_badge())
        print(f"\n免責文:")
        print(example.get_disclaimer())
        print("\n" + "=" * 50)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    elif len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        label = create_label_interactive()
        print("\n" + "=" * 50)
        print("生成されたラベル")
        print("=" * 50)
        print(label.get_badge())
        print("\n免責文:")
        print(label.get_disclaimer())
        print("\nMarkdown Front Matter:")
        print(label.get_markdown_frontmatter())
    else:
        print("使用方法:")
        print("  python uso820_labeler.py --demo        # デモを表示")
        print("  python uso820_labeler.py --interactive # 対話的にラベル作成")
        demo()

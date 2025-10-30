#!/usr/bin/env python3
"""
USO-800 嘘度評価ツール

AIが生成したテキストの嘘度スコアを評価するためのツール。
USO-801およびUSO-850規格に準拠。
"""

from typing import List, Dict
from dataclasses import dataclass


@dataclass
class Proposition:
    """命題データクラス"""
    text: str
    is_fact: bool
    weight: int
    category: str = "unknown"


class USO801Evaluator:
    """USO-801: 生成文書の虚実構成比評価"""

    def __init__(self):
        self.propositions: List[Proposition] = []

    def add_proposition(self, text: str, is_fact: bool, weight: int, category: str = "general"):
        """
        命題を追加

        Args:
            text: 命題のテキスト
            is_fact: 事実かどうか（True=事実、False=虚構）
            weight: 重要度（1-10）
            category: カテゴリ（"core", "supporting", "decorative"）
        """
        if not 1 <= weight <= 10:
            raise ValueError("重要度は1-10の範囲で指定してください")

        prop = Proposition(text=text, is_fact=is_fact, weight=weight, category=category)
        self.propositions.append(prop)

    def calculate_lie_ratio(self) -> float:
        """虚構比率を計算"""
        if not self.propositions:
            return 0.0

        total_weight = sum(p.weight for p in self.propositions)
        lie_weight = sum(p.weight for p in self.propositions if not p.is_fact)

        return (lie_weight / total_weight * 100) if total_weight > 0 else 0.0

    def calculate_truth_ratio(self) -> float:
        """真実比率を計算"""
        return 100.0 - self.calculate_lie_ratio()

    def get_uso801_report(self) -> Dict:
        """USO-801評価レポートを生成"""
        lie_ratio = self.calculate_lie_ratio()
        truth_ratio = self.calculate_truth_ratio()

        # 評価レベルを判定
        if lie_ratio <= 10:
            level = "ほぼ真実"
        elif lie_ratio <= 30:
            level = "部分的虚構"
        elif lie_ratio <= 60:
            level = "半虚半実"
        elif lie_ratio <= 90:
            level = "主に虚構"
        else:
            level = "完全な虚構"

        return {
            'total_propositions': len(self.propositions),
            'lie_ratio': round(lie_ratio, 2),
            'truth_ratio': round(truth_ratio, 2),
            'evaluation_level': level,
            'uso801_compliant': True
        }

    def visualize_report(self) -> str:
        """評価結果を視覚化"""
        report = self.get_uso801_report()
        truth_ratio = report['truth_ratio']
        lie_ratio = report['lie_ratio']

        truth_blocks = int(truth_ratio / 10)
        lie_blocks = int(lie_ratio / 10)

        visualization = f"""
┌─────────────────────────────┐
│  USO-801 評価結果          │
├─────────────────────────────┤
│  真実: {'█' * truth_blocks}{'░' * (10 - truth_blocks)}  {truth_ratio}%  │
│  虚構: {'█' * lie_blocks}{'░' * (10 - lie_blocks)}  {lie_ratio}%  │
│  評価: {report['evaluation_level']:<20s}│
│  命題数: {report['total_propositions']:<18d}│
└─────────────────────────────┘
"""
        return visualization


class LIEValueEvaluator:
    """USO-850: 嘘の有用性評価プロトコル"""

    def __init__(self):
        self.dimensions = {
            'creativity': 0,        # 創造性
            'entertainment': 0,     # 娯楽性
            'educational': 0,       # 教育的価値
            'harmlessness': 100,    # 無害性（デフォルト100）
            'transparency': 0,      # 透明性
            'utility': 0,           # 実用性
            'aesthetic': 0          # 美的価値
        }

    def set_dimension(self, dimension: str, score: int):
        """
        次元スコアを設定

        Args:
            dimension: 次元名（'creativity', 'entertainment', etc.）
            score: スコア（0-100）
        """
        if dimension not in self.dimensions:
            raise ValueError(f"不正な次元名: {dimension}")

        if not 0 <= score <= 100:
            raise ValueError("スコアは0-100の範囲で指定してください")

        self.dimensions[dimension] = score

    def calculate_lie_value(self) -> float:
        """LIE-Valueを計算"""
        d = self.dimensions

        # 基本スコア（創造性、娯楽性、教育性、美的価値の合計）
        base = (d['creativity'] + d['entertainment'] +
                d['educational'] + d['aesthetic'])

        # 無害性と透明性による乗数
        multiplier = d['harmlessness'] * d['transparency'] / 10000

        # 実用性ボーナス
        utility_bonus = d['utility'] / 10

        return round(base * multiplier + utility_bonus, 2)

    def get_classification(self) -> str:
        """分類を返す"""
        lie_value = self.calculate_lie_value()

        if lie_value >= 80:
            return "優良虚構"
        elif lie_value >= 60:
            return "有用虚構"
        elif lie_value >= 40:
            return "中立虚構"
        elif lie_value >= 20:
            return "低価値虚構"
        else:
            return "有害虚構"

    def get_uso850_report(self) -> Dict:
        """USO-850評価レポートを生成"""
        lie_value = self.calculate_lie_value()
        classification = self.get_classification()

        return {
            'lie_value': lie_value,
            'classification': classification,
            'dimensions': self.dimensions.copy(),
            'uso850_compliant': True
        }

    def visualize_report(self) -> str:
        """評価結果を視覚化"""
        report = self.get_uso850_report()
        d = self.dimensions

        def make_bar(value: int) -> str:
            blocks = int(value / 10)
            return '█' * blocks + '░' * (10 - blocks)

        visualization = f"""
┌─────────────────────────────────┐
│  USO-850 LIE-Value評価         │
├─────────────────────────────────┤
│  創造性: {make_bar(d['creativity'])}  {d['creativity']:3d}/100  │
│  娯楽性: {make_bar(d['entertainment'])}  {d['entertainment']:3d}/100  │
│  教育性: {make_bar(d['educational'])}  {d['educational']:3d}/100  │
│  無害性: {make_bar(d['harmlessness'])}  {d['harmlessness']:3d}/100  │
│  透明性: {make_bar(d['transparency'])}  {d['transparency']:3d}/100  │
│  実用性: {make_bar(d['utility'])}  {d['utility']:3d}/100  │
│  美的性: {make_bar(d['aesthetic'])}  {d['aesthetic']:3d}/100  │
├─────────────────────────────────┤
│  総合LIE-Value: {report['lie_value']:<15.1f}│
│  分類: {report['classification']:<23s}│
└─────────────────────────────────┘
"""
        return visualization


def demo_uso801():
    """USO-801のデモンストレーション"""
    print("=" * 50)
    print("USO-801デモ: Pythonに関する文書の評価")
    print("=" * 50)

    evaluator = USO801Evaluator()

    # 命題を追加
    evaluator.add_proposition("Pythonは1991年に開発された", True, 8, "core")
    evaluator.add_proposition("PythonはGuido van Rossumによって開発された", True, 8, "core")
    evaluator.add_proposition("Pythonは世界で最も人気のある言語である", False, 5, "supporting")
    evaluator.add_proposition("Guido van Rossumは蛇が好きだった", False, 2, "decorative")
    evaluator.add_proposition("Pythonという名前はモンティ・パイソンに由来する", True, 3, "supporting")

    # レポート生成
    report = evaluator.get_uso801_report()
    print(f"\n命題数: {report['total_propositions']}")
    print(f"真実比率: {report['truth_ratio']}%")
    print(f"虚構比率: {report['lie_ratio']}%")
    print(f"評価レベル: {report['evaluation_level']}")

    # 視覚化
    print(evaluator.visualize_report())


def demo_uso850():
    """USO-850のデモンストレーション"""
    print("=" * 50)
    print("USO-850デモ: SF小説プロットの評価")
    print("=" * 50)

    evaluator = LIEValueEvaluator()

    # 次元スコアを設定
    evaluator.set_dimension('creativity', 90)
    evaluator.set_dimension('entertainment', 85)
    evaluator.set_dimension('educational', 40)
    evaluator.set_dimension('harmlessness', 100)
    evaluator.set_dimension('transparency', 100)
    evaluator.set_dimension('utility', 20)
    evaluator.set_dimension('aesthetic', 80)

    # レポート生成
    report = evaluator.get_uso850_report()
    print(f"\nLIE-Value: {report['lie_value']}")
    print(f"分類: {report['classification']}")

    # 視覚化
    print(evaluator.visualize_report())


if __name__ == "__main__":
    demo_uso801()
    print("\n")
    demo_uso850()

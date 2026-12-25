"""比较按字汇总和逐句平均的听写错误率。按 Unicode 码点计，不删除标点或空格。"""

from collections.abc import Iterable
from dataclasses import dataclass


def distance(a: str, b: str) -> int:
    """插入、删除、替换各计一次；只保留两行，空间 O(min(m, n))。"""
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, left in enumerate(a, 1):
        row = [i]
        for j, right in enumerate(b, 1):
            row.append(min(prev[j] + 1, row[-1] + 1, prev[j - 1] + (left != right)))
        prev = row
    return prev[-1]


@dataclass(frozen=True)
class Report:
    edits: int
    characters: int
    mean_utterance_cer: float

    @property
    def corpus_cer(self) -> float:
        return self.edits / self.characters


def compare(samples: Iterable[tuple[str, str]]) -> Report:
    """按句对齐后累积编辑次数。静音段需单独评测，不能除以零或悄悄忽略。"""
    edits = characters = count = 0
    total_rate = 0.0
    for ref, hyp in samples:
        if not ref:
            raise ValueError("参考文本为空，请将静音段单独评测")
        errors = distance(ref, hyp)
        edits += errors
        characters += len(ref)
        count += 1
        total_rate += errors / len(ref)
    if not count:
        raise ValueError("至少需要一组参考文本和识别文本")
    return Report(edits, characters, total_rate / count)


if __name__ == "__main__":
    samples = [("木纹", "木文"), ("请把客厅的落地灯调暗", "请把客厅的落地灯调暗")]
    report = compare(samples)
    print(f"按字汇总 {report.edits}/{report.characters} = {report.corpus_cer:.2%}")
    print(f"逐句平均 {report.mean_utterance_cer:.2%}")

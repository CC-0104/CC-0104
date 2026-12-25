"""单遍统计遮罩的分区绝对误差。输入为 [0, 1] 上的 alpha 值。"""

from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Region:
    pixels: int
    mae: float | None  # 空区域不应得到「零误差」


def evaluate(
    reference: Iterable[float], prediction: Iterable[float]
) -> dict[str, Region]:
    """只用参考遮罩划分区域，避免预测错误的像素被移出原评测区域。"""
    labels = ("all", "background", "translucent", "opaque")
    count = dict.fromkeys(labels, 0)
    error = dict.fromkeys(labels, 0.0)

    for truth, pred in zip(reference, prediction, strict=True):
        if not (0 <= truth <= 1 and 0 <= pred <= 1):
            raise ValueError("alpha 必须是 [0, 1] 内的有限数值")
        region = "background" if truth == 0 else "opaque" if truth == 1 else "translucent"
        delta = abs(truth - pred)
        for key in ("all", region):
            count[key] += 1
            error[key] += delta

    if not count["all"]:
        raise ValueError("遮罩不能为空")
    return {
        k: Region(count[k], error[k] / count[k] if count[k] else None)
        for k in labels
    }


if __name__ == "__main__":
    target = [1.0] * 6 + [0.25, 0.75]
    predictions = {"A": [0.90] * 6 + [0.26, 0.74], "B": [0.99] * 6 + [0.35, 0.65]}
    for version, values in predictions.items():
        m = evaluate(target, values)
        print(f"{version}  全图 {m['all'].mae:.4f}  实心 {m['opaque'].mae:.4f}"
              f"  半透明 {m['translucent'].mae:.4f}")

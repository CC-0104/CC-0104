"""按实测墙长重新分配墙段，锁定已经确认的门窗净宽。单位：毫米。"""

from collections.abc import Iterable, Sequence


def calibrate(
    spans: Sequence[int], length: int, *, locked: Iterable[int] = ()
) -> tuple[int, ...]:
    """按原比例分配未锁定的长度。用最大余数法消除逐段取整的累计误差。"""
    if not spans or any(type(n) is not int or n < 0 for n in (*spans, length)):
        raise ValueError("墙段和实测墙长必须是非负整数，且至少有一段")

    fixed = frozenset(locked)
    if any(type(i) is not int or not 0 <= i < len(spans) for i in fixed):
        raise ValueError("锁定位置越界")

    available = length - sum(spans[i] for i in fixed)
    if available < 0:
        raise ValueError("锁定尺寸超过实测墙长，请复尺")

    free = [i for i, width in enumerate(spans) if i not in fixed and width]
    total = sum(spans[i] for i in free)
    if total == 0:
        if available:
            raise ValueError("没有可分配的墙段，请指定新的尺寸约束")
        return tuple(spans)

    result = list(spans)
    remainder = {}
    for i in free:
        result[i], remainder[i] = divmod(spans[i] * available, total)

    # 每段至多补 1 mm。余数相同时按原来的从左到右顺序分配。
    missing = length - sum(result)
    for i in sorted(free, key=remainder.__getitem__, reverse=True)[:missing]:
        result[i] += 1
    return tuple(result)


if __name__ == "__main__":
    scan = (212, 786, 457)  # 左墙、门洞、右墙；演示尺寸
    for mode, locked in [("整体缩放", ()), ("锁定门宽", (1,))]:
        corrected = calibrate(scan, 1395, locked=locked)
        margin = corrected[0] - 200
        print(f"{mode}  {corrected} mm  左侧相对 200 mm：{margin:+d} mm")

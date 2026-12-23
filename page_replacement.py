"""페이지 교체 기법 시뮬레이터 (MIN, LRU, LFU, Working Set)

사용법: python3 page_replacement.py inputs/input1.txt [파일 ...]
"""
import sys
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Step:
    """페이지 하나를 참조한 직후의 상태입니다."""
    page: int
    memory: List[Optional[int]]
    fault: bool
    page_out: Optional[int] = None


def read_input(path):
    """첫 줄은 'N M W K', 둘째 줄은 page reference string입니다."""
    with open(path, encoding="utf-8") as f:
        rows = [list(map(int, line.split())) for line in f if line.strip()]
    if len(rows) != 2 or len(rows[0]) != 4:
        raise ValueError(f"{path}: 'N M W K'와 reference string 두 줄이 필요합니다")
    (pages, frames, window, length), refs = rows
    if length != len(refs):
        raise ValueError(f"{path}: K는 {length}인데 reference string 길이는 {len(refs)}입니다")
    if frames <= 0 or window < 0:
        raise ValueError(f"{path}: 프레임 수는 1 이상, window size는 0 이상이어야 합니다")
    if any(not 0 <= page < pages for page in refs):
        raise ValueError(f"{path}: 페이지 번호는 0부터 {pages - 1}까지입니다")
    return pages, frames, window, refs


def _fixed_allocation(refs, frames, choose_victim):
    """프레임 수가 고정된 기법(MIN, LRU, LFU)의 공통 흐름입니다."""
    memory = [None] * frames
    steps = []
    for now, page in enumerate(refs):
        page_out = None
        fault = page not in memory
        if fault:
            if None in memory:
                slot = memory.index(None)
            else:
                page_out = choose_victim(memory, now)
                slot = memory.index(page_out)
            memory[slot] = page
        steps.append(Step(page, list(memory), fault, page_out))
    return steps


def simulate_min(refs, frames):
    """앞으로 가장 늦게 쓰일 페이지를 내보냅니다."""
    def next_use(page, now):
        for t in range(now + 1, len(refs)):
            if refs[t] == page:
                return t
        return len(refs)  # 다시 쓰이지 않으면 가장 먼 것으로 봅니다.

    return _fixed_allocation(refs, frames, lambda memory, now: max(memory, key=lambda p: next_use(p, now)))


def _last_use(refs, page, now):
    return max(t for t in range(now) if refs[t] == page)


def simulate_lru(refs, frames):
    """가장 오래전에 쓰인 페이지를 내보냅니다."""
    return _fixed_allocation(refs, frames, lambda memory, now: min(memory, key=lambda p: _last_use(refs, p, now)))


def simulate_lfu(refs, frames):
    """지금까지 참조 횟수가 가장 적은 페이지를 내보냅니다. 횟수가 같으면 LRU를 따릅니다."""
    def priority(page, now):
        return refs[:now].count(page), _last_use(refs, page, now)

    return _fixed_allocation(refs, frames, lambda memory, now: min(memory, key=lambda p: priority(p, now)))


def simulate_ws(refs, window, pages):
    """최근 window 구간 [now - window, now]에 참조된 페이지만 메모리에 둡니다."""
    resident = set()
    steps = []
    for now, page in enumerate(refs):
        working_set = set(refs[max(0, now - window):now + 1])
        fault = page not in resident
        # 한 시점에 window를 벗어나는 참조는 하나뿐이므로, 나가는 페이지도 많아야 하나입니다.
        page_out = next(iter(resident - working_set), None)
        resident = working_set
        steps.append(Step(page, [p if p in resident else None for p in range(pages)], fault, page_out))
    return steps


def count_faults(steps):
    return sum(step.fault for step in steps)


def format_steps(title, steps):
    width = max(2, max(len(str(step.page)) for step in steps))

    def cell(value):
        return f"{'-' if value is None else value:>{width}}"

    lines = [f"[{title}]", "page | memory" + " " * max(0, (width + 1) * len(steps[0].memory) - 7) + " | fault | out"]
    for step in steps:
        memory = " ".join(cell(page) for page in step.memory)
        out = "" if step.page_out is None else step.page_out
        lines.append(f"{step.page:>4} | {memory:<6} | {'F' if step.fault else ' ':^5} | {out}".rstrip())
    faults = count_faults(steps)
    lines.append(f"page fault {faults}회 / 참조 {len(steps)}회 ({faults / len(steps):.2%})")
    return "\n".join(lines)


def run_all(pages, frames, window, refs):
    return {
        "MIN": simulate_min(refs, frames),
        "LRU": simulate_lru(refs, frames),
        "LFU": simulate_lfu(refs, frames),
        "WS": simulate_ws(refs, window, pages),
    }


def main(paths):
    if not paths:
        print(__doc__.strip())
        return 1
    for path in paths:
        try:
            pages, frames, window, refs = read_input(path)
        except (OSError, ValueError) as e:
            print(f"입력 오류: {e}", file=sys.stderr)
            return 1
        print(f"=== {path} (페이지 {pages}개, 프레임 {frames}개, window {window}) ===")
        for title, steps in run_all(pages, frames, window, refs).items():
            print(format_steps(title, steps))
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

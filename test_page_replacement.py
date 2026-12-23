import random
import tempfile
import unittest
from functools import lru_cache
from pathlib import Path

from page_replacement import (count_faults, read_input, run_all, simulate_lfu, simulate_lru, simulate_min,
                              simulate_ws)

INPUTS = Path(__file__).parent / "inputs"


def fewest_faults(refs, frames):
    """내보낼 페이지를 모든 경우로 바꿔 보며 구한 최소 page fault 횟수입니다."""
    @lru_cache(None)
    def search(now, memory):
        if now == len(refs):
            return 0
        page = refs[now]
        if page in memory:
            return search(now + 1, memory)
        if len(memory) < frames:
            return 1 + search(now + 1, memory | {page})
        return 1 + min(search(now + 1, (memory - {victim}) | {page}) for victim in memory)

    return search(0, frozenset())


class PageReplacementTest(unittest.TestCase):

    def test_입력_파일별_page_fault_횟수(self):
        expected = {
            "input1.txt": [7, 9, 9, 9],
            "input2.txt": [8, 9, 11, 9],
            "input3.txt": [9, 12, 11, 10],
            "input4.txt": [8, 10, 10, 11],
            "input5.txt": [7, 8, 8, 8],
            "input6.txt": [15, 18, 19, 18],
        }
        for name, faults in expected.items():
            with self.subTest(name):
                results = run_all(*read_input(INPUTS / name))
                self.assertEqual([count_faults(steps) for steps in results.values()], faults)

    def test_MIN은_항상_page_fault가_가장_적다(self):
        rng = random.Random(0)
        for _ in range(500):
            frames = rng.randint(1, 4)
            refs = tuple(rng.randint(0, 6) for _ in range(rng.randint(1, 16)))
            faults = count_faults(simulate_min(refs, frames))
            self.assertEqual(faults, fewest_faults(refs, frames))
            self.assertLessEqual(faults, count_faults(simulate_lru(refs, frames)))
            self.assertLessEqual(faults, count_faults(simulate_lfu(refs, frames)))

    def test_LRU는_가장_오래전에_쓴_페이지를_내보낸다(self):
        self.assertEqual(simulate_lru([1, 2, 1, 3], 2)[-1].page_out, 2)

    def test_LFU는_횟수가_적은_페이지를_내보내고_같으면_LRU를_따른다(self):
        self.assertEqual(simulate_lfu([1, 1, 2, 3], 2)[-1].page_out, 2)
        self.assertEqual(simulate_lfu([1, 2, 3], 2)[-1].page_out, 1)

    def test_WS는_window를_벗어난_페이지를_내보낸다(self):
        steps = simulate_ws([0, 1, 1, 1], window=2, pages=2)
        self.assertEqual([step.memory for step in steps], [[0, None], [0, 1], [0, 1], [None, 1]])
        self.assertEqual(steps[-1].page_out, 0)

    def test_K가_실제_길이와_다르면_거부한다(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.txt"
            path.write_text("3 2 1 4\n0 1 2\n")
            with self.assertRaises(ValueError):
                read_input(path)


if __name__ == "__main__":
    unittest.main()

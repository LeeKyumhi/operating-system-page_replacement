# 페이지 교체 기법 시뮬레이터

Demand paging에서 쓰는 페이지 교체 기법 네 가지를 Python으로 구현하고 비교했습니다.
page reference string을 입력하면 메모리에 올라온 페이지가 어떻게 바뀌는지, page fault가 언제 나는지 보여 줍니다.

대학 운영체제 수업(2022-2학기)의 개인 과제입니다. 제출한 보고서는 [report/](report/)에 있습니다.

## 구현한 기법

| 기법 | 내보내는 페이지 | 프레임 수 |
|---|---|---|
| MIN (OPT) | 앞으로 가장 늦게 쓰일 페이지 | 고정 |
| LRU | 가장 오래전에 쓰인 페이지 | 고정 |
| LFU | 참조 횟수가 가장 적은 페이지 | 고정 |
| WS (Working Set) | 최근 window 구간에 쓰이지 않은 페이지 | 변함 |

MIN은 앞으로의 참조를 미리 알아야 해서 실제 시스템에는 쓸 수 없습니다. 다른 기법이 최적에 얼마나 가까운지 비교하는 기준으로 씁니다.

직접 정한 가정은 다음과 같습니다.

- 처음에는 모든 프레임이 비어 있습니다.
- MIN: 다시 쓰이지 않는 페이지가 여럿이면 앞쪽 프레임의 페이지를 내보냅니다.
- LFU: 참조 횟수는 처음부터 누적하며, 메모리에서 나가도 초기화하지 않습니다. 횟수가 같으면 LRU를 따릅니다.
- WS: window size가 W이면 시점 t에서 `[t - W, t]` 구간에 참조된 페이지를 메모리에 둡니다.

## 실행 방법

Python 3.9 이상이면 되고, 외부 라이브러리는 필요 없습니다.

```bash
python3 page_replacement.py inputs/input1.txt
python3 page_replacement.py inputs/*.txt
python3 -m unittest
```

### 입력 형식

```
6 3 3 15                          N M W K
0 1 2 3 2 3 4 5 4 1 3 4 3 4 5     page reference string
```

N은 페이지 수(번호는 0부터 N-1), M은 프레임 수, W는 window size, K는 reference string의 길이입니다.
오른쪽 설명은 이해를 돕기 위한 것으로, 실제 파일에는 숫자만 적습니다.

### 출력 예시 (input1의 MIN)

```
[MIN]
page | memory   | fault | out
   0 |  0  -  - |   F   |
   1 |  0  1  - |   F   |
   2 |  0  1  2 |   F   |
   3 |  3  1  2 |   F   | 0
   2 |  3  1  2 |       |
   3 |  3  1  2 |       |
   4 |  3  1  4 |   F   | 2
   ...
page fault 7회 / 참조 15회 (46.67%)
```

## 실행 결과

page fault 횟수입니다.

| 입력 | 참조 수 | 프레임 | window | MIN | LRU | LFU | WS |
|---|---:|---:|---:|---:|---:|---:|---:|
| input1 | 15 | 3 | 3 | **7** | 9 | 9 | 9 |
| input2 | 16 | 4 | 4 | **8** | 9 | 11 | 9 |
| input3 | 20 | 3 | 3 | **9** | 12 | 11 | 10 |
| input4 | 16 | 4 | 3 | **8** | 10 | 10 | 11 |
| input5 | 13 | 3 | 3 | **7** | 8 | 8 | 8 |
| input6 | 20 | 3 | 3 | **15** | 18 | 19 | 18 |

- 프레임 수가 같은 MIN, LRU, LFU 중에서는 MIN이 항상 가장 적습니다.
- LRU와 LFU는 입력에 따라 순위가 바뀝니다. input2는 LRU가, input3은 LFU가 더 적습니다.
- WS는 메모리에 두는 페이지 수가 계속 바뀌므로 다른 기법과 횟수만으로 비교할 수 없습니다.

## 구현

MIN, LRU, LFU는 내보낼 페이지를 고르는 방법만 다릅니다. 그래서 공통 흐름은 `_fixed_allocation`에 두고, 고르는 함수만 바꿔 넣었습니다.

| 함수 | 하는 일 |
|---|---|
| `read_input` | 입력 파일을 읽고 형식을 검사 |
| `simulate_min`, `simulate_lru`, `simulate_lfu` | 프레임 수가 고정된 교체 기법 |
| `simulate_ws` | Working Set 기법 |
| `format_steps` | 참조마다 메모리 상태를 표로 정리 |


MIN이 정말 최적인지는 내보낼 페이지를 모든 경우로 바꿔 보는 완전 탐색과 비교했습니다. 무작위 입력 500개에서 결과가 모두 같습니다.

## 파일 구조

```
page_replacement.py        시뮬레이터
test_page_replacement.py   테스트
inputs/                    입력 예시
report/                    제출한 보고서 (PDF)
original/                  제출 당시 코드
```

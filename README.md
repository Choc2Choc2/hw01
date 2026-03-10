# 八皇后问题求解器 (Eight Queens Solver)

> 课程：《人工智能导论》  
> 作业：HW01 八皇后问题  
> 日期：2026-03-10  
> 作者：AI 协作完成

---

## 简介

本项目实现了一个基于 Python 的八皇后问题求解器，使用**回溯算法（Backtracking）**与数组优化技术来高效搜索所有解，并配套提供了完整的单元测试。

- 使用类 `EightQueensSolver` 封装求解逻辑：
  - `solve(n)`：返回在 \(n \times n\) 棋盘上的所有 N 皇后解，每个解用长度为 `n` 的整数列表表示。
  - `print_board(solution)`：将单个解渲染为由 `Q` 和 `.` 组成的棋盘字符串，便于可视化。
- 单元测试基于 `pytest`，验证：
  - `n=4` 时解的数量为 2。
  - `n=8` 时解的数量为 92。
  - 每一个生成的解在行、列、对角线意义上均合法。
  - 棋盘打印函数输出格式正确。

---

## 环境要求

- Python 3.8+
- `pytest`

可以通过以下命令安装测试依赖：

```bash
pip install pytest
```

---

## 运行方式

### 1. 运行求解器示例

项目当前主要以模块形式使用，如需在命令行快速体验，可在项目根目录下执行：

```bash
python -c "from src.queen_solver import EightQueensSolver; s = EightQueensSolver(); sols = s.solve(8); print(len(sols)); print(s.print_board(sols[0]))"
```

或者按照作业要求，也可以直接运行模块文件（若你在 `queen_solver.py` 中添加了 `if __name__ == '__main__':` 的示例代码）：

```bash
python src/queen_solver.py
```

### 2. 运行测试

在项目根目录下执行：

```bash
pytest tests/
```

或更简洁地：

```bash
pytest
```

所有测试通过时，应看到类似输出，表明解的数量与合法性均正确：

```text
.....                                                                    [100%]
5 passed in 0.0Xs
```

---

## 项目结构

项目采用典型的 `src/` + `tests/` 布局，便于测试与模块化开发：

- `src/`
  - `queen_solver.py`  
    - 定义 `EightQueensSolver` 类，包含：
      - `solve(n)`：回溯搜索 N 皇后解。
      - `print_board(solution)`：棋盘可视化。
- `tests/`
  - `test_queen_solver.py`  
    - 基于 `pytest` 的单元测试，验证解的数量、合法性以及输出格式。
- `prompt_log.md`  
  - 记录本次作业中与 AI 协作调试八皇后问题的完整交互与分析过程。

---

## 说明

本项目的代码与文档是在 AI 工具（如 Cursor 中的编程助手）协助下完成的。  
在实现与调试过程中，AI 主要用于：

- 提供回溯算法与 N 皇后问题的实现参考。
- 帮助分析单元测试失败的原因，定位逻辑错误（如回溯状态未正确重置）。
- 协助撰写实验报告式的日志文档（`prompt_log.md`）。

最终的代码结构、测试设计与调试结论均经过人工确认，以满足课程《人工智能导论》对可读性与可解释性的要求。

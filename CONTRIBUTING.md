# 团队协作与版本控制规范

本仓库采用 `main` / `dev` / `feature/*` 三层分支协作模型。

## 1. 分支策略

- `main`：稳定基线分支，仅接收通过完整回归测试的 `dev` 集成合并。
- `dev`：团队日常开发集成分支，所有新模块特性均以此为基准切出并合入。
- `feature/<module>`：成员个人功能开发分支（如 `feature/overdue-fine`、`feature/book-renewal`），完成后通过 Pull Request 合入 `dev`。

## 2. 提交频率与信息规范

- 每个可独立通过编译与测试的功能点或缺陷修复单独提交，不在一次提交中混杂无关模块。
- Commit Message 遵循语义化前缀：`feat:`、`fix:`、`docs:`、`test:`、`merge:`。

## 3. 代码审查（Code Review）与冲突处理要求

1. 任何 `feature/*` 分支不得直接推送至 `dev` 或 `main`，须发起 Pull Request。
2. PR 必须包含变更背景与测试验证结果，并至少经另一名团队成员审查（Review）通过。
3. 若并行开发导致 `library/policy.py` 或业务服务接口发生冲突，功能分支作者需先在本地合并最新 `dev`，保留双方有效策略与接口语义，运行 `python -m unittest discover -s tests -v` 全部通过后再更新 PR。

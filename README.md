# 子智能体额度管家 · subagent-budget

一个用于 Codex 的 Skill，帮助主线程判断任务是否值得拆分、当前能再派几组，以及何时调整并发。简单任务直接完成，独立批次先小规模验收，失败时只重试未通过的组。

## 安装

在有权访问本仓库的电脑上，登录 GitHub CLI 后执行以下命令。若本机已有同名技能，请先核对版本，避免覆盖本地修改。

```sh
skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_dir"
gh repo clone yikuiyuan3-create/subagent-budget "$skills_dir/subagent-budget"
```

新建 Codex 会话，输入以下示例即可使用。

> 用 $subagent-budget 评估这 30 组资料的并行方案。最多同时运行 8 个子任务，先给出分组和验收条件。

## 离线计算可用名额

在仓库目录用 Python 3 执行，无需第三方依赖。

```sh
python3 scripts/slots.py --pending 30 --running 4 --target 8 --slots 7
```

```json
{"start_now": 2, "remaining": 28, "running_after_start": 6}
```

总名额 7 个，主线程占 1 个，已有子任务 4 个，本轮可以再派 2 组。平台直接给出剩余空位时，可将 `--slots 7` 换成 `--free 2`，两者只选一个。

## 使用边界

- 计算器默认目标并发为 6，最多计入 128 个子任务。可用 `--limit` 设置更低上限。实际可用名额取决于当前会话。
- 技能提供调度建议，计算器只输出数字。两者都不会修改 Codex 设置、提高账户额度或强制限制费用。
- 可独立使用，也可配合 Turbo Save。详见 [调度规则](SKILL.md) 和 [计算器源码](scripts/slots.py)。

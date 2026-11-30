# 汇报幻灯片 SOP

**原则：只改 `index.md`，`slides.md` 是生成物。**你负责“说什么”，AI 负责“怎么上屏”。

## 环境（每台电脑装一次）

- VS Code + 插件 **Marp for VS Code**
- Git、Python 3（只用标准库）
- 用 VS Code 打开**仓库根目录**（`code .`），否则主题不生效

## 流程

| 步 | 谁 | 做什么 |
|---|---|---|
| 1 新建 | 你 | `python tools/ppt.py new 2026-12-xxx` |
| 2 写稿 | 你 | 写 `index.md`：封面字段、`##` 小节、要点、`[[占位符]]`。论文放 `paper.pdf`，截图放 `figs/`（文件名含图号） |
| 3 对稿 | AI | `python tools/ppt.py pack 2026-12-xxx` → 新会话上传 `_pack.md`（和 paper.pdf），说“对稿”。按意见改 `index.md`，直到读着像你在说话 |
| 4 生成 | AI | 同一会话说“按 RULES 生成”。把 slides.md（和 img/*.svg）存进目录。**你只审 ✦ 行和改动清单** |
| 5 下图 | 你 | `python tools/ppt.py fetch 2026-12-xxx` |
| 6 预览 | 你 | 打开 slides.md → Marp 预览；导出 HTML |
| 7 试讲 | 你 | 不顺就回第 2 步 |

在仓库里运行的 agent（Codex、Claude Code）会自动读 `AGENTS.md`，第 3 步不用打包，直接说“对稿 talks/2026-12-xxx”。

## 占位符速查

| 写法 | 结果 |
|---|---|
| `[[搜图：描述]]` | 搜真实网图；找不到就标“未找到”，不生成替代 |
| `[[生成：描述]]` | 画示意图 |
| `[[照片：描述]]` | 不放真人照片，改找相关的非人物图 |
| `[[原图：fig1]]` | 插入 `figs/` 里文件名含 fig1 的截图 |
| `[[公式：论文式(3)]]` | 对照原文转写 LaTeX；也可以直接写 `$...$` |

## 常见问题

- **主题不生效**：没用仓库根目录打开 VS Code；或者命令面板运行 `Developer: Reload Window`。
- **fetch 显示 FAIL**：图源打不开。换个图源，或把占位符改成 `[[生成：]]`。
- **导出 PDF/PPTX 失败**：Marp 启动不了浏览器（snap 版 Chromium 常见）。先导出 HTML。
- **改规则**：改 `RULES.md` 并把版本号加一，提交时写清楚改了什么。

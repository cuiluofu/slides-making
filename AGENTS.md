# 给 AI 的说明（新会话先读这里）

这个仓库用来做汇报幻灯片。分工固定：**作者写 `index.md`，AI 按 `RULES.md` 生成 `slides.md`。**

## 文件

- `RULES.md`：扩写规则，**必读，以它为准**。
- `talks/<名>/index.md`：作者的稿子（封面字段、`##` 小节、要点、`[[占位符]]`）。
- `talks/<名>/paper.pdf`：论文原文，用于核对（可能需要作者另外上传）。
- `talks/<名>/figs/`：作者放的论文截图，文件名含图号。
- `talks/<名>/slides.md`：生成物。
- `themes/qdu.css`：主题，AI 不改。

## 作者会让你做的两件事

1. **对稿**：读 index.md（和 paper.pdf），只指出事实错误和逻辑问题，给出修改建议；不改稿，不生成 slides.md。
2. **生成**：严格按 RULES.md 输出完整 slides.md 和改动清单。

## 约束

- 只产出 slides.md（和 `[[生成]]` 需要的 img/*.svg）。不改 index.md、RULES.md、主题，除非作者明确要求。
- 作者可能在 Linux、Windows 或 macOS 上工作：给命令时用 `python tools/ppt.py …`，不用 bash 专属写法。
- 回答要短。

---
name: site-release-workflow
description: Ash 个人网站（github.com/AshXie86/MyResumeWeb，GitHub Pages 托管）的「修改 → 审核 → 发布」流程。当用户提出修改个人网站的需求（改页面内容/样式/排序/新增页面/调整交互），或要求提交审核、发布上线、同步资料库副本时使用本 skill。硬性规则：未经用户明确回复「通过/同意/OK」等放行表述，禁止 commit 与 push。推送成功后固定自动同步资料库中的网站副本。
agent_created: true
---

# Site Release Workflow

## Overview

本 skill 固化 Ash 个人网站的迭代发布流程：**① 接收需求并修改 → ② 本地预览提交审核 → ③ 用户批准后推送 GitHub → ④ 自动同步资料库副本**。审核不通过则回到 ① 修改，循环直至放行。

核心纪律：**GitHub 是唯一事实源**；**push 是对外发布动作，必须由用户明确批准后才执行**；**推送后资料库同步是固定自动步骤，无需再询问**。

## 固定事实

- 仓库：`https://github.com/AshXie86/MyResumeWeb.git`，分支 `main`，GitHub Pages 自动部署（push 后约 1~2 分钟生效）
- 持久克隆工作目录：`D:\WorkBuddyData\MyResumeWeb`（首次使用时若不存在，先 `git clone --depth 5` 建立）
- git 提交身份：使用仓库 config 已配置的身份；克隆后未配置时，从仓库历史提交读取（`git log --format="%an <%ae>" -1`）写入仓库级 config，不在文档或脚本中硬编码个人邮箱
- 本机已存 GitHub 推送凭证（Windows 凭证管理器），`git push` 无需额外认证
- 行尾：仓库工作副本为 CRLF（autocrlf）。用 Python 改文件时保持 `newline=''` 读写，不要引入混合行尾
- 站点结构：`index.html` / `project.html` / `experience.html` / `contact.html` + `assets/`、`script.js`、`style.css`；无构建步骤，纯静态
- 站点约定：Tailwind CDN + 自定义 CSS 变量（`--c-foreground` 等设计令牌）、FontAwesome 6、深浅色双主题、中文文案

## 流程

### Stage 0 — 准备

1. 同步工作副本：`git -C D:\WorkBuddyData\MyResumeWeb pull --rebase`。工作目录不存在则先克隆。
2. 复述需求要点，涉及多个页面/多处改动时列出改动计划（简洁，一两行即可），随后直接开工，不要等待确认。

### Stage 1 — 修改

1. 在工作副本上修改，遵守「最小改动」：不动与需求无关的内容与格式。
2. 自检（按需选用）：
   - HTML 标签配平（html.parser 计数）
   - 修改过 `<script>` 内容时用 `node --check` 验证语法
   - 视觉/交互类改动：本地起 `python -m http.server`（端口从 8765 起找空闲）+ 浏览器工具实测核心交互
3. 新增中文文案时量化指标、数字优先保留；名称用语义化命名，不新增无意义文件。

### Stage 2 — 提交审核（硬性闸门）

向用户输出审核材料：

- **变更摘要**：改动文件清单 + 增删行数（`git diff --stat`）+ 每处关键改动一两句话
- **本地预览**：启动本地静态服务，给出预览地址并告知「审核通过我就推送」。视觉改动必须先自行在浏览器里验证过再提审。
- **明确等待**：只有用户回复明确的放行表述（通过 / 同意 / OK / 可以 / 发布吧 / 推送吧 等）才进入 Stage 3。
- 用户回复「不行/再改改/改成 XX」一律视为驳回，回 Stage 1。**不追问、不猜测**：驳回意见含糊时按最合理解读修改后重新提审。
- 绝不因用户长时间未回复而自行推送。

### Stage 3 — 发布

1. `git add <改动的文件>` + 中文 commit message（50 字内，说清改了什么，如「项目页改版：项目按时间从新到旧排序」）+ `git push origin main`。
2. push 失败（远端领先）：`git pull --rebase` 后重试一次；再失败则停止并报告，等用户指示。
3. **推送成功后自动执行资料库同步**（不再询问），按 `references/library-sync.md` 执行。
4. 向用户汇报：commit hash、GitHub 链接、资料库同步结果、GitHub Pages 预计生效时间。

### Stage 4 — 驳回循环

- 驳回后：仍在同一工作副本上增量修改（保留上下文），改完重新走 Stage 2。
- 仅当用户明确说「推倒重来」或本地状态损坏时，`git checkout .` + 重新 pull 后从远端最新重做。
- 一次提审可以覆盖多个小需求（合并为一次审核），除非用户要求分开审。

## 参考

- `references/repo-conventions.md` — 仓库细节、页面结构、踩坑记录（HEDIT 误报、行尾、CJK 编码等）
- `references/library-sync.md` — 资料库同步的完整操作规程（整体替换 + inject.js 保留 + 归一化对比）

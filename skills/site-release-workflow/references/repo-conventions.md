# 仓库约定与踩坑记录

## 页面与结构

- `project.html`：项目展示页，现为轮播形式（2026-12-01 改版）——顶部 `carousel-tabs` 标签导航切换，卡片为绝对定位 `project-slide`（`is-active` / `is-prev` / `is-next`），舞台 `#projectCarousel` 高度由 JS 依据当前卡片动态设置；无左右箭头。项目按时间从新到旧排序：Music Hub → hiring-brief → 原神商业化分析 → 数据赋能研究 → 绿色供应链研究。
- 卡片格式（project 页）：标题 + 时间/角色 + 右上标签、项目简介（p + ul）、方法/工具标签（`rounded-full border bg-secondary` 胶囊）、项目文件区（download-drop：PDF 下载按钮走 `raw.githubusercontent.com` 链接；开源项目用 GitHub 仓库块，参照 hiring-brief / Music Hub 卡片）。
- 其他页：`index.html`（首页/概览）、`experience.html`（经历）、`contact.html`（联系）。页面标题/导语为中性「项目展示」表述，不要再出现「研究项目」单一表述。
- 全站 Tailwind CDN + `style.css` 内 CSS 变量主题 + FontAwesome 6.5.2 + 深浅色双主题（`localStorage` 持久化）。新元素不带任何 `data-page-node-id` / `<!--pnid:-->` 标记（那是资料库平台注入的，GitHub 版没有）。

## 项目迭代记录（固定字段）

- 位置：项目详情页在「01 概述」与「工具」之间放「02 迭代记录」（工具顺延 03），最新版本在前；首页项目卡加一行「迭代」摘要 + 时间徽章 `· N 版`。同一项目的不同版本不拆成多张项目卡。
- 固定 6 字段：**版本**（v1 / v2…）、**时间**（YYYY.MM）、**代号**（该版本对外名称，如 jd-forge / hiring-brief）、**变更**（一句话摘要 + 明细：改了什么）、**动因**（为什么改：痛点/目标）、**指标**（改前→改后的量化对照，可公开的真实数字优先）。
- 口径：只写可证实的变化与动因；真实案例保持匿名；指标注明实测口径（如「实测」「约」）。

## git 细节

- 克隆工作副本行尾为 CRLF；`git` 会警告 "LF will be replaced by CRLF"，无害。
- Python 读写文件一律 `open(path, encoding='utf-8', newline='')`，避免引入混合行尾。
- commit message 用中文、50 字内；提交身份按仓库 config 配置（缺失时从仓库历史提交读取）；push 前必 `pull --rebase`。
- 凭证在 Windows 凭证管理器（github.com / AshXie86），无需 token 注入；不要在任何输出、日志、产物中打印凭证内容。

## 已知坑

- **HEDIT101 误报**：资料库预检 lint 会把 `return (` 识别为名为 `return` 的裸函数调用（其 `_JS_CONTROL_WORDS` 不含 return）。写 JS 时避免 `return (` 紧跟括号的形式，如改用 `var m = ...; return m;`。
- **预检 lint 的裸调用检测**跨 `<script>` 块扫描，新增 JS 里调用的函数必须在同一产物中有 `function xxx(` 或 `var/let/const xxx =` 定义。
- 本地预览 `python -m http.server` 结束后记得关闭进程（记录 PID 或用 `taskkill //F //PID`），避免残留占用端口。
- 浏览器工具的坐标点击（CUA）在缩放环境下可能落点偏移；验证交互优先用键盘事件或 DOM 节点点击，坐标点击仅作辅助。
- CJK 路径/内容读写统一 UTF-8；不要写含中文路径的 .bat/.ps1 脚本。

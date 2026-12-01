# 资料库网站副本同步规程

推送 GitHub 成功后**自动执行**本规程，无需向用户再确认（2026-12-01 与 Ash 确定的固定步骤）。资料库中的网站页面是 GitHub 的镜像副本。

## 资料库节点结构（space「我的资料」spaceId=gJ24be6ZS49oyGdNDs3srM）

- 个人网站 folder：`fqm9s25nfIq3f6b6c65OhZ`（https://www.workbuddy.cn/space/d/fqm9s25nfIq3f6b6c65OhZ）
  - wb用 folder：`3mn3ZNhroAunTUp3Cb5zc3`
    - `project.html` 页节点：`BFZ3c7aC7jDh3C6ucDPdIg`
    - `index.html` 页节点：`3Wu4AUSPxImzcmixJV2Xct`
    - `experience.html` 页节点：`5M71yXoPLwMCStQYnYw3oK`
    - `contact.html` 页节点：`Exwby58sGy3AMcSYSXt2eV`
    - 「整站快照」页节点：`9zwowRJXX335ffEIX72j1Z`（未维护的旧版整站副本）

同步范围：本轮 push 改了哪些 html，就同步哪些页面节点。

## 操作步骤

工具脚本在 library 内置技能目录下（以当次会话实际加载的 library skill 路径为准）：

1. **检查页面类型**（必须先做）：
   `python3 <library-skill>/page/source_project.py inspect --node-id <页节点id>`
   输出 `content_mode=html-artifact` 才继续。
2. **开事务下载**：`python3 <library-skill>/page/prepare_page_edit.py --node-id <页节点id> --path <文件名>`
   记录返回的 `transactionId`、`work_dir`。
3. **整体覆盖**：把 GitHub 工作副本中对应文件的内容写入 `work_dir` 中的文件，然后**在 `<head>` 开标签后插入一行**：
   `<script src="/page/page_comm/inject.js"></script>`
   （平台运行时脚本，删除会导致平台功能异常，必须保留。）
4. **预检**：`finalize_page_edit.py --check-only --work-dir <work_dir> --path <文件名>`，要求 `status=ready` 且 `warnings` 为空。出现 HEDIT101 误报按 `repo-conventions.md` 的写法规避。
5. **提交**：`finalize_page_edit.py --work-dir <work_dir> --path <文件名> --message "<中文描述>"`，转发输出的 `KS_USER_REPLY` 链接。

## 同步模式说明（已获 Ash 认可，勿回退）

- **整体替换**而非增量移植：以 GitHub HEAD 内容为准，避免两个副本漂移（2026-12-01 实测过增量维护导致的版本失同步问题）。
- 整体替换会移除平台注入的 `data-page-node-id` / `<!--pnid:-->` 标记，这是预期行为；后续编辑按普通 HTML 处理即可。
- 换工作副本行尾：GitHub 检出为 CRLF，写回时保持 `newline=''` 原样。

## 校验技巧（提交前做一次）

把资料库当前版与 GitHub 版都做归一化（去除 pnid 属性与 `<!--pnid:...-->` 注释、inject.js 行）后 diff，确认仅剩预期差异、无意外内容丢失。多页同步时逐页执行上述步骤。

## 状态快照（2026-12-01）

- `project.html`：已同步至 GitHub commit bb51d29（轮播版）。
- `index.html` / `experience.html` / `contact.html`：**尚未核对同步**，下次触碰对应页面时按本规程对比后补齐。

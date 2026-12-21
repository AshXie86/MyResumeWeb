# MyResumeWeb · 个人简历网站

Ash 的个人简历网站，纯静态 HTML 实现，部署于 GitHub Pages。

> 在线访问：https://ashxie86.github.io/MyResumeWeb/

## 网站结构

```
index.html        首页
project.html      项目展示（左侧索引 + 牌堆卡片，按时间从新到旧）
experience.html   工作经历
contact.html      联系方式
assets/           静态资源（样式产物、本地字体/图标、图片、简历 PDF 等）
```

技术栈：原生 HTML + **本地预编译 Tailwind CSS**（`assets/tailwind.css`）+ **图标子集**（`assets/icons.css`：只保留页面用到的 48 个 Font Awesome Free 图标，字体子集以 base64 内嵌，单文件约 12KB、无字体请求）+ **系统字体优先 + Noto Sans SC 子集兜底**（`assets/fonts/`，系统字形覆盖时不会下载）+ 原生 JS。页面运行时不依赖任何外部 CDN；深浅色双主题，移动端适配。

### 样式构建

只有修改页面中的 Tailwind class 或设计令牌映射时才需要重新生成样式：

```bash
npm install        # 首次
npm run build:css  # src: assets/tailwind.src.css → assets/tailwind.css
```

配置见 `tailwind.config.js`；`node_modules/` 不入库。直接改 HTML 内容/内联样式无需构建。

### 图标（Font Awesome 子集）

页面里仍写标准 Font Awesome 标记（如 `<i class="fa-solid fa-house" aria-hidden="true">`），实际由 `assets/icons.css` 渲染：只包含 5 个页面用到的 48 个图标（solid 36 / regular 6 / brands 6），woff2 子集合计约 7KB，以 base64 内嵌在 CSS 中（不再单独请求字体文件）。

新增图标后重新生成一次（依赖 `pip install fonttools brotli`）：

```bash
python tools/build_icons.py
```

源码在 `assets/fontawesome/`（Font Awesome Free 6.5.2；仅构建时读取，页面不加载）。

## 配套 Skill：site-release-workflow

本仓库附带一个为它量身定制的 [WorkBuddy](https://www.workbuddy.cn) Agent Skill —— [`skills/site-release-workflow/`](skills/site-release-workflow/SKILL.md)。

**这个网站和这个 skill 是配套关系**：仓库是网站的「产物」，skill 是网站的「生产流程」。skill 把本仓库的迭代发布流程固化成了可复用的规程，专为「个人网站的持续迭代」场景设计：

```
① 提出修改需求
      ↓
② Agent 在本地工作副本修改 + 自检（HTML 配平 / JS 语法 / 浏览器实测）
      ↓
③ 本地预览 + 变更摘要 → 提交人工审核          ← 硬性闸门：未获明确批准绝不 push
      ↓ 审核通过
④ commit + push main（GitHub Pages 自动部署）
      ↓
⑤ 自动同步资料库中的网站镜像副本（固定步骤，无需再确认）
```

skill 的设计要点：

- **审核优先**：push 是对外发布动作，skill 中写死了「未经明确放行禁止推送」的硬规则，驳回则回到修改环节循环
- **事实源唯一**：GitHub 为唯一事实源，其他副本（如 WorkBuddy 资料库中的镜像）一律在推送后自动对齐，避免多副本漂移
- **约定沉淀**：commit 规范、行尾处理、页面卡片格式、排序规则等本仓库特有约定全部写在 skill 的 references 里

### 安装

将 `skills/site-release-workflow/` 目录复制到 WorkBuddy 的用户级技能目录：

```
~/.workbuddy/skills/site-release-workflow/
```

技能内的固定路径（本地工作副本位置、仓库地址等）可按自己的环境修改 `SKILL.md` 的「固定事实」一节。

## 说明

- 网站内容为个人简历信息，仅供求职交流使用
- 部分网络环境访问 GitHub Pages 可能需要代理

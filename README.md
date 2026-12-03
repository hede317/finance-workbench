# 财务部长工作台 Finance Director Workbench

收支 · 应收应付 · 资金 · 报表 一体化财务工作台。**单文件 Web 应用**（`index.html`，零依赖、离线可用、手机适配、可加到主屏幕）。

[![HTML](https://img.shields.io/badge/HTML-single%20file-orange.svg)](https://github.com/hede317/finance-workbench)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![i18n](https://img.shields.io/badge/i18n-8%20languages-purple.svg)](#八语界面)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#贡献)

> 起稿：Qoder CN（2026-11-17）· 补完：ZCode（七语 i18n 全量字典、eyou 接入、双仓发布）

## 预览

| 中文界面 | 阿拉伯语界面（RTL） |
|---|---|
| ![财务经营总览（中文）](fw-home.png) | ![财务经营总览（阿拉伯语 RTL）](fw-ar-rtl.png) |

## 特性亮点

- **零依赖单文件**：整个应用就是一个 `index.html`，双击即可在浏览器打开，无需构建、无需后端、无网络也能用。
- **28 个财务模块**：覆盖经营、往来、费用资金、资产票据、报表合并、OA 协同、数据系统七大分组。
- **真交互，不是静态样张**：40+ 业务动作全部打通，带撤销窗口、导出备份、重置演示数据。
- **八语界面 + RTL**：1307 条 UI 词条 × 7 种语言全量翻译，阿拉伯语/乌尔都语自动 RTL 镜像，数字与日期按语言习惯格式化。
- **中立数据总线**：「数据连接」预留标准字段映射，接金蝶/用友/SAP/Oracle/ERPNext 只需换数据源，不改前端。
- **PWA**：`manifest.json` + `icon.svg`，可「添加到主屏幕」当原生应用用。

## 功能全景（28 模块）

| 分组 | 模块 |
|---|---|
| 经营 | 财务经营总览 · 收入管理 |
| 往来 | 应收账款 · 应收催收 · 应付账款 · 票据管理 |
| 费用与资金 | 费用报销 · 资金管理 · 现金预测 · 预算管理 · 银企直连 |
| 资产与票据 | 固定资产 · 税务管理 · 发票管理 · 发票认证抵扣 · 发票查验 · 成本分摊 · 工资管理 · 银行对账 |
| 报表与合并 | 财务报表（资产负债/利润/现金流量） · 纳税申报 · 合并报表（多组织多币种 · CAS/IFRS/OHADA） |
| OA 协同 | 审批中心 · 合同管理 |
| 数据与系统 | 电子档案 · 主数据 · 数据连接（金蝶/用友/SAP/Oracle/ERPNext 中立总线） · 设置 |

- 交互全打通：报销/调拨/回款/付款/认证/查验/折旧/归档等 40+ 动作，撤销窗口、导出备份、重置演示数据
- 数据层为**内置演示种子数据**（localStorage 本地存储）；「数据连接」预留标准字段总线，接 ERP 只换数据源不改前端

## 八语界面

中文 / English / العربية(RTL) / اردو(RTL) / বাংলা / Français / Português / Español

- **1307 条 UI 词条 × 7 种语言**全量翻译，阿拉伯语与乌尔都语自动 RTL 镜像
- 数字与日期按语言习惯格式化（如阿拉伯语数字 ٤٨٠١٩）
- 入口：顶栏 🌐 语言菜单或「设置 → 界面语言」

## 快速开始

### 方式一：直接打开（最简单）

```bash
# 克隆后双击 index.html，或用浏览器打开
open index.html          # macOS
xdg-open index.html      # Linux
```

### 方式二：本地静态服务（带 /health 探活）

```bash
python3 server.py 8013
# 浏览器访问 http://127.0.0.1:8013
# 探活：curl http://127.0.0.1:8013/health  →  {"ok":true,...}
```

### 方式三：PWA 安装

用浏览器打开后，选择「添加到主屏幕」，即可像原生应用一样全屏使用，离线可用。

## 技术栈

| 层次 | 技术 |
|---|---|
| 前端 | 原生 HTML + CSS + JavaScript（单文件，无框架、无构建） |
| 数据 | 浏览器 localStorage（内置演示种子数据） |
| 服务 | Python 标准库 `http.server`（仅静态文件 + /health） |
| 国际化 | 内置 i18n 字典，RTL 自动镜像 |
| 部署 | 任意静态托管 / 本地双击 / PWA |

## eyou 工作台接入（本机可选）

- launchd 常驻：`com.hedeyou.finance-workbench`（:8013，日志 `/tmp/finance-workbench.log`）
- 探活：`GET /health` → `{"ok":true,...}`，eyou「系统接入」格子门控 iframe

## 目录结构

```
.
├── index.html      # 应用本体（单文件，含八语字典）
├── server.py       # 静态服务 + /health 探活（端口参数化，默认 8013）
├── manifest.json   # PWA 清单
├── icon.svg        # 应用图标
├── screenshots/    # README 演示截图
│   ├── fw-home.png       # 中文界面
│   └── fw-ar-rtl.png     # 阿拉伯语 RTL 界面
├── ref/            # 设计参考稿（Qoder 阶段素材）
└── .gitignore
```

## 贡献

欢迎 Issue 和 PR。可以贡献的方向：

- 🐛 Bug 修复与浏览器兼容性
- 🌐 新语言翻译或现有词典校对
- ✨ 新财务模块或现有模块增强
- 📖 文档与示例

提交前请确保：在浏览器打开 `index.html` 验证功能正常；涉及 i18n 的改动同步检查中英文界面。

## 许可证

[MIT](LICENSE) — 可自由使用、修改、分发，保留版权声明即可。

## 致谢

起稿 Qoder CN，补完 ZCode。数据为演示种子数据，不含任何真实财务信息。

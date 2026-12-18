<div align="center">

<a href="https://2186748980.github.io/GKD-Merged/"><img src="./docs/images/site-preview.png" alt="GKD-Merged 介绍页" width="100%"></a>

**[🌐 打开在线介绍页（可一键复制订阅地址）](https://2186748980.github.io/GKD-Merged/)**

# GKD-Merged：一个更省心的 GKD 多源综合订阅

第三方社区订阅聚合 · Android

把多个社区 GKD 订阅整合成一个地址，规则获取、去重和更新交给 GitHub Actions。

[![GKD](https://img.shields.io/badge/GKD-订阅支持-4c9aff)](https://github.com/gkd-kit/gkd)
[![自动更新](https://img.shields.io/badge/自动更新-每6小时-2ea44f)](https://github.com/2186748980/GKD-Merged/actions)
[![Build](https://img.shields.io/github/actions/workflow/status/2186748980/GKD-Merged/update-gkd.yml?label=Build)](https://github.com/2186748980/GKD-Merged/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue)](./LICENSE)

当前版本 2026121201 · 每 6 小时自动检查上游 · 4 个上游来源

</div>

> **下一步：** 复制下面的精简版订阅地址，粘贴到 GKD 的订阅管理里。

---

## 大多数人用精简版就够了。

精简版只含默认启用的规则组；需要手动开启默认关闭的规则时再用完整版。

**精简版（推荐）**

```text
https://2186748980.github.io/GKD-Merged/gkd/gkd-lite.json5
```

**完整版**

```text
https://2186748980.github.io/GKD-Merged/gkd/gkd.json5
```

**精简版 Raw 备用**

```text
https://raw.githubusercontent.com/2186748980/GKD-Merged/main/gkd/gkd-lite.json5
```

**完整版 Raw 备用**

```text
https://raw.githubusercontent.com/2186748980/GKD-Merged/main/gkd/gkd.json5
```

GitHub Pages 访问不稳时，改用 Raw 地址。当前版本 2026121201，即 2026 年 12 月 12 日第 1 次内容更新。

| | 精简版 `gkd-lite.json5`（推荐） | 完整版 `gkd.json5` |
| --- | --- | --- |
| 大小 | 约 0.9MB | 约 4.2MB |
| APP | 547 | 1095 |
| 规则组 | 1095 | 4447（约 75% 默认关闭） |
| 规则 | 1919 | 7785（含 16 条全局规则） |
| 说明 | 只含默认启用的规则组，去掉快照/示例链接 | 需要手动开启默认关闭的规则组时用 |

> 以上数字为 2026121201 版本；每次构建的最新数字见 [merge-status.json](./gkd/merge-status.json)。

---

## 四步用上：安装、添加、按需开启、保持更新。

| 步骤 | | 做什么 |
| --- | --- | --- |
| **01 准备** | 安装 GKD | 从 [GKD 官方仓库](https://github.com/gkd-kit/gkd) 下载最新版，并按提示开启无障碍服务。 |
| **02 订阅** | 添加订阅 | 在 GKD 中进入订阅管理 → 添加远程订阅 → 粘贴上面的精简版地址。 |
| **03 调整** | 按需开启规则 | 不建议一次性开启全部规则；某个 APP 出现误触，优先关闭对应规则组。 |
| **04 日常** | 保持更新 | 让 GKD 定期检查订阅即可，本项目每 6 小时自动检查上游并重新构建。 |

👉 更详细的图文步骤：[从零开始的使用教程](./docs/getting-started.md)

---

## 它是订阅聚合器，不是 GKD 客户端。

[GKD](https://github.com/gkd-kit/gkd) 是基于 Android 无障碍服务的自动点击工具，可自动处理开屏广告、弹窗等。

GKD-Merged 不是 GKD 客户端，也不是官方项目，而是第三方社区订阅聚合器：定期获取多个公开订阅，解析、去重、合并成一个订阅。

---

## 四个上游订阅，按优先级合并。

| 来源 | 角色 | 优先级 | 拉取频率 |
| --- | --- | ---: | --- |
| [Lin-arm/GKD_subscription](https://github.com/Lin-arm/GKD_subscription) | 主要来源 | **100** | 每次构建 |
| [ganlinte/GKD-subscription](https://github.com/ganlinte/GKD-subscription) | 活跃补充 | **90** | 每 7 天 |
| [AIsouler/GKD_subscription](https://github.com/AIsouler/GKD_subscription) | 历史规则补充 | **50** | 每 30 天 |
| [Adpro-Team/GKD_subscription](https://github.com/Adpro-Team/GKD_subscription) | 历史规则补充 | **40** | 每 30 天 |

另有本项目自定义规则，如酷狗概念版签到弹窗、抖音。来源在 `sources.json` 里配置，详见 [上游来源](./docs/sources.md) · [自定义规则说明](./docs/custom-rules.md)。

---

## 高优先级先上，低优先级补缺，宁可失败也不发空订阅。

版本号格式 `YYYYMMDDNN`，内容没变就不升版本。

- **优先级合并**：高优先级来源优先，低优先级补充缺失
- **同 APP 规则合并**
- **指纹去重**
- **处理 key 冲突**：同步修正 `preKeys`
- **上游不可用时用缓存**
- **全部来源失败时构建失败**：而不是生成空订阅

👉 [查看详细合并机制](./docs/merge.md)

---

## 常见问题

### 提示“解析订阅失败”？

1. 检查能否访问 GitHub Pages
2. 看最近的 [Actions](https://github.com/2186748980/GKD-Merged/actions) 是否成功
3. 确认地址是否完整
4. 或改用 Raw 地址

👉 [详细排查方法](./docs/troubleshooting.md)

### 为什么规则这么多？

因为是多源聚合，几个订阅的规则合在了一起。

### 这是官方项目吗？

不是，是个人维护的第三方社区项目。

### 使用提醒

GKD 规则有自动点击能力，只启用你理解并信任的规则。上游规则版权归各自项目，本项目只负责聚合与构建。

---

<details>
<summary><b>🛠️ 开发者说明：自动更新、构建状态、项目结构、贡献</b></summary>

### 🔄 自动更新

项目使用 GitHub Actions 自动构建，默认**每 6 小时**检查一次上游。

```text
上游更新
   ↓
定时检查
   ↓
下载 / 缓存
   ↓
JSON5 解析
   ↓
合并 / 去重
   ↓
内容发生变化？
   ├─ 否 → 保持原版本
   └─ 是 → 生成新版本
              ↓
        更新综合订阅
```

#### 版本号很容易看懂

格式：

```text
YYYYMMDDNN
```

例如：

```text
2026081101
```

就是：

> **2026 年 8 月 11 日，第 1 次实际内容更新。**

如果 Actions 跑了 10 次，但规则内容完全没变化，版本号仍然不会变。

---

### 📊 构建状态

最近一次构建产生的状态会写入：

```text
 gkd/merge-status.json
```

其中包括：

- 上游下载状态（冻结来源未到期时会显示 `skipped-fresh`）
- 上游版本
- 最终 APP 数量
- 全局规则数量
- 综合订阅版本
- 内容哈希
- 精简版规模（`lite` 字段）和自定义规则数量（`custom` 字段）

你可以直接查看：[merge-status.json](./gkd/merge-status.json)

去重明细（`duplicate-report.json`）不再提交进仓库，构建成功后作为 Actions 产物保存 30 天，在 Actions 运行记录里下载。主 review 表只保留真正需要人工看的条目，默认关闭组的重复单独计数（`duplicateReviewDisabledGroupItems`）。

---

### 📁 项目结构

```text
GKD-Merged/
│
├── .github/
│   └── workflows/
│       └── update-gkd.yml       # 自动构建（含独立校验）
│
├── cache/
│   └── sources/                 # 上游缓存（含 ETag 元数据 *.meta.json）
│
├── custom/
│   ├── apps/                    # 本项目自己的应用规则
│   └── global/                  # 本项目自己的全局规则
│
├── gkd/
│   ├── gkd.json5                # ⭐ 最终综合订阅（完整版）
│   ├── gkd-lite.json5           # ⭐ 精简版订阅（仅默认启用组）
│   ├── gkd.version.json5        # GKD 更新检查（完整版）
│   ├── gkd-lite.version.json5   # GKD 更新检查（精简版）
│   ├── merge-status.json        # 构建状态
│   └── version-state.json       # 版本状态
│
├── scripts/
│   ├── merge_gkd.py             # 核心合并器
│   └── validate_gkd.py          # 独立校验（CI 每构建必跑）
│
├── sources.json                 # 上游来源配置（优先级/拉取频率）
│
├── docs/
│   ├── getting-started.md       # 新手教程
│   ├── sources.md               # 上游来源
│   ├── merge.md                 # 合并机制
│   ├── custom-rules.md          # 自定义规则
│   └── troubleshooting.md       # 故障排查
│
├── CHANGELOG.md                 # 更新日志
├── CONTRIBUTING.md              # 贡献指南
├── LICENSE                      # 项目许可证
└── README.md                    # 项目主页
```

---

### 🛠️ 我想贡献规则 / 修复问题

欢迎！

如果只是发现某个 APP 的规则失效，最有价值的信息通常是：

- APP 名称 / 包名
- APP 版本
- GKD 版本
- 规则组名称
- GKD 快照
- 事件日志
- 清晰的复现步骤

👉 [贡献指南](./CONTRIBUTING.md)  
👉 [自定义规则说明](./docs/custom-rules.md)

---

</details>

---

## 🔗 GKD 官方入口

如果你刚接触 GKD，建议先看看官方资料：

- [GKD 官方 GitHub](https://github.com/gkd-kit/gkd)
- [GKD 官方网站](https://gkd.li/)
- [GKD 使用教程](https://gkd.li/guide/)
- [GKD API / 规则文档](https://gkd.li/api/)
- [GKD 官方订阅模板](https://github.com/gkd-kit/subscription-template)

---

---

<div align="center">

## 喜欢的话，去仓库点个 ⭐ Star。

[项目仓库](https://github.com/2186748980/GKD-Merged) · [故障排查](./docs/troubleshooting.md) · [GKD 官网](https://gkd.li/) · [GKD 使用教程](https://gkd.li/guide/)

致谢 GKD 项目及 Lin-arm、ganlinte、AIsouler、Adpro-Team。

GKD-Merged 为第三方社区项目，与 GKD 官方无关。

</div>

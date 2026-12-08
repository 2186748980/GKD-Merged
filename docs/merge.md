# 合并机制

GKD-Merged 的目标不是简单把多个 JSON5 文件拼接在一起，而是把多个来源整理成一个可供 GKD 使用的综合订阅。

## 流程

```text
上游订阅
   ↓
下载（带重试 / ETag，冻结来源未到期直接用缓存）
   ↓
失败时读取缓存
   ↓
JSON5 解析
   ↓
统一 rules 数据结构
   ↓
按 APP 合并
   ↓
按规则组名称合并
   ↓
合并自定义规则（custom/，见下）
   ↓
规则指纹去重
   ↓
重新分配冲突 key
   ↓
同步修正 preKeys
   ↓
生成最终订阅（完整版 + 精简版）
   ↓
独立校验（validate_gkd.py）
```

## 为什么需要 key 重映射？

不同订阅可能使用相同的数字 key。如果直接合并，规则之间可能产生冲突。因此构建器会为新增规则分配不冲突的 key，并同步处理依赖这些 key 的 `preKeys`。

## 为什么不是简单覆盖？

假设主要来源已经有某个 APP，而另一个来源还有一条不同的规则。简单覆盖会丢失后者；本项目更倾向于保留互补内容，同时对完全重复的规则进行去重。

## 上游拉取：冻结来源不每轮下载

来源在 `sources.json` 里配置，每个来源有 `checkIntervalDays`：0 表示每次构建都拉，N 表示缓存未满 N 天就直接复用。Lin-arm 每次拉，ganlinte 每 7 天，AIsouler / Adpro 每 30 天——后三者在 2026-11-26 至 12-08 的 20 次构建里版本一次没变。拉取时带 3 次重试（退避 1s / 2s）和 ETag / Last-Modified 条件请求，上游返回 304 就直接用缓存。`merge-status.json` 里对应来源会显示 `skipped-fresh` 或 `not-modified`。

## 自定义规则

`custom/apps/<包名>.json5` 是应用规则（一个 RawApp 对象），`custom/global/*.json5` 是全局规则组。合并时先合上游、后合自定义：同名组做规则级合并，新组直接加入；上游更新永远不会覆盖自定义规则。自定义规则同样经过 key 重映射、去重和校验，校验时它的 activityIds / 快照链接被视为合法来源。

第一条自定义规则：酷狗概念版（`com.kugou.android.lite`）签到弹窗关闭，快照 <https://i.gkd.li/i/36021924>。

## 精简版订阅

`gkd-lite.json5` 由同一次构建从完整版派生：只保留默认启用的规则组（去掉 `enable:false` 的组和只剩关闭组的应用），并去掉规则上的 `snapshotUrls` / `exampleUrls`。2026-12-08 的构建：完整版 4.2MB、1093 个 APP、4441 个组、7778 条规则；精简版 0.9MB、545 个 APP、1089 个组、1913 条规则。两个版本共用版本号，精简版的更新检查地址是 `gkd-lite.version.json5`。

## 去重报告分流

`duplicate-report.json` 不再提交进仓库，构建后作为 Actions 产物保存 30 天。主 review 表只保留真正需要人工看的条目（依赖差异、上游无效引用等）；默认关闭组的重复单独计数，进 `reviewDisabled`，在 `merge-status.json` 里以 `duplicateReviewDisabledGroupItems` 呈现。2026-12-08 的构建：主 review 65 条，关闭组重复 945 条。

## 校验

每次构建后 CI 都会跑 `scripts/validate_gkd.py`（独立于合并器，不共享代码）：key 唯一、引用单命中、悬空引用双向闭合、activityIds 与证据链接未被发明或改写、内容哈希与 `merge-status.json` 一致，以及精简版可解析、版本与完整版一致、是完整版的真子集。任一检查失败，构建失败且不提交。

## 版本号

最终版本使用：

```text
YYYYMMDDNN
```

例如 `2026081101` 表示 2026 年 8 月 11 日第 1 次实际内容更新。

如果构建任务运行但订阅内容没有变化，版本号不会递增。

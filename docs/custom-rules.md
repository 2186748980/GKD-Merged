# 自定义规则

GKD-Merged 自己维护的补充规则，与上游规则分开管理，上游更新时不会覆盖它们。

## 结构

```text
custom/
├── apps/
│   └── com.kugou.android.lite.json5   # 一个 RawApp 对象：id + groups
└── global/
    └── *.json5                        # 全局规则组列表
```

合并顺序：先合上游、后合自定义。同名组做规则级合并（自定义规则加进该组），新组直接加入；自定义规则同样经过 key 重映射、去重和独立校验。

## 已有规则

- 酷狗概念版（`com.kugou.android.lite`）签到弹窗关闭：关闭“我的 / 赚钱”页“每天签到赚概念币”弹窗右上角的 X。节点无 text/id/desc，靠祖先 `AlertDialog` 定位；上游“全屏广告”组里同界面的规则只匹配 TextView/Image，未覆盖这个 Button。快照：<https://i.gkd.li/i/36021924>

## 提交自定义规则前

建议先使用 GKD 的快照功能获取真实 UI 信息，再根据快照编写选择器。

尤其是按钮位置、文本、`clickable`、`visibleToUser` 等属性发生变化时，不建议直接复制旧规则修改文字。

## 推荐提供的信息

- APP 包名
- APP 版本
- GKD 版本
- 规则用途
- 快照链接
- 事件日志（如果有）
- 复现步骤

## 微信等复杂页面

对于 UI 频繁变化的 APP，应尽量使用稳定的文本、resourceId 或结构关系，而不是固定坐标。若确实需要位置选择器，应同时说明适用版本。

# Modii 截图素材库

用于 Modii Vlog 后续选题的原始界面截图，全部来自 Debug 模拟器构建的真实 App 界面，不使用 App Store 上架图，也没有营销边框或文案。

## 规模

- 4 个语言版本：`en`、`zh-hans`、`zh-hant`、`ja`
- 每个语言 24 张完整界面图 + 10 张局部特写
- 合计 136 张 WebP
- 设备覆盖：iPhone、iPhone Duo、Apple Watch

完整界面图直接放在站点现有的截图目录里，后续写文章时可以直接作为 `hero_screen` 使用。例如：

```python
"hero_screen": "iphone-today-rested"
```

对应文件：`modii/assets/img/screens/<locale>/iphone-today-rested.webp`。

局部特写在 `modii/assets/img/library/<locale>/` 下，文件名以 `partial-` 开头。`manifest.json` 记录了每张图的语言、设备、页面、数值场景、尺寸和四语 alt 文本。

Watch 完整界面同时生成了圆角透明素材，位于 `modii/assets/img/hero/<locale>/watch-*.webp`，供文章头图使用。正文插图可以使用内容模块中的 `figures` 字段，构建器会按当前语言从 `manifest.json` 读取图片路径、宽高和 alt。

## 数值场景

截图使用 `-quietDemo` 调试数据，数值仅作示例，不代表真实用户数据。

| 场景 | Recovery | HRV | 静息心率 | 睡眠 | 睡眠评分 | 压力负荷 |
|---|---:|---:|---:|---:|---:|---|
| `balanced` | 82 | 68 ms | 54 bpm | 7h 42m | 86 | low |
| `rested` | 93 | 79 ms | 51 bpm | 8h 12m | 94 | low |
| `training` | 71 | 60 ms | 57 bpm | 7h 06m | 80 | moderate |
| `strained` | 58 | 52 ms | 61 bpm | 6h 18m | 72 | high |
| `depleted` | 39 | 44 ms | 66 bpm | 5h 30m | 64 | high |

## 覆盖页面

- Today：5 组数值场景
- Recovery：rested / strained
- Sleep：rested / strained
- Insights：7 天趋势
- Body：总览、活动详情、VO2 Max 详情
- Perfect Day、Awards、You
- Duo：Today、Insights、Sleep
- Apple Watch：Today 三组数值场景、Perfect Day
- 局部：Today 恢复度、HRV/静息心率/睡眠三列、昨晚睡眠卡片、恢复因素、睡眠节奏、夜间生命体征、洞察趋势、活动圆环、心肺卡片、Watch 恢复度

## 尺寸

- iPhone：`720 × 1565`
- iPhone Duo：`900 × 1279`（Duo 外屏按站点文章比例居中裁切）
- Apple Watch：`422 × 514`
- 局部图：宽度多为 900，原始比例见 `manifest.json`

## 总览

- [English](overview-en.jpg)
- [简体中文](overview-zh-hans.jpg)
- [繁體中文](overview-zh-hant.jpg)
- [日本語](overview-ja.jpg)

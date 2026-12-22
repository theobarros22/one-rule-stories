<div align="center">

<img src="docs/assets/branding/one-rule-logo.jpg" alt="one-rule-stories — 官方标志" width="180" />

# one-rule-stories

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · **🇨🇳 简体中文**

[![开源协议: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
![Claude Opus 5.6 Ready](https://img.shields.io/badge/Claude_Opus_5.6-全面适配-FFB830.svg)
![零成本渲染](https://img.shields.io/badge/单条渲染成本-%240-00E5FF.svg)
![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)

**输入一条奇特规则，本地代码渲染爆款 3D 动画短片——单条零 API 费用。**

</div>

![one-rule-stories — 借势全新 Opus 5.6 打造爆款 3D 变现动画](docs/assets/showcase/zh/hero-zh.png)

### 🎬 项目动态演示

![项目动态演示 — one-rule-stories](docs/assets/showcase/one-rule-presentation.gif)

---

*在这座小镇里，所有丢失的东西都会漂浮到半空，直到有人回来寻找它们。*

<p align="center"><img src="docs/images/example.gif" width="260" alt="示例动画：失物漂浮在街道上空，随后旁白自己也开始漂浮"></p>
<p align="center"><i>仓库内置的真实 3D 样片，100% 由本引擎本地代码渲染，分镜表由 <b>Claude Opus 5.6</b> 编写。</i></p>

[分镜表规范](docs/SHOT_SHEET.md) · [参与贡献](CONTRIBUTING.md) · [致谢](THIRD_PARTY.md) · [在线交互式架构图 ↗](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

---

## 🔥 借势全新 Opus 5.6，打造海外变现爆款动画（真实 2050 万+ 播放验证）

> 以下展示**同类型真实单规则动画的实际播放量**（不虚标数据），并适配面向全球 Shorts、Reels 与 TikTok 的英文字幕模式：

![真实流量验证 — 2050 万+ 真实播放](docs/assets/showcase/zh/viral-proof-zh.png)

- **100% 本地代码渲染（单条 $0 费用）：** 通过 WebGPU 与 C++ 骨骼引擎逐帧绘制，无需昂贵的视频生成 API。
- **渲染前人工审批门禁：** 锁定分镜表哈希，拒绝未审批或被篡改的脚本直接渲染。
- **改一镜只重算一镜：** 未修改镜头直接命中本地缓存，极速迭代。
- **语音驱动剪辑与字幕：** 自动对齐旁白时间轴，精准卡点切镜并生成字幕。
- **物理防滑骨骼：** 自动化单元测试逐帧验证骨骼定长、双脚落地零滑步。

---

## ⚙️ 工作原理与交互式架构图（Archify）

![one-rule-stories 工作原理](docs/assets/showcase/zh/how-it-works-zh.png)

### 🗺️ 交互式系统架构与 60 秒引导演示（Archify）

> 点击下方按钮在浏览器中体验 **完整交互式架构图与 60 秒自动播放演示**（支持缩放、节点搜索、详情卡片与 **1080p60 MP4/WebM 一键导出**）：
>
> [![体验交互式架构图](https://img.shields.io/badge/🗺️_体验交互式架构图-Archify_Story_Live-FFB830?style=for-the-badge)](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

[![one-rule-stories 动态架构演示 (Archify)](docs/interactive/story.svg)](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

### 📊 性能与成本动态遥测图（affectUI）

> [![体验交互式遥测图](https://img.shields.io/badge/📊_体验交互式遥测图-affectUI_Live-FFB830?style=for-the-badge)](https://theobarros22.github.io/one-rule-stories/interactive/telemetry.html)

[![Windows RTX 3050 实测耗时瀑布图 — 单条 $0 成本](docs/assets/showcase/one-rule-telemetry.gif)](https://theobarros22.github.io/one-rule-stories/interactive/telemetry.html)

---

## 🎭 角色库、场景与自动化引擎保障

![角色、场景与工程保障](docs/assets/showcase/zh/cast-and-tests-zh.png)

---

## 🎨 如何用 Opus 5.6 搭建完整动态设计工作室（全流程视觉指南）

> **Claude Opus 5.6** 在视觉与 3D 空间推理上大幅超越 Opus 5.5——一个人即可协同 **7 位专业智能体**（**导演、动画师、3D 美术、灯光摄影、音效师、剪辑师与审核员**）运转整套动画工作室。

![如何用 Opus 5.6 搭建动态设计工作室](docs/assets/opus-studio-guide/01-opus-5-6-motion-studio-cover.jpg)

| Opus 5.6 对比 Opus 5.5 (`91.4%` vs `65.3%`) | 7 位智能体协同工作室 |
| :---: | :---: |
| ![Opus 5.6 vs Opus 5.5](docs/assets/opus-studio-guide/02-opus-5-6-vs-5-5-benchmark.jpg) | ![7 Agents, One Studio](docs/assets/opus-studio-guide/03-seven-agents-one-studio.jpg) |

| 弹跳与挤压物理参数 (`Light` vs `Heavy`) | 单脚本四视图一致性 (`0° · 35° · 90° · 180°`) |
| :---: | :---: |
| ![Bounce Settings](docs/assets/opus-studio-guide/04-bounce-settings.jpg) | ![One Script, Four Sides](docs/assets/opus-studio-guide/05-one-script-four-sides.jpg) |

| 三点布光与三焦段镜头 (`35mm · 50mm · 85mm`) | 声音同步与母带 (`-14 LUFS` & `timing.json`) |
| :---: | :---: |
| ![3 Lights, 3 Lenses](docs/assets/opus-studio-guide/06-three-lights-three-lenses.jpg) | ![How the Sound Works](docs/assets/opus-studio-guide/07-how-the-sound-works.jpg) |

![成片前 5 项核查 — Sheet · Ghosts · Contact · Seam · Squint](docs/assets/opus-studio-guide/08-five-checks-before-the-final.jpg)

---

## ⚡ 快速生成你的第一条 3D 短片

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh

.venv/bin/python -m onerule table   examples/lost-things-float/sheet.json
.venv/bin/python -m onerule frames  examples/lost-things-float/sheet.json frames.jpg
.venv/bin/python -m onerule approve examples/lost-things-float/sheet.json --by "Your name"
.venv/bin/python -m onerule render  examples/lost-things-float/sheet.json example.mp4 --short 540
```

移除 `--short 540` 即可导出高清 `1080 × 1920` 竖屏成片；添加 `--ratio 16:9` 可输出横屏版本。

## 开源协议与致谢

采用 **MIT** 开源协议（详见 [LICENSE](LICENSE)）。角色、世界与 WebGPU 渲染器源自开源项目 [Stickman Video Director](https://github.com/doorlessai/stickman-video-director)（详见 [THIRD_PARTY.md](THIRD_PARTY.md)）。本项目为独立开源项目，与 Anthropic 无隶属关系。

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
<p align="center"><b><a href="docs/videos/lost-things-float.mp4">▶ 观看完整有声版（英文，33 秒）</a></b></p>

[分镜表规范](docs/SHOT_SHEET.md) · [参与贡献](CONTRIBUTING.md) · [致谢](THIRD_PARTY.md) · [在线交互式架构图 ↗](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

---

## 🎬 克隆爆款短片的"格式"

**给它一条你欣赏的视频，得到一条节奏相同的原创短片。** 八个 Claude Code 智能体从参考视频一路做到可发布的文件夹，途中三次停下来等你确认。

```bash
./setup.sh studio
claude
> /clone-format reference.mp4
```

克隆的是**格式**：节奏、结构、运动。故事、角色、台词、配音和音乐全部重新创作。详见 **[Clone a format](docs/CLONE_A_FORMAT.md)**（英文）。

### 由本引擎制作

| **Lost things float** | **Every lie makes you shorter** | **A mala do segredo** (Portuguese) |
|:---:|:---:|:---:|
| [<img src="docs/videos/lost-things-float.gif" width="220" alt="Objects float over a street and then the narrator floats too">](docs/videos/lost-things-float.mp4) | [<img src="docs/videos/lies-make-you-shorter.gif" width="220" alt="A tiny mayor beside a neighbor, and a tiny narrator reaching for a key">](docs/videos/lies-make-you-shorter.mp4) | [<img src="docs/videos/a-mala-do-segredo.gif" width="220" alt="A man beside a suitcase taller than he is">](docs/videos/a-mala-do-segredo.mp4) |

均为原创故事，带旁白。点击即可观看全高清版本，分镜表在 [`examples/`](examples)。

### 改进了什么

<p align="center"><img src="docs/videos/before-and-now.gif" width="440" alt="The same two lines before and now: the character runs in fear and slips, instead of jogging and standing still"></p>

角色现在会惊慌奔跑、滑倒，快速动作带有动态模糊；眼睛先动，头再跟上。旁白响起时音乐自动降低，字幕避开各平台的按钮区域。

**除镜头运动之外的画面运动量：第一版 0.42，现在 0.90**（同一个故事，180 x 320 下每帧像素数）。我们测量的三条他人热门短片为 0.85、1.42 和 1.84，仍有差距。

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

---

## 🎭 角色库、场景与自动化引擎保障

![角色、场景与工程保障](docs/assets/showcase/zh/cast-and-tests-zh.png)

![五个角色：fay、kit、bruno、edd 和 ivy](docs/images/characters.png)

---

## ⚡ 快速生成你的第一条 3D 短片

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh

./story table   examples/lost-things-float/sheet.json
./story frames  examples/lost-things-float/sheet.json frames.jpg
./story approve examples/lost-things-float/sheet.json --by "Your name"
./story render  examples/lost-things-float/sheet.json example.mp4 --short 540
```

移除 `--short 540` 即可导出高清 `1080 × 1920` 竖屏成片；添加 `--ratio 16:9` 可输出横屏版本。

## 开源协议与致谢

采用 **MIT** 开源协议（详见 [LICENSE](LICENSE)）。角色、世界与 WebGPU 渲染器源自开源项目 [Stickman Video Director](https://github.com/doorlessai/stickman-video-director)（详见 [THIRD_PARTY.md](THIRD_PARTY.md)）。本项目为独立开源项目，与 Anthropic 无隶属关系。

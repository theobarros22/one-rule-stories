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

<p align="center"><i>上图中的四个画面来自其他创作者的短片，仅作为格式示例。本引擎的实际画面见下方。</i></p>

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

| | |
|---|---|
| 1. **测量** | 剪辑点、每个镜头的时长、运动量、响度 |
| 2. **写作** | 三个结构相同的全新创意，由你选一个 |
| 3. **分镜** | 镜头、表演与运镜，每个镜头两帧预览。你同意之前不会渲染 |
| 4. **渲染** | 在你的电脑上完成，再与参考视频逐项对比数据 |
| 5. **打包** | 视频、封面、字幕、发布文案和检查清单。由你自己发布 |

克隆的是**格式**：节奏、结构、运动。故事、角色、台词、配音和音乐全部重新创作。详见 **[Clone a format](docs/CLONE_A_FORMAT.md)**（英文）。

## ✍️ 或者不用参考视频，直接创作原创故事

**你不需要先有一条视频。** 在 Claude Code 中打开本文件夹，说你想要一个故事。如果还没有想法，它会给出三条奇怪的规则，由你选一条：

> *写一个开头好笑、结局伤感的故事。主题我还没想好。*

它会写出 25 到 60 秒的故事：规则是什么、人们如何与它共处、它何时反过来落到讲述者身上。然后设计镜头，给你看剧本和每个镜头的两帧画面，
你同意之后才会渲染。下面三个故事都是原创。详见[创作你自己的故事](#创作你自己的故事)。

### 📸 工作室 Skill 特色规划：将你、家人、朋友与宠物变成故事角色（`照片 → 专属角色`）

我们正在交互式工作室 Skill 中规划一项核心差异化功能：当你运行 Skill 时，智能体会主动询问是否要将**你自己、家人、朋友或宠物（如狗狗）**制作成短片角色。**目前尚未实现。** [查看计划](#计划中让你自己成为故事里的角色)：

- **届时只需一张参考照片：** 发送你、家人、好友或宠物的照片，选择本仓库支持的角色风格，Skill 即可将发型、眼镜、胡须、服饰或宠物特征转化为可复用的分镜角色，直接出演你的原创短片。
- **你的照片不会进入 Git 仓库，也不会出现在视频里。** 它只作参考。你的 AI 助手需要查看照片，因此照片适用该助手的隐私条款。

### 由本引擎制作

| **Lost things float** | **Every lie makes you shorter** | **A mala do segredo** (Portuguese) |
|:---:|:---:|:---:|
| [<img src="docs/videos/lost-things-float.gif" width="220" alt="Objects float over a street and then the narrator floats too">](docs/videos/lost-things-float.mp4) | [<img src="docs/videos/lies-make-you-shorter.gif" width="220" alt="A tiny mayor beside a neighbor, and a tiny narrator reaching for a key">](docs/videos/lies-make-you-shorter.mp4) | [<img src="docs/videos/a-mala-do-segredo.gif" width="220" alt="A man beside a suitcase taller than he is">](docs/videos/a-mala-do-segredo.mp4) |

均为原创故事，带旁白。点击即可观看全高清版本，分镜表在 [`examples/`](examples)。

### 如果你是从我们的"进化"视频来的（开源基础版 vs. 私有工作室引擎）

左侧最开始的几个画面（手绘的花园和街道）就是**本仓库所做的风格**：上面三个故事里的五个角色和四个手绘场景。左侧的室内画面和右侧的全部画面
来自我们工作室自用的私有引擎，有 3D 搭建的场景、布料、食物和新的面部。**完整的工作室私有引擎不在本仓库中**——我们在这里提供的是**完整可运行的开源基础版**，
让你免费上手并在此基础上继续开发与扩展自己的风格：

| 核心能力 | `one-rule-stories` 已包含（免费开源基础版） | 在此基础上自由扩展（你的专属演进） |
| :--- | :---: | :--- |
| **分镜表 → 1080×1920 全高清视频（渲染 $0）** | ✅ 已包含 | 扩展自定义运镜、转场与灯光方案 |
| **5 个基础角色 + 4 套手绘场景** | ✅ 已包含 | 接入自定义角色（`照片 → 角色` 尚在计划中）、服饰与 3D 舞台 |
| **8 智能体 Claude Code 流水线（`/clone-format` 与原创）** | ✅ 已包含 | 按频道需求定制提示词、配音与美学规范 |
| **渲染前人工审批门禁 + 单镜头缓存** | ✅ 已包含 | 增加专属视觉与音频自动化质检规则 |
| **逐词字幕对齐与 `-14 LUFS` 音频混音** | ✅ 已包含 | 对接自有音效库、配乐与多平台分发工具 |

最后一列不在本仓库的代码中，是供你自行开发的方向。渲染免费，但用 Claude 写故事会消耗你自己的 Claude 套餐额度。

### 改进了什么

<p align="center"><img src="docs/videos/before-and-now.gif" width="440" alt="The same two lines before and now: the character runs in fear and slips, instead of jogging and standing still"></p>

角色现在会惊慌奔跑、滑倒，快速动作带有动态模糊；眼睛先动，头再跟上。旁白响起时音乐自动降低，字幕避开各平台的按钮区域。
新增：`darkness` 熄灭角色周围的灯光，`caption_height` 移动会挡住重要内容的字幕。

**除镜头运动之外的画面运动量：第一版 0.42，现在 0.90**（同一个故事，180 x 320 下每帧像素数）。我们测量的三条他人热门短片为 0.85、1.42 和 1.84，仍有差距。

---

## 🔥 借势全新 Opus 5.6，打造海外变现爆款动画（真实 2050 万+ 播放验证）

> 以下展示**同类型真实单规则动画的实际播放量**（不虚标数据），并适配面向全球 Shorts、Reels 与 TikTok 的英文字幕模式：

![真实流量验证 — 2050 万+ 真实播放](docs/assets/showcase/zh/viral-proof-zh.png)

*这些短片由其他创作者制作，并非使用本引擎。它们说明这种格式有观众，但不保证你也能获得同样的播放量。*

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

![五个角色：fay、kit、bruno、edd 和 ivy](docs/images/characters.png)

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

你需要 Git、FFmpeg 和 Python 3.12 或更高版本（如果已安装 [uv](https://docs.astral.sh/uv/)，会自动使用）。
推荐 Python 3.12 或 3.13：旁白功能在 Windows 上还没有适用于 3.14 的软件包。Linux 还需要 Vulkan 驱动。

**在 Windows 上，请在 Git Bash 中运行以下所有命令**（随 Git 一起安装），不要使用 PowerShell。首次安装会编译一个小型库，需要三到五分钟。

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

没有显卡？在 Ubuntu 上，`sudo apt install mesa-vulkan-drivers` 可以用处理器绘制，只是更慢：33 秒的示例在 4 核云主机上以 540p 渲染用时 5 分 5 秒。
在配备 RTX 3050（6 GB）的 Windows 笔记本上，同一个故事以 1080 x 1920 渲染用时 2 分 34 秒。

## 示例故事

- [lost-things-float](examples/lost-things-float/sheet.json)（英文）：丢失的东西会飘在空中，直到有人回来找它。
- [lies-make-you-shorter](examples/lies-make-you-shorter/sheet.json)（英文）：每说一次谎，说谎的人就变矮一点。
- [a-mala-do-segredo](examples/a-mala-do-segredo/sheet.json)（葡萄牙文）：保守秘密的人要提着一个和秘密一样大的行李箱。

## 创作你自己的故事

**使用 Claude Code。** 打开本文件夹，说出你想要的故事。`.claude/skills` 中的技能会教它完整流程：

> 写一个故事：在这座小镇，每说一次谎，雨就会落在说谎的人头上。

它会编写分镜表、查看预览帧、修正看不清楚的地方，并在渲染前等待你的批准。

**手动编写。** 复制 `examples/lost-things-float/sheet.json` 并修改。`./story check` 会列出所有问题，全部字段见
[docs/SHOT_SHEET.md](docs/SHOT_SHEET.md)（英文）。

**旁白。** 免费语音 [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M)（Apache 2.0）在你的电脑上运行，只需下载一次（200 MB）：

```bash
./setup.sh voice     # 只需一次
./story voice  sheet.json voice.wav words.json --voice am_michael     # 英文；葡萄牙文用 pm_alex 或 pf_dora
./story render sheet.json video.mp4 --voice voice.wav --words words.json
```

如果使用你自己的录音，`align` 只能识别英文。其他语言请通过 `--words` 传入配音工具生成的时间文件：
`[{"text": "In", "start": 0.0, "end": 0.18}, ...]`。默认字幕字体不含中文字符，中文旁白和中文字幕尚未测试。

## 计划中：让你自己成为故事里的角色

**此功能尚未实现。** 这是我们希望 Claude Code 技能下一步能做到的事，设想的体验如下：

1. 你提出想要一个故事，技能会问：*你想成为其中的角色吗？* 如果回答"不"，就继续使用现有的角色。
2. 你从本仓库提供的风格中选择一种。目前只有一种，即手绘火柴人，以后可能会增加。
3. 你确认有权使用照片，然后发送。可以是你自己、家人、朋友，或者你的狗。
4. 技能会列出它看到的特征，例如发型、眼镜、衣服或毛色，由你来更正。
5. 技能画出角色并给你看。在制作任何视频之前，只有你同意，角色才会加入角色表。

同时有两条规则：

- **照片只作参考。** 它不会进入仓库，也不会出现在视频中。你的 AI 助手需要查看照片，因此照片适用该助手的隐私条款。
- **先征得同意。** 使用他人的照片需要本人许可，使用儿童的照片需要父母或监护人许可。
  没有得到答复，技能就会停在这一步。儿童角色一律穿日常服装，使用同样简单的玩偶身体。

引擎目前缺少的部分：为角色设置自己的头发、肤色和衣服的方法，以及你家狗狗的品种和花色。想和我们一起实现，请看[这里](CONTRIBUTING.md)（英文）。

## 目前还做不到的事

- 只有五个角色、一只狗和四个场景。狗只会站、坐、走和跑。只有街道有真正的夜景。
- 没有 3D 房间、布料纹理或精细道具，场景都是手绘的。
- 不能根据照片生成角色，[已在计划中](#计划中让你自己成为故事里的角色)。
- 没有口型同步：旁白讲述时，角色用表情和身体表演。
- 每次改动都会在 Linux、macOS 和 Windows 上测试安装和一段短渲染，测试机没有独立显卡。
  完整的英文 README 也在配备 RTX 3050 的 Windows 笔记本上走过一遍。欢迎反馈其他显卡的情况。

## 合理使用

讲你自己的故事。不要复制其他创作者的情节、角色、声音或画面风格，只使用你有权发布的音频。

## 开源协议与致谢

采用 **MIT** 开源协议（详见 [LICENSE](LICENSE)）。角色、世界与 WebGPU 渲染器源自开源项目 [Stickman Video Director](https://github.com/doorlessai/stickman-video-director)（详见 [THIRD_PARTY.md](THIRD_PARTY.md)）。本项目为独立开源项目，与 Anthropic 无隶属关系。

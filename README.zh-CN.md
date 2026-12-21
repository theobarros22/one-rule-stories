<!-- 封面 -->
<p align="center"><img src="docs/images/cover.png" alt="one-rule-stories" width="100%"></p>

# one-rule-stories

**输入一条奇特规则，输出一部动画短片。**

*在这个小镇里，任何丢失的东西都会飘到空中，直到有人回来找它。*

<p align="center"><img src="docs/images/example.gif" width="250" alt="示例故事：丢失的东西飘在街道上方，最后旁白自己也飘了起来"></p>
<p align="center"><i>本仓库自带示例，由本引擎真实渲染。分镜表使用 Claude Opus 5.6 协助编写。</i></p>

[English](README.md) · [Português](README.pt-BR.md) · [分镜表说明](docs/SHOT_SHEET.md) · [参与贡献](CONTRIBUTING.md) · [致谢](THIRD_PARTY.md)

one-rule-stories 将一份**分镜表**（简短的 JSON 文件）转化为竖屏或横屏的 3D 动画短片，角色会走路、奔跑、坐下、
漂浮、哭泣和拥抱。你可以自己编写分镜表，也可以让 AI 编程助手（如 Claude Code）和你一起完成。

- **在你的电脑本地运行。** 每一帧都由代码绘制。无需视频生成模型、无需 API 密钥、无按条计费成本。
- **渲染前由你审批。** 引擎会拒绝未经批准的分镜表，也会拒绝批准后又被修改过的分镜表。
- **修改一个镜头，只重绘一个镜头。** 所有未改动的内容都会直接复用缓存。
- **旁白决定剪辑节奏。** 传入配音后，它会自动对齐每个词的时间、按语音切镜并生成字幕。
- **双脚稳稳站在地上。** 骨骼长度固定，落地的脚不会打滑。测试会验证这两项约束。

## 制作你的第一个视频

你需要安装 Git、FFmpeg 和 Python 3.12 或更高版本（如果已安装 [uv](https://docs.astral.sh/uv/) 会自动使用）。
在 Linux 上还需要 `clang++` 或 `g++` 以及 Vulkan 驱动。

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh
```

查看示例分镜表、抽取每个镜头的两帧预览、审批并渲染：

```bash
.venv/bin/python -m onerule table   examples/lost-things-float/sheet.json
.venv/bin/python -m onerule frames  examples/lost-things-float/sheet.json frames.jpg
.venv/bin/python -m onerule approve examples/lost-things-float/sheet.json --by "Your name"
.venv/bin/python -m onerule render  examples/lost-things-float/sheet.json example.mp4 --short 540
```

去掉 `--short 540` 即可输出 1080 × 1920 成片。加上 `--ratio 16:9` 可生成同一故事的横屏版本。

没有独立显卡？在 Ubuntu 上安装 `sudo apt install mesa-vulkan-drivers` 即可用 CPU 渲染。功能一致，只是速度较慢：
33 秒的示例在 4 核云主机上以 540p 渲染耗时 5 分 18 秒。

## 创作你自己的故事

**配合 Claude Code。** 打开此文件夹并说出你的想法，`.claude/skills` 中的技能会引导完成整个流程：

> 创作一个故事：在这个小镇里，每说一次谎，撒谎者头顶就会下雨。

它会编写分镜表、查看预览帧、修正不够清晰的地方，并在渲染前等待你的确认。

**手动编写。** 复制 `examples/lost-things-float/sheet.json` 并修改。一个镜头示例：

```json
{"id": "S03", "what": "The hat comes down to him because he came back for it",
 "framing": "medium", "focus": "grocer", "world": "street",
 "emotion": [["surprised", 0], ["happy", 1.2]],
 "say": "They wait up there until someone comes back for them.",
 "actors": [{"who": "grocer", "at": "corner", "look": "camera"}],
 "props": [{"kind": "hat", "at": "corner", "size": 1.6, "height": [2.5, 1.84]}]}
```

`onerule check` 会用通俗语言列出所有问题。所有字段说明见 [docs/SHOT_SHEET.md](docs/SHOT_SHEET.md)。

### 添加你的配音

录制 `say` 中的台词，或使用任何允许你发布生成结果的语音工具。然后运行：

```bash
.venv/bin/python -m pip install pocketsphinx      # 只需一次；uv 用户可用：uv pip install --python .venv pocketsphinx
.venv/bin/python -m onerule align  sheet.json voice.mp3 words.json     # 英文；其他语言请查看文档
.venv/bin/python -m onerule render sheet.json video.mp4 --voice voice.mp3 --words words.json --music song.mp3
```

## 工作原理

<p align="center"><img src="docs/images/how-it-works.png" alt="工作原理：规则、分镜表、预览帧与成品短片" width="100%"></p>

1. **分镜表**定义谁在何处做什么、带有什么情绪，以及镜头如何取景。
2. 引擎将其转化为场景，由轻量的骨骼求解器逐帧定位每个关节。
3. 来自 [Stickman Video Director](https://github.com/doorlessai/stickman-video-director) 的渲染器使用 WebGPU 绘制画面。
4. FFmpeg 将所有镜头、字幕和你的音频合成为成片。

## 角色阵容

<p align="center"><img src="docs/images/cast.png" alt="五个角色：fay、kit、bruno、edd 与 ivy" width="100%"></p>

来自 Stickman Video Director 的 `fay`、`kit`、`bruno`、`edd` 和 `ivy`。任意角色都可以设置 `"size": 0.7` 变成儿童体型。

## 目前的局限

- 目前仅内置 5 个角色和 4 个场景，只有街道场景支持夜晚变暗。
- 暂不支持口型同步，旁白说话时角色通过表情和肢体动作表演。
- 完整流程目前主要在 Linux 验证（本次展示图帧在 Windows + RTX 3050 Vulkan 环境下实测渲染），macOS 及 Windows（Git Bash / WSL）也可运行。
- `align` 目前仅支持英文；其他语言请通过 `--words` 传入自定义词级时间戳 JSON。

如果这些局限影响了你的使用，[欢迎参与贡献](CONTRIBUTING.md)。

## 合理使用

请创作你自己的原创故事。不要抄袭其他创作者的剧情、角色、声音或视觉风格，并确保只使用你有权发布的音频素材。

## 致谢与许可

MIT 许可，详见 [LICENSE](LICENSE)。角色、场景与渲染器来自同样采用 MIT 许可的 Stickman Video Director 及其贡献者。
详情见 [THIRD_PARTY.md](THIRD_PARTY.md)。

Claude 和 Claude Code 是 Anthropic 的产品。本项目为独立开源项目，与 Anthropic 无隶属、赞助或背书关系。

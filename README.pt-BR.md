<div align="center">

<img src="docs/assets/branding/one-rule-logo.jpg" alt="one-rule-stories — Logo Oficial" width="180" />

# one-rule-stories

[🇺🇸 English](README.md) · **🇧🇷 Português** · [🇨🇳 简体中文](README.zh-CN.md)

[![Licença: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
![Claude Opus 5.6 Ready](https://img.shields.io/badge/Claude_Opus_5.6-Pronto-FFB830.svg)
![Custo Zero](https://img.shields.io/badge/Custo_por_V%C3%ADdeo-R%24_0-00E5FF.svg)
![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)

**Uma regra estranha entra. Um curta 3D viral sai — custo zero por vídeo.**

</div>

![one-rule-stories — Aproveite o Opus 5.6. Lucre com Animações Virais.](docs/assets/showcase/pt/hero-pt.png)

### 🎬 Apresentação Animada do Projeto

![Apresentação Animada — one-rule-stories](docs/assets/showcase/one-rule-presentation.gif)

---

*Nesta cidade, tudo o que se perde flutua no ar até alguém voltar para buscar.*

<p align="center"><img src="docs/images/example.gif" width="260" alt="História de exemplo: objetos perdidos flutuam pela rua até o próprio narrador começar a flutuar"></p>
<p align="center"><i>Exemplo real incluído neste repositório, renderizado 100% localmente por este motor. O roteiro (shot sheet) foi escrito com <b>Claude Opus 5.6</b>.</i></p>

[Especificação do Shot Sheet](docs/SHOT_SHEET.md) · [Como contribuir](CONTRIBUTING.md) · [Créditos](THIRD_PARTY.md) · [Arquitetura Interativa ↗](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

---

## 🔥 Aproveite o Lançamento do Opus 5.6 & Monetize Animações Virais (20,5M+ Views Reais)

> **Transforme ideias de "uma única regra estranha" em canais monetizados de Shorts, Reels e TikTok em inglês — pagando R$ 0 por vídeo renderizado.**
> Os números abaixo são **visualizações reais de animações desse formato**, já com legendas adaptadas para o público global em inglês:

![Prova Real — 20,5M+ Views Reais em Animações de Uma Regra](docs/assets/showcase/pt/viral-proof-pt.png)

O `one-rule-stories` transforma um **shot sheet** (um pequeno arquivo JSON) em um curta animado 3D vertical (`1080×1920`) ou horizontal (`16:9`), com personagens que andam, correm, sentam, flutuam, choram e abraçam:

- **Roda 100% no seu computador (R$ 0 por vídeo).** Cada quadro é desenhado por código (WebGPU + rig C++). Sem gerador de vídeo pago, sem chave de API, sem custo por render.
- **Você aprova antes de renderizar.** O motor trava o hash e recusa qualquer roteiro não aprovado ou alterado depois.
- **Corrigir uma cena custa uma cena.** Tudo o que você não mudou vem direto do cache por plano.
- **Sua voz define os cortes.** Entregue a narração e o motor alinha cada palavra, corta na voz e gera as legendas.
- **Pés firmes no chão.** Ossos com comprimento fixo e zero deslize nos pés — verificado por testes automatizados.

---

## ⚙️ Como funciona & Arquitetura Interativa (Archify)

![Como funciona o one-rule-stories](docs/assets/showcase/pt/how-it-works-pt.png)

### 🗺️ Arquitetura Interativa & Story Guiado (Archify)

> Clique abaixo para abrir o **diagrama interativo completo + Story guiado de ~60s** no navegador (zoom, busca de módulos, *Semantic Passport* clicável e exportação **1080p60 MP4/WebM**):
>
> [![Explorar Arquitetura Interativa](https://img.shields.io/badge/🗺️_Explorar_Arquitetura_Interativa-Archify_Story_Live-FFB830?style=for-the-badge)](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

[![Arquitetura Animada do one-rule-stories (Archify)](docs/interactive/story.svg)](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

### 📊 Telemetria Animada de Tempo & Custo (affectUI)

> [![Abrir Telemetria Interativa](https://img.shields.io/badge/📊_Abrir_Telemetria_Interativa-affectUI_Live-FFB830?style=for-the-badge)](https://theobarros22.github.io/one-rule-stories/interactive/telemetry.html)

[![Trace Waterfall Real na RTX 3050 — R$ 0 por Vídeo](docs/assets/showcase/one-rule-telemetry.gif)](https://theobarros22.github.io/one-rule-stories/interactive/telemetry.html)

---

## 🎭 Personagens, Mundos & Garantias Testadas

![Elenco, Mundos e Garantias do Motor](docs/assets/showcase/pt/cast-and-tests-pt.png)

---

## 🎨 Como Construir um Motion Design Studio com Opus 5.6 (Guia Visual Completo)

> O **Claude Opus 5.6** dá um salto enorme em raciocínio visual e 3D frente ao Opus 5.5 — trabalhe com **7 agentes em equipe** (**Diretor, Animador, Artista 3D, Câmera & Luz, Som, Editor e Revisor**) rodando um estúdio completo em uma única máquina.

![Como Construir um Motion Design Studio com Opus 5.6](docs/assets/opus-studio-guide/01-opus-5-6-motion-studio-cover.jpg)

| Opus 5.6 vs Opus 5.5 (`91,4%` vs `65,3%`) | 7 Agentes, Um Estúdio |
| :---: | :---: |
| ![Opus 5.6 vs Opus 5.5](docs/assets/opus-studio-guide/02-opus-5-6-vs-5-5-benchmark.jpg) | ![7 Agentes, Um Estúdio](docs/assets/opus-studio-guide/03-seven-agents-one-studio.jpg) |

| Física de Bounce & Squash (`Light` vs `Heavy`) | Um Script, Quatro Ângulos (`0° · 35° · 90° · 180°`) |
| :---: | :---: |
| ![Configurações de Bounce](docs/assets/opus-studio-guide/04-bounce-settings.jpg) | ![Um Script, Quatro Ângulos](docs/assets/opus-studio-guide/05-one-script-four-sides.jpg) |

| 3 Luzes, 3 Lentes (`35mm · 50mm · 85mm`) | Como o Som Funciona (`-14 LUFS` e `timing.json`) |
| :---: | :---: |
| ![3 Luzes, 3 Lentes](docs/assets/opus-studio-guide/06-three-lights-three-lenses.jpg) | ![Como o Som Funciona](docs/assets/opus-studio-guide/07-how-the-sound-works.jpg) |

![5 Checagens Antes do Final — Sheet, Ghosts, Contact, Seam, Squint](docs/assets/opus-studio-guide/08-five-checks-before-the-final.jpg)

---

## ⚡ Faça seu primeiro vídeo

Você precisa de Git, FFmpeg e Python 3.12+ (`uv` é usado automaticamente se estiver instalado). No Linux, também `clang++`/`g++` e driver Vulkan.

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh

.venv/bin/python -m onerule table   examples/lost-things-float/sheet.json
.venv/bin/python -m onerule frames  examples/lost-things-float/sheet.json frames.jpg
.venv/bin/python -m onerule approve examples/lost-things-float/sheet.json --by "Seu nome"
.venv/bin/python -m onerule render  examples/lost-things-float/sheet.json example.mp4 --short 540
```

Remova `--short 540` para gerar em `1080 × 1920` final. Adicione `--ratio 16:9` para versão horizontal.

### Crie sua própria história com Claude Opus 5.6

Abra a pasta no **Claude Code (Opus 5.6)** — a skill em `.claude/skills/one-rule-story` já ensina o processo inteiro:

> *Crie uma história onde, nesta cidade, toda mentira faz chover em cima do mentiroso.*

### Adicione sua narração

```bash
.venv/bin/python -m pip install pocketsphinx
.venv/bin/python -m onerule align  sheet.json voice.mp3 words.json
.venv/bin/python -m onerule render sheet.json video.mp4 --voice voice.mp3 --words words.json --music song.mp3
```

## Licença e créditos

Licença **MIT** ([LICENSE](LICENSE)). Personagens, mundos e renderizador baseados no [Stickman Video Director](https://github.com/doorlessai/stickman-video-director) (MIT). Detalhes em [THIRD_PARTY.md](THIRD_PARTY.md). Projeto independente, não afiliado à Anthropic.

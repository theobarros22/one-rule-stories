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

<p align="center"><i>As quatro imagens acima são de vídeos de outros criadores, como exemplo do formato. O que este motor desenha está logo abaixo.</i></p>

### 🎬 Apresentação Animada do Projeto

![Apresentação Animada — one-rule-stories](docs/assets/showcase/one-rule-presentation.gif)

---

*Nesta cidade, tudo o que se perde flutua no ar até alguém voltar para buscar.*

<p align="center"><img src="docs/images/example.gif" width="260" alt="História de exemplo: objetos perdidos flutuam pela rua até o próprio narrador começar a flutuar"></p>
<p align="center"><i>Exemplo real incluído neste repositório, renderizado 100% localmente por este motor. O roteiro (shot sheet) foi escrito com <b>Claude Opus 5.6</b>.</i></p>
<p align="center"><b><a href="docs/videos/lost-things-float.mp4">▶ Assista à história completa, com som, em inglês (33 s)</a></b></p>

[Especificação do Shot Sheet](docs/SHOT_SHEET.md) · [Como contribuir](CONTRIBUTING.md) · [Créditos](THIRD_PARTY.md) · [Arquitetura Interativa ↗](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

---

## 🎬 Clone o formato de um vídeo viral

**Entregue um vídeo que você admira. Receba um original com o mesmo ritmo.** Oito agentes do Claude Code vão da referência até uma pasta
pronta para postar, e param três vezes no caminho para ouvir a sua resposta.

```bash
./setup.sh studio
claude
> /clone-format referencia.mp4
```

| | |
|---|---|
| 1. **Medir** | Onde ele corta, a duração de cada plano, o movimento, o volume |
| 2. **Escrever** | Três ideias novas com a mesma estrutura. Você escolhe uma |
| 3. **Encenar** | Planos, atuação e câmera, com dois quadros de cada. Nada renderiza antes do seu sim |
| 4. **Renderizar** | No seu computador, e depois comparar com a referência, número por número |
| 5. **Empacotar** | Vídeo, capa, legendas, texto do post e uma lista de checagens. Quem posta é você |

O que se clona é o **formato**: ritmo, estrutura, movimento. História, personagens, falas, voz e música são novos, porque os antigos têm
dono. Conheça os agentes e as medições em **[Clone a format](docs/CLONE_A_FORMAT.md)** (em inglês).

## ✍️ Ou crie uma história original, sem referência

**Você não precisa de um vídeo para começar.** Abra esta pasta no Claude Code e peça uma história. Se ainda não tiver ideia, ele oferece três
regras estranhas e você escolhe uma:

> *Faça uma história triste que comece engraçada. Não tenho ideia do tema.*

Ele escreve uma história de 25 a 60 segundos: a regra, como as pessoas vivem com ela e a hora em que ela se volta contra o narrador. Depois
planeja os planos, mostra o roteiro e dois quadros de cada um, e só renderiza depois do seu sim. As três histórias abaixo são originais.
Mais em [Faça a sua história](#faça-a-sua-história).

### 📸 Diferencial em Construção na Skill: Transforme Você, Família, Amigos e Pets em Personagens (`Foto → Personagem`)

Um dos grandes diferenciais planejados para o fluxo interativo da skill do estúdio: logo ao rodar a skill, o agente vai perguntar se você deseja **se transformar em personagem** (ou incluir **familiares, amigos e até o seu cachorro/pet**) na historinha. **Isso ainda não funciona.** [Veja o plano](#planejado-vire-personagem-da-história):

- **Vai bastar uma foto de referência:** você vai mandar uma foto sua, da família, de amigos ou do seu pet, escolher o estilo de personagem disponível no repositório e a skill vai adaptar os traços marcantes (cabelo, óculos, barba, roupas, características do pet) em um personagem pronto para estrelar as suas fichas (`shot sheets`).
- **A sua foto não entra no Git nem no vídeo.** Ela serve só de referência. O seu assistente de IA precisa olhar para ela, então os termos de privacidade dele valem para a foto.

### Feitos com este motor

| **A mala do segredo** | **Lost things float** (inglês) | **Every lie makes you shorter** (inglês) |
|:---:|:---:|:---:|
| [<img src="docs/videos/a-mala-do-segredo.gif" width="220" alt="Um homem ao lado de uma mala maior do que ele">](docs/videos/a-mala-do-segredo.mp4) | [<img src="docs/videos/lost-things-float.gif" width="220" alt="Objetos flutuam sobre a rua e depois o narrador flutua também">](docs/videos/lost-things-float.mp4) | [<img src="docs/videos/lies-make-you-shorter.gif" width="220" alt="Um prefeito minúsculo ao lado do vizinho, e o narrador minúsculo tentando alcançar uma chave">](docs/videos/lies-make-you-shorter.mp4) |

Histórias originais, com narração. Clique em uma para assistir em Full HD. As fichas estão em [`examples/`](examples), para você refazer.

### Se você veio do nosso vídeo de evolução (Base Aberta vs. Estúdio Privado)

As primeiras cenas à esquerda, com o jardim e a rua pintados, mostram **o estilo que este repositório faz**: os cinco personagens e os quatro
cenários pintados das três histórias acima. Os cômodos à esquerda e tudo o que está à direita vêm do motor privado do nosso estúdio, com cenários
construídos em 3D, tecido, comida e rostos novos. **Esse motor completo do estúdio não está neste repositório** — aqui compartilhamos
propositalmente a **versão base aberta e funcional**, para você rodar de graça e desenvolver suas próprias evoluções a partir dela:

| Recurso | Incluído no `one-rule-stories` (Base Aberta Gratuita) | Desenvolva a Partir Daqui (Sua Própria Evolução) |
| :--- | :---: | :--- |
| **Shot Sheet → Vídeo Full HD 9:16 (`R$ 0` para renderizar)** | ✅ Incluído | Expanda com novas câmeras, transições e iluminação |
| **5 Personagens Base + 4 Cenários Pintados** | ✅ Incluído | Crie personagens próprios (`Foto → Personagem` está planejado), roupas e cenários 3D |
| **Equipe de 8 Agentes Claude Code (`/clone-format` e Original)** | ✅ Incluído | Personalize prompts, vozes e regras de estilo do seu canal |
| **Aprovação antes do Render + Cache por Plano** | ✅ Incluído | Adicione seus próprios testes automáticos de qualidade visual/áudio |
| **Sincronia de Voz, Legendas e Mix `-14 LUFS`** | ✅ Incluído | Integre sua biblioteca de SFX, trilhas e publicador multicanal |

A última coluna não está neste código. São ideias para você construir. Renderizar é de graça, mas escrever com o Claude usa o seu próprio plano do Claude.

### O que melhorou

<p align="center"><img src="docs/videos/before-and-now.gif" width="440" alt="As mesmas duas falas antes e agora: o personagem foge com medo e escorrega, em vez de trotar e ficar parado"></p>

Os personagens agora fogem, escorregam e caem, com desfoque de movimento nos momentos rápidos. Os olhos se movem antes da cabeça. A música
abaixa quando a voz fala, e a legenda fica longe dos botões dos aplicativos. Novidade: `darkness` apaga a luz em volta do personagem, e `caption_height`
muda de lugar a legenda que cobriria algo importante.

**Movimento além do da câmera: 0,42 na primeira versão, 0,90 agora**, na mesma história (pixels por quadro em 180 x 320). Três vídeos curtos
populares de outras pessoas mediram 0,85, 1,42 e 1,84, então ainda há o que melhorar.

---

## 🔥 Aproveite o Lançamento do Opus 5.6 & Monetize Animações Virais (20,5M+ Views Reais)

> **Transforme ideias de "uma única regra estranha" em canais monetizados de Shorts, Reels e TikTok em inglês — pagando R$ 0 por vídeo renderizado.**
> Os números abaixo são **visualizações reais de animações desse formato**, já com legendas adaptadas para o público global em inglês:

![Prova Real — 20,5M+ Views Reais em Animações de Uma Regra](docs/assets/showcase/pt/viral-proof-pt.png)

*Esses vídeos são de outros criadores e não foram feitos com este motor. Eles mostram que o formato tem público, não prometem o mesmo resultado para você.*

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

![Os cinco personagens: fay, kit, bruno, edd e ivy](docs/images/characters.png)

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

Você precisa de Git, FFmpeg e Python 3.12 ou mais novo (o [uv](https://docs.astral.sh/uv/) é usado se estiver instalado).
Prefira o Python 3.12 ou 3.13: a etapa de narração ainda não tem pacote para o 3.14 no Windows. No Linux, também precisa de um driver Vulkan.

**No Windows, rode todos os comandos abaixo no Git Bash**, que vem com o Git, e não no PowerShell.
A primeira instalação compila uma biblioteca pequena e leva de três a cinco minutos.

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh
```

Leia o exemplo, veja dois quadros de cada plano, aprove e renderize:

```bash
./story table   examples/lost-things-float/sheet.json
./story frames  examples/lost-things-float/sheet.json frames.jpg
./story approve examples/lost-things-float/sheet.json --by "Seu nome"
./story render  examples/lost-things-float/sheet.json exemplo.mp4 --short 540
```

Tire o `--short 540` para o final em 1080 x 1920. Use `--ratio 16:9` para a versão horizontal da mesma história.

Sem placa de vídeo? No Ubuntu, `sudo apt install mesa-vulkan-drivers` desenha pelo processador. Funciona, só é mais lento:
o exemplo de 33 segundos levou 5 min 5 s em 540p numa máquina de nuvem com 4 núcleos.
Num notebook Windows com RTX 3050 (6 GB), a mesma história levou 2 min 34 s em 1080 x 1920.

## As histórias de exemplo

- [a-mala-do-segredo](examples/a-mala-do-segredo/sheet.json), em português: quem guarda um segredo carrega uma mala do tamanho dele.
- [lost-things-float](examples/lost-things-float/sheet.json), em inglês: o que se perde flutua até alguém voltar para buscar.
- [lies-make-you-shorter](examples/lies-make-you-shorter/sheet.json), em inglês: cada mentira deixa quem mentiu um pouco mais baixo.

## Faça a sua história

**Com o Claude Code.** Abra esta pasta e diga o que quer. A skill em `.claude/skills` ensina o processo inteiro:

> Faça uma história em que, nesta cidade, cada mentira faz chover em cima de quem mentiu.

**À mão.** Copie `examples/lost-things-float/sheet.json` e mude. O `./story check` lista cada problema, e todos os campos estão em
[docs/SHOT_SHEET.md](docs/SHOT_SHEET.md) (em inglês).

**Narração.** A voz grátis [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0) roda no seu computador, depois de um
download de 200 MB:

```bash
./setup.sh voice     # uma vez
./story voice  ficha.json voz.wav palavras.json --voice pm_alex     # ou pf_dora
./story render ficha.json video.mp4 --voice voz.wav --words palavras.json
```

Com a sua própria gravação, o `align` acha o tempo das palavras só em inglês. Em português, passe em `--words` o arquivo de tempos da sua
ferramenta de voz: `[{"text": "Nesta", "start": 0.0, "end": 0.3}, ...]`.

## Planejado: vire personagem da história

**Isto ainda não funciona.** É o próximo passo que queremos dar na skill do Claude Code, e a ideia é ser assim:

1. Você pede uma história, e a skill pergunta: *quer ser um personagem dela?* Se a resposta for não, ela segue com os personagens que já existem.
2. Você escolhe um dos estilos que este repositório tem. Hoje existe um, o bonequinho pintado, e outros podem vir.
3. Você confirma que pode usar a foto e a envia. Pode ser sua, da família, de um amigo ou do seu cachorro.
4. A skill lista o que viu, como cabelo, óculos, roupa ou pelo, e você corrige.
5. Ela desenha o personagem e mostra para você. Ele só entra no elenco depois do seu sim, antes de qualquer vídeo.

Duas regras vêm junto:

- **A foto é só referência.** Ela nunca vai para o repositório nem para o vídeo. O seu assistente de IA precisa olhar a foto, então valem
  para ela os termos de privacidade dele.
- **Peça antes.** Foto de outra pessoa precisa da autorização dela. Foto de criança precisa da autorização do pai, da mãe ou do responsável.
  Sem essa resposta, a skill para ali. Criança sempre recebe roupa comum e o mesmo corpo simples de boneco.

O que falta no motor: um jeito de dar cabelo, tom de pele e roupa próprios a um personagem, e a raça e as manchas do seu cachorro. Se quiser construir uma
dessas partes com a gente, [comece por aqui](CONTRIBUTING.md) (em inglês).

## O que ainda não faz

- São cinco personagens, um cachorro e quatro cenários. O cachorro fica em pé, senta, anda e corre, e mais nada. Só a rua tem noite de verdade.
- Não há cômodos em 3D, textura de tecido nem objetos detalhados. Os cenários são pintados.
- Não cria personagem a partir de foto. [Está planejado](#planejado-vire-personagem-da-história).
- Não há sincronia labial. Os personagens atuam com rosto e corpo enquanto um narrador fala.
- A instalação e um render curto são testados em Linux, macOS e Windows a cada mudança, em máquinas sem placa de vídeo dedicada.
  O README inteiro também foi seguido num notebook Windows com RTX 3050. Relatos de outras placas são bem-vindos.

## Uso justo, créditos e licença

Conte as suas próprias histórias. Não copie enredo, personagens, voz ou visual de outro criador, e só use áudio que você pode
publicar.

Licença MIT, veja [LICENSE](LICENSE). Personagens, cenários e renderizador vêm do
[Stickman Video Director](https://github.com/doorlessai/stickman-video-director), também MIT. Detalhes em
[THIRD_PARTY.md](THIRD_PARTY.md).

Claude e Claude Code são produtos da Anthropic. Este é um projeto independente, sem afiliação, patrocínio ou apoio da Anthropic.

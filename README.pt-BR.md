<!-- CAPA -->
<p align="center"><img src="docs/images/cover.png" alt="one-rule-stories" width="100%"></p>

# one-rule-stories

**Entra uma regra estranha. Sai um curta animado.**

*Nesta cidade, tudo o que se perde flutua no ar até alguém voltar para buscar.*

<p align="center"><img src="docs/images/example.gif" width="250" alt="A história de exemplo: coisas perdidas flutuam sobre a rua, até que o narrador também começa a flutuar"></p>
<p align="center"><i>O exemplo deste repositório, renderizado por este motor. A ficha de planos foi escrita com o Claude Opus 5.6.</i></p>

[English](README.md) · [简体中文](README.zh-CN.md) · [A ficha de planos](docs/SHOT_SHEET.md) · [Como colaborar](CONTRIBUTING.md) · [Créditos](THIRD_PARTY.md)

O one-rule-stories transforma uma **ficha de planos** (um arquivo JSON curto) em um curta 3D vertical ou horizontal, com
personagens que andam, correm, sentam, flutuam, choram e se abraçam. Escreva a ficha você mesmo ou deixe um agente de código com IA,
como o Claude Code, escrevê-la com você.

- **Roda no seu computador.** Cada quadro é desenhado por código. Sem gerador de vídeo, sem chave de API, sem custo por vídeo.
- **Você aprova antes de renderizar.** O motor recusa uma ficha que ninguém aprovou ou que mudou depois da aprovação.
- **Corrigir um plano custa um plano.** Tudo o que você não mexeu vem do cache.
- **A sua voz marca os cortes.** Dê uma narração e ele acha cada palavra, corta na voz e escreve as legendas.
- **O pé fica no chão.** Os ossos têm comprimento fixo e o pé apoiado não desliza. Os testes conferem os dois.

## Faça o primeiro vídeo

Você precisa de Git, FFmpeg e Python 3.12 ou mais novo (o [uv](https://docs.astral.sh/uv/) é usado se estiver instalado).
No Linux, também de `clang++` ou `g++` e de um driver Vulkan.

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh
```

Leia o exemplo, veja dois quadros de cada plano, aprove e renderize:

```bash
.venv/bin/python -m onerule table   examples/lost-things-float/sheet.json
.venv/bin/python -m onerule frames  examples/lost-things-float/sheet.json frames.jpg
.venv/bin/python -m onerule approve examples/lost-things-float/sheet.json --by "Seu nome"
.venv/bin/python -m onerule render  examples/lost-things-float/sheet.json example.mp4 --short 540
```

Tire o `--short 540` para o final em 1080 x 1920. Adicione `--ratio 16:9` para uma versão horizontal da mesma história.

Sem placa de vídeo? No Ubuntu, `sudo apt install mesa-vulkan-drivers` desenha pelo processador. Funciona, só é mais lento:
o exemplo de 33 segundos levou 5 min 18 s em 540p numa máquina de nuvem com 4 núcleos.

## Faça a sua história

**Com o Claude Code.** Abra esta pasta e diga o que quer. A skill em `.claude/skills` ensina o processo inteiro:

> Faça uma história em que, nesta cidade, cada mentira faz chover em cima de quem mentiu.

Ele escreve a ficha, olha os quadros, corrige o que não lê bem e espera o seu sim antes de renderizar.

**À mão.** Copie `examples/lost-things-float/sheet.json` e mude. Um plano fica assim:

```json
{"id": "S03", "what": "The hat comes down to him because he came back for it",
 "framing": "medium", "focus": "grocer", "world": "street",
 "emotion": [["surprised", 0], ["happy", 1.2]],
 "say": "They wait up there until someone comes back for them.",
 "actors": [{"who": "grocer", "at": "corner", "look": "camera"}],
 "props": [{"kind": "hat", "at": "corner", "size": 1.6, "height": [2.5, 1.84]}]}
```

`onerule check` lista cada problema em palavras simples. Todos os campos estão em [docs/SHOT_SHEET.md](docs/SHOT_SHEET.md).

### Adicione a sua narração

Grave as palavras em `say`, ou use qualquer ferramenta de voz cuja licença permita publicar o resultado. Depois:

```bash
.venv/bin/python -m pip install pocketsphinx      # uma vez; com uv: uv pip install --python .venv pocketsphinx
.venv/bin/python -m onerule align  sheet.json voice.mp3 words.json     # inglês; veja os docs para outros idiomas
.venv/bin/python -m onerule render sheet.json video.mp4 --voice voice.mp3 --words words.json --music song.mp3
```

## Como funciona

<p align="center"><img src="docs/images/how-it-works.png" alt="Como funciona: regra, ficha de planos, quadros e vídeo pronto" width="100%"></p>

1. A **ficha** diz quem faz o quê, onde, com qual emoção e como a câmera enxerga.
2. O motor transforma isso em uma cena. Um pequeno solucionador de esqueleto posiciona cada articulação, em cada quadro.
3. O renderizador do [Stickman Video Director](https://github.com/doorlessai/stickman-video-director) pinta tudo com WebGPU.
4. O FFmpeg junta os planos, as legendas e o seu som.

## Personagens

<p align="center"><img src="docs/images/cast.png" alt="Os cinco personagens: fay, kit, bruno, edd e ivy" width="100%"></p>

`fay`, `kit`, `bruno`, `edd` e `ivy`, do Stickman Video Director. Qualquer um deles pode ser criança com `"size": 0.7`.

## O que ainda não faz

- Cinco personagens e quatro cenários. Só a rua escurece à noite.
- Sem sincronia labial. Os personagens atuam com rosto e corpo enquanto um narrador fala.
- Testado apenas no Linux (e quadros deste showcase renderizados no Windows com RTX 3050 via Vulkan). Deve rodar no macOS e no Windows pelo Git Bash ou WSL.
- `align` entende apenas inglês. Em outros idiomas, passe em `--words` o arquivo de tempos da sua ferramenta de voz.

Se algum desses pontos incomoda você, [toda ajuda é bem-vinda](CONTRIBUTING.md).

## Uso justo

Conte as suas próprias histórias. Não copie enredo, personagens, voz ou visual de outro criador, e só adicione áudio que você pode
publicar.

## Créditos e licença

MIT, veja [LICENSE](LICENSE). Os personagens, cenários e renderizador vêm do Stickman Video Director, também MIT, por seus
contribuidores. Detalhes em [THIRD_PARTY.md](THIRD_PARTY.md).

Claude e Claude Code são produtos da Anthropic. Este é um projeto independente, não afiliado, patrocinado ou endossado pela
Anthropic.

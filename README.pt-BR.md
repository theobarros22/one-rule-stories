# one-rule-stories

**Entra uma regra estranha. Sai um curta animado.**

*Nesta cidade, tudo o que se perde flutua no ar até alguém voltar para buscar.*

<p align="center"><img src="docs/images/example.gif" width="250" alt="A história de exemplo: coisas perdidas flutuam sobre a rua, até que o narrador também começa a flutuar"></p>
<p align="center"><i>O exemplo deste repositório, renderizado por este motor. A ficha de planos foi escrita com o Claude Opus 5.6.</i></p>

[English](README.md) · [A ficha de planos](docs/SHOT_SHEET.md) · [Como colaborar](CONTRIBUTING.md) · [Créditos](THIRD_PARTY.md)

O one-rule-stories transforma uma **ficha de planos** (um arquivo JSON curto) em um curta 3D vertical ou horizontal, com
personagens que andam, correm, sentam, flutuam, choram e se abraçam. Escreva a ficha você mesmo ou com um agente de IA, como o
Claude Code.

- **Roda no seu computador.** Cada quadro é desenhado por código. Sem gerador de vídeo, sem chave de API, sem custo por vídeo.
- **Você aprova antes de renderizar.** O motor recusa uma ficha que ninguém aprovou ou que mudou depois da aprovação.
- **Corrigir um plano custa um plano.** O que você não mexeu vem do cache.
- **A sua voz marca os cortes.** Com uma narração, ele acha cada palavra, corta na voz e acende na
  legenda cada palavra na hora em que ela é falada.
- **A câmera nunca fica morta.** Ela gira devagar em todo plano, e o cenário passa atrás dos personagens.
- **O pé fica no chão.** Os ossos têm comprimento fixo e o pé apoiado não desliza. Os testes conferem os dois.

## Faça o primeiro vídeo

Você precisa de Git, FFmpeg e Python 3.12 ou mais novo (o [uv](https://docs.astral.sh/uv/) é usado se estiver instalado).
Prefira o Python 3.12 ou 3.13: a etapa de narração ainda não tem pacote para o 3.14 no Windows. No Linux, também precisa de um driver Vulkan.

**No Windows, rode todos os comandos abaixo no Git Bash**, que vem com o Git, e não no PowerShell.
A primeira instalação compila uma biblioteca pequena e leva uns três minutos.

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

## As histórias de exemplo

- [a-mala-do-segredo](examples/a-mala-do-segredo/sheet.json), em português: quem guarda um segredo carrega uma mala do tamanho dele.
- [lost-things-float](examples/lost-things-float/sheet.json), em inglês: o que se perde flutua até alguém voltar para buscar.
- [lies-make-you-shorter](examples/lies-make-you-shorter/sheet.json), em inglês: cada mentira deixa quem mentiu um pouco mais baixo.

## Faça a sua história

**Com o Claude Code.** Abra esta pasta e diga o que quer. A skill em `.claude/skills` ensina o processo inteiro:

> Faça uma história em que, nesta cidade, cada mentira faz chover em cima de quem mentiu.

**À mão.** Copie `examples/lost-things-float/sheet.json` e mude. O `onerule check` lista cada problema, e todos os campos estão em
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

## O que ainda não faz

- São cinco personagens e quatro cenários. Só a rua escurece à noite.
- Não há sincronia labial. Os personagens atuam com rosto e corpo enquanto um narrador fala.
- A instalação e um render curto são testados em Linux, macOS e Windows a cada mudança, em máquinas sem placa de vídeo dedicada.
  Relatos de quem tem uma são bem-vindos.

## Uso justo, créditos e licença

Conte as suas próprias histórias. Não copie enredo, personagens, voz ou visual de outro criador, e só use áudio que você pode
publicar.

Licença MIT, veja [LICENSE](LICENSE). Personagens, cenários e renderizador vêm do
[Stickman Video Director](https://github.com/doorlessai/stickman-video-director), também MIT. Detalhes em
[THIRD_PARTY.md](THIRD_PARTY.md).

Claude e Claude Code são produtos da Anthropic. Este é um projeto independente, sem afiliação, patrocínio ou apoio da Anthropic.

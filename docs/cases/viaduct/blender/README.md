# Cenário em Blender — refazer "Como é construído um VIADUTO?"

Este é o arquivo para abrir no Blender: **`viaduto_remake.blend`** (Blender 4.2 LTS ou mais novo).
Ele não é o vídeo: é o **cenário montado e a estrutura de edição**, com o viaduto, a cidade, o
personagem e os 68 planos já marcados na linha do tempo — pronto para você animar, trocar o
assunto e renderizar.

![prévia](preview.jpg)

## O que tem dentro

| Coleção | O que é |
|---|---|
| `cidade` | avenida de 4 faixas, cruzamento, calçadas, faixas e zebra, ~40 quarteirões com janelas, postes |
| `viaduto` | laje, 3 vigas longitudinais, 6 pares de pilares com travessa, **aparelhos de apoio** (borracha + chapa de aço), **juntas de dilatação**, **barreira New Jersey** (perfil extrudado), aterro com **laje de transição** e **tubulação/sarjetas** |
| `objetos` | carros (fila do engarrafamento + pista de cima), caminhão verde, carro "arranhado", guindaste, vigas no estoque, depósito de materiais |
| `personagem` | o apresentador low-poly de camisa e boné amarelos, e a variante **`apresentador_olhos_x`** (o "deu errado") — escondida por padrão |
| `escoras` | escoramento de madeira que fecha a avenida nos planos 23–25 — escondida por padrão |
| `cameras` | **68 câmeras**, uma por plano, cada uma com push-in ou pan animado |
| `cartelas_e_rotulos` | as 9 cartelas de conceito e 12 rótulos de componente. Ficam **fora do render** de propósito: no original o texto é embalagem, entra depois (use `../packaging/overlays.ass`) |

A cena está em 30 fps, frames **1–5345** (178,2 s), resolução **1080×1920**, engine EEVEE Next,
saída em `//renders/viaduto_`.

## A linha do tempo é o vídeo

Os tempos dos planos são os **medidos** na decomposição (`../report.md`), não estimativas.
Cada plano tem um marcador (menu *Marker → Add* ou o ícone de marcador no cabeçalho da timeline)
com o nome `#NN m:ss (enquadramento)` e a **câmera já amarrada** — ao dar play, o corte acontece
sozinho, como no vídeo original:

| # | início | # | início | # | início | # | início |
|---|---|---|---|---|---|---|---|
| 01 | 0:00,0 | 18 | 0:46,4 | 35 | 1:28,0 | 52 | 2:13,1 |
| 02 | 0:00,7 | 19 | 0:47,8 | 36 | 1:28,9 | 53 | 2:19,9 |
| 03 | 0:04,7 | 20 | 0:49,3 | 37 | 1:32,6 | 54 | 2:26,6 |
| 04 | 0:06,0 | 21 | 0:51,3 | 38 | 1:33,1 | 55 | 2:26,9 |
| 05 | 0:07,4 | 22 | 0:53,3 | 39 | 1:38,0 | 56 | 2:28,7 |
| 06 | 0:11,7 | 23 | 1:01,6 | 40 | 1:44,3 | 57 | 2:30,0 |
| 07 | 0:15,3 | 24 | 1:04,1 | 41 | 1:44,8 | 58 | 2:33,0 |
| 08 | 0:19,0 | 25 | 1:05,8 | 42 | 1:45,1 | 59 | 2:33,9 |
| 09 | 0:19,5 | 26 | 1:07,0 | 43 | 1:47,0 | 60 | 2:36,2 |
| 10 | 0:19,7 | 27 | 1:09,4 | 44 | 1:48,6 | 61 | 2:38,7 |
| 11 | 0:20,2 | 28 | 1:10,6 | 45 | 1:56,2 | 62 | 2:41,6 |
| 12 | 0:25,1 | 29 | 1:12,1 | 46 | 1:56,3 | 63 | 2:44,6 |
| 13 | 0:26,2 | 30 | 1:13,6 | 47 | 1:57,0 | 64 | 2:46,4 |
| 14 | 0:30,5 | 31 | 1:15,7 | 48 | 2:00,1 | 65 | 2:47,7 |
| 15 | 0:35,1 | 32 | 1:18,4 | 49 | 2:06,5 | 66 | 2:49,1 |
| 16 | 0:35,5 | 33 | 1:26,4 | 50 | 2:10,5 | 67 | 2:50,9 |
| 17 | 0:39,0 | 34 | 1:27,0 | 51 | 2:12,9 | 68 | 2:51,6 |

Dentro do arquivo, o text block **`SHOTLIST.csv`** traz a tabela completa (tempo, duração,
frames, enquadramento e nome da câmera) e o **`LEIA-ME.txt`** repete estas instruções.

## Como usar

1. Abra `viaduto_remake.blend` (Blender 4.2+). Se o seu Blender for mais novo, ele avisa que o
   arquivo é de uma versão anterior — pode abrir normalmente.
2. Escolha um marcador na timeline e dê play: você vê o plano correspondente com a câmera certa.
3. Para trocar o assunto: renomeie/duplique `viaduto` e mantenha o resto (os planos 1–10 e 26–27
   são de cidade; 11–68 são do viaduto).
4. Para reproduzir o visual do original: materiais foscam (nada de textura), sol de ~52°,
   view transform **Standard**. A cor forte entra pela embalagem, não pelo material.
5. Render: `Render → Render Animation` grava 68 planos de uma vez, trocando de câmera nos
   marcadores. Para testar rápido, use 25% de resolução e 16 samples.

## Versão animada (o vídeo que se move)

`viaduto_anim.blend` é o cenário com animação de verdade, e `../remake_animado.mp4`
é o vídeo renderizado a partir dele (2:58, 360×640, 30 fps, com voz e legendas).

O que se move:

- **trânsito** — 14 carros do tabuleiro andam a 4–6 m/s, com ciclo próprio para não
  teleportar dentro do plano; a avenida de baixo fica parada de propósito (é o mote do vídeo)
- **construção progressiva** — pilares e travessas sobem do chão entre 0:20 e 0:29,
  as vigas chegam içadas/deslizando entre 1:10 e 1:18, a laje desce em seguida, e
  aparelhos de apoio, juntas, sarjetas e barreira entram depois (1:25 em diante)
- **personagem** — respiração (3 cm a cada 2 s)
- **guindaste** — balança o braço
- **câmeras** — o push-in de cada plano foi ampliado ~3×, e os 14 planos que estavam
  estáticos ganharam movimento próprio

Como refazer:

```bash
blender -b viaduto_remake.blend -P dar_vida.py        # gera viaduto_anim.blend
OUT_DIR=/tmp/frames blender -b viaduto_anim.blend -P render_animacao.py
# 5345 frames a 360×640 · ~0,7 s/frame em 2 núcleos (~62 min)
```

O render foi feito com **2 amostras por pixel sem denoise** (para caber no tempo) e o
grão foi tratado depois no ffmpeg (`atadenoise` + `hqdn3d`). Com GPU ou mais núcleos,
vale subir para 16–32 amostras com denoise: o cenário já está pronto, muda só a qualidade.

## O vídeo que saiu deste cenário

`../remake_3d.mp4` (2:58, 1080×1920) é a refazenda montada a partir do arquivo:
os 68 planos viram 68 stills renderizados no Blender (Cycles), cada um com um
push-in suave no ffmpeg, cortados nos mesmos tempos medidos do original, com
legendas em português queimadas e narração. A narração é sintética (voz ElevenLabs
escolhida no projeto); o texto de cada bloco está em `../narracao.md`.

Abrir este vídeo e o original lado a lado é a melhor forma de ver o que o
`.blend` já resolve (enquadramento, ordem, duração) e o que ainda é esboço
(materiais, animação dos objetos, riqueza dos modelos).

## O que ainda falta (de propósito)

- **Narração e legendas** não estão no arquivo: a voz é TTS/voz própria e o texto entra na edição.
  Use `../packaging/subtitles.srt` (timing das legendas) e `../packaging/overlays.ass`
  (todas as camadas de texto com tempo, posição e estilo).
- **Animação dos objetos**: os carros e o personagem estão posicionados, não animados. A ordem e
  a duração de cada movimento estão na tabela de planos do relatório.
- **Modelos detalhados**: guindaste, caminhão e personagem são blocos propositalmente simples —
  servem de base para você trocar pelos seus.

## Regerar / ajustar o cenário

Tudo o que está no `.blend` é gerado por `build_viaduto.py`. Para mudar medidas, cores,
quantidade de pilares, posições de câmera etc., edite o script e rode:

```bash
blender -P build_viaduto.py          # regrava viaduto_remake.blend
```

As tabelas no começo do script (`SHOTS`, `PLAN`, `FOCUS`) controlam a linha do tempo e o
enquadramento de cada um dos 68 planos — é o lugar de mexer se você quiser adaptar o método
para outro objeto (um metrô, uma barragem, um estádio).

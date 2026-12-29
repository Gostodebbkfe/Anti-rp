# Como este vídeo foi feito: "Como é construído um VIADUTO?" (Desmontando o Mundo)

**Uma frase:** um explainer 3D low-poly em que o Zé Parafuso constrói um viaduto do zero e cada solução cria um defeito novo — o ciclo *problema → solução ingênua → defeito → correção de engenharia* se repete 8 vezes em 68 planos.

**Como foi feito:** **renderização 3D em 100% dos planos** (estilo Blender, low-poly, materiais foscam sem textura), com legendas queimadas palavra por palavra e cartelas técnicas em caixa alta compostas na edição. Nenhuma filmagem real, nenhum plano de IA generativa.

- 2:58 (178,2 s) · vertical 9:16 · **68 planos**, média de **2,6 s por plano**
- **22,6 cortes por minuto** · narração em 53% da duração · confiança do veredito **86%**
- Base: medições do `rea-video` (cortes, movimento, áudio, OCR) + revisão visual dos 68 planos
- Relatório completo gerado pela ferramenta: [`report_en.md`](report_en.md) · [`report_en.html`](report_en.html) · storyboard: [`storyboard.jpg`](storyboard.jpg)

---

## O que faz funcionar

1. **Gancho em 4,7 s:** carro parado no trânsito → o narrador promete resolver o cruzamento. Nada de apresentação, nada de logo.
2. **Ciclo repetido com defeito novo:** pilar no meio da rua, viga que flecha, obra que não acaba, calor que racha, terra que afunda, chuva que empoça. O espectador aprende a esperar o defeito — é o que segura os 2,6 s médios por plano.
3. **Analogia antes do termo técnico:** a fileira de livros apertada pelas pontas vem **antes** da cartela "CONCRETO PROTENDIDO" (42 s → 59 s). Sempre nessa ordem: imagem → cartela.
4. **Um personagem fixo:** o Zé Parafuso (camisa e boné amarelos) aparece em 11 planos e em todo plano de "deu errado", com os olhos em X. É a bússola emocional do vídeo.
5. **Tudo tem nome na tela:** 261 rótulos e 9 cartelas grandes. O vídeo ensina o vocabulário (viga, pilar, aparelho de apoio, junta, laje de transição, barreira New Jersey) e por isso parece aula, não propaganda.

---

## As três camadas

| Camada | O que é neste vídeo | Como foi feito |
|---|---|---|
| **Imagem** | 68 planos de 3D low-poly: cidade, viaduto, canteiro, guindaste, caminhão, carro verde, personagem | 3D (Blender/C4D/UE). Geometria rígida, materiais foscam, sombra suave e direção de luz constante em todos os cortes — assinatura de render, não de IA |
| **Embalagem** | 261 rótulos em caixa alta (VIGA, PILAR, MACACO, ESCORAS…), 9 cartelas grandes com contorno grosso e pop-in, 17 legendas, 1 sticker animado (19,8–25,0 s) | Editor de vídeo ou código, depois do render: o texto não existe na cena 3D |
| **Som** | Narração contínua (~193 Hz, 53% da duração), 48 efeitos pontuais (ding 21, pop 19, whoosh 5, hit 3) | Voz de TTS (inferida pela forma de onda) + efeitos de biblioteca colocados plano a plano, casados com a entrada dos rótulos |

> Detalhe importante: a narração **não é legendada**, ela é **escrita** — o vídeo queima a fala palavra por palavra, no ritmo em que ela é dita ("Coloca… Gigante… Das… Ruas"). Isso é o que dá a sensação de aula ao vivo e é barato de refazer.

---

## Estrutura narrativa (tempos medidos)

| Tempo | Planos | Função | O que acontece |
|---|---|---|---|
| 0:00–0:07 | #1–#4 | Gancho + premissa | Carro preso → caminhão → cruzamento travado → o personagem é **demitido** do depósito de materiais |
| 0:07–0:20 | #5–#10 | Problema | Aéreo do congestionamento; "passar por baixo"; flashes do personagem com olhos em X |
| 0:20–0:26 | #11–#12 | **Correção 1 (ingênua)** | Rampa gigante de terra sobre as ruas; cartela "CHÃO FIRME" |
| 0:26–0:39 | #13–#16 | **Defeito 1 → correção 2** | Pilares de concreto substituem a terra → os pilares ficam no meio da pista → caminhão bate, carro "arranhado" |
| 0:39–0:61 | #17–#22 | **Correção 3 (o conceito central)** | Analogia da fileira de livros → cabos de aço → macaco esticando → cartela **CONCRETO PROTENDIDO** ("não racha") |
| 1:01–1:09 | #23–#26 | **Defeito 2** | Precisa de escoras na avenida → obra que não acaba → personagem furioso, cartelas "FORA RAMPA" / "ESCORAS" / "CHEGA DE OBRA!" |
| 1:09–1:18 | #27–#31 | **Correção 4** | Vigas **pré-moldadas**: "carga máx. 40t", "28 dias" de cura, fabricadas longe, içadas sem fechar o trânsito |
| 1:18–1:28 | #32–#35 | **Defeito 3** | Calor expande / frio encolhe → puxa e empurra o pilar → "arranhãozinho" |
| 1:28–1:45 | #36–#43 | **Correção 5** | **Aparelho de apoio** (borracha + chapas de aço, "pilar parado") + **junta de dilatação** (folga que abre no frio e fecha no calor) |
| 1:45–2:00 | #44–#48 | **Defeito 4 → correção 6** | "ANOS DEPOIS · 2035": a terra recalca, forma um degrau → **laje de transição** vira rampa suave |
| 2:00–2:20 | #49–#59 | **Defeito 5 → correção 7** | Chuva empoça → pista mais alta no meio, caninhos nas beiradas, bueiros → **rede de drenagem** → sem poça |
| 2:20–2:34 | #60–#64 | **Correção 8** | **Barreira New Jersey**: face inclinada, o carro raspa, sobe e volta para a pista |
| 2:34–2:58 | #65–#68 | Acabamento + CTA | Asfalto, faixas, postes, sinalização → "VOCÊ CONSTRUIU UM VIADUTO" → **"COMENTE 'VIADUTO'"** |

---

## Tabela de planos

Tempos exatos, medidos pelo detector de cortes. "Legenda" = texto queimado que aparece no plano (OCR; alguns rótulos saem truncados na leitura automática).

| # | Tempo | Dur. | O plano | Legenda na tela |
|---|---|---|---|---|
| 1 | 0:00,0 | 0,7 s | Close do personagem ao volante | Atrasa |
| 2 | 0:00,7 | 4,0 s | Câmera sai do carro → caminhão verde → aéreo do cruzamento travado | TAXI, Trabalho, Preso, Cruzamento, Não… Trabalhar |
| 3 | 0:04,7 | 1,3 s | Balcão do depósito de materiais | DEMITIDO |
| 4 | 0:06,0 | 1,4 s | Fachada do depósito | DEPÓSITO DE MATERIAIS, OFERTA, CIMENTO |
| 5 | 0:07,4 | 4,3 s | Aéreo do cruzamento; a ideia da pista gigante | Coloca, Gigante, Das Ruas |
| 6 | 0:11,7 | 3,6 s | Aéreo do quarteirão e do congestionamento | Consegue, Sem… Parado, Congestionamento |
| 7 | 0:15,3 | 3,7 s | Rua no nível do chão, decisão | Agora, PASSAR, Baixo, Decisão |
| 8 | 0:19,0 | 0,5 s | Close do personagem, olhos em X | — |
| 9 | 0:19,5 | 0,2 s | Flash de rua ao entardecer | — |
| 10 | 0:19,7 | 0,5 s | Esquina movimentada | — |
| 11 | 0:20,2 | 4,9 s | Rampa gigante de terra sobre a avenida | Você, Terra, Pontas, Sustenta, Meio, Presos |
| 12 | 0:25,1 | 1,1 s | Cartela de conceito | **CHÃO FIRME** |
| 13 | 0:26,2 | 4,3 s | Pilares de concreto sobem, carros passam embaixo | Mas… Pilares… Carros |
| 14 | 0:30,5 | 4,6 s | Aéreo: pilares no meio da pista | Pilares, Agora, Viga, Carros |
| 15 | 0:35,1 | 0,4 s | Caminhão cruzando na frente da obra | — |
| 16 | 0:35,5 | 3,5 s | Batida / raspão no pilar | Fica… Pouquinho, Arranhado |
| 17 | 0:39,0 | 7,3 s | A analogia da fileira de livros apertada pelas pontas | Acontece, Muito, APERTANDO, Esticado, ESTICANDO, Fileira |
| 18 | 0:46,4 | 1,5 s | Apertar o suficiente | Manter… Apertar, Suficiente |
| 19 | 0:47,8 | 1,5 s | As pontas ancoradas | Pontas, Então |
| 20 | 0:49,3 | 2,0 s | Cabos de aço dentro da viga | Cabos, Aço, Viga |
| 21 | 0:51,3 | 1,9 s | Macaco hidráulico esticando os cabos | Estica, MACACO |
| 22 | 0:53,3 | 8,3 s | Protensão completa: aperto, peso, "não racha" | Macaco, Pontas, Apertado, Peso, **NÃO RACHA**, **CONCRETO PROTENDIDO** |
| 23 | 1:01,6 | 2,5 s | Mas essa viga precisa de apoio na obra | Mas, Essa, Precisa |
| 24 | 1:04,1 | 1,7 s | Escoras invadem a avenida | Avenida, Escoras |
| 25 | 1:05,8 | 1,2 s | Escoras por baixo | Baixo |
| 26 | 1:07,0 | 2,3 s | Personagem furioso; cartelas de reclamação | FORA RAMPA, ESCORAS, **CHEGA DE OBRA!** |
| 27 | 1:09,4 | 1,3 s | Transição: então… | Então |
| 28 | 1:10,6 | 1,5 s | Cartelas de especificação da viga | **CARGA MÁX. 40t**, **28 DIAS**, Vigas, Longe |
| 29 | 1:12,1 | 1,5 s | Viga saindo da forma, pré-moldada | **CONCRETO PRÉ-MOLDADO** |
| 30 | 1:13,6 | 2,1 s | Viga no caminhão | Não |
| 31 | 1:15,7 | 2,7 s | Vigas içadas sem fechar o trânsito | **VIGAS PRÉ-MOLDADAS** |
| 32 | 1:18,4 | 8,0 s | Calor expande → frio encolhe → puxa junto → empurra até quebrar | **CALOR**, Expande, Quente, **FRIO**, Encolhe, PUXA, EMPURRA, Quebrar |
| 33 | 1:26,4 | 0,6 s | Tem… | Tem |
| 34 | 1:27,0 | 1,1 s | …arranhãozinho | Arranhãozinho |
| 35 | 1:28,0 | 0,8 s | Carro arranhado | — |
| 36 | 1:28,9 | 3,7 s | Corte na cabeceira do pilar: borracha + chapas de aço | **VIGA**, **PILAR**, Borracha, **CHAPAS DE AÇO** |
| 37 | 1:32,6 | 0,6 s | Pilar | Pilar |
| 38 | 1:33,1 | 4,9 s | Pilar parado, viga deslizando | **PILAR PARADO**, **APARELHO DE APOIO** |
| 39 | 1:38,0 | 6,3 s | Concretagem da laje, folga entre as pontas | Bota, Concreto, FOLGA, Dilatação |
| 40 | 1:44,3 | 0,5 s | Cartela do componente | **JUNTA DE DILATAÇÃO** |
| 41 | 1:44,8 | 0,3 s | (plano de apoio) | — |
| 42 | 1:45,1 | 1,9 s | Com calor a junta fecha | CALOR |
| 43 | 1:47,0 | 1,6 s | Com frio a junta abre | FRIO, Frio, Consegue |
| 44 | 1:48,6 | 7,6 s | "ANOS DEPOIS · 2035": terra afunda, degrau aparece | **ANOS DEPOIS 2035**, Terra, Vai Afundando, **DEGRAU**, Arranhado |
| 45 | 1:56,2 | 0,1 s | Carro chegando | — |
| 46 | 1:56,3 | 0,7 s | Batida no degrau | — |
| 47 | 1:57,0 | 3,1 s | Corte no asfalto: laje | Então, Laje, Asfalto |
| 48 | 2:00,1 | 6,3 s | Laje vira rampa suave | Afundar, **RAMPA SUAVE**, Rampa, Bate, **LAJE DE TRANSIÇÃO** |
| 49 | 2:06,5 | 4,1 s | Começa a chover na pista | Agora, Chover, Faz, Pista |
| 50 | 2:10,5 | 2,4 s | Batidinha de água, leve | Tem, Batidinha, Leve |
| 51 | 2:12,9 | 0,2 s | Então | Então |
| 52 | 2:13,1 | 6,7 s | Pista mais alta no meio, caninhos nas beiradas, bueiros | **MAIS ALTO**, Caninhos, Beiradas, Bueiros |
| 53 | 2:19,9 | 6,8 s | Água desce pelos tubos até o ralo | Quem… Baixo, Água, RALO |
| 54 | 2:26,6 | 0,3 s | Até… | Até |
| 55 | 2:26,9 | 1,8 s | Chega à rede de drenagem | **REDE DE DRENAGEM** |
| 56 | 2:28,7 | 1,3 s | Não… | Não |
| 57 | 2:30,0 | 3,0 s | Poça/chuva: tudo igual, sem empoçar | Poça, Chuva, Tudo Igual |
| 58 | 2:33,0 | 0,9 s | Carro | Carro |
| 59 | 2:33,9 | 2,3 s | Pouquinho arranhado | Pouquinho, Arranhado |
| 60 | 2:36,2 | 2,5 s | Coloca a barreira na borda | Coloca, Barreira |
| 61 | 2:38,7 | 2,9 s | Face inclinada: batida, raspão | Inclinado, Batida, Raspão |
| 62 | 2:41,6 | 3,0 s | O carro sobe e é desviado | Sobe, Pela, Ajudando… Desviar |
| 63 | 2:44,6 | 1,8 s | Volta para a pista | Volta, Pista |
| 64 | 2:46,4 | 1,3 s | Cartela do componente | **BARREIRA NEW JERSEY** |
| 65 | 2:47,7 | 1,4 s | Asfalto | Coloque, Asfalto |
| 66 | 2:49,1 | 1,7 s | Faixas, postes, sinalização | Faixas, Postes, Sinalização |
| 67 | 2:50,9 | 0,7 s | Parabéns | **PARABÉNS!** |
| 68 | 2:51,6 | 6,5 s | Fecho e CTA | **VOCÊ CONSTRUIU UM VIADUTO**, **MINISTÉRIO DOS TRANSPORTES — EM COLABORAÇÃO COM**, **COMENTE "VIADUTO"**, Desmontando o Mundo |

Frames de cada plano: [`shots/`](shots/) · storyboard único: [`storyboard.jpg`](storyboard.jpg)

---

## Ritmo (medido)

- **Média 2,6 s/plano; 22,6 cortes/min.** Planos de 8 s existem só nos **explicadores** (#17 livros, #22 protensão, #32 calor/frio, #44 recalque) — o vídeo desacelera exatamente quando precisa ensinar.
- Planos de **0,1–0,5 s** são pontuação, não conteúdo: os 7 planos-relâmpago (#8, #9, #10, #45, #51, #54, #41) existem para dar "corte de comédia" e casar com um efeito.
- A curva de mudança de imagem tem picos em 19,3 s, 25,2 s, 30,3 s, 47,0 s, 61,6 s, 79,8 s, 100,8 s, 109,9 s — cada pico é uma virada de raciocínio (cartela nova ou defeito novo).
- **Não há sincronia com batida** (beat-synced: falso). O que existe é sincronia com a **palavra**: 142 dos efeitos entram na aparição de um rótulo.

---

## Embalagem (texto na tela)

- **Legendas palavra a palavra, caixa alta, branco com contorno preto, no meio/centro-inferior.** Entrada dura em 11 casos, fade em 4, pop em 1. É o elemento mais característico do canal.
- **9 cartelas grandes** (tamanho grande, inclinadas, contorno grosso, pop-in, preenchimento marrom/gradiente/amarelo/azul): CHÃO FIRME, CONCRETO PROTENDIDO, VIGAS PRÉ-MOLDADAS, APARELHO DE APOIO, JUNTA DE DILATAÇÃO, LAJE DE TRANSIÇÃO, RAMPA SUAVE, REDE DE DRENAGEM, BARREIRA NEW JERSEY. Elas **nomeiam** o que o desenho acabou de mostrar.
- **261 rótulos curtos** no corpo do plano, colados no objeto (VIGA, PILAR, CABOS, MACACO, BORRACHA, CHAPAS DE AÇO, FOLGA, ESCORAS…), com som de pop/ding na entrada.
- **Cartelas de dados** para dar credibilidade: "CARGA MÁX. 40t", "28 DIAS", "ANOS DEPOIS · 2035", "NÃO RACHA".
- **1 sticker animado** persistente de 19,8 s a 25,0 s (mantido entre cortes, não reaplicado por plano).
- Arquivos prontos: [`packaging/subtitles.srt`](packaging/subtitles.srt) (timing das legendas) e [`packaging/overlays.ass`](packaging/overlays.ass) (todas as camadas de texto com tempo, posição e estilo).

---

## Som

- **Narração contínua em português**, ~193 Hz de pitch médio, presente em 53% da duração, sem silêncio (0,1% de silêncio). Tom didático com piadas curtas ("e o seu carro arranha um pouquinho").
- **Voz provavelmente de TTS** (64% de probabilidade pela forma de onda) — a favor: dicção uniforme e nível constante; contra: ainda há variação de pitch (0,29) que poderia ser voz humana. **Confirmar ouvindo** [`stems/`](../..) — para reproduzir é indiferente: TTS resolve.
- **Sem música de fundo contínua** (só 10% de energia harmônica, em 5 trechos curtos). O vídeo se sustenta em voz + efeitos.
- **48 efeitos** pontuais detectados com confiança baixa-média: ding ×21, pop ×19, whoosh ×5, hit ×3. Eles entram principalmente na aparição dos rótulos (142 âncoras). Amostras: `sfx/` (60 clipes `.wav` no relatório em inglês).
- Volume: −17 dBFS médio, pico −1,4 dBFS.

---

## Refazer

### O que copiar
Copie o **método e o ritmo**, não as imagens: 8 ciclos problema→correção, 68 planos de 2,6 s, explicação longa (8 s) só nos conceitos, cartela de nome logo **depois** da demonstração, personagem fixo como juiz do "deu errado".

### Rota A — 3D de verdade (recomendada para este vídeo)

> **Já está montado:** [`remake_3d.mp4`](remake_3d.mp4) é a refazenda em vídeo
> (2:58, 1080×1920, legendas e narração), gerada a partir do cenário abaixo.
>
> **Já está montado:** [`blender/viaduto_remake.blend`](blender/README.md) traz o cenário low-poly
> (viaduto, cidade, personagem), os 68 marcadores com as câmeras amarradas e a duração exata de
> cada plano. Abra no Blender 4.2+ e dê play.

É o que o original faz, e é o que garante que o personagem e o viaduto fiquem idênticos em 68 planos. Um projeto Blender com:

1. **Kit de modelos** usados uma vez e reaproveitados: quarteirão, avenida, viaduto (pilar/viga/laje parametrizáveis), guindaste, caminhão, carro verde, personagem (rig simples: braços, perna, cabeça, expressões "normal" e "olho em X"), cartelas 3D.
2. **8 cenas** correspondentes aos ciclos, cada uma com 3–6 enquadramentos (aéreo, rua, detalhe, close do personagem).
3. **Render** em 1080×1920, 30 fps, luz fixa (sol alto, sombra curta) — a mesma em todos os planos.
4. **Embalagem** depois: legendas palavra a palavra, 9 cartelas, 261 rótulos (use `packaging/overlays.ass` como mapa de tempo/estilo), 48 efeitos.
5. **Voz**: TTS ou gravação da narração; corte o vídeo pela narração, não o contrário (no original o texto entra exatamente na sílaba).

### Rota B — IA generativa (rápida, menos fiel)

O relatório da ferramenta já traz o plano pronto: **25 gerações** (grupos G1–G25, ≤10 s cada, 1 frame de referência por plano) num modelo com entrada por primeiro/último frame. Vantagens: 1 dia de trabalho. Riscos reais neste caso: modelo de vídeo deforma o personagem e as peças entre planos; o original não tem esse defeito — então a Rota B fica visivelmente "IA", enquanto a Rota A fica igual ao original.

### Passo a passo (as duas rotas)

1. **Roteiro**: escreva os 8 ciclos em português, cada um com 5–7 planos e uma frase de cartela.
2. **Material**: 1 imagem de referência do personagem + o kit 3D (ou os 68 frames de referência, se for Rota B — estão em `shots/`).
3. **Gerar/renderizar**: 3D (Rota A) ou 25 chamadas (Rota B).
4. **Editar**: 68 planos na ordem e duração da tabela acima; cortes secos, sem transição (o original não usa dissolve).
5. **Embalagem**: `subtitles.srt` + `overlays.ass` como base de tempo; troque as palavras e mantenha o estilo.
6. **Som**: voz por cima, 1 efeito a cada aparição de rótulo; whoosh nas viradas de ciclo.
7. **Conferência**: lado a lado com o original. O critério não é "parecido", é: **cada defeito tem a sua correção visível nos 2,6 s seguintes?**

---

## Pontos incertos

1. **IA generativa em planos isolados:** o detector automático não achou nenhum, e visualmente a geometria é estável em todos os 68 planos. Confiança alta, mas sem inspeção frame a frame em 1080p (o arquivo recebido é 360×640).
2. **Voz TTS vs. gravação humana:** inferência pela forma de onda (64% TTS). Não houve transcrição automática (o ambiente não tem Whisper), então o texto falado foi reconstruído pelas legendas queimadas.
3. **Rótulos truncados/errados no OCR:** por exemplo "BUZINOTES" (provavelmente "BUEIROS"), "CHAOFIRME" ("CHÃO FIRME"), "PADAR". O conteúdo é confiável, a grafia exata de alguns rótulos não.
4. **Contagem de efeitos:** 48 detectados com confiança baixa; a ferramenta lista também 169 "candidatos" não confirmados. Trate como ordem de grandeza.
5. **Sem música:** a análise indica ausência de trilha contínua; se houver um pad muito baixo, ele não foi medido.

---

## Como reproduzir a análise

```bash
export PATH="$PWD/.venv/bin:$PATH"
# vídeo: out/viaduct/JJJ.mp4 (cópia 360x640, obtida do repositório)
.venv/bin/rea-video survey out/viaduct/JJJ.mp4 -o out/viaduct        # 68 planos, 67 cortes
.venv/bin/rea-video decompose out/viaduct/JJJ.mp4 -o out/viaduct --lang en
.venv/bin/rea-video summary out/viaduct/breakdown.json
.venv/bin/rea-video review out/viaduct --by assistant                 # revisão visual dos 68 planos
.venv/bin/rea-video apply-review out/viaduct --by assistant
```

Saída completa (inglês, com tabelas por plano, prompts de remake e áudio): `out/viaduct/report.html` · cópia em [`report_en.html`](report_en.html).

> **Ambiente:** o sandbox não tem `ffmpeg`/`ffprobe` do sistema nem acesso ao YouTube. `ffmpeg` veio do pacote `imageio-ffmpeg`; `ffprobe` é um substituto em `.venv/bin/ffprobe`. O vídeo entrou pelo GitHub (`git show origin/main:JJJ.mp4`), não por download direto.

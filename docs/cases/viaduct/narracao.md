# Narração do vídeo refeito (`remake_3d.mp4`)

Texto falado, bloco a bloco, com o segundo em que entra. Foi escrito a partir da
decomposição do original (`report.md`) e gravado com voz sintética (ElevenLabs,
voz masculina em pt-BR escolhida no projeto). A abertura (0–20 s) entra como
cartela escrita, sem voz; a narração começa no aterro.

| entra em | texto |
|---|---|
| 0:20,6 | Primeiro vem uma rampa gigante de terra, o aterro. Ela sustenta as pontas. No meio, os pilares de concreto sobem. Só que pilar no meio da pista é carro raspando em pilar. E aí a obra para, porque ninguém quer fechar a avenida por meses. |
| 0:39,8 | Então o concreto é apertado antes de sair da fábrica. Pensa numa fileira de livros: você empurra as pontas e todos ficam presos no lugar. É isso que os cabos de aço fazem dentro da viga: esticam, comprimem o concreto, e ele aguenta peso sem rachar. Isso tem nome: concreto protendido. |
| 1:04,2 | Só que essa viga precisa de apoio enquanto é colocada. Escoras invadem a avenida, e o trânsito reclama. A solução é a viga vir pronta: pré-moldada, sai da forma e chega de caminhão. O guindaste levanta sem fechar a rua. |
| 1:27,2 | E o concreto não é rígido: com calor ele estica, com frio ele encolhe. Se a viga ficar presa no pilar, essa força vira rachadura. Por isso entra o aparelho de apoio: borracha e chapas de aço, que deixam a viga deslizar. E entre uma viga e outra, a junta de dilatação abre e fecha. |
| 1:45,8 | Agora o detalhe que quase ninguém vê: onde o viaduto encontra a terra entra a laje de transição. Sem ela, a terra afunda com o tempo, forma um degrau, e o carro bate. Com ela, a passagem vira uma rampa suave. |
| 2:00,8 | E a água? Se ela fica em cima da pista, vira poça, e poça é aquaplanagem. |
| 2:14,2 | Por isso o viaduto é um pouco mais alto no meio: a água escorre para as beiradas, entra nos caninhos, desce pelos tubos e vai embora na rede de drenagem. A pista fica seca mesmo na chuva. |
| 2:34,2 | E na borda, a barreira New Jersey: a face inclinada faz o carro subir e voltar pra pista, em vez de atravessar. É concreto protendido, aparelho de apoio, junta, laje de transição e drenagem. Você acabou de construir um viaduto. |

## Duas versões do mesmo roteiro

- `remake_3d.mp4` — **animatic**: 68 stills com push-in no ffmpeg (rápido de gerar, sem animação de cena)
- `remake_animado.mp4` — **animado de verdade**: 5.345 frames renderizados do `blender/viaduto_anim.blend`,
  com trânsito, construção progressiva, personagem e câmeras em movimento

## Como o animatic foi montado

1. **68 stills**: um por plano, renderizado no `.blend` com a câmera daquele plano,
   no frame do meio (Cycles, 540×960, 16 amostras, denoise).
2. **Movimento**: cada still vira um clipe com push-in de 5% (`zoompan`), duração
   exata do plano medido — o corte cai no mesmo frame do original.
3. **Áudio**: os 8 blocos de voz foram posicionados nos segundos da tabela acima,
   mixados em silêncio de 2:58, com `loudnorm` a −16 LUFS.
4. **Legendas**: `.ass` gerado a partir das mesmas frases, distribuidas dentro da
   duração real de cada bloco de voz (nada de tempo chutado), queimadas no vídeo.
5. **Encode final**: h264 1080×1920 a 30 fps, CRF 26, AAC 48 kHz estéreo.

# Medição de uma prévia

Use para comparar regiões de tecido, pele e fundo ou investigar um canal no limite. O utilitário trabalha localmente e imprime JSON. Não escreve imagens, não transmite dados e não classifica pessoas.

## Como executar

Com Python 3.10 ou mais recente e Pillow com suporte ICC, execute a partir da pasta da skill. Se precisar instalar a dependência, use um ambiente virtual apropriado.

```sh
python -m pip install "Pillow>=10"
python scripts/medir_cor.py previa.jpg --ponto 379 430 --ponto 444 431 --lado 21
```

Os pontos são coordenadas de exemplo. Use X e Y em pixels na orientação visual original após aplicar EXIF, contando de zero a partir do canto superior esquerdo. Uma janela de lado 21 usa dez pixels em cada direção. Escolha uma região uniforme que caiba inteira na imagem. Refaça a medição com janelas menores para descobrir se uma borda ou reflexo domina o valor.

Forneça uma prévia RGB de 8 bits em JPEG, TIFF, PNG ou WebP, com um único quadro. Evite áreas transparentes. Para RAW, HDR ou arquivos de alta profundidade, exporte antes uma cópia SDR em sRGB pelo revelador. Se não houver ICC nem indicação de sRGB, o programa pede confirmação da interpretação por meio de `--assumir-srgb`. Só use essa opção se a suposição fizer sentido e informe a limitação.

## Como interpretar

- `mediana_rgb` resume cada canal em sRGB. `y_mediano` é a mediana da luminância relativa calculada por pixel após linearização, entre zero e um. Dois trechos podem ter brilho próximo e matizes diferentes.
- `em_0_rgb` e `em_255_rgb` contam extremos em cada canal da prévia convertida. Esses números não provam perda no sensor. Confira o RAW e o perfil de saída antes de concluir.
- Compare o mesmo local em versões alinhadas. Se a pose, o corte ou a geometria mudar, reposicione as amostras. Evite transformar uma amostra de pele em alvo universal.

## Casos de controle

Uma área de renda sob violeta com mediana [173, 132, 210] e outra mais clara com [225, 207, 227] podem coexistir numa única fotografia. Investigue as fontes antes de puxar a primeira para cinza.

Em 441 pixels de uma faixa vermelha, encontrar 52 no limite do vermelho e zero nos demais canais justifica ampliar aquele reflexo. Desloque a janela antes de decidir se o tecido inteiro precisa de ajuste. Os valores são exemplos de diagnóstico em imagens sintéticas.

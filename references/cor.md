# Correção de cor e revelação

## Base e diagnóstico

Confira a luz ambiente da estação de edição, evite reflexos e filtros noturnos. Para trabalhos críticos, use monitor calibrado e perfilado. Verifique a prévia em um aplicativo com gerenciamento de cor. Não tente compensar em cada foto um desvio do monitor.

- **RAW.** O perfil de câmera altera a renderização inicial. Compare um perfil de uso geral, um de retrato e a simulação de câmera disponível, mantendo os demais controles iguais. Examine cores saturadas, gradação nas faces e detalhe de tecido. Para validar o visual de um revelador específico, use uma prévia gerada nele e registre sua versão.
- **JPEG ou outra saída renderizada.** O balanço de branco, o contraste e parte da nitidez já podem estar incorporados. Trabalhe com mudanças menores, confira blocos e transições e evite ciclos de recompressão. Não transporte valores Kelvin de um RAW para ajustes relativos de JPEG.
- **Perfil ausente.** Verifique a procedência. Atribuir um perfil muda a interpretação dos valores. Converter para outro espaço recalcula os valores para manter a aparência dentro dos limites do destino. Uma suposição de sRGB deve ficar explícita.
- **Óptica.** Examine aberração cromática, vinheta e distorção antes das máscaras de borda. Uma correção automática que estique os rostos nas laterais precisa de revisão.

## Balanço de branco

Use um alvo neutro confiável iluminado pela mesma fonte que o assunto. Prefira superfície fosca e sem recorte. Papel marfim, olhos, dentes, renda brilhante e cetim são referências incertas. Sem alvo, compare outro quadro da mesma pessoa em luz conhecida. Não imponha igualdade RGB a uma roupa que recebe luz colorida.

| Evidência | Teste | Critério para recuar |
| --- | --- | --- |
| Desvio azul ou âmbar geral | No revelador, aumente Temperatura para aquecer e reduza para esfriar. | O fundo melhora, mas rosto e neutros sob a luz principal pioram. |
| Verde ou magenta em toda a cena | No eixo verde–magenta do branco, mova em direção à cor oposta ao desvio. | A correção resolve só uma mancha. Isole essa região. |
| Janela azul de um lado e lâmpada quente do outro | Priorize o rosto e restrinja a segunda correção com máscara suave. | Os dois planos perderam a diferença de luz ou surgiu uma divisória. |
| Violeta na gola e cabelo sob LED | Observe a pele sob a luz principal. Preserve parte da cor ambiente. | Ao neutralizar a gola, a outra metade fica verde ou a pele amarela. |

Um LED com espectro estreito pode deixar pouca informação para distinguir cores. O branco global não recompõe frequências ausentes. Compare um quadro sob outra fase da luz. Se faixas de brilho atravessarem uma sequência sob LED, confira possíveis efeitos de cintilação antes de ajustar o lote.

## Distribuição tonal

1. Regule os meios-tons pela área de interesse. O histograma representa a imagem inteira. Fundo escuro de espetáculo pode estar correto.
2. Use Realces e Sombras para recuperar transições úteis. Ajuste Brancos e Pretos para manter uma âncora de contraste sem perder renda, nuvens, cabelo ou beca.
3. Veja qual canal chegou ao limite e onde. Uma lâmpada pode ficar branca. Uma inscrição no diploma precisa de detalhe. Reduzir a exposição numa cópia ajuda a revelar informação preservada no RAW. Sem registro nos canais, não há detalhe original a recuperar. A reconstrução é estimativa.
4. Na curva, o eixo horizontal é a entrada e o vertical a saída. Uma inclinação maior expande contraste local. Subir a sombra revela detalhes e ruído. Comprimir o topo suaviza brilhos, mas pode deixar cinza um branco limpo. Mantenha transições suaves e compare com a base.

## Cor seletiva e estilo

Escolha a dimensão que falhou. Matiz desloca a família de cor, Saturação altera intensidade e Luminância muda o brilho da faixa cromática. Aumentar a vibração também pode alterar cores importantes. Confira o efeito na pele e nos objetos.

Se a faixa vermelha estiver forte, amostre o tecido em Cor pontual e visualize a gama afetada. Se a boca e as unhas entrarem na seleção, restrinja por localização. Se a cor estiver correta e o problema for apenas um reflexo, trabalhe na luz. Reveja a saída após a conversão para sRGB ou o perfil de impressão.

Na gradação por rodas, a Mesclagem regula a sobreposição das zonas tonais. Equilíbrio desloca a divisão, favorecendo sombras à esquerda e luzes à direita no Lightroom. Experimente uma zona por vez. Um pouco de calor nos realces pode atingir dentes, pele e papel. Quando só a janela precisa de calor, faça o ajuste nela.

## O que a cor comunica

Trate a intenção como hipótese. Cultura, contraste, área ocupada, saturação, gesto e contexto influenciam a leitura. Associação de uma cor com uma emoção não garante a emoção do observador.

- **Acolhimento.** Teste o calor nas lâmpadas e nos reflexos, com transição suave nas faces. Se a pele virar laranja, recue.
- **Solenidade.** Preserve pretos com textura, neutros limpos e cores identificáveis. Um azul profundo pode dar estabilidade a um retrato.
- **Ação.** Use separação de formas e contraste nas diagonais do movimento. Um acento vivo pode bastar. Considere se a saturação deslocou a atenção para a roupa.
- **Intimidade e pausa.** Compare em preto e branco numa cópia se a cor distrair. Revise a separação de mãos, roupa e rosto pelo misturador de cinzas. Preserve a versão em cores quando símbolos ou identidade cromática forem relevantes.

Compare a foto sobre cinza neutro e depois entre as vizinhas. Se ela parecer quente somente ao lado de uma imagem azulada, confira as duas antes de corrigir. Mantenha a versão em que a luz serve à história e as pessoas continuam reconhecíveis.

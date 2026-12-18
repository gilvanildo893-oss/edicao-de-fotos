# Edição de fotos para Codex

Skill em português para selecionar fotografias, corrigir luz e cor e revisar a entrega. O ponto de partida é a finalidade da imagem. Num álbum de formatura, o sorriso com o canudo registra a conquista. A conversa entre colegas e o abraço de olhos fechados podem contar o que aquele dia significou.

## Instalação

Baixe o ZIP do repositório e extraia a pasta que contém [SKILL.md](SKILL.md). Dê a ela o nome `edicao-de-fotos` e coloque-a dentro de `.codex/skills` na sua pasta de usuário, ou na pasta `skills` de seu `CODEX_HOME` personalizado. Preserve as subpastas e abra uma nova sessão do Codex.

A estrutura final termina em `skills/edicao-de-fotos/SKILL.md`. A skill pode ser chamada por `$edicao-de-fotos`. As instruções funcionam sem Python. O utilitário opcional de medição usa Python e Pillow.

## Como pedir

> Use $edicao-de-fotos para escolher os melhores retratos e momentos espontâneos desta formatura. Separe as reservas e explique as decisões difíceis. Ainda não edite as fotos.

> Use $edicao-de-fotos para corrigir o verde refletido no rosto, mantendo o violeta do palco e a cor real da faixa. Preserve o original e exporte uma cópia para tela.

> Use $edicao-de-fotos para comparar uma versão natural e outra com contraluz suave. Verifique se há halos e se as sombras continuam coerentes.

## Conteúdo

- [Seleção e narrativa](references/selecao.md)
- [Cor, pele e revelação](references/cor.md)
- [Luz, retoque e sol artificial](references/luz-e-retoque.md)
- [Casos por tipo de fotografia](references/situacoes.md)
- [Consistência, prova e entrega](references/entrega.md)
- [Análise local de amostras RGB](references/medicao.md)
- [Fontes técnicas e estudos de percepção](references/fontes.md)

A skill orienta o agente a trabalhar com os recursos disponíveis. Não inclui um editor de RAW, modelos de IA nem acesso automático a aplicativos externos. O script analisa prévias e imprime medições. A edição depende das ferramentas disponíveis na sessão.

# Módulo 2: time e memória

## O time

Monte a partir do que a pessoa contou na primeira conversa, não de uma lista pronta.

- **Um assistente principal** fala com ela, resolve o simples e passa o resto adiante.
- **Um agente por assunto**, com função, limites e notas próprias. Comece com três a cinco.
- **Um coordenador**, só se o time passar de seis.

Crie cada um com [modelos/agente.md](../modelos/agente.md) e registre no `equipe.json`:

```text
id      letras minúsculas, números e hífen, sem espaço
nome    como aparece na tela
sala    o assunto dele
cor     código de cor, como #RRGGBB
```

Pessoas diferentes podem dividir a sala quando cuidam do mesmo assunto. Agente novo sempre entra no escritório.

## Quem é o leitor da resposta

Este é o erro mais comum em um time de agentes. O assistente repassa um pedido, o especialista responde **para o assistente**, e a pessoa recebe um relatório do tipo "enviei a atividade ao usuário" no lugar da atividade.

Para evitar, todo pedido repassado diz quem vai ler a resposta:

- **Leitor: pessoa.** O texto chega a ela sem alteração. O agente fala com ela na segunda pessoa e entrega o conteúdo completo.
- **Leitor: assistente.** O agente devolve situação, resultado e pendências.

O programa também confere antes de publicar. Se a resposta destinada à pessoa vier como relatório, peça de novo uma única vez. Não repita sem limite.

## A memória

Uma pasta com arquivos `.md` já basta. O [Obsidian](https://obsidian.md) é opcional e serve para a pessoa ler e editar as mesmas notas.

Use os modelos em branco de `modelos/memoria/`:

| Nota | Para quê |
| --- | --- |
| `comece-aqui.md` | Quem é a pessoa e onde está cada assunto |
| `agora.md` | Prioridades e pendências |
| `decisoes.md` | O que foi decidido, quando e por quê |
| `assunto.md` | Copie uma vez para cada assunto |

Regras que funcionam:

- Cada agente lê só as notas do assunto dele e parte de `comece-aqui.md`.
- Toda informação tem data e origem.
- Fato, decisão e sugestão ficam separados. Uma sugestão da IA não vira decisão sozinha.
- O agente relê a nota antes de editar e não apaga o que outra pessoa escreveu.
- Senhas, dados de clientes e documentos ficam fora.

## Pronto quando

- [ ] Cada agente responde a uma pergunta do próprio assunto.
- [ ] Um pedido feito ao assistente chega ao especialista certo.
- [ ] A resposta volta escrita para a pessoa, sem relatório.
- [ ] Um agente admite que não sabe quando a nota não traz a informação.
- [ ] A pessoa leu e aprovou o que está na memória.

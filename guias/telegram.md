# Módulo 8: Telegram

Permite conversar com o time de qualquer lugar. Pode haver um robô para o assistente ou um para cada agente, juntos em um grupo.

## Passos

1. A pessoa cria os robôs com o [BotFather](https://core.telegram.org/bots/features#botfather), usando `/newbot`.
2. Cada robô recebe uma chave. **A pessoa a digita em uma janela que não mostra o texto**, e o programa a guarda protegida. Nunca peça para colar na conversa.
3. Crie uma ponte que busca as mensagens com [`getUpdates`](https://core.telegram.org/bots/api#getupdates). Assim, não é preciso abrir o computador para a internet.
4. No primeiro uso, a pessoa envia um código mostrado no computador. A ponte grava o número da conta dela e passa a atender só essa conta.
5. A ponte entrega o pedido ao agente certo no OpenBot e publica a resposta com o robô dele.

## Conversa natural

- No grupo, o assistente atende quando ninguém foi citado. Quem for citado responde.
- Responder à mensagem de um agente continua a conversa com ele.
- Mostre "digitando" enquanto o trabalho estiver em andamento.
- A resposta é escrita para a pessoa, como explica o guia de [time e memória](time-e-memoria.md#quem-é-o-leitor-da-resposta).
- Divida textos longos. O Telegram limita cada mensagem a 4.096 caracteres.

## Cuidados

- Confira o número da conta em **toda** mensagem e em todo botão. O nome de usuário não serve, porque pode mudar.
- Guarde o último `update_id` para não repetir um pedido depois de reiniciar.
- Só um programa por robô pode usar `getUpdates` ao mesmo tempo.
- Conversas com robôs não têm criptografia de ponta a ponta. Não trate por ali o que for muito sensível.
- Limite pedidos por hora e perguntas entre agentes, para evitar um ciclo sem fim.
- Nos grupos, confira o [modo de privacidade](https://core.telegram.org/bots/features#privacy-mode) do robô. Ele define quais mensagens são recebidas.

## Pronto quando

- [ ] O pedido chega ao agente certo e a resposta volta uma única vez.
- [ ] Outra conta é ignorada.
- [ ] Reiniciar a ponte não repete mensagens antigas.
- [ ] Com o OpenBot fechado, a pessoa recebe um aviso claro.

# Problemas comuns

| O que aparece | O que conferir |
| --- | --- |
| O escritório não abre | O `servidor.py` está rodando? A porta já é usada? Troque com a variável `PORTA` |
| O servidor responde 403 | O endereço não está na lista de `Host` aceitos |
| O personagem não se mexe | O `id` do agente é igual ao do `equipe.json`? O `/estado` muda? |
| A equipe aparece vazia | O `equipe.json` ainda está sem agentes |
| O estado parou depois de atualizar o OpenBot | O banco interno mudou. Examine de novo ou use a entrada oficial |
| O OpenBot recusa os pedidos | Ele está aberto? **Local scripts** está ligado para aquele agente? A chave muda a cada início |
| A resposta vem como relatório | Falta dizer quem é o leitor. Veja [time e memória](time-e-memoria.md#quem-é-o-leitor-da-resposta) |
| O pedido chega duas vezes | Repita o envio com o mesmo identificador. Consulte o andamento em vez de reenviar |
| O microfone não liga | A página está em `localhost` ou HTTPS? A permissão foi negada? Outro programa está usando? |
| O assistente ouve a si mesmo | Veja a parte de interrupção em [voz](voz.md) |
| O Telegram responde com erro 409 | Dois programas estão buscando mensagens do mesmo robô |
| O celular pede o QR Code de novo | O cookie foi apagado e falta a recuperação descrita em [celular](celular.md) |
| O celular não encontra o computador | O computador está ligado, sem suspensão, com o Tailscale ativo? |
| A mudança no código não aparece | Reinicie o servidor e recarregue a página sem cache |

Ao investigar, reproduza o problema, leia o registro e só então corrija. Mude uma coisa por vez.

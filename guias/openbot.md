# Módulo 1: agentes no OpenBot

O [OpenBot](https://github.com/openbot-hub/openbot) é o aplicativo que roda os agentes, guarda as conversas, executa rotinas e deixa um agente pedir ajuda a outro. Funciona no Windows, no Mac e no Linux.

## Antes de instalar

- **Acesso amplo.** Segundo o próprio projeto, os agentes podem ler e alterar arquivos, executar comandos e usar a rede sem confirmação a cada ação. Faça uma cópia de segurança e comece com tarefas simples.
- **Licença.** É a PolyForm Noncommercial, que não permite uso comercial. Para uma empresa, leia a [licença](https://github.com/openbot-hub/openbot/blob/main/LICENSE) e fale com os autores, ou use a alternativa no fim deste guia.
- **Conta de IA.** O OpenBot usa a conta que você já tem no Claude, no Codex ou em outro provedor. O uso conta no limite do seu plano.

## Passos

1. Baixe a versão do seu sistema na [página oficial de lançamentos](https://github.com/openbot-hub/openbot/releases). A pessoa instala.
2. Abra o OpenBot e conecte o provedor de IA. O login é feito pela pessoa, na página do provedor.
3. Crie o **assistente principal** com o texto de [modelos/assistente.md](../modelos/assistente.md), já preenchido com as respostas dela.
4. Peça algo simples, como "apresente-se em uma frase".
5. Abra as configurações do agente, em **Permissions**, e revise o acesso. Prefira limitar cada agente à própria pasta de trabalho quando a versão oferecer essa opção.

## Ligar o escritório e o aplicativo ao OpenBot

O caminho oficial é a opção **Local scripts**, desligada por padrão e ativada agente por agente em **Permissions**. A documentação está em [docs/automation.md](https://github.com/openbot-hub/openbot/blob/main/docs/automation.md).

- Com ela ligada, o OpenBot atende só neste computador e grava o endereço e a chave na pasta `automation` dos dados dele. A porta e a chave mudam a cada início, então o seu servidor lê os arquivos a cada pedido.
- O servidor manda a mensagem, recebe o número da entrega e consulta até ela terminar.
- Use um identificador fixo por mensagem. Se precisar repetir o envio, ele evita que o agente receba duas vezes.
- Existe um limite de mensagens por hora para cada agente. Consulte o estado sem reenviar o pedido.
- O pedido pode parar esperando a pessoa. Mostre isso na tela em vez de tratar como erro.
- A chave nunca vai para o navegador nem para os registros.

Ligar essa opção também permite que programas da sua conta no computador respondam perguntas e aprovações daquele agente. Ligue só onde for necessário.

## Pronto quando

- [ ] O assistente responde dentro do OpenBot.
- [ ] A pessoa sabe qual conta de IA está sendo usada.
- [ ] As permissões foram revistas com ela.
- [ ] Um pedido enviado pelo seu servidor volta com a resposta certa.

## Alternativa sem o OpenBot

O escritório não depende dele. O [Claude Code](https://code.claude.com/docs/en/sub-agents) permite criar agentes em arquivos dentro de `.claude/agents/`, e outros programas têm recurso parecido. Nesse caso, cada agente informa o que está fazendo com o `avisar.py` da pasta `base/`. Você perde as rotinas e as conversas prontas do OpenBot e precisa construir a parte que precisar. Confira também as regras de uso do provedor escolhido.

# Módulo 4: aplicativo do assistente

É a tela principal: o rosto do assistente, a conversa e o caminho para o escritório.

## O que construir

- **Rosto em destaque**, com expressões para ouvindo, pensando, falando e parado. Pode ser um androide, um animal, um símbolo ou o que a pessoa imaginar. Comece com uma imagem e uma animação leve.
- **Conversa** menor do que o rosto, com campo de texto e respostas em partes curtas.
- **Andamento verdadeiro:** qual agente recebeu o pedido e se ele está trabalhando ou esperando.
- **Escritório** em outra aba, com o botão de volta.
- **Painel do dia**, do [módulo 10](rotinas.md).

## Passos

1. Crie a página no mesmo servidor, por exemplo em `/assistente`.
2. Crie uma rota que recebe a pergunta por `POST` e a envia ao assistente no OpenBot.
3. Mostre na hora que o pedido chegou. Consulte o andamento até terminar.
4. Guarde o número do pedido no navegador. Se a página recarregar, a resposta não se perde.
5. Abra em uma janela própria. O Chrome e o Edge aceitam `--app=http://127.0.0.1:8150/assistente`.
6. Ofereça iniciar junto com o computador. Só ative se a pessoa quiser.

## Respostas mais rápidas

- Assunto simples: o assistente responde direto, sem chamar o time.
- Assunto de especialista: ele avisa quem assumiu e a resposta chega quando ficar pronta.
- Um modelo menor resolve conversa curta. Deixe o maior para tarefas difíceis.
- Agenda, clima e estado da equipe são dados. Busque com código, sem gastar uma chamada de IA.

## Cuidados

- Escreva o texto dos agentes na página como texto, nunca como HTML.
- O navegador não recebe nenhuma chave.
- Respeite quem prefere menos animação (`prefers-reduced-motion`).
- Teste o teclado, a leitura de tela e a largura de 375 pixels.

## Pronto quando

- [ ] Uma pergunta simples é respondida.
- [ ] Uma tarefa de especialista mostra quem está cuidando dela.
- [ ] Recarregar a página não perde a resposta.
- [ ] Erros dizem o que houve e o que fazer.

# Módulo 3: escritório ao vivo

O escritório é uma janela para o trabalho real. Quem trabalha vai para a mesa, quem espera uma resposta vai para o corredor e quem está livre circula.

A pasta `base/` traz uma versão mínima e testada, só com Python e navegador, desenhada em blocos simples. A equipe vem vazia: preencha com a da pessoa.

## Passos

1. Copie `base/` para o projeto e preencha o `equipe.json`.
2. Rode `python servidor.py` e abra o endereço que aparecer.
3. Teste os três estados:

   ```text
   python avisar.py <id> trabalhando "o que está fazendo"
   python avisar.py <id> espera "a pergunta"
   python avisar.py <id> livre
   ```

4. Troque a origem do estado pela atividade real, mantendo o formato de `/estado`.

## De onde vem o estado

Com o OpenBot, combine duas fontes:

- **Entrada oficial (Local scripts):** andamento dos pedidos feitos pelo seu servidor e perguntas ou aprovações pendentes. É a opção mais estável.
- **Banco local do OpenBot, somente leitura:** mostra também as tarefas iniciadas dentro dele. Não é uma interface oficial e pode mudar a cada versão. Examine o banco da versão instalada, nunca escreva nele e mostre "estado indisponível" se o formato mudar.

Com outra ferramenta, use o `avisar.py`.

## Regras

- Estado inventado é pior do que nenhum. Se a fonte cair, a tela diz que caiu.
- O balão mostra um resumo curto, sem dados sensíveis.
- Uma tarefa sem notícia por muito tempo volta a "livre".
- Quem chama o servidor é só a página dele.

## Ideias para deixar vivo

Balões de conversa entre agentes que trocaram um pedido, sala de reunião quando vários trabalham juntos, luz conforme a hora, clima da cidade pelo [Open-Meteo](https://open-meteo.com), nomes sobre os personagens, sons de passos e teclado com botão de silêncio.

## Pronto quando

- [ ] Um pedido real move o personagem certo em poucos segundos.
- [ ] Ao terminar, ele volta a ficar livre.
- [ ] Uma pergunta pendente aparece como espera.
- [ ] Com o servidor desligado, a tela avisa.
- [ ] Ninguém atravessa paredes ou móveis.

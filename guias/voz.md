# Módulo 7: voz

São duas partes independentes: o assistente falar e o assistente ouvir. Faça a fala primeiro.

## Falar

| Opção | Internet | Observação |
| --- | --- | --- |
| Voz do navegador (`speechSynthesis`) | Depende da voz | A mais simples. A qualidade varia |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Não | Roda no computador. O programa é GPL-3.0 e cada voz tem a própria licença |
| Serviço de voz com chave | Sim | Mais natural, geralmente pago. O texto da resposta sai do computador |

Mostre três amostras com a mesma frase e deixe a pessoa escolher. Não imite a voz de alguém sem autorização.

Para soar melhor:

- Fale uma frase por vez, preparando a próxima enquanto a atual toca.
- Retire links, códigos, símbolos e tabelas do texto falado.
- Leia só o essencial e deixe o restante na tela.
- Tenha um botão visível para calar.

## Ouvir

O [sherpa-onnx](https://k2-fsa.github.io/sherpa/onnx/index.html) roda modelos de fala no próprio computador, sem enviar o áudio. Um modelo que reconhece português é o [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3), com licença CC BY 4.0, que exige crédito.

1. Peça a permissão do microfone só depois de um clique.
2. Grave em 16 kHz, um canal. Comece a guardar quando o volume subir e termine após cerca de um segundo de silêncio.
3. Envie o trecho ao servidor local, transcreva e descarte o áudio.
4. Mostre a frase entendida antes de executar algo importante.

O navegador só libera o microfone em `localhost` ou em HTTPS.

## Atender pelo nome

- Transcreva trechos curtos e procure o nome no **começo** da frase. No meio dela, não conta.
- Anote como o modelo costuma errar o nome e aceite essas variações.
- Escolha um nome com duas sílabas ou mais. Nomes curtos falham mais.
- Depois de responder, ouça por alguns segundos sem exigir o nome.
- Só uma janela escuta por vez.
- Mostre quando o microfone está ligado e ofereça um jeito claro de desligar.

## Interromper enquanto ele fala

O microfone também ouve a voz do assistente. Use o cancelamento de eco do navegador, exija um volume maior enquanto ele fala e só interrompa ao reconhecer o nome ou uma ordem como "pare".

## Reconhecer quem fala

Um modelo de identificação de voz pode ignorar pedidos de outras pessoas. Guarde só o resumo numérico da voz, no computador, com um botão para apagar. **Isso não é senha:** uma gravação pode enganar o sistema. Ações importantes continuam pedindo confirmação.

## Pronto quando

- [ ] A pessoa escolheu a voz e ouviu uma resposta completa.
- [ ] Um pedido falado virou texto correto, no ambiente em que ela usa.
- [ ] A TV ou uma conversa por perto não aciona o assistente.
- [ ] Dá para interromper e desligar o microfone.

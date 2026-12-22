# Módulo 9: celular

O aplicativo continua no computador e o celular o acessa pela internet. O computador precisa estar ligado.

## Escolha o tipo de acesso

O [Tailscale](https://tailscale.com/download) dá um endereço HTTPS ao computador sem mexer no roteador.

| Opção | Quem alcança o endereço | Quando usar |
| --- | --- | --- |
| Rede privada (`tailscale serve`) | Só aparelhos na conta do Tailscale dela | **Recomendada.** O celular também precisa do Tailscale |
| [Funnel](https://tailscale.com/kb/1223/funnel) | Qualquer pessoa na internet | Quando não dá para instalar o Tailscale no celular |

Com o servidor na porta 8150, os comandos são `tailscale serve --bg 8150` ou `tailscale funnel --bg 8150`. Confira na documentação da versão instalada. O Funnel aceita só as portas públicas 443, 8443 e 10000.

**Com o Funnel, o cadastro de aparelhos abaixo é obrigatório e precisa estar testado antes de abrir o endereço.** Com a rede privada, continua recomendado.

Em todos os casos, acrescente o novo endereço à lista de `Host` aceitos pelo servidor e mantenha a escuta em `127.0.0.1`.

**O túnel também chega ao servidor como `127.0.0.1`.** Por isso, o endereço de origem não prova que o pedido veio do computador. Diferencie pelo `Host`: só o endereço local pode gerar o QR Code e administrar aparelhos.

## Cadastro pelo QR Code

O objetivo é ler o código **uma vez** e continuar conectado até a pessoa decidir sair.

1. No computador, "Abrir no celular" mostra um QR Code com um código aleatório, válido por dez minutos e usado uma vez.
2. Ao receber o código, o servidor cria uma chave longa e exclusiva daquele aparelho. Ele guarda só o resumo SHA-256, o nome do aparelho e as datas.
3. O celular recebe a chave em um cookie `Secure`, `HttpOnly` e `SameSite=Lax`, com prazo longo e renovado a cada uso.
4. O navegador do celular pode apagar cookies. Para não exigir outro QR Code, guarde também uma credencial de recuperação no navegador e troque por um cookie novo quando faltar. Isso é mais cômodo e um pouco menos protegido: um código malicioso na página poderia lê-la. Explique à pessoa e mantenha a página sem scripts de terceiros.
5. Sem contato com o computador, a tela diz isso, **não apaga o cadastro** e volta sozinha quando ele retornar.

## Desconectar

- No computador, a lista mostra cada celular com um botão **Desconectar**.
- No celular, o menu tem **Desconectar este celular**.
- Fora isso, só a remoção do cadastro no servidor encerra o acesso. Internet ruim, computador desligado e reinício não contam.

## Na tela pequena

Comece pelo rosto e pela conversa. Mostre o escritório em 2D, deixe os botões com pelo menos 44 pixels e respeite as bordas do aparelho com `env(safe-area-inset-*)`. Oriente a pessoa a adicionar a página à tela de início e a ler o QR Code depois, no mesmo lugar em que vai usar.

## Teste de segurança

- [ ] Sem cadastro, toda rota responde 403, inclusive as de dados.
- [ ] Código vencido, usado ou inventado é recusado.
- [ ] O celular não consegue abrir as rotas de administração.
- [ ] Um aparelho desconectado perde o acesso na hora, mesmo com a página aberta.
- [ ] Outro site não consegue enviar pedidos.
- [ ] Muitas tentativas seguidas são limitadas.

## Pronto quando

- [ ] Todos os testes acima passaram.
- [ ] O celular abriu fora do Wi-Fi de casa.
- [ ] Continuou conectado depois de fechar o navegador e reiniciar o computador.
- [ ] Os dois botões de desconectar funcionaram.

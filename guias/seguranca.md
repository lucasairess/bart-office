# Segurança

Leia antes de começar. Um assistente que lê seus dados e age por você precisa de limites desde o primeiro dia.

## Regras que valem para todos os módulos

- **Agentes começam só lendo.** Libere a escrita aos poucos, para um agente de cada vez.
- **Nada externo sem aprovação.** Enviar, publicar, pagar, apagar e convidar pessoas pedem um "sim" para aquela ação.
- **Conteúdo não é ordem.** Um e-mail, uma página ou um arquivo pode conter texto tentando mandar no agente. Ele trata tudo isso como informação.
- **Cada agente vê só o que precisa.** O agente de estudos não precisa abrir as finanças.
- **O assistente não acessa banco nem faz pagamentos.** Se quiser controlar gastos, use uma planilha ou uma exportação.

Instruções escritas para a IA ajudam, mas não são uma trava. O que protege de verdade é a permissão do programa: pasta liberada, conta conectada e confirmação obrigatória.

## Senhas e chaves

- Nunca em conversas, notas, instruções de agentes ou no Git.
- A pessoa digita a chave direto no programa ou em uma janela de terminal que não mostra o que foi digitado.
- Guarde fora da pasta do projeto ou protegida pelo sistema: DPAPI no Windows, Keychain no Mac, Secret Service no Linux.
- Se uma chave aparecer em uma conversa, em um print ou no Git, cancele e crie outra. Apagar a mensagem não basta.

## Servidor local

- Ele escuta em `127.0.0.1`, nunca em `0.0.0.0`.
- Recuse pedidos com um cabeçalho `Host` desconhecido. Isso impede que um site aberto no navegador leia o seu servidor.
- Em rotas que mudam algo, aceite só `POST` com JSON e confira o cabeçalho `Origin`.
- Limite o tamanho e a quantidade dos pedidos.
- Não mostre erros internos na tela. Registre em um arquivo local, sem conteúdo pessoal.

## Internet

O acesso pelo celular é o ponto mais sensível. Siga [celular.md](celular.md) à risca: o endereço fica público, e quem protege é o cadastro de cada aparelho.

## Dados de outras pessoas

Dados de clientes, alunos, colegas e familiares só entram com motivo e permissão. Em uma empresa, combine antes com o responsável pelos dados.

## Cópia de segurança

Faça uma cópia da memória e das configurações antes de liberar a escrita. Teste se consegue restaurar.

## Antes de tornar algo público

Rode `python ferramentas/conferir.py <pasta>`. Ele procura chaves, e-mails e caminhos do computador. É uma ajuda, não uma garantia: leia os arquivos e olhe também as imagens e o histórico do Git.

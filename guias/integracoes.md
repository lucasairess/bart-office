# Módulo 11: integrações

Conecte só o que a pessoa usa. Comece por uma, em modo de leitura.

## Caminhos, do melhor para o pior

1. **Conector do OpenBot ou do provedor de IA**, feito para aquele serviço.
2. **Servidor MCP oficial** do serviço.
3. **API oficial**, com uma chave que só tem as permissões necessárias.
4. **Navegador**, quando não há outra opção. É mais lento e quebra quando o site muda.

Confira quem mantém o conector antes de instalar. Ele terá acesso aos dados da conta.

## O que costuma ser útil

| Área | Começar lendo | Só com aprovação |
| --- | --- | --- |
| Agenda | Compromissos e horários livres | Criar, mudar ou cancelar |
| Tarefas | Pendências e prazos | Criar, concluir ou atribuir |
| E-mail | Resumo e rascunho | Enviar ou apagar |
| Código | Repositórios, erros e revisões | Publicar ou juntar alterações |
| Notas | Busca e resumo | Editar ou apagar |
| Redes sociais | Ideias e rascunhos | Publicar ou responder |
| Sistema da empresa | Consulta com dados de teste | Qualquer alteração |

## Em uma empresa

A mesma estrutura serve para um funcionário: ele pede ao assistente, o agente certo prepara e a pessoa aprova.

- Cada funcionário usa a própria identidade. O agente nunca tem mais acesso do que ele.
- O servidor da empresa confere a permissão. A instrução dada à IA não substitui essa conferência.
- Registre quem pediu, o que foi aprovado e o que mudou.
- Comece em um ambiente de teste, com dados inventados.
- Confira as licenças. A do OpenBot não permite uso comercial.

## Passos

1. Escreva em uma frase o que a pessoa quer resolver.
2. Conecte com o menor acesso possível. O login é feito por ela.
3. Faça uma consulta simples e compare com o serviço original.
4. Só então ofereça uma ação, com prévia e aprovação.
5. Mostre como desconectar e revogar o acesso.

## Pronto quando

- [ ] A leitura bate com o serviço original.
- [ ] Uma ação sem aprovação não acontece.
- [ ] Quando o serviço cai, o agente diz que não conseguiu consultar.
- [ ] A pessoa sabe revogar o acesso.

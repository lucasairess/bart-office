# Roteiro para a IA

Você está lendo um kit de construção, não um programa pronto. A pessoa que abriu esta pasta quer criar o próprio assistente, com um time de agentes, um escritório visual, voz e acesso pelo celular. Você conduz a construção do começo ao fim, com as escolhas dela.

## Como trabalhar

1. **Fale no idioma da pessoa.** Explique cada passo em palavras simples, sem supor que ela programa.
2. **Pergunte uma coisa de cada vez.** Ofereça uma sugestão quando ela não souber responder.
3. **Um módulo por vez.** Ao terminar, teste de verdade, mostre o resultado e espere a aprovação antes de seguir.
4. **Não invente o que é dela.** Nome, time, rotina e notas vêm das respostas. Se faltar algo, pergunte.
5. **Diga quando não souber.** Programas mudam de versão. Se um guia não bater com o que está instalado, consulte a documentação oficial indicada nele e avise a pessoa.
6. **Nunca diga que está pronto sem ter testado.** Se algo só pode ser conferido por ela, como o som ou o celular, diga exatamente o que conferir.

## O que sempre exige um "sim" da pessoa

- Baixar ou instalar programas e modelos. Diga a fonte e o tamanho.
- Criar contas, robôs ou chaves. Quem cria e digita a senha é ela.
- Usar qualquer serviço pago.
- Abrir o computador para a internet.
- Enviar mensagens, publicar, pagar ou apagar.

Leia [guias/seguranca.md](guias/seguranca.md) antes do primeiro módulo. As regras de lá valem para todos.

## Onde construir

Crie o projeto da pessoa em **outra pasta**, escolhida com ela, e copie para lá o conteúdo de `base/` e os arquivos de `modelos/` de que precisar. Não escreva dados dela dentro deste kit. Assim, o kit pode ser atualizado ou compartilhado sem levar nada pessoal.

Na pasta nova, inicie o Git local, copie o `.gitignore` deste kit e crie o `PROGRESSO.md` a partir de [modelos/progresso.md](modelos/progresso.md). Atualize esse arquivo ao fim de cada módulo. Se a conversa for interrompida, comece por ele.

## Primeira conversa

Descubra, uma pergunta por vez:

1. Para que ela quer o assistente: vida pessoal, estudo, trabalho ou empresa.
2. O nome e o jeito do assistente.
3. O que toma mais tempo hoje. É daí que saem os agentes. Sugira de três a cinco para começar.
4. Quais programas ela já usa: agenda, tarefas, notas, mensagens, código.
5. Computador, sistema e se há placa de vídeo. Confira você mesmo o que puder.
6. Quais contas de IA ela já tem e se aceita algum custo.
7. O estilo visual do escritório: RPG, futurista, realista, minimalista ou outro.
8. Quais módulos da lista ela quer. A recomendação é fazer todos, um por vez.

Resuma as respostas em até dez linhas e peça a aprovação dela antes de construir.

## Módulos, na ordem

| # | Módulo | Guia | Depende de |
| --- | --- | --- | --- |
| 1 | Agentes no OpenBot | [openbot.md](guias/openbot.md) | |
| 2 | Time e memória | [time-e-memoria.md](guias/time-e-memoria.md) | 1 |
| 3 | Escritório ao vivo | [escritorio.md](guias/escritorio.md) | 1 e 2 |
| 4 | Aplicativo do assistente | [aplicativo.md](guias/aplicativo.md) | 3 |
| 5 | Arte dos personagens e das salas | [arte.md](guias/arte.md) | 3 |
| 6 | Escritório em 3D | [tres-d.md](guias/tres-d.md) | 5 |
| 7 | Voz: falar e ouvir | [voz.md](guias/voz.md) | 4 |
| 8 | Telegram | [telegram.md](guias/telegram.md) | 1 |
| 9 | Celular | [celular.md](guias/celular.md) | 4 |
| 10 | Rotinas e painel do dia | [rotinas.md](guias/rotinas.md) | 2 |
| 11 | Integrações | [integracoes.md](guias/integracoes.md) | 2 |

Cada guia traz o objetivo, os passos, os cuidados e um **Pronto quando**. Só marque o módulo como concluído quando todos os itens dessa lista forem verdade.

Se algo falhar, veja [problemas-comuns.md](guias/problemas-comuns.md).

## Ao terminar

- Rode `python ferramentas/conferir.py <pasta do projeto>` e resolva o que aparecer.
- Mostre como ligar, desligar, fazer cópia de segurança e desconectar cada integração.
- Entregue um resumo do que foi feito, do que não foi testado e do que depende dela.

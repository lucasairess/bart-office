# B.A.R.T Office

**Crie o seu próprio assistente de IA, com um time de agentes que você vê trabalhando em um escritório.**

[English](README.en.md)

Este repositório é um kit de construção. Você o entrega à sua IA, ela faz algumas perguntas e constrói com você, passo a passo, um assistente com o nome, o time e o visual que você escolher.

## O que você pode construir

- **Assistente principal**, com rosto, conversa e memória.
- **Time de agentes**, cada um com um assunto, rodando no OpenBot.
- **Escritório ao vivo em 2D e 3D**, onde cada personagem mostra o que o agente está fazendo de verdade.
- **Voz**, para falar com ele, chamar pelo nome e interromper.
- **Celular**, conectado por QR Code uma única vez.
- **Telegram**, para conversar com o time de qualquer lugar.
- **Rotinas e painel do dia.**
- **Integrações** com agenda, tarefas, e-mail, código e sistemas de trabalho.

São onze módulos. Você pode fazer todos ou parar quando já estiver bom para você.

## Como usar

1. Baixe este repositório.
2. Abra a pasta no Claude Code, no Codex ou em outra IA que leia e escreva arquivos no seu computador.
3. Cole:

> Leia o AGENTS.md e me ajude a criar o meu assistente. Comece pelas perguntas da primeira conversa, uma de cada vez. Peça a minha autorização antes de instalar algo, criar contas ou usar serviços pagos.

A IA cria o seu projeto em outra pasta. O kit continua limpo e seus dados não entram nele.

## Como funciona

```mermaid
flowchart LR
  P[Você] --> A[Assistente]
  T[Voz, celular e Telegram] --> A
  A --> O[Agentes no OpenBot]
  O <--> M[Memória em Markdown]
  O <--> I[Integrações]
  O -->|estado| S[Servidor local]
  S --> E[Escritório 2D e 3D]
```

O escritório é uma janela para o trabalho, separada dos agentes. Por isso, você pode trocar o visual sem mexer neles.

## O que você precisa

| Item | Para quê | Obrigatório |
| --- | --- | --- |
| [Python](https://python.org/downloads) 3.10 ou mais novo | Servidor e testes | Sim |
| Conta em um provedor de IA | Construir e rodar os agentes | Sim |
| [OpenBot](https://github.com/openbot-hub/openbot) | Rodar o time | Recomendado |
| Ferramenta que gere imagens | Personagens e salas | Para o módulo de arte |
| [Node.js](https://nodejs.org) | Escritório em 3D | Para o módulo 3D |
| [Tailscale](https://tailscale.com/download) | Acesso pelo celular | Para o módulo de celular |

O uso da IA conta no limite do seu plano ou tem o preço do provedor escolhido.

## O que há na pasta

| Pasta | Conteúdo |
| --- | --- |
| [AGENTS.md](AGENTS.md) | O roteiro que a sua IA segue |
| [guias](guias) | Um guia por módulo, com passos, cuidados e o que testar |
| [modelos](modelos) | Instruções de agentes e notas em branco |
| [base](base) | Escritório mínimo que já funciona, com a equipe vazia |
| [ferramentas](ferramentas) | Verificador de chaves e dados pessoais |
| [testes](testes) | Testes da base e do kit |

A base é só o começo do escritório. Voz, 3D, Telegram, celular e aplicativo são construídos pela sua IA, seguindo os guias.

## Ver a base funcionando

```text
cd base
python servidor.py
```

Abra `http://127.0.0.1:8150`. O escritório aparece vazio até você preencher o `equipe.json`.

Para rodar os testes, na raiz do kit:

```text
python -m unittest discover testes
```

## Antes de começar

- Um assistente com acesso ao computador pode errar. Faça uma cópia de segurança e leia o guia de [segurança](guias/seguranca.md).
- O OpenBot tem licença própria, que **não permite uso comercial**. Este kit não inclui nem altera o código dele.
- A base foi testada no Windows. Os guias consideram também Mac e Linux, mas esses sistemas ainda não foram testados.

## Autoria

Criado por [Lucas Aires](https://github.com/lucasairess) a partir da experiência de construir o próprio assistente. Lucas definiu o produto, as regras e a experiência. Os textos e o código foram escritos com o Claude Code, sob a direção dele.

A ideia de publicar uma referência para outras pessoas criarem o próprio assistente foi inspirada no [Jarvis](https://github.com/adewaskar/jarvis), de código aberto.

Este projeto não tem vínculo com o OpenBot, a Anthropic, a OpenAI, o Telegram ou o Tailscale.

## Licença

[MIT](LICENSE). Use, adapte e compartilhe.

# Módulo 6: escritório em 3D

Dá para ter um escritório 3D que mantém o desenho aprovado, sem modelar cada objeto.

## A técnica

A imagem 2D é recortada e colocada no espaço com o [Three.js](https://threejs.org): o chão fica deitado, paredes e móveis ficam em pé e os personagens são figuras planas voltadas para a câmera. De frente, parece o desenho original. Ao girar, a profundidade aparece.

## Passos

1. Instale [Node.js](https://nodejs.org), Three.js e um empacotador, como o esbuild.
2. Projete o prédio vazio no chão e nas paredes.
3. Compare o prédio vazio com o mobiliado. A diferença são os móveis, que viram peças em pé.
4. Coloque os personagens com os mesmos pontos de caminhada do 2D.
5. Limite o giro da câmera ao que fica bonito. Acrescente zoom e clique no agente.
6. Use o mesmo `/estado`. O 2D e o 3D mostram sempre a mesma equipe.

Se a pessoa preferir modelos 3D de verdade, siga outro caminho desde o início e confira a licença de cada modelo.

## Desempenho

- Junte objetos que usam a mesma imagem e reduza o tamanho das texturas.
- Pare a animação quando a aba não estiver visível.
- Ofereça qualidade leve e completa.
- Sem suporte a WebGL, abra o 2D. No celular, comece pelo 2D.

## Pronto quando

- [ ] A vista inicial corresponde ao desenho aprovado.
- [ ] Girar e aproximar não mostra buracos nem móveis flutuando.
- [ ] Os estados são iguais aos do 2D.
- [ ] A animação é fluida no computador da pessoa.
- [ ] O 2D continua funcionando.

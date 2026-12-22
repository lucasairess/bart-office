# Módulo 5: arte dos personagens e das salas

A arte é da pessoa. Pergunte o estilo, mostre uma amostra e só gere o restante depois da aprovação. Use personagens originais, sem copiar jogos, filmes ou pessoas reais sem permissão.

## Ordem

1. **Uma sala e um personagem de amostra.** Ajuste até ela gostar.
2. **O prédio completo.** Uma imagem com todas as salas, corredor largo e uma porta por sala.
3. **O mesmo prédio sem móveis.** Será usado no 3D e para mudar a decoração.
4. **Os personagens**, um por vez, a partir da folha aprovada.
5. **O encaixe no escritório.**

## Pedido para o prédio

Preencha os trechos entre chaves.

> Create a full floor plan of a headquarters in {style}, classic 3/4 top-down angle, roof removed. {number} clearly separate rooms divided by thick walls, in two rows, with one wide horizontal corridor between them. Every room has one open doorway to the corridor, wide enough for a character. Same scale everywhere, with plenty of empty walkable floor. Rooms, from left to right: {room subjects}. No people, no text, no logos.

## Pedido para o personagem

> Create ONE sprite sheet, 1536x1024, with 14 sprites of the same original character in 2 rows of 7, evenly spaced, same size, in {style}. Row 1: standing front, four walking frames in side view, typing, waving. Row 2: standing back, working seen from behind, two walking frames from behind, two walking frames from the front, reading a paper. Character: {description}. Background perfectly flat solid magenta #FF00FF, no shadow, no text. No magenta on the character. Sprites must not touch each other.

Para os próximos, envie a folha aprovada e peça para trocar só o personagem, mantendo poses, tamanho e espaços.

## Encaixe

- Um script em Python, com Pillow e NumPy, retira o fundo, recorta os quadros e alinha todos pelos pés.
- Marque pontos de caminhada nas salas, nas portas e no corredor, ligados entre si. O personagem segue o caminho mais curto entre eles.
- Quem está mais abaixo na tela é desenhado por cima. A frente da mesa cobre quem está atrás.
- Se a imagem do prédio mudar, revise todos os pontos.
- Comprima as imagens. Uma versão WebP costuma ser bem menor que a original em PNG.

## Pronto quando

- [ ] A pessoa aprovou o prédio e cada personagem.
- [ ] Nenhum personagem tem sobra do fundo ou partes cortadas.
- [ ] Todos têm o mesmo tamanho e ficam com os pés no chão.
- [ ] Cada um vai da mesa à porta e volta sem atravessar nada.

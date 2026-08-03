# Point-and-Click Adventure Game

Um jogo de aventura point-and-click desenvolvido em Python usando PgZero.

## Requisitos

- Python 3.6 ou superior
- pgzero

## Configuração do Ambiente

1. Crie e ative o ambiente virtual:

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como executar

1. Ative o ambiente virtual:

```bash
venv\Scripts\activate
```

2. Execute o jogo:

```bash
pgzrun game.py
```

**Importante:** O jogo deve ser executado com `pgzrun`, não com `python game.py` diretamente!

## Objetivo do Jogo

Você controla um **herói** (círculo azul) em uma aventura épica com **múltiplos níveis e missões bem definidas**!

**Objetivo Principal:** Complete todos os níveis e suas missões para alcançar a vitória!

**Níveis:**

- **Nível 1**: 7 missões com inimigos patrulhando territórios
- **Nível 2**: 7 missões mais difíceis com inimigos se movendo livremente + perseguidor na missão final!

**Como Ganhar:**

1. Complete todas as missões na ordem
2. Colete itens necessários (chaves, gemas, pergaminhos)
3. Use os itens para interagir com objetos (baús, portas, altares)
4. Evite os inimigos vermelhos - se você colidir, o jogo termina
5. Finalmente, entre no Portal da Vitória!

**Características:**

- **Sistema de Níveis**: 2 níveis com dificuldade crescente
- **Sistema de Missões**: 7 missões sequenciais por nível com objetivos claros
- **Itens Coletáveis**: Chaves, Gemas, Pergaminhos, Moedas
- **Objetos Interativos**: Baús, Portas, Altares, Portais
- **Sistema de Inventário**: Veja seus itens coletados no canto superior direito
- **Progresso de Missão**: Acompanhe seu progresso no canto superior esquerdo
- **Nível 1**: Inimigos patrulham dentro de seus próprios territórios + perseguidor!
- **Nível 2**: Inimigos se movem livremente por toda a área + perseguidor!
- O herói e os inimigos têm animações quando se movem ou ficam parados

## Como Jogar

### Menu Principal

- **Start Game**: Inicia o jogo
- **Toggle Sound**: Liga/desliga música e sons
- **Exit**: Sai do jogo

### Durante o Jogo

**Movimento:**

- **Clique com o mouse** em qualquer lugar da tela para mover o herói até aquele ponto
- O herói se move automaticamente em direção ao ponto clicado
- Um círculo verde indica o destino do herói quando está se movendo

**Nível 1 - Missões:**

- **Missão 1**: Encontre a Chave Dourada (item dourado pulsante)
- **Missão 2**: Use a chave para abrir o Baú do Tesouro (objeto marrom)
- **Missão 3**: Colete a Gema Azul (item azul pulsante)
- **Missão 4**: Use a gema para desbloquear a Porta Antiga (objeto marrom)
- **Missão 5**: Encontre o Pergaminho Antigo (item branco pulsante)
- **Missão 6**: Coloque o pergaminho no Altar Sagrado (objeto cinza)
- **Missão Final**: Entre no Portal de Nível (objeto roxo) para avançar!

**Nível 2 - Missões (Mais Difícil!):**

- **Missão 1**: Encontre a Chave Prateada
- **Missão 2**: Abra o Baú Místico
- **Missão 3**: Colete a Gema Vermelha
- **Missão 4**: Desbloqueie a Porta de Cristal
- **Missão 5**: Encontre o Pergaminho Místico
- **Missão 6**: Ative o Altar Sombrio
- **Missão Final**: ESCAPE DO PERSEGUIDOR! Um inimigo vermelho brilhante vai te perseguir enquanto você tenta chegar ao Portal da Vitória!

**Dicas:**

- **Itens coletáveis** aparecem como círculos pulsantes coloridos
- **Objetos interativos** aparecem como retângulos coloridos
- Objetos que requerem itens têm um ponto vermelho acima deles
- **Evite os inimigos vermelhos** - se você colidir com um, o jogo termina
- Seu inventário aparece no canto superior direito
- O progresso da missão atual aparece no canto superior esquerdo
- Você interage automaticamente com objetos quando se aproxima deles (se tiver os itens necessários)

### Game Over

- Quando você colidir com um inimigo, aparecerá a tela de "Game Over"

### Avanço de Nível

- Quando você completar todas as missões do Nível 1, você avança automaticamente para o Nível 2
- O Nível 2 tem cor de fundo diferente (azul-escuro) e é mais difícil
- No Nível 2, os inimigos se movem livremente por toda a área (não apenas em territórios)

## Controles

- **Mouse**: Clique para mover o herói
- **Menu**: Clique nos botões para navegar

## Referências:

- https://mixkit.co/free-sound-effects/game/

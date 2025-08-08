import pygame
import sys
import random


class SnakeGame:
    """Simple snake game using Pygame.

    The player controls a snake on a grid. The snake moves
    automatically and the player can change direction with the arrow
    keys. Eating food grows the snake. Colliding with the walls or
    its own body ends the game.

    To play the game run this file with Python (Python 3 required)
    after installing Pygame:

        pip install pygame
        python snake_game.py
    """

    def __init__(self, width: int = 600, height: int = 600, cell_size: int = 20):
        # Initialize the Pygame module and set up display parameters
        pygame.init()
        self.cell_size = cell_size
        self.width = width - (width % cell_size)  # ensure width is multiple of cell size
        self.height = height - (height % cell_size)  # ensure height is multiple of cell size
        self.display = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption('Snake Game')
        self.clock = pygame.time.Clock()
        # Colours
        self.bg_colour = pygame.Color('black')
        self.snake_colour = pygame.Color('green')
        self.food_colour = pygame.Color('red')
        # Game state
        self.reset()

    def reset(self) -> None:
        """Reset the game state to its initial conditions."""
        self.direction = 'RIGHT'
        # Start snake at centre of screen
        self.snake: list[tuple[int, int]] = [
            (self.width // 2, self.height // 2),
            (self.width // 2 - self.cell_size, self.height // 2),
            (self.width // 2 - 2 * self.cell_size, self.height // 2),
        ]
        self.spawn_food()
        self.score = 0
        self.game_over = False

    def spawn_food(self) -> None:
        """Spawn food at a random position not occupied by the snake."""
        grid_width = self.width // self.cell_size
        grid_height = self.height // self.cell_size
        while True:
            x = random.randint(0, grid_width - 1) * self.cell_size
            y = random.randint(0, grid_height - 1) * self.cell_size
            if (x, y) not in self.snake:
                self.food_pos = (x, y)
                break

    def handle_input(self) -> None:
        """Handle user input for direction changes and quitting."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RIGHT, pygame.K_d) and self.direction != 'LEFT':
                    self.direction = 'RIGHT'
                elif event.key in (pygame.K_LEFT, pygame.K_a) and self.direction != 'RIGHT':
                    self.direction = 'LEFT'
                elif event.key in (pygame.K_UP, pygame.K_w) and self.direction != 'DOWN':
                    self.direction = 'UP'
                elif event.key in (pygame.K_DOWN, pygame.K_s) and self.direction != 'UP':
                    self.direction = 'DOWN'
                elif event.key == pygame.K_r and self.game_over:
                    # Reset game when pressing R after game over
                    self.reset()

    def move_snake(self) -> None:
        """Move the snake in the current direction and handle growth/collision."""
        if self.game_over:
            return
        head_x, head_y = self.snake[0]
        if self.direction == 'RIGHT':
            head_x += self.cell_size
        elif self.direction == 'LEFT':
            head_x -= self.cell_size
        elif self.direction == 'UP':
            head_y -= self.cell_size
        elif self.direction == 'DOWN':
            head_y += self.cell_size
        new_head = (head_x, head_y)
        # Check collisions with walls
        if (
            head_x < 0
            or head_x >= self.width
            or head_y < 0
            or head_y >= self.height
        ):
            self.game_over = True
            return
        # Check collision with self
        if new_head in self.snake:
            self.game_over = True
            return
        # Insert new head
        self.snake.insert(0, new_head)
        # Check for food consumption
        if new_head == self.food_pos:
            self.score += 1
            self.spawn_food()
        else:
            # Remove tail if no food consumed
            self.snake.pop()

    def draw_objects(self) -> None:
        """Render all game objects (snake, food, score)."""
        self.display.fill(self.bg_colour)
        # Draw snake
        for pos in self.snake:
            pygame.draw.rect(
                self.display,
                self.snake_colour,
                pygame.Rect(pos[0], pos[1], self.cell_size, self.cell_size),
            )
        # Draw food
        pygame.draw.rect(
            self.display,
            self.food_colour,
            pygame.Rect(self.food_pos[0], self.food_pos[1], self.cell_size, self.cell_size),
        )
        # Draw score
        font = pygame.font.SysFont('Arial', 24)
        score_surface = font.render(f'Score: {self.score}', True, pygame.Color('white'))
        self.display.blit(score_surface, (10, 10))
        if self.game_over:
            game_over_font = pygame.font.SysFont('Arial', 36, bold=True)
            text = game_over_font.render('Game Over! Press R to restart', True, pygame.Color('yellow'))
            rect = text.get_rect(center=(self.width // 2, self.height // 2))
            self.display.blit(text, rect)
        pygame.display.update()

    def run(self) -> None:
        """Run the main game loop."""
        # Limit frames per second
        speed = 10
        while True:
            self.handle_input()
            if not self.game_over:
                self.move_snake()
            self.draw_objects()
            self.clock.tick(speed)


if __name__ == '__main__':
    game = SnakeGame()
    game.run()
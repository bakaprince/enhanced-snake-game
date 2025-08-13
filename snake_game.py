import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Game constants
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
CELL_SIZE = 20
CELL_NUMBER_X = WINDOW_WIDTH // CELL_SIZE
CELL_NUMBER_Y = WINDOW_HEIGHT // CELL_SIZE

# Colors (Nokia-style green on black)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 150, 0)
WHITE = (255, 255, 255)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.body = [(CELL_NUMBER_X // 2, CELL_NUMBER_Y // 2)]
        self.direction = RIGHT
        self.new_block = False
        
    def draw_snake(self, screen):
        for index, block in enumerate(self.body):
            x_pos = int(block[0] * CELL_SIZE)
            y_pos = int(block[1] * CELL_SIZE)
            block_rect = pygame.Rect(x_pos, y_pos, CELL_SIZE, CELL_SIZE)
            
            # Head is slightly different color
            if index == 0:
                pygame.draw.rect(screen, GREEN, block_rect)
            else:
                pygame.draw.rect(screen, DARK_GREEN, block_rect)
                
    def move_snake(self):
        if self.new_block:
            body_copy = self.body[:]
            body_copy.insert(0, (body_copy[0][0] + self.direction[0], body_copy[0][1] + self.direction[1]))
            self.body = body_copy[:]
            self.new_block = False
        else:
            if len(self.body) > 0:
                body_copy = self.body[:-1]
                body_copy.insert(0, (self.body[0][0] + self.direction[0], self.body[0][1] + self.direction[1]))
                self.body = body_copy[:]
            
    def add_block(self):
        self.new_block = True
        
    def check_collision(self):
        # Check wall collision
        if not 0 <= self.body[0][0] < CELL_NUMBER_X or not 0 <= self.body[0][1] < CELL_NUMBER_Y:
            return True
            
        # Check self collision
        for block in self.body[1:]:
            if block == self.body[0]:
                return True
                
        return False

class Food:
    def __init__(self):
        self.randomize()
        
    def draw_food(self, screen):
        food_rect = pygame.Rect(int(self.pos[0] * CELL_SIZE), int(self.pos[1] * CELL_SIZE), CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, WHITE, food_rect)
        
    def randomize(self):
        self.x = random.randint(0, CELL_NUMBER_X - 1)
        self.y = random.randint(0, CELL_NUMBER_Y - 1)
        self.pos = (self.x, self.y)

class Game:
    def __init__(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False
        
    def update(self):
        if not self.game_over:
            self.snake.move_snake()
            self.check_collision()
            self.check_fail()
            
    def draw_elements(self, screen):
        screen.fill(BLACK)
        self.food.draw_food(screen)
        self.snake.draw_snake(screen)
        
    def check_collision(self):
        # Check if snake ate food
        if self.food.pos == self.snake.body[0]:
            self.food.randomize()
            self.snake.add_block()
            self.score += 1
            
            # Make sure food doesn't spawn on snake
            for block in self.snake.body[1:]:
                if block == self.food.pos:
                    self.food.randomize()
                    
    def check_fail(self):
        if self.snake.check_collision():
            self.game_over = True
            
    def draw_score(self, screen, font):
        score_text = f"Score: {self.score}"
        score_surface = font.render(score_text, True, WHITE)
        score_rect = score_surface.get_rect(topleft=(10, 10))
        screen.blit(score_surface, score_rect)
        
    def draw_game_over(self, screen, font):
        game_over_text = "GAME OVER"
        restart_text = "Press SPACE to restart or ESC to quit"
        
        game_over_surface = font.render(game_over_text, True, WHITE)
        restart_surface = font.render(restart_text, True, WHITE)
        
        game_over_rect = game_over_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 30))
        restart_rect = restart_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 10))
        
        screen.blit(game_over_surface, game_over_rect)
        screen.blit(restart_surface, restart_rect)
        
    def restart_game(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

def main():
    # Set up the display
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Nokia Snake Game')
    clock = pygame.time.Clock()
    
    # Font for text
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    
    # Create game instance
    game = Game()
    
    # Game loop
    SCREEN_UPDATE = pygame.USEREVENT
    pygame.time.set_timer(SCREEN_UPDATE, 150)  # Snake moves every 150ms
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == SCREEN_UPDATE and not game.game_over:
                game.update()
                
            if event.type == pygame.KEYDOWN:
                if not game.game_over:
                    # Movement controls
                    if event.key == pygame.K_UP and game.snake.direction != DOWN:
                        game.snake.direction = UP
                    if event.key == pygame.K_DOWN and game.snake.direction != UP:
                        game.snake.direction = DOWN
                    if event.key == pygame.K_RIGHT and game.snake.direction != LEFT:
                        game.snake.direction = RIGHT
                    if event.key == pygame.K_LEFT and game.snake.direction != RIGHT:
                        game.snake.direction = LEFT
                        
                    # Alternative WASD controls
                    if event.key == pygame.K_w and game.snake.direction != DOWN:
                        game.snake.direction = UP
                    if event.key == pygame.K_s and game.snake.direction != UP:
                        game.snake.direction = DOWN
                    if event.key == pygame.K_d and game.snake.direction != LEFT:
                        game.snake.direction = RIGHT
                    if event.key == pygame.K_a and game.snake.direction != RIGHT:
                        game.snake.direction = LEFT
                else:
                    # Game over controls
                    if event.key == pygame.K_SPACE:
                        game.restart_game()
                    if event.key == pygame.K_ESCAPE:
                        running = False
        
        # Draw everything
        game.draw_elements(screen)
        game.draw_score(screen, small_font)
        
        if game.game_over:
            game.draw_game_over(screen, font)
            
        pygame.display.update()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

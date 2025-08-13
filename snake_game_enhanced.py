import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 25
CELL_NUMBER_X = WINDOW_WIDTH // CELL_SIZE
CELL_NUMBER_Y = WINDOW_HEIGHT // CELL_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
DARK_GRAY = (40, 40, 40)
LIGHT_GRAY = (100, 100, 100)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)

# Snake color options
SNAKE_COLORS = {
    'Classic Green': [(0, 255, 0), (0, 200, 0)],
    'Electric Blue': [(0, 150, 255), (0, 100, 200)],
    'Fire Red': [(255, 50, 50), (200, 0, 0)],
    'Royal Purple': [(150, 0, 255), (100, 0, 200)],
    'Sunset Orange': [(255, 140, 0), (200, 100, 0)],
    'Neon Pink': [(255, 20, 147), (200, 20, 100)],
    'Ocean Cyan': [(0, 255, 255), (0, 200, 200)],
    'Golden Yellow': [(255, 215, 0), (200, 170, 0)]
}

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self, color_scheme='Classic Green'):
        self.body = [(CELL_NUMBER_X // 2, CELL_NUMBER_Y // 2)]
        self.direction = RIGHT
        self.new_block = False
        self.color_scheme = color_scheme
        self.head_color, self.body_color = SNAKE_COLORS[color_scheme]
        
    def draw_snake(self, screen):
        for index, block in enumerate(self.body):
            x_pos = int(block[0] * CELL_SIZE)
            y_pos = int(block[1] * CELL_SIZE)
            
            # Create rounded rectangle effect
            block_rect = pygame.Rect(x_pos + 2, y_pos + 2, CELL_SIZE - 4, CELL_SIZE - 4)
            
            if index == 0:  # Head
                # Draw head with gradient effect
                pygame.draw.rect(screen, self.head_color, block_rect, border_radius=8)
                # Add inner highlight
                inner_rect = pygame.Rect(x_pos + 4, y_pos + 4, CELL_SIZE - 8, CELL_SIZE - 8)
                highlight_color = tuple(min(255, c + 50) for c in self.head_color)
                pygame.draw.rect(screen, highlight_color, inner_rect, border_radius=6)
                
                # Draw eyes
                eye_size = 3
                if self.direction == RIGHT:
                    eye1_pos = (x_pos + CELL_SIZE - 8, y_pos + 6)
                    eye2_pos = (x_pos + CELL_SIZE - 8, y_pos + CELL_SIZE - 9)
                elif self.direction == LEFT:
                    eye1_pos = (x_pos + 5, y_pos + 6)
                    eye2_pos = (x_pos + 5, y_pos + CELL_SIZE - 9)
                elif self.direction == UP:
                    eye1_pos = (x_pos + 6, y_pos + 5)
                    eye2_pos = (x_pos + CELL_SIZE - 9, y_pos + 5)
                else:  # DOWN
                    eye1_pos = (x_pos + 6, y_pos + CELL_SIZE - 8)
                    eye2_pos = (x_pos + CELL_SIZE - 9, y_pos + CELL_SIZE - 8)
                
                pygame.draw.circle(screen, BLACK, eye1_pos, eye_size)
                pygame.draw.circle(screen, BLACK, eye2_pos, eye_size)
                
            else:  # Body
                # Draw body segments with gradient
                pygame.draw.rect(screen, self.body_color, block_rect, border_radius=6)
                # Add subtle inner highlight
                inner_rect = pygame.Rect(x_pos + 5, y_pos + 5, CELL_SIZE - 10, CELL_SIZE - 10)
                highlight_color = tuple(min(255, c + 30) for c in self.body_color)
                pygame.draw.rect(screen, highlight_color, inner_rect, border_radius=4)
                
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
    
    def change_color(self, color_scheme):
        self.color_scheme = color_scheme
        self.head_color, self.body_color = SNAKE_COLORS[color_scheme]

class Food:
    def __init__(self):
        self.randomize()
        
    def draw_food(self, screen):
        x_pos = int(self.pos[0] * CELL_SIZE)
        y_pos = int(self.pos[1] * CELL_SIZE)
        
        # Draw apple-like food
        food_rect = pygame.Rect(x_pos + 3, y_pos + 3, CELL_SIZE - 6, CELL_SIZE - 6)
        
        # Main apple body
        pygame.draw.ellipse(screen, RED, food_rect)
        
        # Apple highlight
        highlight_rect = pygame.Rect(x_pos + 6, y_pos + 6, CELL_SIZE - 12, CELL_SIZE - 12)
        pygame.draw.ellipse(screen, (255, 100, 100), highlight_rect)
        
        # Apple stem
        stem_rect = pygame.Rect(x_pos + CELL_SIZE//2 - 1, y_pos + 2, 2, 4)
        pygame.draw.rect(screen, (139, 69, 19), stem_rect)
        
    def randomize(self):
        self.x = random.randint(0, CELL_NUMBER_X - 1)
        self.y = random.randint(0, CELL_NUMBER_Y - 1)
        self.pos = (self.x, self.y)

class Game:
    def __init__(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.high_score = 0
        self.game_over = False
        self.paused = False
        self.color_menu_open = False
        self.selected_color_index = 0
        self.color_names = list(SNAKE_COLORS.keys())
        
    def update(self):
        if not self.game_over and not self.paused:
            self.snake.move_snake()
            self.check_collision()
            self.check_fail()
            
    def draw_elements(self, screen):
        # Draw grid background
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(screen, DARK_GRAY, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(screen, DARK_GRAY, (0, y), (WINDOW_WIDTH, y))
            
        self.food.draw_food(screen)
        self.snake.draw_snake(screen)
        
    def check_collision(self):
        # Check if snake ate food
        if self.food.pos == self.snake.body[0]:
            self.food.randomize()
            self.snake.add_block()
            self.score += 10
            
            # Make sure food doesn't spawn on snake
            for block in self.snake.body[1:]:
                if block == self.food.pos:
                    self.food.randomize()
                    
    def check_fail(self):
        if self.snake.check_collision():
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
                
    def draw_ui(self, screen, font, small_font):
        # Score
        score_text = f"Score: {self.score}"
        score_surface = small_font.render(score_text, True, WHITE)
        screen.blit(score_surface, (10, 10))
        
        # High Score
        high_score_text = f"High Score: {self.high_score}"
        high_score_surface = small_font.render(high_score_text, True, WHITE)
        screen.blit(high_score_surface, (10, 35))
        
        # Current snake color
        color_text = f"Snake: {self.snake.color_scheme}"
        color_surface = small_font.render(color_text, True, WHITE)
        screen.blit(color_surface, (10, 60))
        
        # Controls hint
        if not self.game_over:
            controls_text = "C: Change Color | P: Pause | ESC: Quit"
            controls_surface = small_font.render(controls_text, True, LIGHT_GRAY)
            controls_rect = controls_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT - 20))
            screen.blit(controls_surface, controls_rect)
            
    def draw_pause_screen(self, screen, font):
        pause_text = "PAUSED"
        resume_text = "Press P to resume"
        
        pause_surface = font.render(pause_text, True, WHITE)
        resume_surface = font.render(resume_text, True, WHITE)
        
        pause_rect = pause_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 30))
        resume_rect = resume_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 10))
        
        # Semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        screen.blit(pause_surface, pause_rect)
        screen.blit(resume_surface, resume_rect)
        
    def draw_color_menu(self, screen, font, small_font):
        menu_width = 300
        menu_height = 400
        menu_x = (WINDOW_WIDTH - menu_width) // 2
        menu_y = (WINDOW_HEIGHT - menu_height) // 2
        
        # Menu background
        menu_rect = pygame.Rect(menu_x, menu_y, menu_width, menu_height)
        pygame.draw.rect(screen, DARK_GRAY, menu_rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, menu_rect, 3, border_radius=10)
        
        # Title
        title_text = "Choose Snake Color"
        title_surface = font.render(title_text, True, WHITE)
        title_rect = title_surface.get_rect(center=(WINDOW_WIDTH//2, menu_y + 30))
        screen.blit(title_surface, title_rect)
        
        # Color options
        for i, color_name in enumerate(self.color_names):
            y_pos = menu_y + 70 + i * 35
            
            # Highlight selected option
            if i == self.selected_color_index:
                highlight_rect = pygame.Rect(menu_x + 10, y_pos - 5, menu_width - 20, 30)
                pygame.draw.rect(screen, LIGHT_GRAY, highlight_rect, border_radius=5)
            
            # Color preview
            head_color, body_color = SNAKE_COLORS[color_name]
            color_rect = pygame.Rect(menu_x + 20, y_pos, 20, 20)
            pygame.draw.rect(screen, head_color, color_rect, border_radius=3)
            
            # Color name
            color_text = color_name
            color_surface = small_font.render(color_text, True, WHITE)
            screen.blit(color_surface, (menu_x + 50, y_pos + 2))
        
        # Instructions
        instruction_text = "↑↓: Navigate | ENTER: Select | C: Cancel"
        instruction_surface = small_font.render(instruction_text, True, LIGHT_GRAY)
        instruction_rect = instruction_surface.get_rect(center=(WINDOW_WIDTH//2, menu_y + menu_height - 20))
        screen.blit(instruction_surface, instruction_rect)
        
    def draw_game_over(self, screen, font, small_font):
        game_over_text = "GAME OVER"
        score_text = f"Final Score: {self.score}"
        high_score_text = f"High Score: {self.high_score}"
        restart_text = "SPACE: Restart | C: Change Color | ESC: Quit"
        
        game_over_surface = font.render(game_over_text, True, WHITE)
        score_surface = small_font.render(score_text, True, WHITE)
        high_score_surface = small_font.render(high_score_text, True, WHITE)
        restart_surface = small_font.render(restart_text, True, WHITE)
        
        game_over_rect = game_over_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 60))
        score_rect = score_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 20))
        high_score_rect = high_score_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 10))
        restart_rect = restart_surface.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 50))
        
        # Semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        screen.blit(game_over_surface, game_over_rect)
        screen.blit(score_surface, score_rect)
        screen.blit(high_score_surface, high_score_rect)
        screen.blit(restart_surface, restart_rect)
        
    def restart_game(self):
        current_color = self.snake.color_scheme
        self.snake = Snake(current_color)
        self.food = Food()
        self.score = 0
        self.game_over = False
        self.paused = False

def main():
    # Set up the display
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Enhanced Snake Game')
    clock = pygame.time.Clock()
    
    # Fonts
    font = pygame.font.Font(None, 48)
    small_font = pygame.font.Font(None, 24)
    
    # Create game instance
    game = Game()
    
    # Game loop
    SCREEN_UPDATE = pygame.USEREVENT
    pygame.time.set_timer(SCREEN_UPDATE, 120)  # Slightly faster than original
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == SCREEN_UPDATE:
                game.update()
                
            if event.type == pygame.KEYDOWN:
                if game.color_menu_open:
                    # Color menu controls
                    if event.key == pygame.K_UP:
                        game.selected_color_index = (game.selected_color_index - 1) % len(game.color_names)
                    elif event.key == pygame.K_DOWN:
                        game.selected_color_index = (game.selected_color_index + 1) % len(game.color_names)
                    elif event.key == pygame.K_RETURN:
                        selected_color = game.color_names[game.selected_color_index]
                        game.snake.change_color(selected_color)
                        game.color_menu_open = False
                    elif event.key == pygame.K_c:
                        game.color_menu_open = False
                        
                elif not game.game_over and not game.paused:
                    # Movement controls
                    if event.key == pygame.K_UP and game.snake.direction != DOWN:
                        game.snake.direction = UP
                    elif event.key == pygame.K_DOWN and game.snake.direction != UP:
                        game.snake.direction = DOWN
                    elif event.key == pygame.K_RIGHT and game.snake.direction != LEFT:
                        game.snake.direction = RIGHT
                    elif event.key == pygame.K_LEFT and game.snake.direction != RIGHT:
                        game.snake.direction = LEFT
                        
                    # WASD controls
                    elif event.key == pygame.K_w and game.snake.direction != DOWN:
                        game.snake.direction = UP
                    elif event.key == pygame.K_s and game.snake.direction != UP:
                        game.snake.direction = DOWN
                    elif event.key == pygame.K_d and game.snake.direction != LEFT:
                        game.snake.direction = RIGHT
                    elif event.key == pygame.K_a and game.snake.direction != RIGHT:
                        game.snake.direction = LEFT
                        
                    # Game controls
                    elif event.key == pygame.K_p:
                        game.paused = True
                    elif event.key == pygame.K_c:
                        game.color_menu_open = True
                        
                elif game.paused:
                    if event.key == pygame.K_p:
                        game.paused = False
                    elif event.key == pygame.K_c:
                        game.color_menu_open = True
                        
                elif game.game_over:
                    # Game over controls
                    if event.key == pygame.K_SPACE:
                        game.restart_game()
                    elif event.key == pygame.K_c:
                        game.color_menu_open = True
                        
                # Global controls
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Draw everything
        screen.fill(BLACK)
        game.draw_elements(screen)
        game.draw_ui(screen, font, small_font)
        
        if game.paused and not game.color_menu_open:
            game.draw_pause_screen(screen, font)
        elif game.game_over and not game.color_menu_open:
            game.draw_game_over(screen, font, small_font)
            
        if game.color_menu_open:
            game.draw_color_menu(screen, font, small_font)
            
        pygame.display.update()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

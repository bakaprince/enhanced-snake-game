# 🐍 Enhanced Snake Game

A modern take on the classic Nokia Snake game built with Python and Pygame, featuring customizable snake colors, enhanced graphics, and smooth gameplay.

![Snake Game Preview](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.5+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🎨 Visual Enhancements
- **Modern Graphics**: Rounded snake segments with gradient effects and highlights
- **Directional Eyes**: Snake eyes that show movement direction
- **Apple Food**: Realistic apple design with stem and shine effect
- **Grid Background**: Subtle grid lines for better visual guidance
- **Larger Display**: 800x600 resolution for enhanced gameplay

### 🌈 Customization
- **8 Color Schemes**: Choose from various snake color combinations
  - Classic Green
  - Electric Blue
  - Fire Red
  - Royal Purple
  - Sunset Orange
  - Neon Pink
  - Ocean Cyan
  - Golden Yellow

### 🎮 Gameplay Features
- **High Score Tracking**: Keeps track of your best performance
- **Pause Functionality**: Take breaks without losing progress
- **Smooth Movement**: Optimized game speed for better experience
- **Score System**: 10 points per food item collected

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- Pygame library

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/bakaprince/enhanced-snake-game.git
   cd enhanced-snake-game
   ```

2. **Install dependencies**
   ```bash
   # Using pip
   pip install pygame

   # Or using pip3
   pip3 install pygame

   # On Ubuntu/Debian
   sudo apt install python3-pygame
   ```

3. **Run the game**
   ```bash
   python3 snake_game_enhanced.py
   ```

## 🎮 How to Play

### Controls

#### Movement
- **Arrow Keys** or **WASD**: Move the snake
- **↑/W**: Move up
- **↓/S**: Move down
- **←/A**: Move left
- **→/D**: Move right

#### Game Controls
- **C**: Open color selection menu
- **P**: Pause/unpause game
- **SPACE**: Restart game (when game over)
- **ESC**: Quit game

#### Color Menu Navigation
- **↑↓**: Navigate through color options
- **ENTER**: Select color
- **C**: Cancel and close menu

### Objective
- Control the snake to eat apples and grow longer
- Avoid hitting walls or the snake's own body
- Try to achieve the highest score possible!

## 📁 Project Structure

```
enhanced-snake-game/
│
├── snake_game_enhanced.py    # Main enhanced game file
├── snake_game.py            # Original simple version
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🎯 Game Rules

1. **Movement**: The snake moves continuously in the current direction
2. **Food**: Eat red apples to grow and increase your score
3. **Growth**: Each apple makes the snake one segment longer
4. **Collision**: Game ends if you hit walls or your own body
5. **Scoring**: Each apple is worth 10 points

## 🛠️ Technical Details

### Built With
- **Python 3**: Core programming language
- **Pygame**: Graphics and game engine library

### Key Components
- `Snake` class: Handles snake movement, rendering, and collision detection
- `Food` class: Manages food placement and rendering
- `Game` class: Controls game state, scoring, and UI elements

### Performance Features
- Optimized rendering with rounded rectangles
- Efficient collision detection
- Smooth 60 FPS gameplay
- Memory-efficient sprite handling

## 🎨 Customization

### Adding New Colors
To add new snake colors, modify the `SNAKE_COLORS` dictionary in `snake_game_enhanced.py`:

```python
SNAKE_COLORS = {
    'Your Color Name': [(head_color_rgb), (body_color_rgb)],
    # Example:
    'Custom Purple': [(200, 0, 200), (150, 0, 150)]
}
```

### Adjusting Game Speed
Modify the timer value in the main game loop:
```python
pygame.time.set_timer(SCREEN_UPDATE, 120)  # Lower = faster, Higher = slower
```

## 🐛 Troubleshooting

### Common Issues

**"No module named 'pygame'"**
```bash
pip install pygame
# or
sudo apt install python3-pygame
```

**Game window doesn't appear**
- Ensure you have a display/GUI environment
- Try running with `DISPLAY=:0 python3 snake_game_enhanced.py` on Linux

**Performance warnings**
- The AVX2 warning is harmless and doesn't affect gameplay
- For better performance, compile pygame with AVX2 support

## 🤝 Contributing

Contributions are welcome! Here are some ways you can help:

1. **Report Bugs**: Open an issue describing the problem
2. **Suggest Features**: Share ideas for new game features
3. **Submit Pull Requests**: Fix bugs or add new features
4. **Improve Documentation**: Help make the README clearer

### Development Setup
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎮 Screenshots

### Classic Green Snake
The traditional Nokia-style green snake with modern graphics.

### Color Selection Menu
Interactive menu to choose from 8 different color schemes.

### Game Over Screen
Clean game over interface with score display and restart options.

## 🏆 High Scores

Challenge yourself to beat these milestones:
- 🥉 **Bronze**: 100 points
- 🥈 **Silver**: 250 points
- 🥇 **Gold**: 500 points
- 💎 **Diamond**: 1000+ points

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the troubleshooting section above
- Make sure you have the latest version of Python and Pygame

## 🙏 Acknowledgments

- Inspired by the classic Nokia Snake game
- Built with the amazing Pygame library
- Thanks to the Python community for continuous support

---

**Enjoy the game! 🐍🎮**

*Made with ❤️ and Python*

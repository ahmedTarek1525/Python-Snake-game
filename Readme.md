# 🐍 Modern Snake Arcade

A professional, modular Snake game built with Python and Pygame. This project demonstrates advanced concepts such as state management (menus), modular programming (settings separation), and persistent data storage using JSON.



## 🚀 Features

* **Multi-Level Difficulty:** Choose between **Easy**, **Medium**, and **Hard** modes. Each mode adjusts the game tick rate via the Pygame Clock.
* **Difficulty-Specific High Scores:** High scores are tracked independently for each level using a persistent JSON-based scoreboard.
* **Modular Architecture:** Game constants and configurations are decoupled into a `settings.py` file for scalability.
* **Anti-Collision Logic:** Implemented input validation to prevent 180-degree self-collisions.
* **Professional UI:** Features a main menu, a dynamic HUD (Heads-Up Display), and a Game Over state with reset capabilities.

## 🛠️ Project Structure

```text
Snake-Arcade/
├── SNAKE.py          # Main game engine, menu systems, and rendering logic.
├── settings.py       # Configuration file (colors, speeds, dimensions).
├── highscores.json   # (Auto-generated) Stores persistent records for all modes.
└── README.md         # Project documentation.
⚙️ Installation & Setup
Prerequisites
Python 3.x

Pygame Library

Quick Start
Install dependencies:

Bash

pip install pygame
Clone or download the project files into a single directory.

Launch the game:

Bash

python SNAKE.py
🎮 How to Play
Menu: Use 1, 2, or 3 to select difficulty. Use Q to quit.

Movement: Use the Arrow Keys to navigate the snake.

Objective: Eat the red food to grow and increase your score. Avoid hitting the walls or your own tail!

🧠 Technical Highlights
File I/O: Uses the json library to read/write game data, ensuring records are saved even after the application is closed.

Coordinate Math: Food and snake positions are snapped to a grid based on the SNAKE_BLOCK constant to ensure perfect collision detection.

Event Handling: Utilizes Pygame's event queue to handle keyboard inputs and window management.
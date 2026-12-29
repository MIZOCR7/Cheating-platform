# Cheating Platform

Welcome to **Cheating Platform**, a troll platformer game inspired by *Level Devil* where the land you think is safe might disappear right under your feet, and you have to survive spikes and fake floors until you finally beat the level.

## Description

I am incredibly proud to have built this entire game from scratch! Instead of relying on heavy game engines like Unity or Godot, I used **pure Python and Pygame**—I wrote my own movement, gravity, and tile collision system, and even built my own custom level editor (`editor.py`) to design and save the map to JSON.

## Things you might want to read
All the visuals (tiles, spikes, player, and traps) are drawn directly in Pygame, with a jump sound effect (`jump.mp3`) bundled into the game.
I faced some problems with tile collisions, frame rate, and a few last-minute bugs with spikes and the fake blocks while finishing the game on a tight timer, so I used AI briefly to help guide and fix those bugs—everything else, including the level design and editor, is mine :)

### Screenshots

<p align="center">
  <img width="48%" alt="Screenshot 1" src="https://github.com/user-attachments/assets/3be598c3-41fe-4ba3-a119-df84f785a60d" />
  <img width="48%" alt="Screenshot 2" src="https://github.com/user-attachments/assets/f581ca99-eac8-44ed-b5be-f0002d939609" />
</p>

## Getting Started

### Dependencies

- Python installed on your system
- Pygame library (`pygame` or `pygame-ce`)

### Installing

Windows (`.exe`): https://github.com/MIZOCR7/Cheating-platform/releases/tag/v1

### Executing program

You can play the game in one of two ways:

### Option 1: Quick Play (No Setup Required)
1. Download the standalone executable (`.exe`) from the [v1 Release page](https://github.com/MIZOCR7/Cheating-platform/releases/tag/v1).
2. Double-click the file to launch the game instantly. No Python or extra dependencies needed!

### Option 2: Run from Source Code
If you prefer to run the raw code, follow these steps in your terminal or PowerShell:

1. Clone the repository:
   ```bash
   git clone [https://github.com/MIZOCR7/Cheating-platform](https://github.com/MIZOCR7/Cheating-platform)
   cd Cheating-platform
   ```
2. Install Pygame (`pip3` if U have Mac, or `pip` if U have Windows):
   ```bash
   pip install pygame
   ```
3. Run the game directly from the code:
   ```bash
   python main.py
   ```

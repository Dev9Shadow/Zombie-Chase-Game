# 🧟 Zombie Chase Game

A simple **2D survival game** made with **Python** and **Pygame**.
You control a red square while a yellow square (the zombie) relentlessly chases you.
Survive as long as you can — the game ends as soon as the zombie touches you.

---

## 📸 Screenshot of Game

![Demo Screenshot](game.png)

---

## 🛠 Features

- **Player movement**: Move the red square with the arrow keys (↑ ↓ ← →).
- **Zombie**: The zombie moves step by step toward the player.
- **Game Over condition**: The game ends when the zombie reaches the player.

---

## 🚀 Getting Started

### 1️⃣ Requirements

Install **Python 3.x** and **pygame**:

```bash
pip install pygame
```


### 2️⃣ Run the Game

Clone the repository and run:

```bash
python main.py 
```

### 3️⃣ Controls

| Key  | Action     |
| ---- | ---------- |
| ⬅️ | Move left  |
| ➡️ | Move right |
| ⬆️ | Move up    |
| ⬇️ | Move down  |

---

## 🧩 Code Structure

* **Class_carre.py** → defines a `Carre` class (square) with position, size, color, movement, and drawing logic.
* **main.py** → main game loop, player input handling, zombie movement, and game over condition.

---

## 🎯 Objective

Avoid the zombie for as long as possible!

The game ends when the zombie catches you.

---

## 🤝 Contributing

Ideas for improvements:

* Add a timer to display how long you survived.
* Add multiple zombies or increasing difficulty.
* Add a score system and restart button.

Pull requests are welcome! 🎉

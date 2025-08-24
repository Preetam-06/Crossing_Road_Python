# 🐢 Turtle Crossing Game - Python Turtle Implementation

A fun arcade-style **Turtle Crossing Game** built with Python's Turtle graphics module.  
The player controls a turtle that must cross a busy road filled with moving cars — without getting hit!

---

## 📋 Project Overview

This game is inspired by the classic **Frogger-style crossing game**.  
The player guides a turtle from the bottom of the screen to the finish line at the top.  
Each successful crossing increases the score and makes the cars move faster.  

### 🎯 Game Objective
- Safely move the turtle to the finish line.  
- Earn **10 points** for every successful crossing.  
- Avoid getting hit by a car — or it’s **Game Over**!  

---

## 🚀 Features

- 🐢 **Player Turtle**: Moves step by step upwards with the **W** key.  
- 🚗 **Vehicles**: Randomly generated cars of different colors and speeds.  
- 🏁 **Finish Line**: Reach the top safely to score points.  
- 📊 **Scoreboard**: Tracks score in real-time (10 points per crossing).  
- ⏩ **Difficulty Increase**: Cars speed up after each successful crossing.  
- ❌ **Game Over Screen**: Displays final score and message when hit.  
- 🎮 **Simple Controls**: Intuitive, single-key gameplay.  

---

## 🛠️ Language & Libraries

- **Python 3.7+**  
- **Turtle** (built-in Python graphics library)  
- **Random** (car positions/colors)  
- **Time** (for loop pacing)  

### Dependencies
✅ No external libraries required — works with standard Python installation.

---

## 📁 Project Structure

```
Turtle_Crossing_Game/
├── src/
│   ├── main.py          # Main game loop & event handling
│   ├── vehicle.py       # Vehicle class (random car-generate & movement)
│   ├── turtle_f.py      # Player Turtle + Finish Line
│   ├── score_board.py   # Score display & Game Over screen
├── assets/              # Screenshots
│   ├── crossing01.png
│   ├── crossing02.png
│── README.md
└── requirements.txt
```

---

## 🔧 Installation & Setup

### Prerequisites
- Python 3.7 or higher  
- Turtle module (included by default with Python)

### Setup Instructions
1. **Clone the Repository**
   ```bash
   git clone https://github.com/YourUsername/Turtle_Crossing_Game.git
   cd Turtle_Crossing_Game
   ```

2. **Run the Game**
   ```bash
   python src/main.py
   ```

---

## 🎮 How to Play

1. **Start the Game** → Runs automatically when launched  
2. **Control the Turtle**  
   - Press **W** → Move up one step  
3. **Rules**  
   - Cross the road to reach the pink finish line.  
   - Cars move from right to left at increasing speeds.  
   - If turtle collides with a car → **Game Over**.  
   - Each successful crossing resets the turtle to start and increases score by **10 points**.  

---

## 🧮 Concepts Demonstrated

- ✅ **Object-Oriented Programming** – Separate classes for Turtle, Vehicles, Finish Line, and Scoreboard.  
- ✅ **Collision Detection** – Detects when the turtle hits a car.  
- ✅ **Randomization** – Cars appear at random positions and colors.  
- ✅ **Game State Management** – Handles scoring, restart logic, and game over.  
- ✅ **Event Handling** – Keyboard control (`onkeypress`) for movement.  

---

## 🐛 Troubleshooting

| Issue                     | Solution                                       |
|---------------------------|------------------------------------------------|
| Game window not opening   | Ensure Python and Turtle module are installed  |
| Turtle not moving         | Click inside the game window before pressing W |
| Cars move too fast/slow   | Adjust `time.sleep()` or `veh.speed_t` in code |

---

## 👨‍🎓 Author

**Preetam Prajapati**  
*Hobby Project – Python Turtle Game Development*  

---

## 📄 License

This project is licensed under the **MIT License**.  
You are free to use, modify, and distribute with attribution.  

---

## 📷 Screenshots

### 🟢 Start
<img src="assets/crossing01.png" width="300"/>  

### 🟢 Gameplay
<img src="assets/crossing02.png" width="300"/>  

### 🔴 Game Over
<img src="assets/crossing03.png" width="300"/>  

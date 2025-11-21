# BattleGame

A simple terminal-based battle game between **two player objects**. Each player has:

* **Health**: Starts at 100
* **Attack**: Deals **1–10 random damage**
* **Defend** *(planned)*: Possible future mechanic where defending penalizes the opponent (e.g., reflecting double damage) at a cost to the defender.

The goal of the game is straightforward:

> **Bring the opponent's health to 0**.

---

## 🚀 Current Features

* Single `battle.py` file containing the base game logic
* Two-player turn-based combat
* Randomized attack damage
* Simple terminal interactions

---

## 🛠️ Future Improvements / Expansion Ideas

### 1. **Defense Mechanism**

* Introduce a defend action
* Possible rules:

  * Reflect damage (damage × 2)
  * Defender loses some health or stamina as a cost

### 2. **Transition to a Web-Based Game**

Inspired by Pokémon-style battles:

* Player selection screen
* Attack animations
* Online/remote play

### 3. **Add Graphics**

* Basic sprites for characters
* Health bar UI
* Animation for attack/defense

### 4. **Multiple Playable Characters**

Each with:

* Unique stats
* Special attacks
* Element type (optional)

### 5. **Player Logging / User Accounts**

* Store battle history
* Track wins/losses
* Unlockable characters or achievements

---

## 📁 Project Structure

```
battlegame/
│
├── battle.py
└── README.md
```

---

## 🧪 Running the Game

Make sure you have Python installed. Then:

```
python battle.py
```

---

## 🤝 Contributing

Feel free to fork the repository, open issues, or submit pull requests with new ideas or improvements.

---

## 📌 Repository

**Repo Name:** `battlegame.git`

This is just the beginning — more features will be added as the project evolves!

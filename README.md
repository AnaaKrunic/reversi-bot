# ♟️ Reversi (Othello) – AI vs Human (Python)

A console-based implementation of the **Reversi (Othello)** board game in **Python**, featuring an intelligent computer opponent powered by the **Minimax algorithm** with **Alpha–Beta pruning** and a custom **heuristic evaluation function**.

---

## 🧠 Overview

Reversi is a two-player strategy board game played on an 8×8 grid.  
Each player alternates placing pieces (X or O) on the board, flipping the opponent’s pieces that are trapped between two of their own.  
The goal is to finish the game with the **majority of your color pieces** on the board.

This project allows you to play against an **AI opponent** that simulates possible moves, evaluates the board using a **heuristic function**, and makes optimal decisions based on **minimax search**.

---

## ⚙️ Features

- 🎮 **Human vs Computer** gameplay  
- 🧩 **Minimax algorithm** for AI move calculation  
- ⚡ **Alpha–Beta pruning** for faster decision-making  
- 🧮 **Heuristic evaluation function** based on:
  - Number of available moves (mobility)
  - Corner and edge control
  - Disk stability and parity
- 💡 **Move hints** toggleable during play
- 🕐 **Average AI move time under 3 seconds**
- 💾 **Move caching** using hash map (memoization)
- 🖥️ **Console-based board visualization**

---

## 🧩 Algorithm Highlights

### **Minimax Algorithm**
Simulates possible moves recursively to find the optimal strategy, assuming the opponent also plays optimally.

### **Alpha–Beta Pruning**
Skips unnecessary branches in the search tree, significantly improving performance and allowing deeper lookahead.

### **Heuristic Evaluation**
The AI scores each board position based on several weighted factors:
- **Corners (high value)**  
- **Edges and near-corner risks**  
- **Piece count and stability**  
- **Available mobility**

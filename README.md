<div align="center">

<!-- Animated Capsule Render Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:58a6ff&height=200&section=header&text=HANGMAN%20PRO&fontSize=52&fontColor=f0f6fc&animation=fadeIn&fontAlignY=38&desc=CodeAlpha%20Internship%20Task%2001%20%E2%80%A2%20CLI%20%26%20Desktop%20Edition&descAlignY=58&descSize=16" width="100%" />

<!-- Animated Typing SVG -->
<a href="https://github.com/0XRC-1973/CodeAlpha_Hangman">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=3000&pause=1000&color=58A6FF&center=true&vCenter=true&width=650&lines=Multi-Level+Word+Guessing+Engine+%E2%9A%A1;Dark-Mode+Tkinter+Desktop+App+%2B+Standalone+.EXE;Zero-Repeat+Word+Pool+%26+Built-in+Audio+SFX+%F0%9F%94%8A;Built+with+100%25+Standard+Python+Libraries+%F0%9F%90%8D" alt="Typing SVG" />
</a>

<br/>

<!-- Tech & Repo Badges -->
![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter%20Dark%20UI-58a6ff?style=for-the-badge&logo=windows&logoColor=white)
![PyInstaller](https://img.shields.io/badge/Build-Standalone%20.EXE-3fb950?style=for-the-badge&logo=files&logoColor=white)
![CodeAlpha](https://img.shields.io/badge/Internship-CodeAlpha%20Task%2001-bc8cff?style=for-the-badge)

</div>

---

## 🚀 Overview

**Hangman Pro** is a dual-mode implementation of the classic word-guessing game developed for **CodeAlpha Python Programming Internship (Task 1)**. It includes both the core **Console/CLI version** (`hangman.py`) adhering strictly to the task scope and an upgraded **Standalone Desktop GUI App** (`hangman_gui.pyw` / `hangman_gui.exe`) with a splash loading screen, multi-level difficulty pools, smart hints, and synthesized audio feedback.

---

## ✨ Key Features

| Module | Highlights |
| :--- | :--- |
| 🖥️ **Dual Execution Modes** | Includes both `hangman.py` (Terminal CLI) and `hangman_gui.pyw` (Windowed Desktop App). |
| ⚡ **Animated Splash Screen** | Custom progress bar loader before launching the main dark-mode interface. |
| 🎯 **3 Difficulty Levels** | **Easy** (6 lives), **Medium** (6 lives), and **Hard** (5 lives) with curated tech vocabulary. |
| 🔁 **Zero-Repeat Engine** | Shuffled word pool ensures no word repeats until the entire level cycle is completed. |
| 💡 **Smart Hint System** | Reveals contextual clues at the cost of `1 Life` with low-life protection guards. |
| 🔊 **Non-Blocking Audio SFX** | Built-in `winsound` frequency synthesis running on background threads + **Mute/Unmute** toggle. |
| 🏆 **Score & Streak Tracker** | Live score counter, session high-score memory, and consecutive win-streak bonuses. |
| ⌨️ **Dual Input Support** | Play seamlessly using either the on-screen clickable keyboard or physical keyboard keys. |

---

## 🏗️ Project Architecture

```text
CodeAlpha_Hangman/
├── hangman.py              # Core CLI console version (Task 1 baseline)
├── hangman_gui.pyw         # Dark-mode Tkinter GUI app (windowed, no console)
├── dist/
│   └── hangman_gui.exe     # Standalone Windows executable (PyInstaller build)
└── README.md               # Project documentation
# Python Learning Workspace 🐍

A collection of Python practice exercises, projects, and utility scripts for learning Python fundamentals.

## 📁 Project Structure

```
python/
├── New folder/
│   └── Project.py             # Rock, Paper, Scissors game
└── .github/
    └── copilot-instructions.md # AI agent guidelines
```

## 🎯 Contents

### Practice Exercises (`New folder/practice.py`)
A comprehensive collection of Python exercises covering:
- **Tuples**: Accessing, reversing, swapping without temporary variables
- **Lists**: Custom length calculation, finding min/max values, sorting
- **Loops**: Sum calculations, iteration patterns
- **Conditionals**: Grade checking, calculator operations, age comparisons
- **User Input**: Interactive programs with validation

**Usage Pattern:**
```python
# Exercises are numbered and commented out
##1. WAP to access tuple value in reverse order.
# Uncomment the exercise you want to run
t1 = (100, "Tarun")
t2 = (102, "Harish", 26)
t1, t2 = t2, t1
```

### Rock, Paper, Scissors Game (`New folder/Project.py`)
A fully-featured interactive game with:
- 🎮 Object-oriented design with `RockPaperScissors` class
- 📊 Score tracking across multiple rounds
- ⏱️ Animated countdown using `time.sleep()`
- 🎯 Input validation and error handling
- 🏁 Final game statistics and winner declaration

**How to Play:**
```bash
python "New folder\Project.py"
```

### System Utilities (`shutdown.py`)
⚠️ **WARNING**: Immediate system shutdown script for Windows

```python
import os
os.system("shutdown /s /t 0")  # Shuts down immediately
```

**Safe Testing:**
```python
# Add delay for safety testing (60 seconds)
os.system("shutdown /s /t 60")
# Cancel with: shutdown /a
```

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed
- Windows OS (for `shutdown.py`)

### Running the Code

**Practice Exercises:**
```powershell
python "New folder\practice.py"
```

**Rock, Paper, Scissors Game:**
```powershell
python "New folder\Project.py"
```

**Individual Exercise Testing:**
1. Open `practice.py`
2. Uncomment the specific exercise block
3. Run the file
4. Re-comment when done

## 📚 Learning Topics Covered

### Data Structures
- Tuples (immutable sequences)
- Lists (mutable sequences)
- String manipulation

### Control Flow
- `if/elif/else` conditionals
- `for` loops with `range()`
- `while` loops

### Built-in Functions
- `input()` for user interaction
- `print()` with f-strings
- `len()`, `sum()`, `sort()`
- `reversed()` for sequences

### Object-Oriented Programming
- Class definition (`RockPaperScissors`)
- Instance methods and attributes
- Constructor (`__init__`)
- Encapsulation of game logic

### Standard Library Usage
- `random` module for game mechanics
- `time` module for delays/animations
- `os` module for system operations

## 💡 Code Conventions

- **Descriptive variable names**: `user_score`, `computer_choice`
- **Commented exercises**: Numbered format `##1.`, `##2.`, etc.
- **Interactive programs**: Heavy use of `input()` prompts
- **Windows-specific**: System commands use Windows syntax

## 🎓 Learning Approach

This workspace follows a **progressive learning model**:
1. Simple exercises start commented out
2. Uncomment and run to test understanding
3. Keep previous exercises commented for reference
4. Build up to complete projects like the game

## ⚠️ Safety Notes

- **`shutdown.py`**: Test only in safe environments (VM recommended)
- **System commands**: Understand before executing
- **User input**: Examples assume valid input for learning purposes

## 🤖 AI Agent Support

This repository includes `.github/copilot-instructions.md` to guide AI coding assistants in:
- Maintaining the exercise format
- Preserving learning progression
- Following project conventions
- Providing beginner-friendly explanations

## 📖 Resources

Topics covered align with Python fundamentals:
- Variables and data types
- Operators (arithmetic, comparison, logical)
- Control structures
- Functions and methods
- Basic OOP concepts

## 🔧 Future Enhancements

Potential additions:
- More complex data structure exercises (dictionaries, sets)
- File I/O operations
- Exception handling patterns
- Additional game projects
- Unit tests for practice exercises

## 📝 License

This is a personal learning workspace. Feel free to use for educational purposes.

---

**Happy Coding! 🎉**

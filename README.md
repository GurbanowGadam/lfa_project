# Automata Project

This project implements and simulates different types of automata: Deterministic Finite Automata (DFA), Non-deterministic Finite Automata (NFA), and Lambda-NFA (LNFA).

## How to Run

To run a specific automaton mode, use the `main.py` script with the desired mode as an argument:

- **DFA Mode:**
  ```bash
  python main.py dfa
  ```

- **NFA Mode:**
  ```bash
  python main.py nfa
  ```

- **LNFA Mode:**
  ```bash
  python main.py lnfa
  ```

Each mode expects an `input.txt` file in its respective `data` subdirectory (e.g., `data/dfa/input.txt`) and will write its output to `output.txt` in the same directory (e.g., `data/dfa/output.txt`).
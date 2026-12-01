# AI for Airport Operations – Constraint Satisfaction and A*

Two-part project for the **Heuristics and Optimization** course at Universidad Carlos III de Madrid, applying artificial intelligence techniques to airport operations.

## Part 1 – Aircraft maintenance scheduling (CSP)

Models the scheduling of aircraft maintenance as a **constraint satisfaction problem** with the `python-constraint` library: variables, domains and constraints are generated from an input file, and the solver returns a valid schedule.

- `Parte-1/CSPMaintenance.py` – builds and solves the CSP
- `Parte-1/avion.py` – aircraft model
- `Parte-1/input.txt` – sample input

## Part 2 – Aircraft taxiing route planning (A*)

Plans aircraft taxiing routes on an airport map with **A\* search** and admissible heuristics.

- `Parte-2/ASTARRodaje.py` – A* implementation
- `Parte-2/ASTAR-calls.sh` – example runs

## How to run

Requires Python 3 and `python-constraint` (`pip install python-constraint`). Part 1 reads its input from `Parte-1/input.txt`; `Parte-2/ASTAR-calls.sh` contains example runs of the A* search.

## Author

Adriana Alonso Casado – Universidad Carlos III de Madrid.

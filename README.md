# Tic-Tac-Toe-AI

A modern PyQt6 Tic-Tac-Toe app where you play locally against the CPU (Level 1–5).

## Installation

`pip install -r requirements.txt`

## Running

`python main.py`

## How to play

- Pick a CPU level (1 = easiest, 5 = hardest) and play as **X**.
- Use **Reset** to start a new match.

## Logging

- Logs are written to `logs/app.log` (rotating, up to ~5MB total).
- Set `GLUON_LOG_LEVEL` to `DEBUG`, `INFO`, `WARNING`, etc. to control console verbosity.

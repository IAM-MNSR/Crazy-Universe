# Crazy-Universe

A lightweight Python space simulator/emulator for experimenting with gravitational motion between space objects.

## What it does

- Simulates multiple bodies in 2D using Newtonian gravity.
- Ships with a default mini-system (`Sun`, `Earth`, `Mars`).
- Prints time-step snapshots of each body's position and velocity.

## Run it

```bash
python3 space_simulator.py --steps 5 --dt 86400
```

### Options

- `--steps`: Number of simulation steps (default: `10`)
- `--dt`: Step size in seconds (default: `86400`, one day)

## Example

```text
Initial state:
Sun      pos=( 0.000e+00,  0.000e+00) m vel=( 0.000e+00,  0.000e+00) m/s
Earth    pos=( 1.496e+11,  0.000e+00) m vel=( 0.000e+00,  2.978e+04) m/s
Mars     pos=( 2.279e+11,  0.000e+00) m vel=( 0.000e+00,  2.408e+04) m/s
```

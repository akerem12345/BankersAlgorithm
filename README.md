# Banker's Algorithm

**METU NCC — CNG 334 Introduction to Operating Systems**

A Python implementation of Dijkstra's Banker's Algorithm for deadlock avoidance. Given a set of processes and resources, the program determines whether the system is in a safe state and outputs a valid safe execution sequence if one exists.

---

## What is the Banker's Algorithm?

The Banker's Algorithm simulates a bank that never allocates cash in a way that could prevent all customers from eventually getting their maximum requested funds. Applied to operating systems, it prevents deadlock by only granting resource requests when it can guarantee that all processes will eventually finish.

At its core, the algorithm checks:
- What resources are currently **allocated** to each process
- What each process still **needs** at most
- What resources are currently **available**
- Whether a **safe sequence** exists — an order in which all processes can run to completion

---

## Features

- Validates all inputs (correct number of resources per process)
- Calculates available resources automatically from totals and allocations
- Prints a formatted table showing Allocated / Maximum / Needed / Available per process
- Steps through the algorithm iteration by iteration, printing each decision
- Detects unsafe states (deadlock risk) and reports which processes are stuck
- Shows an updated state table after each process completes

---

## Requirements

- Python 3.7+
- NumPy

Install NumPy if needed:
```
pip install numpy
```

---

## How to Use

Run the script and follow the prompts:

```
python bankersalgorithm.py
```

**Step 1 — Number of resource types**
Enter a single integer for how many distinct resource types exist.
```
How many different resources do you want?: 3
```

**Step 2 — Total units per resource**
For each resource, enter its total capacity in the system.
```
Total value for R0?: 10
Total value for R1?: 4
Total value for R2?: 6
```

**Step 3 — Number of processes**
Enter a single integer for how many processes to simulate.
```
How many processes do you want?: 5
```

**Step 4 — Maximum values per process**
For each process, enter its maximum possible resource demand — one integer per resource type, separated by spaces.
```
Values for P0 maximum values: 7 5 3
```

**Step 5 — Allocated values per process**
For each process, enter how many resources are currently allocated to it.
```
Values for P0 allocated values: 0 1 0
```

Repeat steps 4 and 5 for each process.

---

## Example

Using the classic Banker's Algorithm example from textbooks (5 processes, 3 resource types):

```
How many different resources do you want?: 3
Total value for R0?: 10
Total value for R1?: 5
Total value for R2?: 7
How many processes do you want?: 5

Values for P0 maximum values: 7 5 3
Values for P0 allocated values: 0 1 0

Values for P1 maximum values: 3 2 2
Values for P1 allocated values: 2 0 0

Values for P2 maximum values: 9 0 2
Values for P2 allocated values: 3 0 2

Values for P3 maximum values: 2 2 2
Values for P3 allocated values: 2 1 1

Values for P4 maximum values: 4 3 3
Values for P4 allocated values: 0 0 2
```

Expected output:
```
Safe sequence: P1 -> P3 -> P4 -> P0 -> P2
```

---

## Output

The program produces three sections of output:

**Initial State** — a table showing the starting allocation, maximum, needed, and available values for all processes.

**Step-by-step execution** — for each iteration, the program prints which process is being checked, whether it can run given current available resources, and the updated available vector after it finishes.

**Final result** — either a valid safe sequence or an unsafe state warning listing which processes could not complete.

---

## Notes

- If a process cannot run in the current step, it is returned to the back of the queue and retried later.
- If no safe sequence exists, the program detects the cycle and reports an unsafe state rather than looping indefinitely.
- The `print_table()` function & `README.md` was developed with the assistance of AI tools. All remaining code is written by me.

---

## Academic Integrity

This project was written for personal learning purposes — to reinforce understanding of resource allocation and deadlock avoidance while practicing Python. It is not intended for submission as coursework.
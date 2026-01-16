# Cheapest Flights Within K Stops - Console Application

This project is a console-based application that solves the "Cheapest Flights Within K Stops" problem (LeetCode 787). It reads input from a JSON file, calculates the cheapest price using a modified Dijkstra/Bellman-Ford algorithm, and displays the result.

## Prerequisites

- Python 3.x
- (Optional) Visual Studio with Python development workload

## Project Structure

```
CheapestFlightsSolution/
│
├── CheapestFlights.sln           # Visual Studio Solution File
├── README.md                     # This file
├── Report.docx                   # Project Report (Generated)
│
└── CheapestFlights/              # Main Project Directory
    ├── CheapestFlights.pyproj    # VS Project File
    ├── main.py                   # Application Entry Point
    ├── flight_solver.py          # Core Logic (Solution Class)
    ├── input.json                # Input Data
    ├── __init__.py
    │
    └── tests/                    # Unit Tests
        ├── __init__.py
        └── test_solver.py
```

## How to Run

### Using Command Line

1. Navigate to the project directory:
   ```bash
   cd CheapestFlightsSolution/CheapestFlights
   ```

2. Run the application:
   ```bash
   python main.py
   ```
   By default, it reads `input.json` from the same directory. You can specify a different file:
   ```bash
   python main.py /path/to/your/input.json
   ```

### Using Visual Studio

1. Open `CheapestFlights.sln`.
2. Set `CheapestFlights` as the Startup Project.
3. Press **F5** or click **Start** to run.

## Input Format (`input.json`)

The input must be a valid JSON file with the following structure:
```json
{
    "n": 4,              // Total number of cities
    "flights": [         // List of flights [from, to, price]
        [0, 1, 100],
        [1, 2, 100],
        [2, 0, 100],
        [1, 3, 600],
        [2, 3, 200]
    ],
    "src": 0,            // Source city index
    "dst": 3,            // Destination city index
    "k": 1               // Maximum allowed stops
}
```

## Running Tests

To run the unit tests, execute the following command from the root or solution folder:

```bash
python -m unittest discover -s CheapestFlights/tests -t CheapestFlights
```
or from within the `CheapestFlights` directory:
```bash
python -m unittest discover -s tests
```

## Solution Approach

The solution utilizes a variation of the **Bellman-Ford algorithm** (or BFS with state tracking) tracking the minimum cost to reach each node within `i` stops. It iterates `k + 1` times to ensure we consider at most `k` stops (which equals `k + 1` edges).

## Known Issues

### Visual Studio Debugger Crash with Python 3.14
If you are using **Python 3.14 (Alpha/Beta)**, you may encounter an `AttributeError: '_MainThread' object has no attribute '_handle'` from `debugpy` when the program exits.
- **Cause**: Incompatibility between the pre-release Python 3.14 threading internals and the current Visual Studio debugger.
- **Solution**: 
  - Use a stable version of Python (e.g., 3.11, 3.12).
  - Or, run the application without debugging (Ctrl+F5).
  - This error does not affect the correctness of the algorithm, only the debugger's shutdown process.

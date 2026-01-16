import json
import os
import sys
from flight_solver import Solution

def main():
    print("--------------------------------------------------")
    print("   Cheapest Flights Within K Stops - Console App")
    print("--------------------------------------------------")

    # Determine the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "input.json")
    
    # Allow passing file path as argument
    if len(sys.argv) > 1:
        input_file = sys.argv[1]

    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        return

    try:
        with open(input_file, 'r') as f:
            data = json.load(f)
            
        # Validate input
        required_keys = ["n", "flights", "src", "dst", "k"]
        for key in required_keys:
            if key not in data:
                print(f"Error: Missing key '{key}' in input JSON.")
                return

        n = data["n"]
        flights = data["flights"]
        src = data["src"]
        dst = data["dst"]
        k = data["k"]

        print(f"Input Loaded from {input_file}:")
        print(f"  Cities (n) : {n}")
        print(f"  Source     : {src}")
        print(f"  Dest       : {dst}")
        print(f"  Max Stops  : {k}")
        print(f"  Flights    : {flights}")
        print("--------------------------------------------------")
        print("Calculating...")
        
        solver = Solution()
        result = solver.findCheapestPrice(n, flights, src, dst, k)
        
        print("--------------------------------------------------")
        print(f"Result: The Cheapest Price is: {result}")
        print("--------------------------------------------------")

    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from '{input_file}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()

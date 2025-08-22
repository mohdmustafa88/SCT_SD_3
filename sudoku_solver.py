import time

class SudokuSolver:
    def __init__(self):
        self.size = 9
        self.box_size = 3
    
    def is_valid(self, grid, row, col, num):
        for j in range(self.size):
            if grid[row][j] == num:
                return False
        
        for i in range(self.size):
            if grid[i][col] == num:
                return False
        
        start_row = (row // self.box_size) * self.box_size
        start_col = (col // self.box_size) * self.box_size
        
        for i in range(start_row, start_row + self.box_size):
            for j in range(start_col, start_col + self.box_size):
                if grid[i][j] == num:
                    return False
        
        return True
    
    def find_empty_cell(self, grid):
        for i in range(self.size):
            for j in range(self.size):
                if grid[i][j] == 0:
                    return i, j
        return None
    
    def solve(self, grid):
        empty_cell = self.find_empty_cell(grid)
        if not empty_cell:
            return True
        
        row, col = empty_cell
        
        for num in range(1, 10):
            if self.is_valid(grid, row, col, num):
                grid[row][col] = num
                
                if self.solve(grid):
                    return True
                
                grid[row][col] = 0
        
        return False
    
    def print_grid(self, grid):
        for i in range(self.size):
            if i % 3 == 0 and i != 0:
                print("- - - - - - - - - - - -")
            
            for j in range(self.size):
                if j % 3 == 0 and j != 0:
                    print(" | ", end="")
                
                if j == 8:
                    print(grid[i][j])
                else:
                    print(str(grid[i][j]) + " ", end="")
    
    def solve_puzzle(self, puzzle):
        print("Original Puzzle:")
        self.print_grid(puzzle)
        print("\n" + "="*30 + "\n")
        print("Solving...")
        
        grid = [row[:] for row in puzzle]
        
        if self.solve(grid):
            time.sleep(2)
            print("✅ PUZZLE SOLVED SUCCESSFULLY!")
            print("Solution:")
            self.print_grid(grid)
            print("\n" + "="*30)
            return grid
        else:
            time.sleep(2)
            print("❌ NO SOLUTION EXISTS!")
            print("This puzzle cannot be solved - it may have:")
            print("• Invalid initial setup")
            print("• Multiple solutions")
            print("• No valid solution")
            print("\nPartial attempt:")
            self.print_grid(grid)
            print("\n" + "="*30)
            return None

def input_puzzle():
    print("Enter your Sudoku puzzle (use 0 for empty cells):")
    print("Enter each row with spaces between numbers (e.g., '5 3 0 0 7 0 0 0 0')")
    
    puzzle = []
    for i in range(9):
        while True:
            try:
                row_input = input(f"Row {i+1}: ").strip()
                row = [int(x) for x in row_input.split()]
                if len(row) != 9 or not all(0 <= x <= 9 for x in row):
                    print("Please enter exactly 9 numbers (0-9)")
                    continue
                puzzle.append(row)
                break
            except ValueError:
                print("Please enter only numbers separated by spaces")
    
    return puzzle

def main():
    solver = SudokuSolver()
    
    print("Sudoku Solver")
    print("=============")
    print("1. Solve example puzzle")
    print("2. Input your own puzzle")
    
    choice = input("Choose option (1 or 2): ").strip()
    
    if choice == "2":
        puzzle = input_puzzle()
        solver.solve_puzzle(puzzle)
    else:
        print("\nSolving example puzzle...")
        puzzle = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        
        solver.solve_puzzle(puzzle)

if __name__ == "__main__":
    main()
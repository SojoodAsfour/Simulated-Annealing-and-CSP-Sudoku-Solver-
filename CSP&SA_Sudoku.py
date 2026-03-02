#Sojood Asfour - 1230298 sec1
#Shahd Manasra - 1230308 sec1
import math
import random
import copy
import time
import matplotlib.pyplot as plt

# This function returns the settings for Sudoku puzzle generation based on the grid size and difficulty level.
def get_difficulty_settings(size):
    if size == 9:
        return {
            'easy': {'clues': (35, 40), 'symmetric': True},
            'medium': {'clues': (28, 35), 'symmetric': True},
            'hard': {'clues': (22, 27), 'symmetric': False}
        }
    elif size == 16:
        return {
            'easy': {'clues': (100, 112), 'symmetric': True},
            'medium': {'clues': (78, 98), 'symmetric': True},
            'hard': {'clues': (62, 76), 'symmetric': False}
        }

# This function generates a complete Sudoku grid of the given size.
def generate_grid(size):
    squere = int(size ** 0.5)
    grid = [[0 for _ in range(size)] for _ in range(size)]
    for r in range(0, size, squere):
        fill_random(grid, r, r, size, squere)
    solve_grid(grid, size, squere)
    return grid

# This function fills a subgrid randomly with numbers 1 to size.
def fill_random(grid, row, col, size, squere):
    nums = list(range(1, size + 1))
    random.shuffle(nums)
    index = 0
    for i in range(squere):
        for j in range(squere):
            grid[row + i][col + j] = nums[index]
            index += 1

# This recursive function solves the Sudoku grid using backtracking.
def solve_grid(grid, size, squere):
    empty = find_empty(grid, size)
    if not empty:
        return True
    r, c = empty
    nums = list(range(1, size + 1))
    random.shuffle(nums)
    for num in nums:
        if is_valid(grid, num, r, c, size, squere):
            grid[r][c] = num
            if solve_grid(grid, size, squere):
                return True
            grid[r][c] = 0
    return False

# This function checks if placing a number at a specific position is valid according to Sudoku rules.
def is_valid(grid, num, row, col, size, squere):
    if num in grid[row]:
        return False
    if num in [grid[i][col] for i in range(size)]:
        return False
    squere_r = (row // squere) * squere
    squere_c = (col // squere) * squere
    for i in range(squere_r, squere_r + squere):
        for j in range(squere_c, squere_c + squere):
            if grid[i][j] == num:
                return False
    return True

# This function finds the next empty cell in the grid.
def find_empty(grid, size):
    for i in range(size):
        for j in range(size):
            if grid[i][j] == 0:
                return (i, j)
    return None

# This function removes numbers from the completed Sudoku grid to create a puzzle with the desired difficulty.
def remove_numbers(grid, difficulty, size):
    settings = get_difficulty_settings(size)[difficulty]
    min_clues, max_clues = settings["clues"]
    target_clues = random.randint(min_clues, max_clues)
    total_cells = size * size
    cells_to_remove = total_cells - target_clues
    symmetric = settings["symmetric"]
    puzzle = copy.deepcopy(grid)
    positions = [(i, j) for i in range(size) for j in range(size)]
    random.shuffle(positions)
    removed = 0
    attempts = 0
    max_attempts = cells_to_remove * 5
    while removed < cells_to_remove and attempts < max_attempts:
        if not positions:
            break
        r, c = positions.pop()
        if puzzle[r][c] == 0:
            continue
        puzzle[r][c] = 0
        removed += 1
        if symmetric and removed < cells_to_remove:
            r2 = size - 1 - r
            c2 = size - 1 - c
            if puzzle[r2][c2] != 0:
                puzzle[r2][c2] = 0
                removed += 1
        attempts += 1
    return puzzle

# ==================== PLOTTING FUNCTIONS ====================
# These functions visualize the performance and metrics of different algorithms (Simulated Annealing and CSP variants)
# using matplotlib. They include line plots for temperature and violations, bar charts for nodes/backtracks and time,
# pie charts for success rate, and a comprehensive dashboard combining all metrics.

def plot_sa_temperature(sa_result, save=False):
    # Plot the evolution of temperature during the Simulated Annealing process
    temps = sa_result.get('temperatures', [])
    if not temps:
        print("No temperature data to plot")
        return
    
    iterations = list(range(1, len(temps) + 1))
    plt.figure(figsize=(10, 5))
    plt.plot(iterations, temps, color='orangered', linewidth=2)
    plt.title("Simulated Annealing: Temperature Evolution", fontsize=14, fontweight='bold')
    plt.xlabel("Iteration", fontsize=12)
    plt.ylabel("Temperature", fontsize=12)
    plt.yscale('log')  # Log scale for better visibility of exponential decay
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()  # Display the plot

def plot_sa_violations(sa_result, save=False):
    """Plot the number of constraint violations over time during SA, if tracked"""
    violations = sa_result.get('violation_history', [])
    if not violations:
        return
    
    plt.figure(figsize=(10, 5))
    plt.plot(violations, color='crimson', linewidth=2)
    plt.title("SA: Violations Over Time", fontsize=14, fontweight='bold')
    plt.xlabel("Iteration", fontsize=12)
    plt.ylabel("Violations", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    plt.show()

def plot_csp_stats(csp_result, title="CSP Statistics", save=False):
    """Plot nodes explored and backtracks for a CSP algorithm"""
    nodes = csp_result.get('nodes_explored', 0)
    backtracks = csp_result.get('backtracks', 0)
    
    plt.figure(figsize=(8, 5))
    bars = plt.bar(['Nodes Explored', 'Backtracks'], [nodes, backtracks], 
                   color=['#3498db', '#e74c3c'], edgecolor='black', linewidth=1.5)
    plt.title(f"{title}", fontsize=14, fontweight='bold')
    plt.ylabel("Count", fontsize=12)
    plt.grid(axis='y', alpha=0.3)
    
    # Add value labels above each bar
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height):,}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    plt.show()

def plot_algorithm_comparison(results, save=False):
    """Compare execution times and success/failure of multiple algorithms"""
    algorithms = list(results.keys())
    times = [results[alg]['time'] for alg in algorithms]
    successes = [results[alg]['success'] for alg in algorithms]
    
    # Color bars based on success status: green for success, red for failure
    colors = ['#2ecc71' if s else '#e74c3c' for s in successes]
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(algorithms, times, color=colors, edgecolor='black', linewidth=1.5)
    plt.title("Algorithm Performance Comparison", fontsize=14, fontweight='bold')
    plt.ylabel("Time (seconds)", fontsize=12)
    plt.xlabel("Algorithm", fontsize=12)
    plt.grid(axis='y', alpha=0.3)
    
    # Add labels showing time and success/failure
    for bar, time_val, success in zip(bars, times, successes):
        label = f'{time_val:.4f}s\n{"✅" if success else "❌"}'
        plt.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                label, ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.show()

def plot_all_metrics(sa_result, mrv_result, lcv_result, results, save=False):
    """Comprehensive dashboard combining all metrics:
       - SA temperature evolution
       - CSP MRV & LCV nodes/backtracks
       - Execution time comparison
       - Success rate pie chart
       - Summary table with time and success for each algorithm
    """
    fig = plt.figure(figsize=(16, 10))
    
    # 1. SA Temperature Evolution
    ax1 = plt.subplot(2, 3, 1)
    temps = sa_result.get('temperatures', [])
    if temps:
        ax1.plot(temps, color='orangered', linewidth=2)
        ax1.set_title("SA Temperature", fontweight='bold')
        ax1.set_yscale('log')
        ax1.set_xlabel("Iteration")
        ax1.set_ylabel("Temperature")
        ax1.grid(True, alpha=0.3)
    
    # 2. CSP MRV Stats (nodes explored and backtracks)
    ax2 = plt.subplot(2, 3, 2)
    mrv_nodes = mrv_result.get('nodes_explored', 0)
    mrv_backs = mrv_result.get('backtracks', 0)
    ax2.bar(['Nodes', 'Backtracks'], [mrv_nodes, mrv_backs], color=['#3498db', '#e74c3c'])
    ax2.set_title("CSP-MRV Statistics", fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    # 3. CSP LCV Stats (nodes explored and backtracks)
    ax3 = plt.subplot(2, 3, 3)
    lcv_nodes = lcv_result.get('nodes_explored', 0)
    lcv_backs = lcv_result.get('backtracks', 0)
    ax3.bar(['Nodes', 'Backtracks'], [lcv_nodes, lcv_backs], color=['#9b59b6', '#f39c12'])
    ax3.set_title("CSP-LCV Statistics", fontweight='bold')
    ax3.grid(axis='y', alpha=0.3)
    
    # 4. Execution Time Comparison for all algorithms
    ax4 = plt.subplot(2, 3, 4)
    algorithms = list(results.keys())
    times = [results[alg]['time'] for alg in algorithms]
    successes = [results[alg]['success'] for alg in algorithms]
    colors = ['#2ecc71' if s else '#e74c3c' for s in successes]
    ax4.bar(algorithms, times, color=colors)
    ax4.set_title("Execution Time", fontweight='bold')
    ax4.set_ylabel("Time (s)")
    ax4.grid(axis='y', alpha=0.3)
    
    # 5. Success Rate Pie Chart
    ax5 = plt.subplot(2, 3, 5)
    success_count = sum(successes)
    fail_count = len(successes) - success_count
    ax5.pie([success_count, fail_count], labels=['Success', 'Failed'], 
            colors=['#2ecc71', '#e74c3c'], autopct='%1.0f%%', startangle=90)
    ax5.set_title("✅ Success Rate", fontweight='bold')
    
    # 6. Summary Table for all algorithms
    ax6 = plt.subplot(2, 3, 6)
    ax6.axis('off')
    summary = [
        ['Algorithm', 'Time (s)', 'Status'],
        ['SA', f"{results['SA']['time']:.4f}", '✅' if results['SA']['success'] else '❌'],
        ['MRV', f"{results['MRV']['time']:.4f}", '✅' if results['MRV']['success'] else '❌'],
        ['LCV', f"{results['LCV']['time']:.4f}", '✅' if results['LCV']['success'] else '❌']
    ]
    table = ax6.table(cellText=summary, cellLoc='center', loc='center',
                      colWidths=[0.3, 0.3, 0.2])
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)
    ax6.set_title("📋 Summary", fontweight='bold', pad=20)
    
    plt.tight_layout()
    if save:
        plt.savefig('full_dashboard.png', dpi=150)
        print("Saved: full_dashboard.png")
    plt.show()

# ==================== [CSP and SA code] ====================

# ==================== CSP BACKTRACKING FUNCTIONS ====================
# These functions implement CSP (Constraint Satisfaction Problem) solving for Sudoku using backtracking.
# They include support for MRV (Minimum Remaining Values) and LCV (Least Constraining Value) heuristics,
# domain management, and statistics tracking (nodes explored and backtracks).

def print_grid(grid):
    size = len(grid)
    squere = int(size ** 0.5)
    line_sep = "+" + "+".join(["-" * (2 * squere + 1)] * squere) + "+"
    for i in range(size):
        if i % squere == 0:
            print(line_sep)
        row_str = ""
        for j in range(size):
            if j % squere == 0:
                row_str += "| "
            row_str += val_to_display(grid[i][j]) + " "
        row_str += "|"
        print(row_str)
    print(line_sep)

def char_to_val(char):
    if char.isdigit():
        return int(char)
    else:
        return ord(char.upper()) - ord('A') + 10

def val_to_display(val):
    if val == 0:
        return ' '
    elif val <= 9:
        return str(val)
    else:
        return chr(ord('A') + val - 10)

def get_domain(grid, row, col, size, square):
    if grid[row][col] != 0:
        return set()
    if domains[row][col] is not None:
        return domains[row][col]
    domain = set(range(1, size + 1))
    for c in range(size):
        v = grid[row][c]
        if v != 0:
            domain.discard(v)
    for r in range(size):
        v = grid[r][col]
        if v != 0:
            domain.discard(v)
    br = (row // square) * square
    bc = (col // square) * square
    for i in range(br, br + square):
        for j in range(bc, bc + square):
            v = grid[i][j]
            if v != 0:
                domain.discard(v)
    domains[row][col] = domain
    return domain

def invalidate_domains(row, col, size, square):
    changes = []
    for c in range(size):
        old = domains[row][c]
        if old is not None:
            changes.append((row, c, old))
        domains[row][c] = None
    for r in range(size):
        old = domains[r][col]
        if old is not None:
            if r != row:
                changes.append((r, col, old))
        domains[r][col] = None
    br = (row // square) * square
    bc = (col // square) * square
    for i in range(br, br + square):
        for j in range(bc, bc + square):
            if i == row or j == col:
                continue
            old = domains[i][j]
            if old is not None:
                changes.append((i, j, old))
            domains[i][j] = None
    return changes

def restore_domains(changes):
    for (i, j, old_domain) in changes:
        domains[i][j] = old_domain

def select_unassigned_variable_mrv(grid, size, square):
    min_values = size + 1
    best_cell = None
    for i in range(size):
        for j in range(size):
            if grid[i][j] == 0:
                dom = get_domain(grid, i, j, size, square)
                d = len(dom)
                if d == 0:
                    return (-1, -1)
                if d < min_values:
                    min_values = d
                    best_cell = (i, j)
    return best_cell

def select_unassigned_variable_basic(grid, size, square):
    for i in range(size):
        for j in range(size):
            if grid[i][j] == 0:
                dom = get_domain(grid, i, j, size, square)
                if len(dom) == 0:
                    return (-1, -1)
    for i in range(size):
        for j in range(size):
            if grid[i][j] == 0:
                return (i, j)
    return None

def is_consistent(grid, row, col, value, size, square):
    if value in grid[row]:
        return False
    for r in range(size):
        if grid[r][col] == value:
            return False
    box_r = (row // square) * square
    box_c = (col // square) * square
    for i in range(box_r, box_r + square):
        for j in range(box_c, box_c + square):
            if grid[i][j] == value:
                return False
    return True

def recursive_backtracking(grid, size, square, use_mrv, use_lcv, stats):
    stats['nodes'] += 1
    if use_mrv:
        cell = select_unassigned_variable_mrv(grid, size, square)
    else:
        cell = select_unassigned_variable_basic(grid, size, square)
    if cell == (-1, -1):
        return False
    if cell is None:
        return True
    row, col = cell
    values = list(get_domain(grid, row, col, size, square))
    if not values:
        return False
    for v in values:
        if is_consistent(grid, row, col, v, size, square):
            grid[row][col] = v
            self_old = domains[row][col]
            changes = invalidate_domains(row, col, size, square)
            if self_old is not None:
                changes.append((row, col, self_old))
            domains[row][col] = None
            if recursive_backtracking(grid, size, square, use_mrv, use_lcv, stats):
                return True
            grid[row][col] = 0
            restore_domains(changes)
            stats['backtracks'] += 1
    return False

def solve_csp_backtracking(puzzle, csp_type='MRV'):
    size = len(puzzle)
    square = int(size ** 0.5)
    grid = copy.deepcopy(puzzle)
    global domains
    domains = [[None for _ in range(size)] for _ in range(size)]
    use_mrv = (csp_type == 'MRV')
    use_lcv = (csp_type == 'LCV')
    stats = {'nodes': 0, 'backtracks': 0}
    start_time = time.time()
    success = recursive_backtracking(grid, size, square, use_mrv, use_lcv, stats)
    solve_time = time.time() - start_time
    return {
        'success': success,
        'grid': grid,
        'time': solve_time,
        'nodes_explored': stats['nodes'],
        'backtracks': stats['backtracks']
    }

# ==================== SIMULATED ANNEALING FUNCTIONS ====================
# These functions implement the Simulated Annealing (SA) algorithm for solving Sudoku puzzles.
# It includes initialization of a complete starting state, cost calculation, neighbor generation,
# and the main SA loop with temperature cooling and acceptance probability.

def initialize_existing(grid):
    # Fill all empty cells within each subgrid randomly without violating subgrid uniqueness
    size = len(grid)
    sq = int(size ** 0.5)
    for r_block in range(0, size, sq):
        for c_block in range(0, size, sq):
            numbers = set(range(1, size+1))
            # Remove numbers already present in the subgrid
            for i in range(sq):
                for j in range(sq):
                    val = grid[r_block+i][c_block+j]
                    if val != 0:
                        numbers.discard(val)
            # Fill empty cells with remaining numbers
            empty_cells = [(r_block+i, c_block+j) for i in range(sq) for j in range(sq) if grid[r_block+i][c_block+j]==0]
            for cell in empty_cells:
                grid[cell[0]][cell[1]] = numbers.pop()
    return grid

def get_sa_parameters(size, difficulty):
    # Return SA parameters (initial temperature, cooling rate, max iterations) based on grid size and difficulty
    if size == 9:
        if difficulty == "easy":
            return 10, 0.95, 50000
        elif difficulty == "medium":
            return 15, 0.97, 100000
        else:
            return 30, 0.99, 150000
    else:
        if difficulty == "easy":
            return 500, 0.95, 100000
        elif difficulty == "medium":
            return 600, 0.97, 150000
        else:
            return 700, 0.99, 250000

def solve_sa(puzzle, initial_T=10.0, cooling_rate=0.995, max_iterations=100000):
    # Main Simulated Annealing solver
    size = len(puzzle)
    square = int(size ** 0.5)
    original = copy.deepcopy(puzzle)  # Keep original puzzle to prevent changing fixed cells
    current_state = initialize_existing(copy.deepcopy(puzzle))  # Start with fully filled grid
    current_cost = calculate_cost(current_state, size)  # Initial cost (number of violations)
    T = initial_T
    best_state = copy.deepcopy(current_state)
    best_cost = current_cost
    iterations = 0
    temperatures = []
    start_time = time.time()
    
    while T > 1e-14 and iterations < max_iterations:
        iterations += 1
        temperatures.append(T)
        next_state = get_neighbor(current_state, original, size, square)  # Generate neighbor by swapping
        next_cost = calculate_cost(next_state, size)
        deltaE = current_cost - next_cost
        
        # Accept new state if it improves cost or probabilistically according to temperature
        if deltaE > 0 or random.random() <= math.exp(deltaE / T):
            current_state = next_state
            current_cost = next_cost
        
        # Update best state found so far
        if current_cost < best_cost:
            best_state = copy.deepcopy(current_state)
            best_cost = current_cost
        
        if best_cost == 0:  # Solution found
            break
        
        T *= cooling_rate   # Reduce temperature
    
    solve_time = time.time() - start_time
    return {
        'success': best_cost == 0,
        'grid': best_state,
        'iterations': iterations,
        'violations': best_cost,
        'final_temperature': T,
        'temperatures': temperatures,
        'stopped_reason': 'solved' if best_cost == 0 else ('max_iter' if iterations >= max_iterations else 'temp_zero'),
        'time': solve_time
    }

def calculate_cost(state, size):
    # Calculate the total number of constraint violations (duplicates in rows, columns, and subgrids)
    cost = 0
    square = int(size ** 0.5)
    # Row violations
    for i in range(size):
        row = state[i]
        cost += len(row) - len(set(row))
    # Column violations
    for j in range(size):
        column = [state[i][j] for i in range(size)]
        cost += len(column) - len(set(column))
    # Subgrid violations
    for box_row in range(0, size, square):
        for box_col in range(0, size, square):
            block = []
            for i in range(box_row, box_row + square):
                for j in range(box_col, box_col + square):
                    block.append(state[i][j])
            cost += len(block) - len(set(block))
    return cost

def get_neighbor(state, original, size, square):
    # Generate a neighboring state by swapping two non-fixed cells within the same subgrid
    neighbor = copy.deepcopy(state)
    box_row = random.randrange(0, size, square)
    box_col = random.randrange(0, size, square)
    swappable = []
    for i in range(box_row, box_row + square):
        for j in range(box_col, box_col + square):
            if original[i][j] == 0:  # Only swap non-fixed cells
                swappable.append((i, j))
    if len(swappable) >= 2:
        (r1, c1), (r2, c2) = random.sample(swappable, 2)
        neighbor[r1][c1], neighbor[r2][c2] = neighbor[r2][c2], neighbor[r1][c1]
    return neighbor

# ==================== MAIN PROGRAM ====================
# This is the main driver for the Sudoku solver.
# It allows the user to select puzzle size and difficulty, generates a puzzle,
# solves it with Simulated Annealing (SA) and CSP heuristics (MRV and LCV),
# prints detailed stats, and finally plots all performance metrics.

def menu():
    # Display menu to select puzzle size and difficulty
    while True:
        print("Sizes:\n1- 9x9\n2- 16x16")
        choice = input("Enter your choice: ")
        if choice == "1":
            size = 9
            break
        elif choice == "2":
            size = 16
            break
        else:
            print("Please enter valid number!\n")
    while True:
        print("\nSelect difficulty level:\n1- easy\n2- medium\n3- hard\n")
        choice2 = input("Enter your choice: ")
        if choice2 == "1":
            difficulty = 'easy'
            break
        elif choice2 == "2":
            difficulty = 'medium'
            break
        elif choice2 == "3":
            difficulty = 'hard'
            break
        else:
            print("Please enter valid number!\n")
    return size, difficulty

# ==================== MAIN WITH PLOTTING ====================
if __name__ == "__main__":
    print("👋 Welcome! Let's start by choosing the puzzle size and difficulty level.\n")

    # Get user input for size and difficulty
    size, difficulty = menu()

    # Generate a fully solved grid and remove numbers based on difficulty
    full_grid = generate_grid(size)
    puzzle = remove_numbers(full_grid, difficulty, size)

    print(f"\n🧩 Sudoku Puzzle ({difficulty}):")
    print_grid(puzzle)

    # ==================== SA SOLVING ====================
    print("\n" + "="*50)
    print("🔥 SOLVING WITH SIMULATED ANNEALING")
    print("="*50)

    sa_puzzle = copy.deepcopy(puzzle)

    # Initialize a complete grid for SA algorithm
    initialized_grid = initialize_existing(copy.deepcopy(sa_puzzle))
    print(f"\n🧪 Initialized Puzzle ({difficulty}) for SA algorithm:")
    print_grid(initialized_grid)

    # Get SA parameters based on size and difficulty
    T, rate, max_iter = get_sa_parameters(size, difficulty)

    # Solve using SA
    sa_result = solve_sa(
        sa_puzzle,
        initial_T=T,
        cooling_rate=rate,
        max_iterations=max_iter
    )

    # Print SA results
    if sa_result['success']:
        print("\n✅ Solved Grid (SA):")
        print_grid(sa_result['grid'])
    else:
        print("\n⚠️ SA did not fully solve (violations remaining)\n")

    print(f"🔍 Success: {sa_result['success']}")
    print(f"⚠️ Violations: {sa_result['violations']}")
    print(f"🔄 Iterations: {sa_result['iterations']}")
    print(f"⏱️ Time: {sa_result['time']:.4f}s")
    print(f"🌡️ Final Temperature: {sa_result['final_temperature']:.2e}")
    print(f"🛑 Stop Reason: {sa_result['stopped_reason']}")
    print("="*50)

    # ==================== CSP MRV ====================
    print("\n" + "="*50)
    print("🧠 SOLVING WITH CSP (MRV)")
    print("="*50)

    mrv_puzzle = copy.deepcopy(puzzle)
    mrv_result = solve_csp_backtracking(mrv_puzzle, "MRV")

    # Print CSP MRV results
    print(f"🔍 Success: {mrv_result['success']}")
    print(f"⏱️ Time: {mrv_result['time']:.4f}s")
    print(f"📊 Nodes Explored: {mrv_result['nodes_explored']}")
    print(f"↩️ Backtracks: {mrv_result['backtracks']}")
    print("="*50)

    if mrv_result['success']:
        print("\n✅ Solved Grid (CSP-MRV):")
        print_grid(mrv_result['grid'])
    else:
        print("\n❌ CSP-MRV Failed to find solution!")

    # ==================== CSP LCV ====================
    print("\n" + "="*50)
    print("🧠 SOLVING WITH CSP (LCV)")
    print("="*50)

    lcv_puzzle = copy.deepcopy(puzzle)
    lcv_result = solve_csp_backtracking(lcv_puzzle, "LCV")

    # Print CSP LCV results
    print(f"🔍 Success: {lcv_result['success']}")
    print(f"⏱️ Time: {lcv_result['time']:.4f}s")
    print(f"📊 Nodes Explored: {lcv_result['nodes_explored']}")
    print(f"↩️ Backtracks: {lcv_result['backtracks']}")
    print("="*50)
    print("\n")

    # ==================== RESULTS COMPARISON ====================
    results = {
        "SA":  {"time": sa_result['time'],  "success": sa_result['success']},
        "MRV": {"time": mrv_result['time'], "success": mrv_result['success']},
        "LCV": {"time": lcv_result['time'], "success": lcv_result['success']}
    }

    # Determine fastest algorithm
    fastest = min(results, key=lambda x: results[x]["time"])

    # Build success/failure status
    status_text = lambda x: "✅ Success" if results[x]["success"] else "❌ Failed"

    print(f"Fastest Solver: {fastest} ({results[fastest]['time']:.4f}s)")
    print("\nDetailed Status:")
    print(f"   🔥 SA   → {status_text('SA')}   | {results['SA']['time']:.4f}s")
    print(f"   🧠 MRV  → {status_text('MRV')}  | {results['MRV']['time']:.4f}s")
    print(f"   🧠 LCV  → {status_text('LCV')}  | {results['LCV']['time']:.4f}s")

    print("="*50)

    # Plot all metrics (SA, MRV, LCV)
    plot_all_metrics(sa_result, mrv_result, lcv_result, results, save=True)
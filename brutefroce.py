import time
import sys

def read_file(filename): 
    board = []
    with open (filename, 'r') as f: 
        for line in f: 
            line = line.strip()
            if line: 
                board.append(list(line))

    if len(board) == 0:
        raise ValueError("File input kosong")
    
    n = len(board)
    for row in board:
        if len(row) != n: 
            raise ValueError("Papan tidak berbentuk persegi")
        
    return board, n

def is_valid_configuration(board_color, queen, n):
    used_col = [False] * n 
    is_valid = set()

    for row in range(n):
        col = queen[row]
        if used_col[col]:
            return False
        used_col[col] = True

        valid = board_color[row][col]
        if valid in is_valid: 
            return False
        is_valid.add(valid)

    for row1 in range(n): 
        for row2 in range(row1 + 1, n): 
            col1 = queen[row1]
            col2 = queen[row2]

            if abs(row1 - row2) <= 1 and abs(col1 - col2) <= 1:
                return False
            
    return True

def live_update(board_color, queen, n, row_now):
    print("\n--- LIVE UPDATE ---")
    for r in range(n): 
        line = ""
        for a in range(n):
            if r <= row_now and queen[r] == a:
                line += "#"
            else: 
                line += board_color[r][a]
        print(line)
    time.sleep(0.05)

def generate(row, board_color, queen, n, result): 
    if row == n: 
        result["iterations"] += 1
        if is_valid_configuration(board_color, queen, n): 
            result["solutions"] = queen.copy()
            return True
        return False
    
    for col in range(n): 
        queen[row] = col
        live_update(board_color, queen, n, row)
        if generate(row + 1, board_color, queen, n, result): 
            return True
        
    return False

def show_solution(board_color, solution, n): 
    for row in range(n): 
        line = ""
        for col in range(n): 
            if solution[row] == col:
                line += "#"
            else: 
                line += board_color[row][col]
        print(line)

def main(): 
    filename = input("Masukkan nama file tersebut (.txt): ").strip()

    try:
        board_color, n = read_file(filename)
    except Exception as e: 
        print("Error membaca file:", e)
        sys.exit(1)

    queen = [0] * n
    result = {
        "iterations": 0,
        "solutions": None
    }

    time_start = time.perf_counter()
    generate(0, board_color, queen, n, result)
    time_end = time.perf_counter()

    elapsed_ms = (time_end - time_start) * 1000

    if result["solutions"] is not None: 
        print("\nSolusi ditemukan: \n")
        show_solution(board_color, result["solutions"], n)
    else: 
        print("\nTidak ada solusi yang ditemukan.")

    print("\nWaktu pencarian: {:.3f} ms".format(elapsed_ms))
    print("Banyak Kasus yang diperiksa: : ", result["iterations"])

    save = input("\nApkah Anda ingin menyimpan solusi? (ya/tidak): ").strip().lower()
    if save == "ya" and result["solutions"] is not None: 
        output_file = "solutions.txt"
        with open(output_file, "w") as f:
            for row in range(n): 
                line = ""
                for col in range(n): 
                    if result["solutions"][row] == col:
                        line += "#"
                    else:
                        line += board_color[row][col]
                f.write(line + "\n")
        print("Solusi disimpan ke", output_file)

if __name__ == "__main__":
    main()
        

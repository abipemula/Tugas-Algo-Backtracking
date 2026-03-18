import time
import os

maze = [
    [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
    [0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1],
    [0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1],
    [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1],
    [0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1],
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1],
    [0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1],
    [0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1]
]

N = len(maze)
jalur = [[' ' for _ in range(N)] for _ in range(N)]

def print_maze_visual():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Mencari jalan keluar...\n")
    
    for i in range(N):
        baris = ""
        for j in range(N):
            if jalur[i][j] != ' ':
                baris += f"[{jalur[i][j]}] "
            elif maze[i][j] == 0:
                baris += "[|] "
            else:
                baris += "[ ] "
        print(baris)
        
    print("\nKeterangan: [*] = Jalan dicoba | [-] = Jalan buntu | [|] = Tembok")
    time.sleep(0.35)

def is_safe(x, y):
    return 0 <= x < N and 0 <= y < N and maze[x][y] == 1

def solve_maze(x, y):
    if x == N - 1 and y == N - 1 and maze[x][y] == 1:
        jalur[x][y] = '*'
        print_maze_visual()
        print("\nJalan keluar ditemukan!")
        return True

    if is_safe(x, y):
        if jalur[x][y] == '*':
            return False

        jalur[x][y] = '*'
        print_maze_visual()

        if solve_maze(x + 1, y): return True
        if solve_maze(x, y + 1): return True
        if solve_maze(x - 1, y): return True
        if solve_maze(x, y - 1): return True

        jalur[x][y] = '-'
        print_maze_visual()
        return False

    return False

if __name__ == "__main__":
    if not solve_maze(0, 0):
        print("\nTidak ada jalan keluar.")

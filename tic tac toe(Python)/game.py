def print_board(board):
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return True
        

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return True
        
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return True
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return True
    
    return False

def is_draw(board):
    for row in board:
        if " " in row:
            return False
    return True

def main():
    board = [[" " for _ in range (3)] for _ in range(3)]
    current_player = "X"

    while True:
        print_board(board)
        print(f"Gilirannya {current_player}")

        try:
            row = int(input("Pilih baris (1-3):")) - 1
            col = int(input("pilih kolom (1-3):")) - 1

            if row not in range(3) or col not in range(3):
                print("❌ posisis di luar jangakauan, pilih antara 1-3.")
                continue

            if board[row][col] != " ":
                print("⚠️ posisi sudah terisi, pilih tempat lain.")
                continue

            board[row][col] = current_player

            if check_winner(board):
                print_board(board)
                print(f"🎉 pemain {current_player} menang!")
                break

            if is_draw(board):
                print_board(board)
                print("😑 hasil seri!")
                break

            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("⚠️ Masukkan angka ya bro (1, 2, atau 3).")

if __name__ == "__main__":
    main()            


   

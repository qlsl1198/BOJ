n = int(input())

board = [0] * n

def promising(x):
    for i in range(x):
        if board[x] == board[i] or abs(board[x] - board[i]) == x - i:
            return False
    return True

def n_queen(x):
    if x == n:
        return 1
    else:
        result = 0
        for i in range(n):
            board[x] = i
            if promising(x):
                result += n_queen(x+1)
        return result

print(n_queen(0))
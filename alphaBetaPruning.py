
import math

game_tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['L1', 'L2'],
    'E': ['L3', 'L4'],
    'F': ['L5', 'L6'],
    'G': ['L7', 'L8'],
    'L1': 10,
    'L2': 9,
    'L3': 14,
    'L4': 18,
    'L5': 5,
    'L6': 4,
    'L7': 50,
    'L8': 3
}

def print_tree():
    print("\nGame Tree Structure:\n")
    print("          A (MAX)")
    print("         /       \\")
    print("     B (MIN)    C (MIN)")
    print("     /   \\      /   \\")
    print("  D(MAX) E(MAX) F(MAX) G(MAX)")
    print("  / \\    / \\    / \\    / \\")
    print(" 10  9  14 18   5  4   50  3")
    print()

def alphabeta(node, depth, alpha, beta, maximizing_player):

    indent = " " * depth

    # Leaf node
    if isinstance(game_tree[node], int):
        print(f"{indent}Leaf {node} = {game_tree[node]}")
        return game_tree[node]

    # MAX node
    if maximizing_player:
        value = -math.inf
        print(f"{indent}MAX Node: {node}")

        for child in game_tree[node]:
            result = alphabeta(child, depth + 1,
                               alpha, beta, False)

            value = max(value, result)
            alpha = max(alpha, value)

            if alpha >= beta:
                print(f"{indent}Pruned at {node}")
                break

        return value

    # MIN node
    else:
        value = math.inf
        print(f"{indent}MIN Node: {node}")

        for child in game_tree[node]:
            result = alphabeta(child, depth + 1,
                               alpha, beta, True)

            value = min(value, result)
            beta = min(beta, value)

            if beta <= alpha:
                print(f"{indent}Pruned at {node}")
                break

        return value


# Main Program
print_tree()

print("Starting Alpha-Beta Pruning...\n")

best_value = alphabeta('A', 0, -math.inf,
                       math.inf, True)

print("\nBest achievable value at root (A):", best_value)

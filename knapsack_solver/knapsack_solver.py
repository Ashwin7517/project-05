"""0/1 knapsack dynamic programming solver."""
import argparse


def solve_knapsack(items, capacity):
    """items: list of (name, weight, value); returns (max_value, chosen_names)."""
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, (_, weight, value) in enumerate(items, 1):
        for cap in range(capacity + 1):
            skip = dp[i - 1][cap]
            take = dp[i - 1][cap - weight] + value if weight <= cap else -1
            dp[i][cap] = max(skip, take)
    chosen = []
    cap = capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i - 1][cap]:
            name, weight, _ = items[i - 1]
            chosen.append(name)
            cap -= weight
    return dp[n][capacity], chosen[::-1]


def parse_items(text):
    items = []
    for token in text.split(","):
        if not token.strip():
            continue
        name, weight, value = token.split(":")
        items.append((name.strip(), int(weight), int(value)))
    return items


def main():
    p = argparse.ArgumentParser(description="0/1 knapsack solver")
    p.add_argument("--capacity", type=int, required=True)
    p.add_argument("--items", required=True, help='e.g. "laptop:6:8,book:2:3,mug:3:4"')
    a = p.parse_args()
    value, chosen = solve_knapsack(parse_items(a.items), a.capacity)
    print(f"Maximum value: {value}")
    print(f"Chosen items: {', '.join(chosen) if chosen else '(none)'}")


if __name__ == "__main__":
    main()

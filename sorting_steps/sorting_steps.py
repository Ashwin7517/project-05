"""Sorting algorithms that record each intermediate state."""
import argparse


def bubble_sort_steps(items):
    arr = list(items)
    steps = [list(arr)]
    for end in range(len(arr) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
                steps.append(list(arr))
        if not swapped:
            break
    return arr, steps


def insertion_sort_steps(items):
    arr = list(items)
    steps = [list(arr)]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        steps.append(list(arr))
    return arr, steps


def merge_sort_steps(items):
    arr = list(items)
    steps = [list(arr)]

    def sort(lo, hi):
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        sort(lo, mid)
        sort(mid, hi)
        merged = []
        i, j = lo, mid
        while i < mid and j < hi:
            merged.append(arr[i] if arr[i] <= arr[j] else arr[j])
            if arr[i] <= arr[j]:
                i += 1
            else:
                j += 1
        merged += arr[i:mid] + arr[j:hi]
        arr[lo:hi] = merged
        steps.append(list(arr))

    sort(0, len(arr))
    return arr, steps


ALGORITHMS = {"bubble": bubble_sort_steps, "insertion": insertion_sort_steps, "merge": merge_sort_steps}


def main():
    p = argparse.ArgumentParser(description="Visualize sorting steps")
    p.add_argument("numbers", nargs="+", type=int)
    p.add_argument("--algorithm", choices=ALGORITHMS, default="insertion")
    a = p.parse_args()
    result, steps = ALGORITHMS[a.algorithm](a.numbers)
    for i, state in enumerate(steps):
        print(f"step {i:2d}: {state}")
    print(f"sorted -> {result} ({len(steps) - 1} changes)")


if __name__ == "__main__":
    main()

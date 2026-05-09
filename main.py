def heapify(arr, n, i):
    largest = i
    l, r    = 2*i+1, 2*i+2
    if l < n and arr[l] > arr[largest]: largest = l
    if r < n and arr[r] > arr[largest]: largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)
    for i in range(n//2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    return arr

def counting_sort(arr):
    if not arr: return []
    mn, mx = min(arr), max(arr)
    count  = [0] * (mx - mn + 1)
    for v in arr: count[v - mn] += 1
    return [v+mn for v, c in enumerate(count) for _ in range(c)]

if __name__ == "__main__":
    arr = [12, 11, 13, 5, 6, 7]
    print("Heap sort  :", heap_sort(arr[:]))
    print("Counting   :", counting_sort(arr))

    import time
    import random
    big = random.sample(range(100_000), 10_000)
    t = time.perf_counter()
    heap_sort(big[:])
    print(f"Heap sort 10k: {time.perf_counter()-t:.4f} sek")

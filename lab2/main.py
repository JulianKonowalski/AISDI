import copy
import time

#------------------------------------------------------------------------------#

def bubble_sort(data: list[any]) -> list[any]:
    output: list[any] = copy.deepcopy(data)
    was_swapped: bool = True
    while was_swapped:  # this should be a do-while loop, but yknow, python
        was_swapped = False
        for i in range(len(output)):
            if i < len(output) - 1 and output[i] > output[i + 1]:
                tmp: any      = output[i]
                output[i]     = output[i + 1]
                output[i + 1] = tmp
                was_swapped   = True
    return output

#------------------------------------------------------------------------------#

def selection_sort(data: list[any]) -> list[any]:
    output: list[any] = copy.deepcopy(data)
    for i in range(len(output)):
        min_value: any    = output[i]
        min_index: int    = i 
        was_swapped: bool = False
        for j in range(i + 1, len(output)):
            if output[j] < min_value:
                min_value = output[j]
                min_index = j
        if i != min_index:
            tmp               = output[i]
            output[i]         = min_value
            output[min_index] = tmp
            was_swapped       = True
        if not was_swapped:
            break
    return output

#------------------------------------------------------------------------------#

def insertion_sort(data: list[any]) -> list[any]:
    output: list[any] = copy.deepcopy(data)
    for i in range(1, len(output)):
        key: any = output[i]
        if key >= output[i - 1]:
            continue
        start_index: int = 0
        while key > output[start_index]:
            start_index += 1
        tmp_index: int        = 0
        tmp_buffer: list[any] = [output[start_index], None]
        for j in range(start_index + 1, i + 1):
            tmp_buffer[(tmp_index + 1) & 0b1] = output[j]
            output[j]                         = tmp_buffer[tmp_index]
            tmp_index                         = (tmp_index + 1) & 0b1
        output[start_index] = key
    return output

#------------------------------------------------------------------------------#

def merge_sort(data: list[any]) -> list[any]:
    output: list[any] = [None] * len(data)
    return output

#------------------------------------------------------------------------------#

def quick_sort(data: list[any]) -> list[any]:
    output: list[any] = [None] * len(data)
    return output

#------------------------------------------------------------------------------#

if __name__ == "__main__":
    data: list[int] = [5, 6, 1, 3]

    time_start: float = time.perf_counter()
    sorted: list[int] = bubble_sort(data)
    time_end: float   = time.perf_counter()
    print(f"=== BUBBLE SORT ===\ndata: {data}\nsorted: {sorted}\ntime: " \
          f"{time_end - time_start}\n")

    time_start = time.perf_counter()
    sorted     = selection_sort(data)
    time_end   = time.perf_counter()
    print(f"=== SELECTION SORT ===\ndata: {data}\nsorted: {sorted}\ntime: " \
          f"{time_end - time_start}\n")

    time_start = time.perf_counter()
    sorted     = insertion_sort(data)
    time_end   = time.perf_counter()
    print(f"=== INSERTION SORT ===\ndata: {data}\nsorted: {sorted}\ntime: " \
          f"{time_end - time_start}\n")

#------------------------------------------------------------------------------#

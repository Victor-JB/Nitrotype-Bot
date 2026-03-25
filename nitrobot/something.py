import random
import time


def visualize_merge_sort(list_size, min_value=1, max_value=50, delay=0.2, seed=None):
    """
    Generate a random list of `list_size` integers and visualize merge sort steps
    in the terminal.

    Args:
            list_size: Number of elements in the random list.
            min_value: Smallest random value.
            max_value: Largest random value.
            delay: Pause (seconds) between visualization frames.
            seed: Optional random seed for repeatable output.

    Returns:
            The sorted list.
    """
    if list_size <= 0:
        raise ValueError("list_size must be greater than 0")

    if seed is not None:
        random.seed(seed)

    data = [random.randint(min_value, max_value) for _ in range(list_size)]

    def render(values, highlight_start=None, highlight_end=None, label=""):
        print("\n" + label)
        for index, value in enumerate(values):
            bar = "█" * max(1, value // 2)
            if (
                highlight_start is not None
                and highlight_end is not None
                and highlight_start <= index <= highlight_end
            ):
                print(f"[{index:02}] {value:3} | {bar}")
            else:
                print(f" {index:02}  {value:3} | {bar}")
        time.sleep(delay)

    def merge_sort(start, end):
        if start >= end:
            return

        mid = (start + end) // 2
        merge_sort(start, mid)
        merge_sort(mid + 1, end)

        left = data[start : mid + 1]
        right = data[mid + 1 : end + 1]

        left_index = 0
        right_index = 0
        data_index = start

        while left_index < len(left) and right_index < len(right):
            if left[left_index] <= right[right_index]:
                data[data_index] = left[left_index]
                left_index += 1
            else:
                data[data_index] = right[right_index]
                right_index += 1
            data_index += 1

        while left_index < len(left):
            data[data_index] = left[left_index]
            left_index += 1
            data_index += 1

        while right_index < len(right):
            data[data_index] = right[right_index]
            right_index += 1
            data_index += 1

        render(
            data,
            highlight_start=start,
            highlight_end=end,
            label=f"Merged segment [{start}:{end}]",
        )

    render(data, label="Initial list")
    merge_sort(0, len(data) - 1)
    render(data, label="Sorted list")

    return data


if __name__ == "__main__":
    visualize_merge_sort(list_size=12, delay=0.12)

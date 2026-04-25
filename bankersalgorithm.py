from collections import deque
import numpy as np


class Process:
    def __init__(self, n: int, allocated: list, max_val: list):
        self.n = n
        self.allocated = np.array(allocated)
        self.max_val = np.array(max_val)
        self.needed = self.calculate_needed()

    def calculate_needed(self):
        return np.subtract(self.max_val, self.allocated)

    def __str__(self):
        return f"Process:{self.n}"

    def __repr__(self):
        return f"P{self.n}"


def sum_of_resources(queue):
    s = np.zeros(len(next(iter(queue)).allocated), dtype=int)
    for p in queue:
        s = np.add(s, p.allocated)
    return s


def is_in_bounds(available: list, requested: list) -> bool:
    diff = np.subtract(available, requested)
    for n in diff:
        if n < 0:
            return False
    return True


def print_table(resource_list: list, processes: list, available_resources: list, finished: list):
    nr = len(resource_list)
    res_headers = [f"R{i}" for i in range(nr)]

    col_w = 4
    group_w = nr * col_w

    def fmt_group(values):
        return "".join(f"{str(v):>{col_w}}" for v in values)

    def center(label, width):
        return label.center(width)

    groups = ["Allocated", "Maximum", "Needed", "Available"]
    header1 = f"{'':11}" + " | ".join(center(g, group_w) for g in groups) + "  | Status"
    header2 = f"{'Process':10}" + " | ".join(fmt_group(res_headers) for _ in groups)
    separator = "-" * (len(header2) + 10)

    print(separator)
    print(header1)
    print(header2)
    print(separator)

    for i, p in enumerate(processes):
        avail_display = available_resources if i == 0 else [""] * nr
        status = "✓ Done" if repr(p) in finished else "  Waiting"
        row = (
            f"{repr(p):10}"
            + " | ".join([
                fmt_group(p.allocated),
                fmt_group(p.max_val),
                fmt_group(p.needed),
                fmt_group(avail_display),
            ])
            + f"  | {status}"
        )
        print(row)

    print(separator)


if __name__ == "__main__":

    nr = int(input("How many different resources do you want?: "))

    resource_list = []
    for i in range(nr):
        resource_value = int(input(f"Total value for R{i}?: "))
        resource_list.append(resource_value)

    n_p = int(input("How many processes do you want?: "))

    process_queue = deque()

    for i in range(n_p):
        while True:
            max_val = list(map(int, input(f"Values for P{i} maximum values: ").split()))
            if len(max_val) == nr:
                break
            print(f"Expected {nr} values, got {len(max_val)}. Try again.")

        while True:
            allocated = list(map(int, input(f"Values for P{i} allocated values: ").split()))
            if len(allocated) == nr:
                break
            print(f"Expected {nr} values, got {len(allocated)}. Try again.")

        process_queue.append(Process(i, allocated, max_val))

    resource_list = np.array(resource_list)
    available_resources = np.subtract(resource_list, sum_of_resources(process_queue))
    all_processes = list(process_queue)

    print("\n--- Initial State ---")
    print_table(resource_list, all_processes, available_resources, finished=[])

    finish_queue = []
    stuck_count = 0
    iteration = 1

    print("\n--- Step-by-step Execution ---")

    while process_queue:
        current_process = process_queue.popleft()
        can_run = is_in_bounds(available_resources, current_process.needed)

        print(f"\nStep {iteration}: Checking {repr(current_process)}")
        print(f"  Available : {available_resources.tolist()}")
        print(f"  Needed    : {current_process.needed.tolist()}")

        if not can_run:
            print(f"  Result    : ✗ Resources not available, process goes back to queue")
            process_queue.append(current_process)
            stuck_count += 1
            if stuck_count >= len(process_queue) + 1:
                print("\n  !! Unsafe state: no safe sequence exists. !!")
                break
        else:
            print(f"  Result    : ✓ Resources available, processing")
            finish_queue.append(repr(current_process))
            available_resources = np.add(current_process.allocated, available_resources)
            print(f"  Released  : {current_process.allocated.tolist()} → Available now: {available_resources.tolist()}")
            stuck_count = 0

            print(f"\n  State after {repr(current_process)} finishes:")
            print_table(resource_list, all_processes, available_resources, finished=finish_queue)

        iteration += 1

    print("\n--- Final Result ---")
    if len(finish_queue) == len(all_processes):
        print("Safe sequence:", " -> ".join(finish_queue))
    else:
        done = ", ".join(finish_queue) if finish_queue else "none"
        remaining = ", ".join(repr(p) for p in process_queue)
        print(f"Unsafe state detected. Completed: {done}. Stuck on: {remaining}")
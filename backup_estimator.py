"""Backup estimator - CS-117 Open-Ended Lab, Task 3.

Asks for file sizes, available storage and speed, then says whether the
backup fits and how long it will take. 1 GB = 1024 MB.

Own feature: the user can choose how many backup copies to make. The space
needed and the time are multiplied by the number of copies, and a low-space
warning appears if less than 10% of the storage would be left.
"""

LOW_SPACE_PERCENT = 10  # warn if free space after backup is below this


def read_number(prompt, whole=False):
    """Keep asking until the user enters a number greater than zero."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text) if whole else float(text)
        except ValueError:
            print("  Please enter a valid number.")
            continue
        if value <= 0:
            print("  Value must be greater than 0. Try again.")
            continue
        return value


def format_time(seconds):
    minutes, secs = divmod(round(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours} h {minutes} min {secs} s"


def main():
    print("=== Lab Backup Estimator ===")
    count = read_number("Number of files: ", whole=True)

    total_mb = 0.0
    for i in range(1, count + 1):
        total_mb += read_number(f"Size of file {i} (MB): ")

    storage_gb = read_number("Available storage (GB): ")
    speed_mbps = read_number("Backup speed (Mbps): ")
    copies = read_number("Number of backup copies: ", whole=True)  # own feature

    needed_mb = total_mb * copies
    needed_gb = needed_mb / 1024
    seconds = (needed_mb * 8) / speed_mbps

    print()
    print(f"Total size of files: {total_mb:.2f} MB ({total_mb / 1024:.3f} GB)")
    print(f"Space needed for {copies} cop{'y' if copies == 1 else 'ies'}: "
          f"{needed_mb:.2f} MB ({needed_gb:.3f} GB)")

    if needed_gb <= storage_gb:
        print("Result: the backup FITS in the available storage.")
        free_gb = storage_gb - needed_gb
        free_percent = free_gb / storage_gb * 100
        print(f"Space left after backup: {free_gb:.3f} GB ({free_percent:.1f}%)")
        if free_percent < LOW_SPACE_PERCENT:
            print(f"WARNING: low space! Less than {LOW_SPACE_PERCENT}% will remain.")
    else:
        short_gb = needed_gb - storage_gb
        print(f"Result: the backup does NOT fit. You are short by {short_gb:.3f} GB.")

    print(f"Estimated time: {seconds:.0f} seconds ({format_time(seconds)})")


if __name__ == "__main__":
    main()

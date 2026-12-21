"""Backup estimator (basic version) - CS-117 Open-Ended Lab, Task 3.

Asks for file sizes, available storage and speed, then says whether the
backup fits and how long it will take. 1 GB = 1024 MB.
"""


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

    total_gb = total_mb / 1024
    seconds = (total_mb * 8) / speed_mbps

    print()
    print(f"Total size: {total_mb:.2f} MB ({total_gb:.3f} GB)")
    if total_gb <= storage_gb:
        print("Result: the backup FITS in the available storage.")
    else:
        print("Result: the backup does NOT fit. Free space or reduce files.")
    print(f"Estimated time: {seconds:.0f} seconds ({format_time(seconds)})")


if __name__ == "__main__":
    main()

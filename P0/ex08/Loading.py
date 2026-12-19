import os


def ft_tqdm(lst: range) -> None:
    """Display a tqdm-like progress bar while yielding elements."""
    total = len(lst)

    if total == 0:
        return

    try:
        columns = os.get_terminal_size().columns
    except OSError:
        columns = 80

    bar_width = max(columns - 30, 10)

    for index, element in enumerate(lst):
        current = index + 1
        percent = current / total * 100
        filled = int(bar_width * current / total)

        if filled < bar_width:
            bar = "=" * filled + ">"
            bar = bar.ljust(bar_width)
        else:
            bar = "=" * bar_width

        print(
            f"\r{percent:6.0f}%|[{bar}]| {current}/{total}",
            end="",
            flush=True
        )

        yield element

    print()

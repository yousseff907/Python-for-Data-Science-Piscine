import os


def format_time(seconds: float) -> str:
    """Return seconds formatted as MM:SS."""
    seconds = int(seconds)
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def make_bar(fraction: float, width: int) -> str:
    """Return a bar of the given width filled with block characters."""
    fill = fraction * width
    full = int(fill)
    if full >= width:
        return "█" * width
    partial = " ▏▎▍▌▋▊▉"[int((fill - full) * 8)]
    return "█" * full + partial + " " * (width - full - 1)


def ft_tqdm(lst: range) -> None:
    """Yield the items of lst one by one while drawing a progress bar."""
    try:
        columns = os.get_terminal_size(2).columns
    except OSError:
        columns = 80
    total = len(lst)
    start = os.times().elapsed
    for i, item in enumerate(lst, start=1):
        yield item
        elapsed = os.times().elapsed - start
        if elapsed > 0:
            rate = i / elapsed
            info = (f"{format_time(elapsed)}<"
                    f"{format_time((total - i) / rate)}, {rate:5.2f}it/s")
        else:
            info = "00:00<?, ?it/s"
        left = f"{int(i / total * 100):3d}%|"
        right = f"| {i}/{total} [{info}]"
        width = columns - len(left) - len(right) - 1
        line = f"\r{left}{make_bar(i / total, width)}{right}"
        os.write(2, line.encode())

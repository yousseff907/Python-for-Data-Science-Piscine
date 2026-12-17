import matplotlib.pyplot as plt
from load_image import ft_load
from zoom import zoom


def main():
    """Run zoom with values that should fail, without opening windows."""
    plt.show = lambda: None
    array = ft_load("animal.jpeg")
    cases = [
        (array, 369, 0, 400), (array, 500, 0, 400), (array, -1, 0, 400),
        (array, -399, 0, 400), (array, -769, 0, 400), (array, 0, 625, 400),
        (array, 0, -399, 400), (array, 0, -1025, 400),
        (array, 101, 0, 668), (array, 0, 357, 668), (None, 0, 0, 400),
        (array, 1.5, 0, 400), (array, "1", 0, 400), (array, 0, 0, 400.0),
        (array, 0, 0, -5), (array, 0, 0, 0), (array, True, 0, 400),
    ]
    for arr, row, col, size in cases:
        label = f"row={row!r}, col={col!r}, size={size!r}"
        try:
            result = zoom(arr, row, col, size)
            if result is None:
                print(f"[HANDLED]  {label}")
            else:
                print(f"[NO ERROR] {label} -> shape {result.shape}")
        except Exception as e:
            print(f"[CRASH]    {label} -> {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
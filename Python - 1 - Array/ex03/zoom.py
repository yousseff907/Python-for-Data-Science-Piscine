import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from load_image import ft_load


def zoom(array: np.ndarray, row: int, col: int, size: int) -> np.ndarray:
    """Cut a size x size square out of array, starting at (row, col),
    turn it grey, print and display it, and return it.

    Prints an error and returns None if row, col or size are not ints,
    size is not positive, array is not an RGB image, or the square
    does not fit in it.
    """
    try:
        if not isinstance(array, np.ndarray):
            raise AssertionError("zoom needs an image array, got "
                                 f"{type(array).__name__}")
        if type(row) is not int or type(col) is not int \
                or type(size) is not int:
            raise TypeError("row, col and size must be int")
        if size <= 0:
            raise AssertionError("size must be a positive value")
        if array.ndim != 3:
            raise AssertionError("zoom needs an RGB image "
                                 "(height, width, 3)")
        if row < 0:
            row = array.shape[0] + row
        if col < 0:
            col = array.shape[1] + col
        if row < 0 or col < 0:
            raise AssertionError("zoom start is outside the image")
        if array.shape[0] - row < size or array.shape[1] - col < size:
            raise AssertionError("zoom area does not fit in the image")
        end_row = row + size
        end_col = col + size
        new_array = array[row:end_row, col:end_col]
        grey = np.array(Image.fromarray(new_array).convert("L"))
        print(f"New shape after slicing: {grey.shape}")
        print(grey)
        plt.imshow(grey, cmap="gray", vmin=0, vmax=255)
        plt.show()
        return grey
    except (AssertionError, TypeError) as e:
        print(f"{type(e).__name__}: {e}")
        return None


def main():
    """Load animal.jpeg, print its pixels, then zoom on part of it."""
    try:
        array = ft_load("animal.jpeg")
        if array is None:
            return
        print(array)
        zoom(array, 100, 450, 400)
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()

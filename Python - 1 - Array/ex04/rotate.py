import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def rotate(array: np.ndarray) -> np.ndarray:
    """Transpose a square 2D array by hand (the value at [i, j] moves
    to [j, i]), print its new shape and data, display it and return it.

    Prints an error and returns None if array is not a square
    2D numpy array.
    """
    try:
        if not isinstance(array, np.ndarray):
            raise AssertionError("rotate needs an image array, got "
                                 f"{type(array).__name__}")
        if array.ndim != 2:
            raise AssertionError("rotate needs a 2D (grey) image")
        if array.shape[0] != array.shape[1]:
            raise AssertionError("rotate needs a square image")
        for i in range(array.shape[0]):
            for j in range(i + 1, array.shape[1]):
                temp = array[i, j]
                array[i, j] = array[j, i]
                array[j, i] = temp
        print(f"New shape after Transpose: {array.shape}")
        print(array)
        plt.imshow(array, cmap="gray", vmin=0, vmax=255)
        plt.show()
        return array
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return None


def main():
    """Load a grey square from animal.jpeg, print it, then transpose
    and display it."""
    try:
        array = ft_load("animal.jpeg", False)
        if array is None:
            return
        print(array)
        rotate(array)
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()

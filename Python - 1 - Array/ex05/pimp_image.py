import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def is_image(array) -> bool:
    """Return True if array is an RGB image of shape (height, width, 3).

    Prints an error and returns False otherwise.
    """
    if (isinstance(array, np.ndarray) and array.ndim == 3
            and array.shape[2] == 3):
        return True
    print("AssertionError: the filter needs an RGB image array")
    return False


def ft_invert(array) -> np.ndarray:
    """Inverts the color of the image received (operators: =, -).

    Each value v becomes 255 - v, so black becomes white and
    white becomes black. The input array is not modified.

    Prints an error and returns None if array is not an RGB image.
    """
    if not is_image(array):
        return None
    new_array = array.copy()
    new_array[:, :, 0] = 255 - new_array[:, :, 0]
    new_array[:, :, 1] = 255 - new_array[:, :, 1]
    new_array[:, :, 2] = 255 - new_array[:, :, 2]
    plt.imshow(new_array)
    plt.show()
    return new_array


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keep only the red channel of the image (operators: =, *).

    Each pixel is multiplied by [1, 0, 0], which keeps red and turns
    green and blue to 0. The input array is not modified.

    Prints an error and returns None if array is not an RGB image.
    """
    if not is_image(array):
        return None
    new_array = array * np.array([1, 0, 0], dtype=np.uint8)
    plt.imshow(new_array)
    plt.show()
    return new_array


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keep only the green channel of the image (operators: =, -).

    Red and blue are set to 0 by subtracting each channel from itself.
    The input array is not modified.

    Prints an error and returns None if array is not an RGB image.
    """
    if not is_image(array):
        return None
    new_array = array.copy()
    new_array[:, :, 0] = new_array[:, :, 0] - new_array[:, :, 0]
    new_array[:, :, 2] = new_array[:, :, 2] - new_array[:, :, 2]
    plt.imshow(new_array)
    plt.show()
    return new_array


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keep only the blue channel of the image (operators: =).

    Red and green are set to 0 by assignment. The input array
    is not modified.

    Prints an error and returns None if array is not an RGB image.
    """
    if not is_image(array):
        return None
    new_array = array.copy()
    new_array[:, :, 0] = 0
    new_array[:, :, 1] = 0
    plt.imshow(new_array)
    plt.show()
    return new_array


def ft_grey(array) -> np.ndarray:
    """Turn the image grey (operators: =).

    Each pixel's red and blue values are set to its green value, so
    R = G = B and the pixel becomes a shade of grey. The input array
    is not modified.

    Prints an error and returns None if array is not an RGB image.
    """
    if not is_image(array):
        return None
    new_array = array.copy()
    new_array[:, :, 0] = new_array[:, :, 1]
    new_array[:, :, 2] = new_array[:, :, 1]
    plt.imshow(new_array)
    plt.show()
    return new_array


def main():
    """Load landscape.jpg, print it, apply the five filters and print
    the documentation of ft_invert."""
    try:
        array = ft_load("landscape.jpg")
        if array is None:
            return
        print(array)
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
        print(ft_invert.__doc__)
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()

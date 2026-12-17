from PIL import Image, UnidentifiedImageError
import numpy as np


def ft_load(path: str, modular: bool = False) -> np.ndarray:
    """Load the image at path in grey, cut a square out of it, print
    its shape and return it as a numpy array.

    If modular is True, the square is the biggest one that fits in the
    top-left corner. If False, it is the 400 x 400 square starting at
    row 100, column 450 (the animal's face).

    Prints an error message and returns None if modular is not a bool
    or the image cannot be loaded.
    """
    try:
        if type(modular) is not bool:
            raise AssertionError("Modular must be a boolean")
        if not isinstance(path, str):
            raise AssertionError("path must be a string")
        with Image.open(path) as img:
            grey = np.array(img.convert('L'))
            if modular:
                side = min(grey.shape)
                array = grey[0:side, 0:side]
            else:
                array = grey[100:500, 450:850]
            print(f"The shape of image is: {array.shape}")
            return array
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except FileNotFoundError:
        print(f"Error: file not found: {path}")
    except IsADirectoryError:
        print(f"Error: {path} is a directory, not an image")
    except PermissionError:
        print(f"Error: permission denied: {path}")
    except UnidentifiedImageError as e:
        print(f"Error: {e}")
    except Image.DecompressionBombError:
        print(f"Error: {path} is too large to load safely")
    except OSError as e:
        print(f"Error: cannot read image {path}: {e}")

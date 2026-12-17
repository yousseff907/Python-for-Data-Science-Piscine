from PIL import Image, UnidentifiedImageError
import numpy as np


def ft_load(path: str, modular: bool) -> np.ndarray:
    """Load the image at path in grey, cut the biggest square out of
    its top-left corner, print its shape and return it as a numpy
    array of shape (side, side).

    Prints an error message and returns None if the image
    cannot be loaded.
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
    except OSError as e:
        print(f"Error: cannot read image {path}: {e}")

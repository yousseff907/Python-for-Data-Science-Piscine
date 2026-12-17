from PIL import Image, UnidentifiedImageError
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """Load the image at path, print its shape and return its pixels
    as an RGB numpy array of shape (height, width, 3).

    Prints an error message and returns None if the image
    cannot be loaded.
    """
    try:
        if not isinstance(path, str):
            raise AssertionError("path must be a string")
        with Image.open(path) as img:
            img = img.convert('RGB')
            array = np.array(img)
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

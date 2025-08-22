import numpy as np

def create_zeros(shape):
    """
    Creates a tensor (numpy array) of zeros with the given shape.

    Args:
        shape (tuple): The shape of the tensor to create.

    Returns:
        numpy.ndarray: A numpy array of zeros.
    """
    return np.zeros(shape)

def create_ones(shape):
    """
    Creates a tensor (numpy array) of ones with the given shape.

    Args:
        shape (tuple): The shape of the tensor to create.

    Returns:
        numpy.ndarray: A numpy array of ones.
    """
    return np.ones(shape)

def add_tensors(tensor1, tensor2):
    """
    Adds two tensors (numpy arrays) element-wise.

    Args:
        tensor1 (numpy.ndarray): The first tensor.
        tensor2 (numpy.ndarray): The second tensor.

    Returns:
        numpy.ndarray: The result of the addition.
    """
    return np.add(tensor1, tensor2)

import numbers
import numpy as np

def view_as_windows(arr_in, window_shape, step=1):
    """
    Rolling window view of the input n-dimensional array.
    Uses sliding_window_view for safety and compatibility with NumPy 2.x.
    """
    if not isinstance(arr_in, np.ndarray):
        raise TypeError("`arr_in` must be a numpy ndarray")

    ndim = arr_in.ndim

    if isinstance(window_shape, numbers.Number):
        window_shape = (window_shape,) * ndim
    if not (len(window_shape) == ndim):
        raise ValueError("`window_shape` is incompatible with `arr_in.shape`")

    if isinstance(step, numbers.Number):
        if step < 1:
            raise ValueError("`step` must be >= 1")
        step = (step,) * ndim
    if len(step) != ndim:
        raise ValueError("`step` is incompatible with `arr_in.shape`")

    arr_shape = np.array(arr_in.shape)
    window_shape = np.array(window_shape, dtype=arr_shape.dtype)

    if ((arr_shape - window_shape) < 0).any():
        raise ValueError("`window_shape` is too large")

    # This is technically redundant — values < 1 would already fail above check,
    # but we keep it for extra safety.
    if ((window_shape - 1) < 0).any():
        raise ValueError("`window_shape` is too small")

    # Use sliding_window_view for safety in NumPy 2.x
    try:
        from numpy.lib.stride_tricks import sliding_window_view
    except ImportError:
        raise ImportError("sliding_window_view is required for NumPy 2.x compatibility.")

    arr_out = sliding_window_view(arr_in, window_shape)

    # Apply step if needed
    slices = tuple(slice(None, None, st) for st in step)
    arr_out = arr_out[slices]

    return arr_out

"""Small, readable research-calculation example for the workshop."""

import math

import numpy as np


def ndvi_value(red, nir, quality):
    """Calculates the ndvi (for a singe data take).
    
    Parameters
    ----------
    red : float
        red measurement value in range ''[-1.0 ,1.0]
    nir : float 
        nir measuerement value in range ''[-1.0, 1.0]''
    quality : int
        flag indicating a valid data-take
        
    Returns
    -------
    float
        NDI value, or ''nan'' if invalid input
    """
    
    # Move the calculation from archive/analysis.py here; return its value.
    # Preserve its existing numerical behavior for now, including its defects.
    if red + nir == 0:
        value = float("nan")

    elif red == 0 and nir == 0:
        value = float("nan")

    elif quality == 1:
        value = float("nan")

    elif red < -1 or red > 1:
        value = float("nan")

    elif nir < -1 or nir > 1:
        value = float("nan")

    else:
        value = (nir - red) / (nir + red)

    return value

    raise NotImplementedError("Extract the per-row calculation from analysis.py")


def ndvi(red, nir, quality):
    """Calculates the ndvi (for an array).
    
    Parameters
    ----------
    red : array
        array of the red values
    nir : array 
        array of the nir values
    quality : array
        arrays of quality flags
        
    Raises
    ------
    ValueError
        If 'red', 'nir', and 'quality' have not the same size
    """
    red = np.asarray(red, dtype=float)
    nir = np.asarray(nir, dtype=float)
    quality = np.asarray(quality)
    if red.ndim != 1 or nir.shape != red.shape or quality.shape != red.shape:
        raise ValueError("red, nir, and quality must be equally shaped 1-D arrays")
    result = []
    for index in range(len(red)):
        result.append(ndvi_value(red[index], nir[index], quality[index]))

    return np.array(result, dtype=float)


def summarize(values):
    """ Computes the mean over all valid observations of ndvi.
    
    Masurements with non valid results (''nan'' or ''inf'') are not taken into 
    account.
    
    Parameters
    ----------
    values : array
        array of ndvi values
        
    Returns
    -------
    dict 
        Dictionary containing ''n_total'' (int), ''n_valid'' (int), and 
        ''mean_ndvi'' (float).
        
    Raises
    ------
    ValueError
        If 'values' is not an array
    
    """
    values = np.asarray(values, dtype=float)
    if values.ndim != 1:
        raise ValueError("values must be 1-D")
    # Supplied boundary: the extracted loop works with ordinary Python numbers.
    values = values.tolist()
    # Move the finite-value loop and summary calculations here.
    # Return n_total, n_valid, and mean_ndvi in a dictionary.
    # Use None for an empty mean so the supplied CLI can reject that analysis.

    valid_values = []
    for value in values:
        if math.isfinite(value):
            valid_values.append(value)

    n_total = len(values)

    n_valid = sum(1 for v in valid_values if v != math.nan)
    # INACTIVE now skip only zero in count not Nan
    # n_valid = sum(1 for v in valid_values if v != 0)
    mean_ndvi = sum(valid_values) / len(valid_values)

    dic = {"n_total": n_total, "n_valid": n_valid, "mean_ndvi": mean_ndvi}

    return dic

    raise NotImplementedError("Extract the summary from analysis.py")

# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 16:26:30 2026

@author: pirc_mi
"""

import pytest
import math

from fieldcheck.core import ndvi_value, summarize


def test_clear_obs():
    assert ndvi_value(0.2, 0.6, 0) == pytest.approx(0.5)
    assert ndvi_value(0.6, 0.2, 0) == pytest.approx(-0.5)
    assert ndvi_value(0.3, 0.3, 0) == pytest.approx(0.0)
    assert ndvi_value(0.0, 0.8, 0) == pytest.approx(1.0)
    
    assert math.isnan(ndvi_value(0.0, 0.0, 0))          # division by 0
    assert math.isnan(ndvi_value(math.nan, 0.1, 0))     # handling Nan inputs
    
    assert math.isnan(ndvi_value(0.2, 0.8, 1))
    assert math.isnan(ndvi_value(1.2, 0.4, 0))
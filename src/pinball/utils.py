#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Python Pinball Game 
File: utils.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Utility helpers (math and turtle primitives) shared across modules.

Usage: 
python -m pinball 

Notes: 
- No side-effects on import.

===================================================================
"""
from __future__ import annotations

import math
import random
from typing import Tuple


def clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def random_heading() -> float:
    """Return a random initial heading for the ball (avoid near-vertical)."""
    angles = list(range(20, 70)) + list(range(110, 160))
    return float(random.choice(angles))


def reflect_angle(angle: float, normal_angle: float) -> float:
    """Reflect 'angle' around 'normal_angle' (both degrees)."""
    # Convert to radians
    a = math.radians(angle)
    n = math.radians(normal_angle)
    # Reflection formula: r = 2n - a
    r = 2 * n - a
    deg = math.degrees(r) % 360
    return deg


def aabb_intersect(ax, ay, aw, ah, bx, by, bw, bh) -> bool:
    """Axis-aligned bounding box intersection check."""
    return (abs(ax - bx) * 2 < (aw + bw)) and (abs(ay - by) * 2 < (ah + bh))

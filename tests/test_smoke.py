#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Python Pinball Game 
File: test_smoke.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Basic smoke tests that safely import modules without opening a window.

Usage: 
pytest -q 

Notes: 
- We avoid running the Turtle loop in CI, just importability checks.

===================================================================
"""
from __future__ import annotations

import importlib


def test_import_package():
    m = importlib.import_module("pinball")
    assert hasattr(m, "__version__")


def test_import_game_modules():
    importlib.import_module("pinball.config")
    importlib.import_module("pinball.objects")
    importlib.import_module("pinball.game")

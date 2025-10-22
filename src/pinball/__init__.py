#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Python Pinball Game 
File: __init__.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Package initializer exposing version and run helper.

Usage: 
python -m pinball [options] 

Notes: 
- Safe to import in tests (no Turtle window created on import)

===================================================================
"""
from __future__ import annotations

__all__ = ["__version__", "run"]

__version__ = "0.1.0"


def run(*args, **kwargs) -> None:
    """Convenience to run the game programmatically.

    Example:
        from pinball import run
        run(width=800, height=600)
    """
    from .game import main

    main(*args, **kwargs)

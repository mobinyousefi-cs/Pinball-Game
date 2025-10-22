#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Python Pinball Game 
File: __main__.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Module entry point so the game can be launched with `python -m pinball`.

Usage: 
python -m pinball [--width 800] [--height 600] [--speed 7]

Notes: 
- Delegates to pinball.game.main

===================================================================
"""
from __future__ import annotations

from .game import main


if __name__ == "__main__":
    main()

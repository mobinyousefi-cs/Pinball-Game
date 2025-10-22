#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Python Pinball Game 
File: config.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Configuration dataclasses and constants for the Pinball game.

Usage: 
python -m pinball 

Notes: 
- Tunable parameters: board size, speeds, paddle/ball params.

===================================================================
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GameConfig:
    width: int = 800
    height: int = 600
    bg_color: str = "#0b1021"
    title: str = "Python Pinball"

    # physics
    frame_delay_ms: int = 10  # lower is faster
    ball_speed: float = 0.35
    ball_radius: int = 10

    paddle_width: int = 100
    paddle_height: int = 20
    paddle_speed: int = 20
    paddle_color: str = "#39d353"
    ball_color: str = "#f0f6fc"
    wall_color: str = "#58a6ff"

    score_color: str = "#f2cc60"

    # boundaries (computed at runtime based on width/height)


DEFAULT_CONFIG = GameConfig()

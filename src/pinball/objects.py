#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Python Pinball Game 
File: objects.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Game objects implemented with Turtle: Paddle, Ball, Walls, and Score.

Usage: 
python -m pinball 

Notes: 
- Objects manage only their own rendering and state; game loop in game.py.

===================================================================
"""
from __future__ import annotations

from dataclasses import dataclass
from turtle import Turtle

from .config import GameConfig
from .utils import clamp


@dataclass
class Paddle:
    t: Turtle
    cfg: GameConfig

    def __post_init__(self) -> None:
        self.t.hideturtle()
        self.t.shape("square")
        self.t.shapesize(stretch_wid=self.cfg.paddle_height / 20.0, stretch_len=self.cfg.paddle_width / 20.0)
        self.t.color(self.cfg.paddle_color)
        self.t.penup()
        self.reset()
        self.t.showturtle()

    def reset(self) -> None:
        self.t.goto(0, -self.cfg.height // 2 + 50)

    @property
    def half_w(self) -> float:
        return self.cfg.paddle_width / 2

    @property
    def half_h(self) -> float:
        return self.cfg.paddle_height / 2

    def move(self, dx: float) -> None:
        x, y = self.t.position()
        x = clamp(x + dx, -self.cfg.width / 2 + self.half_w + 10, self.cfg.width / 2 - self.half_w - 10)
        self.t.goto(x, y)


@dataclass
class Ball:
    t: Turtle
    cfg: GameConfig
    vx: float
    vy: float

    def __post_init__(self) -> None:
        self.t.hideturtle()
        self.t.shape("circle")
        self.t.shapesize(stretch_wid=self.cfg.ball_radius / 10.0, stretch_len=self.cfg.ball_radius / 10.0)
        self.t.color(self.cfg.ball_color)
        self.t.penup()
        self.reset()
        self.t.showturtle()

    def reset(self) -> None:
        self.t.goto(0, 0)

    def step(self) -> None:
        x, y = self.t.position()
        self.t.goto(x + self.vx, y + self.vy)

    def bounce_x(self) -> None:
        self.vx = -self.vx

    def bounce_y(self) -> None:
        self.vy = -self.vy


@dataclass
class Score:
    t: Turtle
    cfg: GameConfig
    value: int = 0

    def __post_init__(self) -> None:
        self.t.hideturtle()
        self.t.penup()
        self.t.color(self.cfg.score_color)
        self.t.goto(0, self.cfg.height // 2 - 40)
        self.draw()

    def add(self, n: int = 1) -> None:
        self.value += n
        self.draw()

    def draw(self) -> None:
        self.t.clear()
        self.t.write(f"Score: {self.value}", align="center", font=("Courier", 16, "bold"))


@dataclass
class Walls:
    t: Turtle
    cfg: GameConfig

    def __post_init__(self) -> None:
        self.t.hideturtle()
        self.t.speed(0)
        self.t.color(self.cfg.wall_color)
        self.t.pensize(3)
        self.t.penup()
        half_w, half_h = self.cfg.width // 2, self.cfg.height // 2
        self.t.goto(-half_w + 5, -half_h + 5)
        self.t.pendown()
        for _ in range(2):
            self.t.forward(self.cfg.width - 10)
            self.t.left(90)
            self.t.forward(self.cfg.height - 10)
            self.t.left(90)
        self.t.penup()

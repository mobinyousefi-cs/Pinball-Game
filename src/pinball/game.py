#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Python Pinball Game 
File: game.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Main game loop and orchestration of Turtle objects.

Usage: 
python -m pinball [--width 800] [--height 600] [--speed 7]

Notes: 
- Uses simple AABB for paddle collision. Ball speed constant.

===================================================================
"""
from __future__ import annotations

import argparse
import sys
import time
from random import choice
from turtle import Screen, Turtle

from .config import DEFAULT_CONFIG, GameConfig
from .objects import Ball, Paddle, Score, Walls
from .utils import aabb_intersect, clamp, random_heading


class Game:
    def __init__(self, cfg: GameConfig = DEFAULT_CONFIG, speed: int | None = None) -> None:
        self.cfg = cfg
        self.screen = Screen()
        self.screen.title(cfg.title)
        self.screen.setup(width=cfg.width, height=cfg.height)
        self.screen.bgcolor(cfg.bg_color)
        if speed is not None:
            self.screen.tracer(speed)
        else:
            self.screen.tracer(0)

        # Objects
        self.paddle = Paddle(Turtle(), cfg)
        heading = random_heading()
        speed = cfg.ball_speed
        self.ball = Ball(Turtle(), cfg, vx=speed * (1 if choice([True, False]) else -1), vy=speed)
        self.score = Score(Turtle(), cfg)
        self.walls = Walls(Turtle(), cfg)

        # Input
        self.screen.listen()
        self.screen.onkeypress(lambda: self.paddle.move(-cfg.paddle_speed), "Left")
        self.screen.onkeypress(lambda: self.paddle.move(cfg.paddle_speed), "Right")
        self.screen.onkeypress(self.quit, "q")
        self.screen.onkeypress(self.quit, "Q")

        self.running = True

    # ------------------------
    # Game loop
    # ------------------------
    def loop(self) -> None:
        half_w, half_h = self.cfg.width / 2, self.cfg.height / 2
        while self.running:
            self.ball.step()
            bx, by = self.ball.t.position()

            # Wall collisions (left/right)
            if bx <= -half_w + self.cfg.ball_radius + 5 or bx >= half_w - self.cfg.ball_radius - 5:
                self.ball.bounce_x()

            # Top collision
            if by >= half_h - self.cfg.ball_radius - 5:
                self.ball.bounce_y()

            # Bottom: check paddle or game over
            if by <= -half_h + self.cfg.ball_radius + 5:
                # test AABB with paddle
                px, py = self.paddle.t.position()
                hit = aabb_intersect(
                    bx,
                    by,
                    self.cfg.ball_radius * 2,
                    self.cfg.ball_radius * 2,
                    px,
                    py,
                    self.paddle.cfg.paddle_width,
                    self.paddle.cfg.paddle_height,
                )
                if hit and (by < py + self.paddle.half_h + self.cfg.ball_radius):
                    # nudge ball above paddle to avoid sticking
                    self.ball.t.sety(py + self.paddle.half_h + self.cfg.ball_radius + 1)
                    self.ball.bounce_y()
                    self.score.add(1)
                    # add slight x tweak based on where it hit the paddle
                    offset = (bx - px) / self.paddle.half_w
                    self.ball.vx += 0.05 * offset
                    self.ball.vx = clamp(self.ball.vx, -self.cfg.ball_speed * 1.5, self.cfg.ball_speed * 1.5)
                else:
                    self.game_over()
                    break

            self.screen.update()
            time.sleep(self.cfg.frame_delay_ms / 1000.0)

    def game_over(self) -> None:
        t = Turtle()
        t.hideturtle()
        t.color("#ff6b6b")
        t.penup()
        t.goto(0, 0)
        t.write(
            f"Game Over! Final Score: {self.score.value}\nPress Q to Quit",
            align="center",
            font=("Courier", 18, "bold"),
        )

    def quit(self) -> None:
        self.running = False
        try:
            self.screen.bye()
        except Exception:
            pass


# ------------------------
# CLI Entrypoint
# ------------------------

def main(*, width: int | None = None, height: int | None = None, speed: int | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run Python Pinball Game")
    parser.add_argument("--width", type=int, default=width or DEFAULT_CONFIG.width)
    parser.add_argument("--height", type=int, default=height or DEFAULT_CONFIG.height)
    parser.add_argument("--speed", type=int, default=speed or 0, help="turtle tracer speed (0 for manual updates)")
    args = parser.parse_args(sys.argv[1:])

    cfg = GameConfig(width=args.width, height=args.height)
    game = Game(cfg=cfg, speed=args.speed)
    try:
        game.loop()
    except KeyboardInterrupt:
        game.quit()

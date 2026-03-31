import pygame
import os

class Room:
    def __init__(self, bounds, name, id):
        self.bounds = bounds
        self.name = name
        self.id = id
        self.tiles_placed = []
# -*- coding: utf-8 -*-
"""
Created on Thu Apr 30 06:40:11 2026

@author: acer
"""

import random

# Distance matrix (example with 4 cities)
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

# Create random path
def create_path(n):
    path = list(range(n))
    random.shuffle(path)
    return path

# Calculate total distance (fitness)
def path_distance(path):
    total = 0
    for i in range(len(path)):
        total += dist[path[i]][path[(i+1) % len(path)]]
    return total

# Selection (choose best path)
def select(population):
    population = sorted(population, key=lambda x: path_distance(x))
    return population[:2]

# Crossover (combine two paths)
def crossover(p1, p2):
    cut = len(p1)//2
    child = p1[:cut] + [x for x in p2 if x not in p1[:cut]]
    return child

# Mutation (small change)
def mutate(path):
    i, j = random.sample(range(len(path)), 2)
    path[i], path[j] = path[j], path[i]
    return path

# Main algorithm (Dolphin + GA idea)
population = [create_path(4) for _ in range(10)]

for _ in range(100):
    p1, p2 = select(population)      # best paths (echo feedback)
    child = crossover(p1, p2)        # combine
    child = mutate(child)            # random change
    population.append(child)

# Best solution
best = min(population, key=path_distance)
print("Best Path:", best)
print("Distance:", path_distance(best))
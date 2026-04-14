#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Apr 14 22:45:50 2026

@author: naoufal
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter
import matplotlib.animation as animation

# ============================================================
# 1) Fonction basée sur ton idée
# ============================================================

def pi_via_numpy_avec_points(n, rng):
    """
    Approxime pi avec n points tirés uniformément dans [-1,1]^2
    et renvoie aussi les points et le masque d'appartenance
    au disque unité.
    """
    couples = rng.uniform(low=-1.0, high=1.0, size=(n, 2))
    C = (couples**2).sum(axis=1)
    dedans = C <= 1.0
    M = np.mean(dedans)
    return 4 * M, couples, dedans


# ============================================================
# 2) Paramètres
# ============================================================

N_values = [10, 50, 100, 200, 500, 1000, 5000, 10000, 50000, 100000, 200000, 500000, 700000, 1000000]
max_points_affiches = 10000
interval_ms = 1200
taille_points = 1

rng = np.random.default_rng()

# ============================================================
# 3) Figure
# ============================================================

fig, ax = plt.subplots(figsize=(7, 7))

def dessine_cadre():
    ax.clear()

    carre = plt.Rectangle((-1, -1), 2, 2, fill=False, lw=2)
    cercle = plt.Circle((0, 0), 1, fill=False, lw=2)

    ax.add_patch(carre)
    ax.add_patch(cercle)

    ax.set_xlim(-1.05, 1.05)
    ax.set_ylim(-1.05, 1.05)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)


def update(frame):
    n = N_values[frame]

    pi_estime, couples, dedans = pi_via_numpy_avec_points(n, rng)

    if n > max_points_affiches:
        idx = np.linspace(0, n - 1, max_points_affiches, dtype=int)
        couples = couples[idx]
        dedans = dedans[idx]

    points_dedans = couples[dedans]
    points_dehors = couples[~dedans]

    dessine_cadre()

    if len(points_dedans) > 0:
        ax.scatter(
            points_dedans[:, 0],
            points_dedans[:, 1],
            s=taille_points,
            alpha=0.7,
            label="dans le disque"
        )

    if len(points_dehors) > 0:
        ax.scatter(
            points_dehors[:, 0],
            points_dehors[:, 1],
            s=taille_points,
            alpha=0.7,
            label="hors du disque"
        )

    ax.legend(loc="upper right")
    ax.set_title(
        "Méthode de Monte Carlo pour π\n"
        f"n = {n:,}   |   π ≈ {pi_estime:.8f}   |   erreur = {abs(np.pi - pi_estime):.8f}"
    )


# ============================================================
# 4) Animation
# ============================================================

ani = FuncAnimation(
    fig,
    update,
    frames=len(N_values),
    interval=interval_ms,
    repeat=False
)

# ============================================================
# 5) Sauvegarde MP4 si ffmpeg est disponible
# ============================================================

writers_disponibles = animation.writers.list()
print("Writers disponibles :", writers_disponibles)

if "ffmpeg" in writers_disponibles:
    writer = FFMpegWriter(fps=2, bitrate=1800)
    ani.save("pi_monte_carlo.mp4", writer=writer, dpi=150)
    print("Vidéo enregistrée sous : pi_monte_carlo.mp4")
else:
    print("ffmpeg n'est pas disponible. Installe-le avec :")
    print("conda install -c conda-forge ffmpeg")

plt.show()

import os

nom_image = "pi_monte_carlo.png"
fig.savefig(nom_image, dpi=300, bbox_inches="tight")

print("Image enregistrée ici :")
print(os.path.abspath(nom_image))

 












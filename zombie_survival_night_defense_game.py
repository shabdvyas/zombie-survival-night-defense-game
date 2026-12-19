"""Zombie Survival Night Defense Game

Defend a safehouse through escalating zombie nights by placing barricades, traps and watchtowers.
Stdlib only. Run directly for a seeded autoplay demo.
"""
import math, random
from dataclasses import dataclass, field


@dataclass
class Defense:
    health: int = 100
    coins: int = 220
    towers: int = 2
    traps: int = 3
    kills: int = 0
    leaked: int = 0

def wave_size(n): return 6 + n * 4
def enemy_hp(n): return 20 + n * 9

def build(d, rng):
    actions = []
    while d.coins >= 60:
        if d.traps < d.towers * 2 and d.coins >= 40:
            d.coins -= 40; d.traps += 1; actions.append("spike trap")
        else:
            d.coins -= 60; d.towers += 1; actions.append("watchtower")
    return ", ".join(actions) or "saved coins"

def fight_wave(d, n, rng):
    enemies = wave_size(n); hp = enemy_hp(n)
    power = d.towers * 26 + d.traps * 11
    stopped = 0
    for _ in range(enemies):
        damage = power * rng.uniform(0.75, 1.2) / max(1, enemies // 4)
        if damage >= hp * rng.uniform(0.7, 1.15):
            stopped += 1
    leaked = enemies - stopped
    d.kills += stopped; d.leaked += leaked
    d.health -= leaked * 4
    d.coins += stopped * 9 + 30
    print(f"Wave {n:2d}: {enemies} zombies (HP {hp}), stopped {stopped}, "
          f"leaked {leaked}, safehouse health {max(d.health,0)}, coins {d.coins}")
    return d.health > 0

def main():
    rng = random.Random(7); d = Defense()
    print("Zombie Survival Night Defense Game - autoplay demo\n")
    for n in range(1, 13):
        print(f"Build phase {n}: {build(d, rng)} "
              f"(towers={d.towers}, traps={d.traps})")
        if not fight_wave(d, n, rng):
            print("The safehouse has fallen."); break
    else:
        print("\nVictory! All waves survived.")
    score = d.kills * 10 + max(d.health, 0) * 5 + d.coins
    print(f"Stopped {d.kills}, leaked {d.leaked}, final score {score}")


STRATEGY_TIPS = [
    "Watch the trend, not just one round: patterns beat luck.",
    "Keep a reserve for emergencies instead of spending everything.",
    "Upgrade early when you can afford it; small gains compound.",
    "When pressure rises, protect safety before chasing score.",
    "Review the final report and change one decision next run.",
]

def difficulty_curve(rounds=10):
    """Return a simple rising difficulty curve for planning."""
    curve = []
    for r in range(1, rounds + 1):
        curve.append(round(1.0 + 0.18 * r + 0.012 * r * r, 2))
    return curve

def print_strategy_tips():
    print("\nStrategy tips:")
    for i, tip in enumerate(STRATEGY_TIPS, 1):
        print(f"  {i}. {tip}")
    print("Difficulty curve:", difficulty_curve())

if __name__ == "__main__":
    main()
    print_strategy_tips()

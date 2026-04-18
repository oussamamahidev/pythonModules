import random


ALL_ACHIEVEMENTS: set[str] = {
    "First Steps", "Speed Runner", "Boss Slayer", "Treasure Hunter",
    "Survivor", "Crafting Genius", "World Savior", "Master Explorer",
    "Collector Supreme", "Untouchable", "Strategist", "Unstoppable",
    "Sharp Mind", "Hidden Path Finder",
}


def gen_player_achievements() -> set[str]:
    count = random.randint(4, 9)
    return set(random.sample((ALL_ACHIEVEMENTS), count))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")

    players = ["Alice", "Bob", "Charlie", "Dylan"]
    player_sets: dict[str, set[str]] = {}

    for name in players:
        player_sets[name] = gen_player_achievements()
        print(f"Player {name}: {player_sets[name]}")

    all_distinct: set[str] = set()
    for s in player_sets.values():
        all_distinct = all_distinct.union(s)
    print(f"\nAll distinct achievements: {all_distinct}")

    common = all_distinct.copy()
    for s in player_sets.values():
        common = common.intersection(s)
    print(f"Common achievements: {common}")

    print()
    for name in players:
        others: set[str] = set()
        for other_name, other_set in player_sets.items():
            if other_name != name:
                others = others.union(other_set)
        unique = player_sets[name].difference(others)
        print(f"Only {name} has: {unique}")

    print()
    for name in players:
        missing = ALL_ACHIEVEMENTS.difference(player_sets[name])
        print(f"{name} is missing: {missing}")

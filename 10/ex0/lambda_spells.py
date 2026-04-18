artifacts = [
    {'name': 'Fire Staff', 'power': 92, 'type': 'weapon'},
    {'name': 'Crystal Orb', 'power': 85, 'type': 'focus'},
]

spells = ['fireball', 'heal', 'shield']


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        'max_power': max(mages, key=lambda x: x['power']),
        'min_power': min(mages, key=lambda x: x['power']),
        'avg_power': sum(map(lambda x: x['power'], mages)) / len(mages)
    }


def main() -> None:
    print("Testing artifact sorter...")
    p = artifact_sorter(artifacts)
    print(
        f"{p[0]['name']} ({p[0]['power']} power)"
        f" comes before {p[1]['name']} ({p[1]['power']} power)"
    )

    print("Testing spell transformer...")
    print(*spell_transformer(spells), sep=" ")


if __name__ == "__main__":
    main()

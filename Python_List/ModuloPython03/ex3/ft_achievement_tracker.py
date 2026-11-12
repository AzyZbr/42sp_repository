import random


ACHIEVEMENTS = [
    "First Steps",
    "Master Explorer",
    "Boss Slayer",
    "Treasure Hunter",
    "World Savior",
    "Crafting Genius",
    "Collector Supreme",
    "Untouchable",
    "Unstoppable",
    "Strategist",
    "Speed Runner",
    "Survivor",
    "Sharp Mind",
    "Hidden Path Finder",
]


def gen_player_achivements() -> set[str]:
    amount = random.randint(5, 10)
    chosen = random.sample(ACHIEVEMENTS, amount)
    return set(chosen)


def main() -> None:
    print("=== Achivement Tracker System ===")

    alice = gen_player_achivements()
    bob = gen_player_achivements()
    charlie = gen_player_achivements()
    dylan = gen_player_achivements()

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    all_distinct = set.union(
        alice,
        bob,
        charlie,
        dylan
    )

    common = set.intersection(
        alice,
        bob,
        charlie,
        dylan
    )

    print(f"All distinct achievements: {all_distinct}")
    print(f"Common achievements: {common}")

    others = set.union(bob, charlie, dylan)
    print(f"Only Alice has: {set.difference(alice, others)}")

    others = set.union(alice, charlie, dylan)
    print(f"Only Bob has: {set.difference(bob, others)}")

    others = set.union(alice, bob, dylan)
    print(f"Only Charlie has: {set.difference(charlie, others)}")

    others = set.union(alice, bob, charlie)
    print(f"Only Dylan has: {set.difference(dylan, others)}")

    all_achievements = set(ACHIEVEMENTS)

    print(
        f"Alice is missing: "
        f"{set.difference(all_achievements, alice)}"
    )
    print(
        f"Bob is missing: "
        f"{set.difference(all_achievements, bob)}"
    )
    print(
        f"Charlie is missing: "
        f"{set.difference(all_achievements, charlie)}"
    )
    print(
        f"Dylan is missing: "
        f"{set.difference(all_achievements, dylan)}"
    )


if __name__ == "__main__":
    main()

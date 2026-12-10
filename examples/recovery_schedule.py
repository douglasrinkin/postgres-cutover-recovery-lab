from graphlib import TopologicalSorter


PREREQUISITES = {
    "Restore database": (),
    "Restore identity": (),
    "Start application": ("Restore database", "Restore identity"),
    "Verify order": ("Start application",),
}
DURATIONS = {
    "Restore database": 25,
    "Restore identity": 18,
    "Start application": 6,
    "Verify order": 9,
}


def finish_times(durations, prerequisites):
    tasks = durations.keys()
    if tasks != prerequisites.keys() or any(
        dependency not in tasks for dependencies in prerequisites.values() for dependency in dependencies
    ):
        raise ValueError("Each task and prerequisite needs a duration and a graph entry.")
    if any(minutes < 0 for minutes in durations.values()):
        raise ValueError("Task durations must be nonnegative.")

    finish = {}
    for task in TopologicalSorter(prerequisites).static_order():
        earliest_start = max((finish[dependency] for dependency in prerequisites[task]), default=0)
        finish[task] = earliest_start + durations[task]
    return finish


if __name__ == "__main__":
    results = finish_times(DURATIONS, PREREQUISITES)
    for task, minute in results.items():
        print(f"{task} finishes at minute {minute}")
    print(f"Total if all tasks run sequentially: {sum(DURATIONS.values())} minutes")
    print(f"Elapsed to verified order with independent restores: {results['Verify order']} minutes")

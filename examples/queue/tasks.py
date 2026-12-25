"""Small, offline exercise for the adoption guide."""


def pending(tasks):
    """Return unfinished tasks in input order."""
    return [task for task in tasks if not task["done"]]

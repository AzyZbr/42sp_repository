import importlib


def check_reagent(name: str, description: str) -> bool:
    try:
        module = importlib.import_module(name)
        version = module.__dict__["__version__"]

        print(
            f"[OK] {name} ({version}) - "
            f"{description}"
        )
        return True

    except ImportError:
        print(f"[MISSING] {name}")
        print(
            "Install with pip: "
            "pip insttal -r ex0/requirements.txt"
        )
        print(
            "Install with Poetry: "
            "poetry install"
        )
        return False


def main() -> None:
    print("REAGENT STATUS: loading reagents...")
    print("Checking dependencies:")

    pandas_ok = check_reagent(
        "pandas",
        "Data manipulation ready"
    )

    numpy_ok = check_reagent(
        "numpy",
        "Numerical computation ready"
    )

    print("pip vs Poetry:")
    print(
        "requirements.txt declares what to install; "
        "pip resolves it at install time."
    )
    print(
        "pyproject.toml declares the same constraints, "
        "and Poetry pins the resolved"
    )
    print(
        "versions in poetry.lock so every install "
        "is identical."
    )

    if pandas_ok and numpy_ok:
        print("ALL reagents present and accounted for.")
    else:
        print("Some reagents are missing.")


if __name__ == "__main__":
    main()

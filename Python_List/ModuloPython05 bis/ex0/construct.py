import os
import sys
import site


def get_global_site_packages() -> str:
    if os.name == "nt":
        return os.path.join(
            sys.base_prefix,
            "Lib",
            "site-packages"
        )

    return os.path.join(
        sys.base_prefix,
        "lib"
        f"python{sys.version_info.major}.{sys.version_info.minor}",
        "site-packages"
    )


def main() -> None:
    in_venv = sys.prefix != sys.base_prefix
    current_packages = site.getsitepackages()[0]
    global_packages = get_global_site_packages()

    if not in_venv:
        print("LABORATORY STATUS: You are working in the open")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print(f"Global package location: {global_packages}")
        print("WARNING: You are in the global environment!")
        print(
            "Every reagent you install here leaks into"
            "the whole system."
        )
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # on Unix")
        print("lab_env\\Scripts\\activate # on Windows")
        print("Then run this program again.")
        return

    print("LABORATORY STATUS: The laboratory is sealed")
    print(f"Current Python: {sys.executable}")
    print(
        "Virtual Environment: "
        f"{os.path.basename(sys.prefix)}"
    )
    print(f"Environment Path: {sys.prefix}")
    print(
        "SUCCESS: You are working in an isolated "
        "environment!"
    )
    print(
        "Safe to install reagents without affecting "
        "the global system."
    )
    print("Reagent installation path:")
    print(current_packages)
    print("Global package location:")
    print(global_packages)


if __name__ == "__main__":
    main()

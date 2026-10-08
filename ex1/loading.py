#!/usr/bin/env python3

from importlib.metadata import version, PackageNotFoundError


def verify_package(pack: str, msg: str) -> bool:
    try:
        print(f"[OK] {pack} ({version(pack)}) - {msg}")
    except PackageNotFoundError:
        print(f"[ERROR] {pack} - missing dependency")
        return False
    return True


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print()
    packages = [("pandas", "Data manipulation ready"),
                ("numpy", "Numerical computation ready"),
                ("matplotlib", "Visualization ready")]

    packages_installed = [verify_package(pack, msg) for pack, msg in packages]
    if not all(packages_installed):
        print("\nPlease install missing dependencies and try again.")
        print()
        print("To install using pip, run:")
        print("pip intall -r requirements.txt")
        print()
        print("To install using poetry, run:")
        print("poetry install\npoetry run python3 loading.py")
        return

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    # np.set_printoptions(suppress=True)
    # np.set_printoptions(formatter={'float_kind': '{:.2f}'.format})
    print("\nAnalyzing Matrix data...")
    years = np.arange(100)
    # print(years)
    money = 1000*(1.1)**years
    # print(money)
    print("Processing 100 data points...")
    df = pd.DataFrame({"Year": years, "Money": money})
    print("Generating visualization...")
    # print(df["Money"])
    plt.figure(figsize=(10, 6))
    plt.plot(df["Year"], df["Money"])
    plt.title('Compound Interest in the Matrix: 10% p.a.')
    plt.xlabel("Time (Years)")
    plt.ylabel("Amount (R$)")
    plt.ticklabel_format(style='plain')
    plt.savefig("matrix_analysis.png")
    plt.close()
    print()
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()

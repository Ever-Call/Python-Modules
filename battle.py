#!/usr/bin/env python3
from ex0 import FlameFactory, AquaFactory


if __name__ == "__main__":
    print("Testing factory")
    flameling = FlameFactory().create_base()
    pyrodon = FlameFactory().create_evolved()
    print(flameling.describe())
    print(flameling.attack())
    print(pyrodon.describe())
    print(pyrodon.attack())
    print()
    print("Testing factory")
    aquabub = AquaFactory().create_base()
    torragon = AquaFactory().create_evolved()
    print(aquabub.describe())
    print(aquabub.attack())
    print(torragon.describe())
    print(torragon.attack())
    print()
    print("Testing factory")
    print(flameling.describe())
    print("vs.")
    print(aquabub.describe())
    print("fight!")
    print(flameling.attack())
    print(aquabub.attack())

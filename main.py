#!/usr/bin/env python3
"""Write one Yelp-style review of living with its owner, from the dog."""

import os

LINE = (
    "★★★★☆ She apologises to Kevin the Roomba for bumping him, "
    "then steps over me like a rug with opinions. Still, she leaves "
    "the warm laundry out for my nap, so I renew the lease."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

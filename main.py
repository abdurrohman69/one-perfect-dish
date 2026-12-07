"""One Perfect Dish: The Indonesian Recipe — make.fun entry.

Writes a single original recipe line for Rendang Daging Sapi (Padang)
to /output/entry.txt. The line is embedded here as a literal: the
program writes exactly this text (no trailing newline), so the graded
output is byte-identical to the entry in entry.txt.
"""

import os

ENTRY = (
    "Rendang Daging Sapi (Padang): simmer 1 kg beef chuck, cut into 5 cm cubes, "
    "in 1 litre thick coconut milk with a ground paste of 10 dried red chillies, "
    "8 shallots, 5 garlic cloves, 5 cm ginger, 5 cm galangal, 3 cm turmeric, "
    "2 bruised lemongrass stalks, 3 lime leaves, 2 turmeric leaves and "
    "1 tablespoon toasted coriander over low heat for 3 to 4 hours, stirring "
    "every 15 minutes, until the sauce turns dark brown, the oil splits and the "
    "meat yields to a fork \u2014 then rest it 30 minutes and serve with warm "
    "steamed rice, the beef glossy, fragrant and meltingly tender."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

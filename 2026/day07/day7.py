# pip install z3-solver
from z3 import *

from typing import TypedDict
import sys


fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip().split("\n")


class Coordinate(TypedDict, total=False):
    is_known: bool
    coord: tuple[int, int] | None
    rule: tuple | None


def upsert(locations: dict[str, list[Coordinate]], loc: str, coord: Coordinate):
    # if loc is new, add to locations
    if loc not in locations:
        locations[loc] = [coord]
        return

    # if incoming coord is known, replace
    if coord["is_known"]:
        locations[loc] = [coord]
        return

    # if we already know loc, no action is needed
    if locations[loc][-1]["is_known"]:
        return

    # if none of previously added rules are known, append
    locations[loc].append(coord)


def parse_input(input: list[str]) -> dict[str, list[Coordinate]]:
    locations: dict[str, list[Coordinate]] = {}
    for line in input:
        loc, description = line.split(maxsplit=1)
        if description.startswith("is at"):
            r, c = map(int, description[len("is at "):].split(","))
            coord = Coordinate(is_known=True, coord=(r, c))
        elif description.startswith("is between"):
            loc1, loc2 = description[len("is between "):].split(" and ")
            coord = Coordinate(is_known=False, rule=("between", loc1, loc2))
        else:  # description := "is dr,dc from LOC"
            toks = description.split()
            dr, dc = map(int, toks[1].split(","))
            coord = Coordinate(is_known=False, rule=("from", (dr, dc), toks[-1]))
            # upsert the inverse as well
            upsert(locations, toks[-1], Coordinate(is_known=False, rule=("from", (-dr, -dc), loc)))

        upsert(locations, loc, coord)
    return locations


def create_solver(input: list[str]):
    s = Solver()

    for line in input:
        loc, description = line.split(maxsplit=1)
        loc_r, loc_c = Reals(f"{loc}_r {loc}_c")

        if description.startswith("is at"):
            r, c = map(int, description[len("is at "):].split(","))
            s.add(loc_r == r)
            s.add(loc_c == c)
        elif description.startswith("is between"):
            loc1, loc2 = description[len("is between "):].split(" and ")
            loc1_r, loc1_c = Reals(f"{loc1}_r {loc1}_c")
            loc2_r, loc2_c = Reals(f"{loc2}_r {loc2}_c")
            s.add(2 * loc_r == loc1_r + loc2_r)
            s.add(2 * loc_c == loc1_c + loc2_c)
        else:  # description := "is dr,dc from LOC"
            toks = description.split()
            dr, dc = map(int, toks[1].split(","))
            loc1_r, loc1_c = Reals(f"{toks[-1]}_r {toks[-1]}_c")
            s.add(loc_r == loc1_r + dr)
            s.add(loc_c == loc1_c + dc)

    return s


def find_coord(
    loc: str,
    locations: dict[str, list[Coordinate]],
    seen: set[str],
) -> bool:
    seen.add(loc)

    for coord in locations.get(loc, []):
        if coord["is_known"]:
            return True

        rule = coord["rule"]
        assert rule is not None

        if rule[0] == "from":
            dep = rule[-1]
            if (
                dep in seen or
                not find_coord(dep, locations, seen)
            ):
                continue

            dep_coords = locations[dep]
            assert len(dep_coords) == 1 and dep_coords[0]["is_known"] == True and dep_coords[0]["coord"] is not None
            rr, cc = dep_coords[0]["coord"]

            dr, dc = rule[1]
            locations[loc] = [Coordinate(is_known=True, coord=(rr + dr, cc + dc))]

            seen.discard(loc)
            return True

        elif rule[0] == "edge":
            # dep1 is the other edge point, and dep2 is the midpoint
            dep1, dep2 = rule[1], rule[2]
            print("edge", end=" ")
            if (
                dep1 in seen or dep2 in seen or
                not find_coord(dep1, locations, seen) or
                not find_coord(dep2, locations, seen)
            ):
                print("NOPE")
                continue
            print()

            dep1_coords = locations[dep1]
            assert len(dep1_coords) == 1 and dep1_coords[0]["is_known"] == True and dep1_coords[0]["coord"] is not None
            rr1, cc1 = dep1_coords[0]["coord"]

            dep2_coords = locations[dep2]
            assert len(dep2_coords) == 1 and dep2_coords[0]["is_known"] == True and dep2_coords[0]["coord"] is not None
            rr2, cc2 = dep2_coords[0]["coord"]

            dr, dc = rr2 - rr1, cc2 - cc1
            rr, cc = rr2 + dr, cc2 + dc
            locations[loc] = [Coordinate(is_known=True, coord=(rr, cc))]

            seen.discard(loc)
            return True

        elif rule[0] == "between":
            dep1, dep2 = rule[1], rule[2]
            if (
                dep1 in seen or dep2 in seen or
                not find_coord(dep1, locations, seen) or
                not find_coord(dep2, locations, seen)
            ):
                continue

            dep1_coords = locations[dep1]
            assert len(dep1_coords) == 1 and dep1_coords[0]["is_known"] == True and dep1_coords[0]["coord"] is not None
            rr1, cc1 = dep1_coords[0]["coord"]

            dep2_coords = locations[dep2]
            assert len(dep2_coords) == 1 and dep2_coords[0]["is_known"] == True and dep2_coords[0]["coord"] is not None
            rr2, cc2 = dep2_coords[0]["coord"]

            r, c = (rr1 + rr2) // 2, (cc1 + cc2) // 2
            locations[loc] = [Coordinate(is_known=True, coord=(r, c))]

            seen.discard(loc)
            return True

    seen.discard(loc)
    return False


locations = parse_input(input)

# part 1
if find_coord("SHOVEL", locations, set()):
    print(locations["SHOVEL"][0]["coord"])
else:
    print("Could not find coordinate for SHOVEL!!")

# part 2
s = create_solver(input)
target_r, target_c = Reals("X_r X_c")
if s.check() == sat:
    m = s.model()
    print(m[target_r], m[target_c], sep=",")
else:
    print("unsat")

import math
from typing import Any


def NULL_not_found(obj: Any) -> int:
    """Print the type of null-like objects and return 0, otherwise return 1."""
    if obj is None:
        print(f"Nothing: None {type(obj)}")
        return 0
    if isinstance(obj, float) and math.isnan(obj):
        print(f"Cheese: nan {type(obj)}")
        return 0
    if obj == 0 and not isinstance(obj, bool):
        print(f"Zero: 0 {type(obj)}")
        return 0
    if obj == "":
        print(f"Empty: {type(obj)}")
        return 0
    if obj is False:
        print(f"Fake: False {type(obj)}")
        return 0
    print("Type not Found")
    return 1

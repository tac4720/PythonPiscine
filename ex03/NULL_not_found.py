from typing import Any

def NULL_not_found(object: Any) -> int:
    if object is None:
        print(f"None : {type(object)}")
    elif type(object) is float and object != object:
        print(f"Nah : {type(object)}")
    elif type(object) is int and object == 0:
        print(f"Zero : {type(object)}")
    elif type(object) is str and object == "":
        print(f"Empty : {type(object)}")
    elif type(object) is bool and object == False:
        print(f"Fake : {type(object)}")
    else:
        print("Type not found")
        return 1
    return 0

import re
from tkinter import *


def age(value):
    if type(value) == str and re.match("\d", value):
        value = int(value)
        if 1 <= value <= 90:
            print(value)
        else:
            raise ValueError("Age must be between 1 and 90")
    else:
        raise ValueError("Age must be a number!")


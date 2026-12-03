import inspect
import os
from pathlib import Path
import httpx
from dotenv import load_dotenv


from collections import *
from heapq import *
from functools import *
from itertools import *
import re
from dataclasses import *


load_dotenv()
YEAR = os.environ.get("AOC_YEAR")
SESSION = os.environ.get("AOC_SESSION")
if not SESSION:
    raise ValueError("Set your AOC_SESSION environment variable first")


class NotTimeYet(Exception):
    pass


def load(year=YEAR, day=None):

    if day is None:
        frame = inspect.currentframe().f_back  # ty:ignore
        module = inspect.getmodule(frame)

        day = int(module.__name__.split(".")[0][3:])  # ty:ignore

    day_dir = Path.cwd() / f"days/day{day:02d}"
    if not day_dir.exists():
        raise ValueError(f"Initialize {day_dir}")

    day_input = day_dir / "input.txt"
    if day_input.exists():
        return day_input.read_text()

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    with httpx.Client(cookies={"session": SESSION}) as client:  # ty:ignore
        r = client.get(url)
        if r.status_code == 404:
            print(r)
            raise NotTimeYet(f"{year=}, {day=}")
        try:
            r.raise_for_status()
        except httpx.HTTPStatusError as e:
            print(e.response)
            raise
        with day_input.open("w") as f:
            f.write(r.text)
        return r.text

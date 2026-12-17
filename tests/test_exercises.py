"""Runs the exercises and checks their output."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def call(exercise: str, name: str, stdin: str = "", args: str = "") -> str:
    """Call the function of one exercise and return what it prints."""
    result = subprocess.run(
        [sys.executable, "-c", f"from {name} import {name}; {name}({args})"],
        cwd=ROOT / exercise, input=stdin, capture_output=True, text=True,
        check=True,
    )
    return result.stdout


def test_output() -> None:
    assert call("ex0", "ft_hello_garden") == "Hello, Garden Community!\n"
    assert "Garden: Eden" in call("ex1", "ft_garden_name", "Eden\n")


def test_arithmetic() -> None:
    assert "Plot area: 15" in call("ex2", "ft_plot_area", "5\n3\n")
    assert "Total harvest: 16" in call(
        "ex3", "ft_harvest_total", "5\n8\n3\n"
    )


def test_conditions() -> None:
    assert "ready to harvest" in call("ex4", "ft_plant_age", "61\n")
    assert "more time" in call("ex4", "ft_plant_age", "60\n")
    assert "Water the plants!" in call("ex5", "ft_water_reminder", "3\n")
    assert "Plants are fine" in call("ex5", "ft_water_reminder", "2\n")


def test_iterative_and_recursive_counts_match() -> None:
    iterative = call("ex6", "ft_count_harvest_iterative", "5\n")
    recursive = call("ex6", "ft_count_harvest_recursive", "5\n")
    assert iterative == recursive
    assert "Day 5\nHarvest time!" in iterative


def test_seed_inventory() -> None:
    def inventory(args: str) -> str:
        return call("ex7", "ft_seed_inventory", args=args)

    assert inventory("'tomato', 15, 'packets'") == (
        "Tomato seeds: 15 packets available\n"
    )
    assert "8 grams total" in inventory("'carrot', 8, 'grams'")
    assert "covers 12 square meters" in inventory("'lettuce', 12, 'area'")
    assert "Unknown unit type" in inventory("'basil', 1, 'boxes'")

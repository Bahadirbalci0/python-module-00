*This project has been created as part of the 42 curriculum by bbalci.*

# Python Module 00: Python basics

[![CI](https://github.com/Bahadirbalci0/python-module-00/actions/workflows/ci.yml/badge.svg)](https://github.com/Bahadirbalci0/python-module-00/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)
![42 project](https://img.shields.io/badge/42-project-000000?logo=42&logoColor=white)

First steps in Python: input and output, arithmetic, conditions, loops, recursion and string formatting. The exercises share a community-garden theme.

## Exercises

| File | Topic |
|---|---|
| `ex0/ft_hello_garden.py` | Defining and calling a function |
| `ex1/ft_garden_name.py` | Reading user input |
| `ex2/ft_plot_area.py` | Converting input and multiplying |
| `ex3/ft_harvest_total.py` | Adding several values |
| `ex4/ft_plant_age.py` | `if` / `else` |
| `ex5/ft_water_reminder.py` | Comparisons |
| `ex6/ft_count_harvest_iterative.py` | Counting with a `for` loop |
| `ex6/ft_count_harvest_recursive.py` | The same count with recursion |
| `ex7/ft_seed_inventory.py` | Parameters, type hints and f-strings |

## Usage

Each file defines one function with the same name as the file:

```bash
cd ex7
python3 -c "from ft_seed_inventory import *; ft_seed_inventory('tomato', 15, 'packets')"
```

```
Tomato seeds: 15 packets available
```

## Tests

```bash
pip install -r tests/requirements.txt
pytest
```

The tests and `flake8` run on every push.

## About

Part of a series of Python modules completed at 42 Istanbul. This README, the tests and
the CI configuration were added with AI assistance after the module was completed.

**Bahadır Balcı** ([@Bahadirbalci0](https://github.com/Bahadirbalci0), `bbalci` at 42 Istanbul)

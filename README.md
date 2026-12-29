# PREPOC _- Data preprocessing CLI tool for Machine Learning_

---

#### Do you waste countless hours preprocessing data for your neural network training, rewriting repeatable code for each project just so you can preprocess the data to train your models? This is your solution. Meet _PREPOC_. A light-weight python cli tool with all the necessary functionalities to process your data and get them ready for model training!

---

## Prerequisites

```bash
python>=3.15
numpy>=2.5.5
pandas>=3.1.2
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
cd src
python cli.py <path_to_csv_file>
```

**Arguments**
| Argument | Required | Description |
|---|---|---|
| `path_to_csv_file` | Yes | Path to the CSV file |

**Example**

```bash
cd src
python cli.py pharmasalesmonthly.csv
```

## Available features

**As for the features, I have implemented plenty and many more to come. The list goes as follows:**

- Description of a specific column
- Properties of each column (dtypes, null count)
- Null count
- Column(s) removal
- Filling NA/NaN values (mean, median, mode)
- Showing categorical columns
- Encoding a specific column using OneHot Encoder
- Normalization of a specific column or the whole dataset
- Standardization of a specific column or the whole dataset
- Showing N number of rows (if N > rows -> it will show the whole dataset)
- Downloading the modified dataset to a new file without interfering with the original

## Architecture

**Architecture of this project is mainly to showcase an optimal preprocessing path. Check out it [here](ARCHITECTURE.md)!**

## TODOS

- Implementation of more feature scaling functions (Robust, Mean Normalization, Max-Abs, etc.)
- Implementation of more encoding capabilties (Ordinal, Label, Hashing, Helmert, etc.)
- Feature scaling on multiple columns with a single prompt (not the whole dataset)
- Go into further detail in ARCHITECTURE.md and showcase the workflow of the tool
- GUI Implementation

## Show some love

_If you liked the project please ⭐ it. It would be greatly appreciated._

Made by _Lefter Sotiri_

Copyright (c) 2026 Lefter Sotiri. All rights reserved.

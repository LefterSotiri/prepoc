import argparse
import pandas
from pathlib import Path

from utilities import data_description, download_dataset, encoding_cat_data, feature_scaling, handling_null_values

"""Helper functions"""
from helpers import display_menu
"""End of helper functions"""


def get_csv_path():
    parser = argparse.ArgumentParser(prog='ml_preproc', description='A ML tool for fast preprocessing data!')
    parser.add_argument("csv_file", type=Path, help='path to the CSV file')
    args = parser.parse_args()
    if not args.csv_file.is_file():
        parser.error(f"file not found: {args.csv_file}")
    if args.csv_file.suffix.lower() != '.csv':
        parser.error("File type not supported. Supported file types: 'csv'")
    return args.csv_file

def read_columns(path):
    file = pandas.read_csv(path)
    if file.columns is None:
        raise SystemExit(f"CSV file is empty. {path}")
    return file.columns

def choose_target_variable(columns):
    print('Columns 👇\n')
    print(" ".join(columns))
    
    while True:
        target = input("Which is the target variable? (Press -1 to exit) ").strip()
        if target == "-1":
            raise SystemExit('Bye!')
        if target not in columns:
            print("No such column on file. Try again!")
            continue
        if input('Are you sure?(y/n)').strip().lower() == "y":
            print("Done....!")
            return target

# Global Variables
csv_path = get_csv_path()   
columns = read_columns(csv_path)
target_variable = choose_target_variable(columns)

def start_cli_sequence(df, *args):
    while True:
        print("\nTasks (Preprocessing)\n")
        MENU = {
            "1": ("Data Description", data_description.data_description_menu),
            "2": ("Handling NULL Values", handling_null_values.handling_null_values_menu),
            "3": ("Encoding Categorical Data", encoding_cat_data.encoding_categorical_data_menu),
            "4": ("Feature Scaling of the Dataset", feature_scaling.feature_scaling_menu),
            "5": ("Download the modified dataset", download_dataset.download_dataset),
            "-1": ("Exit", None)
        }
        display_menu.display_menu(MENU)
        choice = input("What do you want to do? ").strip().lower()
        if choice == "-1":
            print("Bye!👋👋")
            exit()
        if choice not in MENU:
            print("Invalid choice. Try again!")
            continue
        _, action = MENU[choice]
        print()
        if df is not None:
            action(df)
        else:
            action(pandas.read_csv(csv_path))

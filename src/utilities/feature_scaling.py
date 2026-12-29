import pandas

"""Helpers"""
from helpers import show_dataset, display_menu
"""End of helpers"""


def feature_scaling_menu(df: pandas.DataFrame, *args) -> None:
    from cli import start_cli_sequence
    MENU = {
        "1": ("Perform Normalization(MinMax Scaler)", normalization),
        "2": ("Perform Standardization(Standard Scaler)", standardization),
        "3": ("Show dataset", show_dataset.show_dataset),
        "-1": ("Go back", start_cli_sequence)
    }
    print("Tasks (Feature Scaling) 👇")
    while True:    
        display_menu.display_menu(MENU)
        choice = input("What do you want to do? ").strip().lower()
        if choice not in MENU:
            print("Invalid option. Please try again!")
            continue
        _, action = MENU[choice]
        action(df, feature_scaling_menu)

def normalization(df: pandas.DataFrame, *args) -> None:
    MENU = {
        "1": ("Normalize a specific column", None),
        "2": ("Normalize the whole dataset", None),
        "3": ("Show dataset", show_dataset.show_dataset),
        "-1": ("Go back", feature_scaling_menu)
    }
    numeric_cols = df.select_dtypes(include='number').columns
    while True:
        display_menu.display_menu(MENU)
        choice = input("What do you want to do? ")
        if choice not in MENU:
            print("Invalid option. Please try again!")
            continue
        if choice == "1":
            print("Columns 👇\n")
            print(numeric_cols)
            col_to_normalize = input("Select a column to normalize: (Press -1 to go back) ").strip()
            if col_to_normalize == "-1":
                continue
            if col_to_normalize not in numeric_cols:
                print("This column is not a valid option. Please try again")
                continue
            col = df[col_to_normalize]
            df[col_to_normalize] = (col - col.min()) / (col.max() - col.min())
            print("Done....")
            continue
        if choice == "2":
            for col in numeric_cols:
                df[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())
            print("Done....")
            continue
        else:
            _, action = MENU[choice]
            print()
            action(df, normalization)
            
            
def standardization(df: pandas.DataFrame, *args) -> None:
    MENU = {
        "1": ("Standardize a specific column", None),
        "2": ("Standardize the whole dataset", None),
        "3": ("Show dataset", show_dataset.show_dataset),
        "-1": ("Go back", feature_scaling_menu)
    }
    numeric_cols = df.select_dtypes(include='number').columns
    while True:
        display_menu.display_menu(MENU)
        choice = input("What do you want to do? ")
        if choice not in MENU:
            print("Invalid option. Please try again!")
            continue
        if choice == "1":
            print("Columns 👇\n")
            print(numeric_cols)
            col_to_normalize = input("Select a column to standardize: (Press -1 to go back) ").strip()
            if col_to_normalize == "-1":
                continue
            if col_to_normalize not in numeric_cols:
                print("This column is not a valid option. Please try again")
                continue
            col = df[col_to_normalize]
            df[col_to_normalize] = (col - col.mean()) / col.std()
            print("Done....")
            continue
        if choice == "2":
            for col in numeric_cols:
                df[col] = (df[col] - df[col].mean()) / df[col].std()
            print("Done....")
            continue
        else:
            _, action = MENU[choice]
            print()
            action(df, standardization)
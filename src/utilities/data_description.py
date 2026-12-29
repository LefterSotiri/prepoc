import pandas

"""Helpers"""
from helpers import show_dataset, display_menu
"""End of helpers"""

def data_description_menu(df: pandas.DataFrame, *args) -> None:
    from cli import start_cli_sequence
    MENU = {
        "1": ("Describe a specific column", describe_a_column),
        "2": ("Show Properties of each column", properties_of_column),
        "3": ("Show the dataset", show_dataset.show_dataset),
        "-1": ("Go back", start_cli_sequence)
    }
    while True:
        print("Tasks (Data Description) 👇\n")
        display_menu.display_menu(MENU)  
        choice = input("What you want to do? ").strip().lower()
        if choice not in MENU:
            print("Invalid option. Please try again!\n")
            continue
        _, action = MENU[choice]
        print()
        action(df, data_description_menu)
    
    
def describe_a_column(df: pandas.DataFrame, *args) -> None:
    print(" ".join(df.columns))
    while True:
        col = input("Which column? ").strip()
        if col == "-1":
            raise SystemExit("Invalid argument. -1 is used for system exit.")
        if col not in df.columns:
            print("Invalid column. Please try again!")
            continue
        else:
            print(df[col].describe())
            data_description_menu(df, args)
            return
    
           
def properties_of_column(df: pandas.DataFrame, *args) -> None:
    print(df.describe(include="all"))
    print()
    print(df.info(verbose=True))
    data_description_menu(df, args)
    return
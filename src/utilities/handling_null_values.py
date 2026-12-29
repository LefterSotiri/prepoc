import pandas

"""Start of helpers"""
from helpers import show_dataset, display_menu
"""End of helpers"""


def handling_null_values_menu(df: pandas.DataFrame, *args) -> None:
    from cli import start_cli_sequence
    MENU = {
        "1": ("Show number of Null values", show_number_of_null_values),
        "2": ("Remove columns", remove_columns),
        "3": ("Fill Null Values (with mean)", fill_na_values_mean),
        "4": ("Fill Null Values (with median)", fill_na_values_median),
        "5": ("Fill Null Values (with mode)", fill_na_values_mode),
        "6": ("Show the Dataset", show_dataset.show_dataset),
        "-1": ("Go back.", start_cli_sequence)
    }
    print("Tasks (Handling Null Values) 👇\n")
    while True:
        display_menu.display_menu(MENU)
        choice = input("What you want to do? ").strip()
        if choice not in MENU:
            print("Invalid option. Please try again!")
            continue
        _, action = MENU[choice]
        action(df, handling_null_values_menu)

def show_number_of_null_values(df: pandas.DataFrame, *args) -> None:
    final_output = f"NULL values of each column:\n"
    for col in df.columns:
        final_output += f"{col.ljust(20)}{sum(df[col].isna())}\n"
    print(final_output + "\n")
    handling_null_values_menu(df, args)

def remove_columns(df: pandas.DataFrame, *args) -> None:
    print("Columns 👇\n")
    print()
    print(" ".join(df.columns))
    while True:
        cols_to_remove = input("Enter all the column(s) you want to remove (Press -1 to go back) ").strip()
        if cols_to_remove.split(" ")[0] == "-1":
            handling_null_values_menu(df, args)
            return 
        if input('Are you sure?(y/n)').strip().lower() == "y":
            cols_to_remove = cols_to_remove.split(" ")
            for col in cols_to_remove:
                if col not in df.columns:
                    print(f"Column '{col}' not found in dataset please try again!")
                    break
            df = df.drop(columns=cols_to_remove)
            
            print("Done....")
            handling_null_values_menu(df, args)
            return

def fill_na_values_mean(df: pandas.DataFrame, *args) -> None:
    print("Columns 👇\n")
    print()
    print(" ".join(df.columns))
    while True:
        col = input("Enter the column name (Press -1 to go back) ").strip()
        if col == "-1":
            handling_null_values_menu(df, args)
            return 
        if input('Are you sure?(y/n)').strip().lower() == "y":
            df[col] = df[col].fillna(df[col].mean())
            handling_null_values_menu(df, args)
            return
    
def fill_na_values_median(df: pandas.DataFrame, *args) -> None:
    print("Columns 👇\n")
    print()
    print(" ".join(df.columns))
    while True:
        col = input("Enter the column name (Press -1 to go back) ").strip()
        if col == "-1":
            handling_null_values_menu(df, args)
            return 
        if input('Are you sure?(y/n)').strip().lower() == "y":
            df[col] = df[col].fillna(df[col].median())
            handling_null_values_menu(df, args)
            return
    
    
def fill_na_values_mode(df: pandas.DataFrame, *args) -> None:
    print("Columns 👇\n")
    print()
    print(" ".join(df.columns))
    while True:
        col = input("Enter the column name (Press -1 to go back) ").strip()
        if col == "-1":
            handling_null_values_menu(df, args)
            return 
        if input('Are you sure?(y/n)').strip().lower() == "y":
            df[col] = df[col].fillna(df[col].mode()[0])
            handling_null_values_menu(df, args)
            return
    
    
    

        
        
        
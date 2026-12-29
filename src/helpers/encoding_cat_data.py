import pandas

"""Start of helpers"""
from helpers import show_dataset, display_menu
"""End of helpers"""


def encoding_categorical_data_menu(df: pandas.DataFrame, *args) -> None:
    from cli import start_cli_sequence
    MENU = {
        "1": ("Show categorical columns", show_categorical_columns),
        "2": ("Perform One Hot encoding", perform_one_hot_encoding),
        "3": ("Show the dataset", show_dataset.show_dataset),
        "-1": ("Go back", start_cli_sequence)
    }
    print("Tasks (Encoding Categorical Data) 👇\n")
    while True:
        display_menu.display_menu(MENU)
        choice = input("What you want to do? ").strip().lower()
        if choice not in MENU:
            print("Invalid option. Please try again!")
            continue
        _, action = MENU[choice]
        action(df, encoding_categorical_data_menu)
        
def show_categorical_columns(df: pandas.DataFrame, *args) -> None:
    cat_cols = df.select_dtypes(include=['object'], exclude=['number']).columns
    final_output = f"Categorical Column  Unique Values\n"
    for col in cat_cols:
        final_output += f"{col.ljust(30)}{len(df[col].unique())}\n"
    print("\n")
    print(final_output)
    encoding_categorical_data_menu(df, args)

def perform_one_hot_encoding(df: pandas.DataFrame, *args) -> None:
    cat_cols = df.select_dtypes(include=['object'], exclude=['number']).columns
    print("Categorical columns 👇\n")
    print()
    print(" ".join(cat_cols))
    while True:
        col_to_encode = input("Enter the name of the column to encode (Press -1 to go back)").strip().lower()
        if col_to_encode.split(" ")[0] == "-1":
            encoding_categorical_data_menu(df, args)
            return 
        if col_to_encode not in cat_cols:
            print("Invalid selected column. Please try again!")
            continue
        if input('Are you sure?(y/n)').strip().lower() == "y":
            df = pandas.get_dummies(df, columns=[col_to_encode], drop_first=True)
            print("Done....")
            encoding_categorical_data_menu(df, args)
            df.to_csv()
            return
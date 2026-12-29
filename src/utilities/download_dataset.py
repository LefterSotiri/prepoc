import pandas
def download_dataset(df: pandas.DataFrame) -> None:
    from cli import start_cli_sequence
    while True:
        filename = input("Please enter the desired FILENAME: (Press -1 to go back) ")
        if filename == "-1":
            start_cli_sequence(df)
        if filename is None or not filename:
            print("FILENAME cannot be empty. Please try again!")
            continue
        df.to_csv(f"{filename}.csv")
        print(f"Modified dataset was successfully saved to {filename}.csv")
        return
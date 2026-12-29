import pandas
def show_dataset(df: pandas.DataFrame, menu_func: function, *args) -> None:
    while True:
        row_count = input("How many rows (>0) to print? (Press -1 to go back) ").strip().lower()
        if row_count == "-1":
            menu_func(df, args)
            return
        if int(row_count) <= 0:
            print("Invalid number of rows. Please insert a positive number!")
        if int(row_count) > len(df.index):
            print(df)
            menu_func(df, args)
        print(df.head(int(row_count)))
        print()
        return
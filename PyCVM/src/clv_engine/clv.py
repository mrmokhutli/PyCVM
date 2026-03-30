import pandas as pd

class CLVEngine:
    def __init__(self, df, customer_id_col, date_col, amount_col):
        self.df = df.copy()
        self.customer_id_col = customer_id_col
        self.date_col = date_col
        self.amount_col = amount_col
        self.df[self.date_col] = pd.to_datetime(self.df[self.date_col])

    def basic_clv(self):
        return self.df.groupby(self.customer_id_col)[self.amount_col].sum().reset_index(name="clv")

import pandas as pd
from utils import calculate_risk

def load_and_process_data():
    # Load data
    accounts_df = pd.read_csv("data/accounts.csv")
    usage_df = pd.read_csv("data/usage_metrics.csv")
    tickets_df = pd.read_csv("data/support_tickets.csv")
    nps_df = pd.read_csv("data/nps_responses.csv")

    #  Rename account_id → customer_id 
    accounts_df.rename(columns={"account_id": "customer_id"}, inplace=True)
    usage_df.rename(columns={"account_id": "customer_id"}, inplace=True)
    tickets_df.rename(columns={"account_id": "customer_id"}, inplace=True)
    nps_df.rename(columns={"account_id": "customer_id"}, inplace=True)

    #  Usage calculation (use api_calls)
    usage_grouped = usage_df.groupby("customer_id")["api_calls"].mean().reset_index()
    usage_grouped.rename(columns={"api_calls": "avg_usage"}, inplace=True)

    #  Ticket aggregation
    ticket_counts = tickets_df.groupby("customer_id").size().reset_index(name="ticket_count")

    #  NPS score fix (rename column)
    nps_df.rename(columns={"score": "nps_score"}, inplace=True)

    #  Merge all
    df = accounts_df.merge(usage_grouped, on="customer_id", how="left")
    df = df.merge(ticket_counts, on="customer_id", how="left")
    df = df.merge(nps_df, on="customer_id", how="left")

    df.fillna(0, inplace=True)

    #  Risk calculation
    df[["risk", "reason"]] = df.apply(
        lambda row: calculate_risk(row), axis=1, result_type="expand"
    )

    return df
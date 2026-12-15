from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data/clean/tickets_clean.csv"; OUT=ROOT/"reports"; IMG=ROOT/"visuals"
OUT.mkdir(exist_ok=True); IMG.mkdir(exist_ok=True)

def main():
    df=pd.read_csv(DATA,parse_dates=["created_at","closed_at"]); closed=df[df.resolution_hours.notna()]
    kpis={"total_tickets":len(df),"closed_tickets":len(closed),
      "average_resolution_hours":round(closed.resolution_hours.mean(),2),
      "sla_breach_pct":round(100*closed.sla_breached.dropna().mean(),2),
      "reopened_tickets":int(df.reopened.sum()),
      "unresolved_or_missing_close_time":int(df.closed_at.isna().sum()),
      "weekend_created_tickets":int(df.created_at.dt.dayofweek.ge(5).sum())}
    pd.DataFrame([kpis]).to_csv(OUT/"kpi_summary.csv",index=False)
    df.groupby("priority").size().rename("ticket_count").to_csv(OUT/"tickets_by_priority.csv")
    df.groupby("category").size().rename("ticket_count").to_csv(OUT/"tickets_by_category.csv")
    sample=closed.head(20).copy()
    sample["manual_resolution_hours"]=((sample.closed_at-sample.created_at).dt.total_seconds()/3600).round(2)
    sample["duration_match"]=(sample.manual_resolution_hours-sample.resolution_hours).abs()<=.01
    sample[["ticket_id","created_at","closed_at","resolution_hours","manual_resolution_hours","duration_match"]].to_csv(OUT/"manual_verification.csv",index=False)
    for col in ["priority","category","status"]:
        ax=df[col].value_counts().plot(kind="bar",figsize=(8,5),title=f"Tickets by {col.title()}")
        ax.set_xlabel(col.title()); ax.set_ylabel("Number of tickets"); plt.tight_layout()
        plt.savefig(IMG/f"tickets_by_{col}.png",dpi=150); plt.close()
    monthly=df.dropna(subset=["created_at"]).assign(month=lambda x:x.created_at.dt.to_period("M").astype(str)).groupby("month").size()
    ax=monthly.plot(kind="line",marker="o",figsize=(10,5),title="Monthly Ticket Volume")
    ax.set_xlabel("Month"); ax.set_ylabel("Number of tickets"); plt.xticks(rotation=45); plt.tight_layout()
    plt.savefig(IMG/"monthly_ticket_volume.png",dpi=150); plt.close()
    print(pd.Series(kpis).to_string())
if __name__=="__main__": main()

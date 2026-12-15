from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
N = 500
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw"
OUT.mkdir(parents=True, exist_ok=True)

def main():
    rng = np.random.default_rng(SEED)
    priorities = rng.choice(["Critical", "High", "Medium", "Low"], N, p=[.10,.25,.45,.20])
    categories = rng.choice(["Network", "Hardware", "Software", "Access", "Email"], N)
    statuses = rng.choice(["Closed", "Resolved", "In Progress", "Open"], N, p=[.48,.25,.15,.12])
    created = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365*2, N), unit="D") + pd.to_timedelta(rng.integers(0,1440,N),unit="m")
    durations = rng.gamma(shape=2.2, scale=9, size=N)
    closed = [c + pd.Timedelta(hours=float(h)) if s in ("Closed","Resolved") else pd.NaT for c,h,s in zip(created,durations,statuses)]
    df = pd.DataFrame({
        "ticket_id":[f"TKT{i:05d}" for i in range(1,N+1)],
        "created_at":created.astype(str), "closed_at":[x.isoformat() if pd.notna(x) else "" for x in closed],
        "priority":priorities, "category":categories, "status":statuses,
        "assignee_group":rng.choice(["Service Desk","Network Team","Applications","End User Computing"],N),
        "reopened":rng.choice([0,1],N,p=[.88,.12])
    })
    df.loc[5,"priority"]=" high "; df.loc[12,"category"]="network"; df.loc[19,"status"]="in progress"
    df.loc[23,"assignee_group"]=""; df.loc[31,"closed_at"]="not-a-date"; df.loc[44,"created_at"]=""
    df.loc[55,"ticket_id"]=df.loc[54,"ticket_id"]; df.loc[70,"priority"]="Urgent"
    df.loc[88,"reopened"]=3; df.loc[101,"created_at"]="2026-15-40"
    df.to_csv(OUT/"tickets_raw.csv",index=False)
    print(f"Wrote {len(df)} synthetic rows (seed={SEED}).")

if __name__ == "__main__": main()

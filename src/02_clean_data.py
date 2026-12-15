from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data/raw/tickets_raw.csv"; OUT=ROOT/"data/clean"
OUT.mkdir(parents=True,exist_ok=True)
TARGET={"Critical":4,"High":8,"Medium":24,"Low":72}
VALID={"priority":set(TARGET),"category":{"Network","Hardware","Software","Access","Email"},
       "status":{"Open","In Progress","Resolved","Closed"}}

def main():
    df=pd.read_csv(RAW,dtype={"ticket_id":"string"}); log=[]
    def record(issue,rule,count): log.append({"issue":issue,"rule_applied":rule,"rows_affected":int(count)})
    before=len(df); df["ticket_id"]=df["ticket_id"].str.strip()
    dup=df["ticket_id"].duplicated(keep="first")
    record("duplicate ticket_id","Keep first occurrence; log duplicate count",dup.sum())
    df=df.loc[~dup].copy()
    for col in ["priority","category","status","assignee_group"]:
        old=df[col].copy(); df[col]=df[col].astype("string").str.strip().str.title()
        record(f"inconsistent {col} text","Trim whitespace and title-case labels",old.fillna("").ne(df[col].fillna("")).sum())
    for col in ["created_at","closed_at"]:
        parsed=pd.to_datetime(df[col],errors="coerce")
        record(f"missing/invalid {col}","Parse as datetime; invalid and blank values become null",parsed.isna().sum())
        df[col]=parsed
    for col,valid in VALID.items():
        bad=~df[col].isin(valid)
        record(f"invalid {col}","Map unrecognised values to Unknown; retain row",bad.sum())
        df.loc[bad,col]="Unknown"
    missing_id=df.ticket_id.isna() | df.ticket_id.eq("")
    record("missing ticket_id","Assign stable UNKNOWN_ROW key",missing_id.sum())
    df.loc[missing_id,"ticket_id"]=[f"UNKNOWN_{i}" for i in range(int(missing_id.sum()))]
    df["reopened"]=pd.to_numeric(df["reopened"],errors="coerce")
    bad=~df.reopened.isin([0,1]); record("invalid reopened flag","Set invalid flags to 0 and log",bad.sum())
    df.loc[bad,"reopened"]=0; df["reopened"]=df.reopened.fillna(0).astype(int)
    missing=df.assignee_group.isna() | df.assignee_group.eq("")
    record("missing assignee_group","Replace blank group with Unassigned",missing.sum())
    df.loc[missing,"assignee_group"]="Unassigned"
    df["sla_target_hours"]=df.priority.map(TARGET)
    valid_dates=df.created_at.notna() & df.closed_at.notna() & (df.closed_at>=df.created_at)
    invalid_order=df.created_at.notna() & df.closed_at.notna() & (df.closed_at<df.created_at)
    record("closure before creation","Keep row; set duration and SLA result null",invalid_order.sum())
    df["resolution_hours"]=((df.closed_at-df.created_at).dt.total_seconds()/3600).where(valid_dates).round(2)
    df["sla_breached"]=pd.NA
    eligible=df.resolution_hours.notna() & df.sla_target_hours.notna()
    df.loc[eligible,"sla_breached"]=(df.loc[eligible,"resolution_hours"]>df.loc[eligible,"sla_target_hours"]).astype(int)
    df["reopened"]=df.reopened.astype(bool)
    df.to_csv(OUT/"tickets_clean.csv",index=False)
    pd.DataFrame(log).to_csv(OUT/"data_quality_log.csv",index=False)
    print(f"Raw rows: {before}; clean rows: {len(df)}; duplicates removed: {int(dup.sum())}")
if __name__=="__main__": main()

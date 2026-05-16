import pandas as pd
from .utils import rag_status

def calculate_performance(db):
    df = pd.read_sql_query("SELECT * FROM tasks", db)

    if df.empty:
        return []

    df['due_date'] = pd.to_datetime(df['due_date'])
    df['completed_date'] = pd.to_datetime(df['completed_date'])

    total = df.groupby('employee_id')['task_id'].count()
    completed = df[df['status'] == 'completed'].groupby('employee_id')['task_id'].count()

    completion_rate = (completed / total).fillna(0)

    df['on_time'] = df['completed_date'] <= df['due_date']
    on_time_rate = df[df['status'] == 'completed'].groupby('employee_id')['on_time'].mean()

    df['delay'] = (df['completed_date'] - df['due_date']).dt.days
    avg_delay = df.groupby('employee_id')['delay'].mean().fillna(0)

    result = pd.DataFrame({
        "completion_rate": completion_rate,
        "on_time_rate": on_time_rate,
        "avg_delay": avg_delay
    }).fillna(0)

    # Productivity Score
    result["score"] = (
        result["completion_rate"] * 0.4 +
        result["on_time_rate"] * 0.4 -
        (result["avg_delay"] / 10) * 0.2
    )

    result["rag"] = result["score"].apply(rag_status)

    return result.reset_index().to_dict(orient="records")
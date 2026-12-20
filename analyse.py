from pathlib import Path
import sqlite3
import pandas as pd

def clean(raw):
    df = raw.drop_duplicates().copy()
    assert df.id.is_unique and df.id.notna().all(), 'Invalid or conflicting IDs'
    assert df.status.isin(['Delivered', 'Cancelled']).all()
    assert df.amount.gt(0).all() and df.promise.gt(0).all()
    assert df.loc[df.status.eq('Delivered'), 'minutes'].gt(0).all()
    df['day'] = pd.to_datetime(df.day).dt.strftime('%Y-%m-%d')
    assert not df[['day', 'city', 'slot']].isna().any().any()
    return df

def aggregate(df):
    with sqlite3.connect(':memory:') as db:
        df.to_sql('orders', db, index=False)
        return pd.read_sql_query(Path('metrics.sql').read_text(), db)

if __name__ == '__main__':
    raw = pd.read_csv('orders.csv')
    df = clean(raw)
    summary = aggregate(df)
    delivered = df[df.status == 'Delivered']
    assert summary.sales.sum() == delivered.amount.sum()
    assert summary.late.sum() == (delivered.minutes > delivered.promise).sum()
    summary.to_csv('summary.csv', index=False)
    page = Path('template.html').read_text(encoding='utf8')
    data = summary.to_json(orient='records').replace('<', r'\u003c')
    Path('index.html').write_text(page.replace('DATA_HERE', data), encoding='utf8')
    print(len(raw)-len(df), 'duplicates removed')
    print(summary.groupby(['city','slot'])[['late','delivered']].sum())

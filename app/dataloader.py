import pandas as pd

def load_messages(csv_path):
    df = pd.read_csv(csv_path, header=None)

    messages = []

    for _, row in df.iterrows():
        conv = str(row[0])
        msgs = conv.split("\n")
        msgs = [m.strip() for m in msgs if m.strip()]
        messages.extend(msgs)

    print(f"✅ Total messages loaded: {len(messages)}")
    return messages
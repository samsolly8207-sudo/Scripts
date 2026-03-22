def add_targets(df):
    # Future return (30 days)
    df['target_return'] = df['close'].shift(-30) / df['close'] - 1

    # Risk = volatility
    df['risk'] = df['returns'].rolling(30).std()

    # Loss probability (more realistic)
    df['loss'] = (df['target_return'] < -0.02).astype(int)

    df.dropna(inplace=True)
    return df
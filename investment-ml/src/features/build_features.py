import ta

def add_features(df):
    df = df.sort_values(['asset_id', 'date'])

    # Basic returns
    df['returns'] = df['close'].pct_change(fill_method=None)

    # Technical indicators
    df['rsi'] = ta.momentum.RSIIndicator(df['close']).rsi()
    df['macd'] = ta.trend.MACD(df['close']).macd()
    df['volatility'] = df['returns'].rolling(14).std()

    # Moving averages
    df['ma_10'] = df['close'].rolling(10).mean()
    df['ma_50'] = df['close'].rolling(50).mean()
    df['ma_200'] = df['close'].rolling(200).mean()

    # Extra signals
    df['momentum'] = df['close'] - df['close'].shift(10)
    df['price_change'] = df['close'] - df['open']

    df.dropna(inplace=True)
    return df
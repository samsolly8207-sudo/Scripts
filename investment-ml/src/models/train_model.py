# Train per asset_type instead of asset_id
for asset_type in df['asset_type'].unique():
    print(f"\nTraining for category: {asset_type}")

    category_df = df[df['asset_type'] == asset_type].copy()

    # Use recent data
    category_df = category_df.sort_values(['asset_id', 'date'])
    category_df = category_df.groupby('asset_id').tail(2000)

    if len(category_df) < 100:
        print("Skipping (not enough data)")
        continue

    # Time-based split
    split = int(len(category_df) * 0.8)
    train_df = category_df[:split]
    test_df = category_df[split:]

    X_train = train_df[features]
    X_test = test_df[features]

    y_return_train = train_df['target_return']
    y_return_test = test_df['target_return']

    y_risk_train = train_df['risk']
    y_risk_test = test_df['risk']

    y_loss_train = train_df['loss']
    y_loss_test = test_df['loss']

    # Models
    model_return = XGBRegressor(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8
    )

    model_risk = XGBRegressor(n_estimators=200, max_depth=5)
    model_loss = XGBClassifier(n_estimators=200, max_depth=5)

    # Train
    model_return.fit(X_train, y_return_train)
    model_risk.fit(X_train, y_risk_train)
    model_loss.fit(X_train, y_loss_train)

    # Evaluate
    return_preds = model_return.predict(X_test)
    loss_preds = model_loss.predict(X_test)

    print("Return RMSE:", mean_squared_error(y_return_test, return_preds))
    print("Loss Accuracy:", accuracy_score(y_loss_test, loss_preds))

    # Save CATEGORY models
    joblib.dump(model_return, f"models/{asset_type}_return.pkl")
    joblib.dump(model_risk, f"models/{asset_type}_risk.pkl")
    joblib.dump(model_loss, f"models/{asset_type}_loss.pkl")
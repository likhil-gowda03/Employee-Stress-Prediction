import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import joblib

def retrain_model_without_bio_metrics():
    """
    Retrain the stress prediction model without blood pressure and body temperature
    """
    print("🔄 Retraining the stress prediction model without biological metrics...")
    print("=" * 70)
    
    # Load the dataset
    df = pd.read_csv('modified_employee_stress_dataset.csv')
    print(f"Original dataset shape: {df.shape}")
    
    # Clean the data
    # Drop rows where stress level is 4 (outlier with only 1 sample)
    df_clean = df[df['Stress Level'] != 4].copy()
    
    # Handle missing values by filling with median for numerical columns
    numerical_cols = ['Age', 'Hours Worked', 'Sleeping Hours', 'Meetings per Day', 'Credit Received']
    for col in numerical_cols:
        df_clean[col] = df_clean[col].fillna(df_clean[col].median())
    
    print(f"Cleaned dataset shape: {df_clean.shape}")
    print(f"Stress level distribution:")
    print(df_clean['Stress Level'].value_counts().sort_index())
    
    # Select features excluding Blood Pressure and Body Temperature
    feature_columns = ['Age', 'Hours Worked', 'Sleeping Hours', 'Meetings per Day', 'Credit Received']
    X = df_clean[feature_columns]
    y = df_clean['Stress Level']
    
    print(f"\n📊 Features used for training: {feature_columns}")
    print(f"Feature matrix shape: {X.shape}")
    print(f"Target variable shape: {y.shape}")
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print(f"\nTraining set shape: {X_train.shape}")
    print(f"Test set shape: {X_test.shape}")
    
    # Create and train the Random Forest model
    rf_model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        class_weight='balanced'  # Handle class imbalance
    )
    
    print("\n🤖 Training the Random Forest model...")
    rf_model.fit(X_train, y_train)
    
    # Make predictions
    y_pred = rf_model.predict(X_test)
    
    # Evaluate the model
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\n✅ Model Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
    
    print(f"\n📈 Classification Report:")
    print(classification_report(y_test, y_pred))
    
    print(f"\n🔍 Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': feature_columns,
        'importance': rf_model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(f"\n📊 Feature Importance:")
    print(feature_importance)
    
    # Save the new model
    model_filename = 'random_forest_model_no_bio.pkl'
    joblib.dump(rf_model, model_filename)
    print(f"\n💾 New model saved as: {model_filename}")
    
    # Test with sample predictions
    print(f"\n🧪 Testing with sample predictions:")
    sample_data = [
        [35, 12, 6, 3, 2],  # Age=35, Hours=12, Sleep=6, Meetings=3, Credit=2
        [45, 8, 7, 2, 1],   # Age=45, Hours=8, Sleep=7, Meetings=2, Credit=1
        [25, 15, 4, 5, 1]   # Age=25, Hours=15, Sleep=4, Meetings=5, Credit=1
    ]
    
    predictions = rf_model.predict(sample_data)
    prediction_mapping = {0: 'low/normal', 1: 'medium', 2: 'high'}
    
    for i, (data, pred) in enumerate(zip(sample_data, predictions)):
        print(f"Sample {i+1}: {dict(zip(feature_columns, data))} -> Stress Level: {prediction_mapping[pred]}")
    
    return rf_model, feature_columns, accuracy

if __name__ == "__main__":
    model, features, acc = retrain_model_without_bio_metrics()
    print(f"\n🎉 Model retraining completed successfully!")
    print(f"📊 Final accuracy: {acc:.4f}")
    print(f"🔧 Features used: {features}")
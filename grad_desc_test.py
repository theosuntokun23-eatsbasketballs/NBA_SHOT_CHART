import numpy as np
from sklearn.linear_model import SGDRegressor

# 1. Initialize online regression model
model = SGDRegressor(learning_rate='constant', eta0=0.01)

# 2. Define fixed input features
features = [1.5, 2.0, 3.1]

# 3. Initialize with dummy shape (matches 3 features)
X_dummy = np.array([features])
y_dummy = np.array([0.0])
model.partial_fit(X_dummy, y_dummy)


def train_step(input_variables, target_estimation):
    X = np.array([input_variables])
    y = np.array([target_estimation])

    # 1. Predict based on current state
    prediction = model.predict(X)[0]

    # 2. Update weights incrementally based on the target
    model.partial_fit(X, y)

    return prediction


# 4. Continuous feedback loop
while True:
    target_input = input("Enter target number (or 'q' to quit): ")
    if target_input.lower() == 'q':
        break

    user_target = float(target_input)

    # Pass features and target into the step function
    pred = train_step(features, user_target)

    print(f"Model Predicted: {pred:.2f} | Your Target: {user_target}\n")
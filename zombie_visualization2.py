import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Define gun types with their properties
GUN_TYPES = {
    "M416": 1,
    "Uzi": 2,
    "Sniper": 3,
    "SMG": 4,
    "Shotgun": 5,
    "Pistol": 6
}

def get_gun_properties(gun):
    """Define specific properties for each gun affecting zombie spawning."""
    if gun == "Uzi":
        return 1, 0.9, 0.7  # Close-range, high fire rate, high zombie density
    elif gun == "Sniper":
        return 3, 0.3, 0.1  # Long-range, low fire rate, low zombie density
    elif gun == "Shotgun":
        return 5, 0.5, 0.5  # Medium-range, medium fire rate, moderate zombie density
    else:
        return 2, 0.6, 0.4  # Default settings

# Define Neural Network
class ZombieNet(nn.Module):
    def __init__(self):
        super(ZombieNet, self).__init__()
        self.fc1 = nn.Linear(3, 10)
        self.fc2 = nn.Linear(10, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = self.fc2(x)
        return self.sigmoid(x) * 100  # Scale output

# Initialize Model
model = ZombieNet()

# Generate Dataset
np.random.seed(42)
data = []
for _ in range(50000):
    gun = np.random.choice(list(GUN_TYPES.keys()))
    gun_type = GUN_TYPES[gun]
    mag_size = np.random.randint(10, 50)  # Larger magazine size
    fire_rate = np.random.uniform(0.1, 1.0)
    difficulty_factor = get_gun_properties(gun)[2]
    zombies = int((fire_rate * mag_size * difficulty_factor) + np.random.randint(5, 15))
    data.append([gun_type, mag_size, fire_rate, zombies])

df = pd.DataFrame(data, columns=["Gun Type", "Magazine Size", "Fire Rate", "Zombies"])
df.to_csv("zombie_training_data.csv", index=False)

# Load Training Data
X_train = torch.tensor(df.iloc[:, :-1].values, dtype=torch.float32)
Y_train = torch.tensor(df.iloc[:, -1].values.reshape(-1, 1), dtype=torch.float32)

# Define Loss & Optimizer
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-5)

# Train Model
for epoch in range(1000):
    optimizer.zero_grad()
    output = model(X_train)
    loss = criterion(output, Y_train)
    loss.backward()
    optimizer.step()

# User Input Loop
while True:
    try:
        gun_name = input(f"Enter Gun Name {list(GUN_TYPES.keys())}: ").strip()
        if gun_name not in GUN_TYPES:
            print("❌ Invalid gun name!")
            continue
        gun_type = GUN_TYPES[gun_name]
        mag_size = float(input("Enter Magazine Capacity (10-50): "))
        fire_rate = float(input("Enter Fire Rate (0.1-1.0): "))

        # Predict Zombies
        input_tensor = torch.tensor([[gun_type, mag_size, fire_rate]], dtype=torch.float32)
        num_zombies = int(model(input_tensor).item())
        print(f"🔴 Estimated Zombies: {num_zombies}")

        # Plot Setup
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.set_facecolor("black")
        ax.set_xlabel("Gun Type", color="white")
        ax.set_ylabel("Magazine Size", color="white")
        ax.set_title("Zombie Distribution", color="white")
        ax.tick_params(colors="white")

        # Adjust zombie spread based on gun type
        spread_factor = get_gun_properties(gun_name)[1]
        x_vals = np.random.normal(gun_type, spread_factor, num_zombies)
        y_vals = np.random.normal(mag_size, spread_factor, num_zombies)

        # Plot Zombies
        ax.scatter(x_vals, y_vals, color="red", s=10)
        plt.show()

    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

    cont = input("Do you want to continue? (yes/no): ").strip().lower()
    if cont != "yes":
        break

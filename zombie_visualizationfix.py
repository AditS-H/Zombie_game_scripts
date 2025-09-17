import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import matplotlib.pyplot as plt

class ZombieNet(nn.Module):
    def __init__(self):
        super(ZombieNet, self).__init__()
        self.fc1 = nn.Linear(3, 10)
        self.fc2 = nn.Linear(10, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = self.fc2(x)
        return self.sigmoid(x) * 50  # Scale output

# Initialize Model
model = ZombieNet()

# Training Data: (Gun Type, Magazine Size, Fire Rate) → Zombies
X_train = torch.tensor([[1, 30, 0.2], [2, 15, 0.5], [3, 10, 0.8]], dtype=torch.float32)
Y_train = torch.tensor([[20], [35], [50]], dtype=torch.float32)

# Define Loss & Optimizer
criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-5)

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
        # Get User Input
        gun_type = float(input("Enter Gun Type (1-3): "))
        mag_size = float(input("Enter Magazine Capacity (10-30): "))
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

        # Spread zombie positions randomly around the predicted point
        x_vals = np.random.normal(gun_type, 0.1, num_zombies)  # Random spread along X
        y_vals = np.random.normal(mag_size, 0.1, num_zombies)  # Random spread along Y

        # Plot Zombies
        ax.scatter(x_vals, y_vals, color="red", s=10)  # Red dots for zombies

        plt.show()

    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

    # Continue or Exit
    cont = input("Do you want to continue? (yes/no): ").strip().lower()
    if cont != "yes":
        break

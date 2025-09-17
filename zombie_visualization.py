# import torch
# import torch.nn as nn
# import torch.optim as optim
# import numpy as np
# import matplotlib.pyplot as plt

# # Define the neural network model
# class ZombieNet(nn.Module):
#     def __init__(self):
#         super(ZombieNet, self).__init__()
#         self.fc1 = nn.Linear(3, 10)  # Input layer: 3 features -> 10 neurons
#         self.fc2 = nn.Linear(10, 1)  # Hidden layer -> 1 output (zombies)
#         self.sigmoid = nn.Sigmoid()

#     def forward(self, x):
#         x = torch.relu(self.fc1(x))
#         x = self.fc2(x)
#         return self.sigmoid(x) * 50  # Scale output to 0-50 zombies

# # Create an instance of the model
# model = ZombieNet()

# # Sample training data: (gun type, mag size, fire rate) -> zombies
# X_train = torch.tensor([[1, 30, 0.2], [2, 15, 0.5], [3, 10, 0.8]], dtype=torch.float32)
# Y_train = torch.tensor([[20], [35], [50]], dtype=torch.float32)

# # Define loss function and optimizer
# criterion = nn.MSELoss()
# optimizer = torch.optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-5)

# # Train the model
# for epoch in range(1000):
#     optimizer.zero_grad()
#     output = model(X_train)
#     loss = criterion(output, Y_train)
#     loss.backward()
#     optimizer.step()

# # Generate predictions for visualization
# gun_types = np.linspace(1, 3, 10)  # Range of gun types
# mag_sizes = np.linspace(10, 30, 10)  # Range of magazine sizes
# fire_rate = 0.5  # Keep fire rate fixed

# zombie_positions = []  # List to store zombie positions

# for gun in gun_types:
#     for mag in mag_sizes:
#         input_tensor = torch.tensor([[gun, mag, fire_rate]], dtype=torch.float32)
#         num_zombies = model(input_tensor).item()
#         zombie_positions.append((gun, mag, int(num_zombies)))

# # Plot the zombies as red dots on a black background
# fig, ax = plt.subplots(figsize=(6, 6))
# ax.set_facecolor("black")  # Set black background
# ax.set_xlabel("Gun Type", color="white")
# ax.set_ylabel("Magazine Size", color="white")
# ax.set_title("Zombie Distribution", color="white")
# ax.tick_params(colors="white")

# # Plot zombies as red dots
# for gun, mag, count in zombie_positions:
#     ax.scatter([gun] * count, [mag] * count, color="red", s=10)  # Red dots for zombies

# plt.show()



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
        return self.sigmoid(x) * 50

model = ZombieNet()

X_train = torch.tensor([[1, 30, 0.2], [2, 15, 0.5], [3, 10, 0.8]], dtype=torch.float32)
Y_train = torch.tensor([[20], [35], [50]], dtype=torch.float32)

criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-5)

for epoch in range(1000):
    optimizer.zero_grad()
    output = model(X_train)
    loss = criterion(output, Y_train)
    loss.backward()
    optimizer.step()

while True:
    try:
        gun_type = float(input("Enter Gun Type (1-3): "))
        mag_size = float(input("Enter Magazine Capacity (10-30): "))
        fire_rate = float(input("Enter Fire Rate (0.1-1.0): "))

        input_tensor = torch.tensor([[gun_type, mag_size, fire_rate]], dtype=torch.float32)
        num_zombies = int(model(input_tensor).item())

        print(f"🔴 Estimated Zombies: {num_zombies}")

        fig, ax = plt.subplots(figsize=(6, 6))
        ax.set_facecolor("black")
        ax.set_xlabel("Gun Type", color="white")
        ax.set_ylabel("Magazine Size", color="white")
        ax.set_title("Zombie Distribution", color="white")
        ax.tick_params(colors="white")

        ax.scatter([gun_type] * num_zombies, [mag_size] * num_zombies, color="red", s=10)
        plt.show()

    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

    cont = input("Do you want to continue? (yes/no): ").strip().lower()
    if cont != "yes":
        break



# import torch
# import torch.nn as nn
# import torch.optim as optim
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.preprocessing import MinMaxScaler

# # Load dataset
# df = pd.read_csv("zombie_dataset.csv")

# # Extract features and labels
# X = df[['gun_type', 'magazine_size', 'fire_rate']].values
# Y = df[['num_zombies']].values

# # Normalize data
# scaler_X = MinMaxScaler()
# scaler_Y = MinMaxScaler()

# X = scaler_X.fit_transform(X)
# Y = scaler_Y.fit_transform(Y)  # Scaling to range [0, 1]

# # Convert to tensors
# X_train = torch.tensor(X, dtype=torch.float32)
# Y_train = torch.tensor(Y, dtype=torch.float32)

# # Define the model
# class ZombieNet(nn.Module):
#     def __init__(self):
#         super(ZombieNet, self).__init__()
#         self.fc1 = nn.Linear(3, 10)  # Input: 3 features
#         self.fc2 = nn.Linear(10, 1)  # Output: 1 neuron
#         self.sigmoid = nn.Sigmoid()

#     def forward(self, x):
#         x = torch.relu(self.fc1(x))
#         x = self.fc2(x)
#         return self.sigmoid(x)  # Output is already normalized

# # Create model instance
# model = ZombieNet()

# # Define loss function and optimizer
# criterion = nn.MSELoss()
# optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-5)

# # Training loop
# for epoch in range(1000):
#     optimizer.zero_grad()
#     output = model(X_train)
#     loss = criterion(output, Y_train)
#     loss.backward()
#     optimizer.step()
    
#     if epoch % 100 == 0:
#         print(f"Epoch {epoch}: Loss = {loss.item()}")

# print("Training complete!")

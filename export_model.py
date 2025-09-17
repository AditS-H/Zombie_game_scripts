import torch
import torch.nn as nn

# Define the same model architecture as before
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

# Load the trained model (Ensure you have trained weights)
model = ZombieNet()

# Convert to TorchScript format
scripted_model = torch.jit.script(model)

# Save the model as a TorchScript file
scripted_model.save("zombie_net.pt")

print("✅ Model exported successfully as 'zombie_net.pt'!")
print("the first got ohk")
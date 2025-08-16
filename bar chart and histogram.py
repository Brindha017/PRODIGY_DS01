import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Sample data for demonstration
np.random.seed(42)
sample_size = 100
ages = np.random.randint(18, 70, size=sample_size)
genders = np.random.choice(['Male', 'Female', 'Other'], size=sample_size, p=[0.45, 0.45, 0.10])

# Create DataFrame
data = pd.DataFrame({'Age': ages, 'Gender': genders})

# Set up subplots
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Age distribution histogram
sns.histplot(data['Age'], bins=10, kde=True, ax=axes[0], color='skyblue')
axes[0].set_title('Age Distribution')
axes[0].set_xlabel('Age')
axes[0].set_ylabel('Frequency')

# Gender distribution bar chart
gender_counts = data['Gender'].value_counts()
sns.barplot(x=gender_counts.index, y=gender_counts.values, ax=axes[1], palette='pastel')
axes[1].set_title('Gender Distribution')
axes[1].set_xlabel('Gender')
axes[1].set_ylabel('Count')

plt.tight_layout()
plt.show()


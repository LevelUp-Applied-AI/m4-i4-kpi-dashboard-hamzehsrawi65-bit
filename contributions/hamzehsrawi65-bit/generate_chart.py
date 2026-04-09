import matplotlib.pyplot as plt
from pathlib import Path

# Mock data (بدل CSV)
labels = ["Yes", "No"]
avg_gpa = [3.4, 2.8]  # قيم افتراضية

# Output path
output_path = Path("contributions/hamzehsrawi65-bit/chart.png")

# Plot
plt.figure(figsize=(8, 6))
bars = plt.bar(labels, avg_gpa)

# Title and labels
plt.title("Students with internships have a higher average GPA", pad=15)
plt.xlabel("Internship Status")
plt.ylabel("Average GPA")

# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.02,
        f"{height:.2f}",
        ha="center",
        va="bottom"
    )

plt.ylim(0, 4)
plt.tight_layout()

# Save
plt.savefig(output_path, dpi=150, bbox_inches="tight")
plt.show()
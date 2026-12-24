# FODS Lab - Slot C - Experiment 1: Average score per subject
# AKKISETTY VIVEK - 192425260
import os
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Experiment 1: Average score per subject")
print("AKKISETTY VIVEK - 192425260")
print("-" * 55)

subjects = ["Math", "Science", "English", "History"]
student_scores = np.array([[85, 90, 78, 88],
                           [70, 95, 80, 75],
                           [92, 89, 84, 79],
                           [65, 76, 91, 82]])
average = student_scores.mean(axis=0)
for s, a in zip(subjects, average):
    print(f"{s:8}: {a:.2f}")
print("Highest average subject:", subjects[np.argmax(average)])

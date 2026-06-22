
import zipfile
import os
import pandas as pd

zip_file = 'batch_task.csv.zip'
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

with zipfile.ZipFile(zip_file, 'r') as z:
    files_in_zip = z.namelist()
    print("\n Files inside the ZIP:", files_in_zip)

    z.extractall(data_dir)

files = os.listdir(data_dir)
print("\n Extracted files:", files)

csv_file = None
for f in files:
    if f.endswith('.csv'):
        csv_file = os.path.join(data_dir, f)

if not csv_file:
    print("\n No .csv file found inside the ZIP.")
    exit()

columns = ["start_time", "end_time", "job_id", "task_id",
           "machine_id", "status", "resource_request_1", "resource_request_2"]

data = pd.read_csv(csv_file, header=None, names=columns)

print("\n First 5 Rows:\n", data.head())
print("\n Dataset Info:\n", data.info())

import matplotlib.pyplot as plt
import seaborn as sns

data["duration"] = data["end_time"] - data["start_time"]

plt.figure(figsize=(12, 6))
sns.histplot(data["start_time"], bins=100, kde=False, color="blue")
plt.title("Distribution of Task Start Times (Batch Task Workload)")
plt.xlabel("Start Time (seconds)")
plt.ylabel("Number of Tasks")
plt.show()

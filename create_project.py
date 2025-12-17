import os

project_name = "sales_forecasting"

structure = {
    "data": ["raw.csv", "cleaned.csv"],
    "notebooks": ["eda.ipynb", "feature_engineering.ipynb", "modeling.ipynb"],
    "model": ["forecast_model.pkl"],
    "api": ["app.py"],
    "dashboard": ["dashboard.py"],
    "docs": ["problem_statement.md", "architecture.md", "evaluation.md"]
}

# Create root folder
os.makedirs(project_name, exist_ok=True)

# Create subfolders and files
for folder, files in structure.items():
    folder_path = os.path.join(project_name, folder)
    os.makedirs(folder_path, exist_ok=True)
    
    for file in files:
        file_path = os.path.join(folder_path, file)
        open(file_path, 'a').close()

# Create README
readme_path = os.path.join(project_name, "README.md")
open(readme_path, 'a').close()

print("✅ Project structure created successfully!")

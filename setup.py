from setuptools import setup, find_packages

def read_requirements():
    """
    Reads the requirements from the requirements.txt 
    file and returns them as a list.
    """
    with open("requirements.txt", "r") as f:
        requirements = f.read().splitlines()
        if "-e ." in requirements:
            requirements.remove("-e .")
        print(f"Requirements read from requirements.txt: {requirements}")   
        return requirements

setup(
    name="customer_churn_prediction",
    version="0.1.0",
    author="Mohammad Noaman Khan",
    description="End-to-end customer churn prediction project",
    packages=find_packages(),
    python_requires=">=3.12",
    install_requires=read_requirements()
)
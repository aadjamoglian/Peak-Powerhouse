#!/bin/bash

echo "Beginning Peak Powerhouse Installation..."

# Step 1: Install virtual environment and modules
if python3 "./python_quick_install_modules.py"; then
    echo "Virtual environment and modules installation complete! (1/3)"

    # Activate virtual environment
    if [ -f ".venv/bin/activate" ]; then
        source ".venv/bin/activate"
        echo "Virtual environment activated! (2/3)"
    else
        echo "WARNING: Virtual environment activation script not found."
    fi
else
    echo "WARNING: Error occurred during module installation."
fi

# Step 2: Load DDL and Stored Procedures
if python3 "./python_quick_install_ddl.py"; then
    echo "DDL and Stored Procedures Loaded To DB! (3/3)"
    echo "Installation has completed successfully!"
else
    echo "WARNING: DDL and Stored Procedures did not load properly."
    echo "Try again, or attempt manual install."
fi

# Step 3: Launch program
echo "Initiating program now..."

if python3 "./peak_cli.py"; then
    :
else
    echo "WARNING: Failure initiating program."
    echo "Something went wrong... unable to start program."
fi

echo "Quick install closing now..."
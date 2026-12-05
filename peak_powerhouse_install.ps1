Write-Host "Beginning Peak Powerhouse Installation..."
try {
    python ".\python_quick_install_modules.py"
    Write-Host "Virtual environment and modules installation complete! (1/3)"
    & "$PSScriptRoot\.venv\Scripts\Activate.ps1"
    Write-Host "Virtual environment activated! (2/3)"
}
catch {
    Write-Warning "Error Occured: $($_Exception.Message)"
}
try {
    python ".\python_quick_install_ddl.py"
    Write-Host "DDL and Stored Procedures Loaded To DB! (3/3)"
    Write-Host "Installation has completed successfully!"
}
catch {
    Write-Warning "DDL and Stored Procedure did not load properly: $($_Exception.Message)"
    Write-Host "Try again, or attempt manual install."
}
try {
    Write-Host "Initiating program now..."
    python ".\peak_cli.py"
}
catch {
    Write-Warning "Failure initiating program: $($_Exception.Message)"
    Write-Hose "Something went wrong... unable to start program."
}
Write-Host "Quick install closing now..."





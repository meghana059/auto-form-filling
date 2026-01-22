"""
Create Desktop Shortcut Script
Creates a desktop shortcut for the Excel to PDF Form Filling application
"""

import os
import sys
import subprocess
from pathlib import Path

def create_desktop_shortcut():
    """Create a desktop shortcut for the application using PowerShell"""
    try:
        # Get the current directory (where the exe is located)
        current_dir = Path.cwd()
        exe_path = current_dir / "ExcelToPDFFormFiller.exe"
        icon_path = current_dir / "app_icon.ico"
        
        # Check if the executable exists
        if not exe_path.exists():
            print(f"ERROR: {exe_path} not found!")
            print("Please run this script from the distribution folder containing ExcelToPDFFormFiller.exe")
            return False
        
        # PowerShell script to create .lnk via WScript.Shell
        # Fix f-string backslash issue by pre-processing paths
        exe_path_escaped = str(exe_path).replace('\\', '\\\\')
        current_dir_escaped = str(current_dir).replace('\\', '\\\\')
        icon_path_escaped = str(icon_path).replace('\\', '\\\\')
        
        ps = f"$W=New-Object -ComObject WScript.Shell;"
        ps += f"$D=[Environment]::GetFolderPath('Desktop');"
        ps += f"$S=$W.CreateShortcut((Join-Path $D 'Excel to PDF Form Filler.lnk'));"
        ps += f"$S.TargetPath='{exe_path_escaped}';"
        ps += f"$S.WorkingDirectory='{current_dir_escaped}';"
        ps += f"$S.Description='Excel to PDF Form Filling Desktop Application';"
        ps += f"if (Test-Path '{icon_path_escaped}'){{$S.IconLocation='{icon_path_escaped}';}}$S.Save();"
        
        # Execute PowerShell command
        result = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps], 
                              capture_output=True, text=True, check=False)
        
        if result.returncode == 0:
            print(f"SUCCESS: Desktop shortcut created")
            return True
        else:
            print(f"ERROR: PowerShell failed: {result.stderr}")
            return False
        
    except Exception as e:
        print(f"ERROR: Failed to create desktop shortcut: {e}")
        return False

def create_start_menu_shortcut():
    """Create a Start Menu shortcut for the application using PowerShell"""
    try:
        # Get the current directory (where the exe is located)
        current_dir = Path.cwd()
        exe_path = current_dir / "ExcelToPDFFormFiller.exe"
        icon_path = current_dir / "app_icon.ico"
        
        # Check if the executable exists
        if not exe_path.exists():
            print(f"ERROR: {exe_path} not found!")
            return False
        
        # PowerShell script to create .lnk via WScript.Shell
        # Fix f-string backslash issue by pre-processing paths
        exe_path_escaped = str(exe_path).replace('\\', '\\\\')
        current_dir_escaped = str(current_dir).replace('\\', '\\\\')
        icon_path_escaped = str(icon_path).replace('\\', '\\\\')
        
        ps = f"$W=New-Object -ComObject WScript.Shell;"
        ps += f"$P=Join-Path ([Environment]::GetFolderPath('StartMenu')) 'Programs';"
        ps += f"$S2=$W.CreateShortcut((Join-Path $P 'Excel to PDF Form Filler.lnk'));"
        ps += f"$S2.TargetPath='{exe_path_escaped}';"
        ps += f"$S2.WorkingDirectory='{current_dir_escaped}';"
        ps += f"$S2.Description='Excel to PDF Form Filling Desktop Application';"
        ps += f"if (Test-Path '{icon_path_escaped}'){{$S2.IconLocation='{icon_path_escaped}';}}$S2.Save();"
        
        # Execute PowerShell command
        result = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps], 
                              capture_output=True, text=True, check=False)
        
        if result.returncode == 0:
            print(f"SUCCESS: Start Menu shortcut created")
            return True
        else:
            print(f"ERROR: PowerShell failed: {result.stderr}")
            return False
        
    except Exception as e:
        print(f"ERROR: Failed to create Start Menu shortcut: {e}")
        return False

def main():
    """Main function to create shortcuts"""
    print("Excel to PDF Form Filler - Shortcut Creator")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("ExcelToPDFFormFiller.exe"):
        print("ERROR: ExcelToPDFFormFiller.exe not found in current directory")
        print("Please run this script from the distribution folder")
        return
    
    print("Creating desktop and start menu shortcuts...")
    
    # Create desktop shortcut
    desktop_success = create_desktop_shortcut()
    
    # Create Start Menu shortcut
    start_menu_success = create_start_menu_shortcut()
    
    if desktop_success or start_menu_success:
        print("\nDone! Check your desktop for the shortcut.")
        print("You can now launch the application from:")
        if desktop_success:
            print("- Desktop shortcut")
        if start_menu_success:
            print("- Start Menu")
    else:
        print("\nERROR: Failed to create shortcuts")
        print("Please check that you have the necessary permissions and try again.")

if __name__ == "__main__":
    main()



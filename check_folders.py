import os

def check_folder_contents():
    print("=== Checking Folder Contents ===")
    print(f"Current directory: {os.getcwd()}")
    print("\n Files and folders in current directory:")
    for item in os.listdir('.'):
        print(f"  - {item}")
    
    print("\n Contents of PR folder:")
    if os.path.exists('PR'):
        for root, dirs, files in os.walk('PR'):
            print(f"  Folder: {root}")
            for file in files:
                print(f"    File: {file}")
    else:
        print("  PR folder not found!")
    
    print("\n Contents of GHI folder:")
    if os.path.exists('GHI'):
        for root, dirs, files in os.walk('GHI'):
            print(f"  Folder: {root}")
            for file in files:
                print(f"    File: {file}")
    else:
        print("  GHI folder not found!")

if __name__ == "__main__":
    check_folder_contents()
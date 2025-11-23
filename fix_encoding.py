import os

def fix_encoding(filename):
    content = ""
    try:
        # Try reading as UTF-16 (common PowerShell encoding)
        with open(filename, 'r', encoding='utf-16') as f:
            content = f.read()
    except UnicodeError:
        try:
            # Try UTF-8 with BOM
            with open(filename, 'r', encoding='utf-8-sig') as f:
                content = f.read()
        except UnicodeError:
            # Fallback to binary and decode ignoring errors
            with open(filename, 'rb') as f:
                content = f.read().decode('utf-8', errors='ignore')

    # Write back as standard UTF-8
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"Fixed encoding for {filename}")

if __name__ == "__main__":
    fix_encoding(".env")

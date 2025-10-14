import os

def copyJsonFile(src, dst):
    try:
        with open(src, 'r', encoding='utf-8') as fsrc:
            content = fsrc.read()
        with open(dst, 'w', encoding='utf-8') as fdst:
            fdst.write(content)
    except Exception as e:
        print(f"Error copying JSON file: {e}")


if __name__ == "__main__":
   print("jsonf.py")
   makeAuth()
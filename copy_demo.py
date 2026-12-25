import sys

def copy_file(source, destination):
    try:
        with open(source, 'r') as src:
            data = src.read()

        with open(destination, 'w') as dest:
            dest.write(data)

        print("File copied successfully.")

    except Exception as e:
        print("Error:", e)


if len(sys.argv) != 3:
    print("Usage: python3 copy_demo.py source destination")
else:
    copy_file(sys.argv[1], sys.argv[2])

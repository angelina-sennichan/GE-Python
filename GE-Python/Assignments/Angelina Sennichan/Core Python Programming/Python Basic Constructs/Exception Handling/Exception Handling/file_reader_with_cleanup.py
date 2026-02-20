def read_config(filename):
    try:
        with open(filename, 'r') as f:
            content = f.read()
        print(content)
    except FileNotFoundError:
        print("Not found")
    finally:
        print("Check done")

read_config("missing.txt")

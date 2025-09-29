def print_list(title, items):
    print(f"\n{title}:")
    if not items:
        print("  None")
    else:
        for i in items:
            print(" -", i)

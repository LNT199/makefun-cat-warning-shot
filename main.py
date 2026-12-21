ENTRY = "You feed me at six. It's 6:04. The mug was a warning shot."

def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()

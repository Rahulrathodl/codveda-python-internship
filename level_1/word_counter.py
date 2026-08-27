def count_words(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()

        words = content.split()
        word_count = len(words)

        print(f"\nFile: {filename}")
        print(f"Total words: {word_count}")
        return word_count

    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Check the file path/name.")

    except PermissionError:
        print(f"Error: No permission to read '{filename}'.")

    except Exception as e:
        print(f"Unexpected error: {e}")


def main():
    print("=== Word Counter ===")
    filename = input("Enter the filename (with .txt extension): ").strip()
    count_words(filename)


if __name__ == "__main__":
    main()
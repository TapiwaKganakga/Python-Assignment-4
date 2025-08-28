def modify_content(content, choice):
    """Modify the file content based on user choice."""
    if choice == "1":
        return content.upper()
    elif choice == "2":
        return content.lower()
    elif choice == "3":
        return content[::-1]  # reverse text
    elif choice == "4":
        # Capitalize first letter of each word
        return content.title()
    else:
        return content  # no modification


def main():
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as file:
            content = file.read()

        # Ask the user how they want to modify the content
        print("\nChoose a modification option:")
        print("1 - Convert to UPPERCASE")
        print("2 - Convert to lowercase")
        print("3 - Reverse the text")
        print("4 - Capitalize Each Word")
        print("5 - No change")
        
        choice = input("Enter your choice (1-5): ")

        # Modify the content
        modified_content = modify_content(content, choice)

        # Create a new output filename
        new_filename = "modified_" + filename

        # Write the modified content to the new file
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"\n✅ Modified content written to '{new_filename}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
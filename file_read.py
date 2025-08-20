def process_file():
    """
    Reads a file, modifies its content, and writes to a new file
    with comprehensive error handling
    """
    
    # Get filename from user with input validation
    while True:
        try:
            filename = input("Enter the filename to read: ").strip()
            if not filename:
                print("❌ Filename cannot be empty. Please try again.")
                continue
            break
        except KeyboardInterrupt:
            print("\n👋 Operation cancelled by user.")
            return
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return

    # Read and process the file
    try:
        # Read the original file
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            
        print(f"✅ Successfully read '{filename}'")
        
        # Modify the content (example: convert to uppercase and add line numbers)
        modified_content = modify_content(content)
        
        # Create output filename
        output_filename = create_output_filename(filename)
        
        # Write to new file
        with open(output_filename, 'w', encoding='utf-8') as output_file:
            output_file.write(modified_content)
            
        print(f"✅ Successfully created modified file: '{output_filename}'")
        print(f"📊 Original file size: {len(content)} characters")
        print(f"📊 Modified file size: {len(modified_content)} characters")
        
    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
        print("💡 Please check the filename and try again.")
    except PermissionError:
        print(f"❌ Error: Permission denied to read '{filename}'.")
        print("💡 Check file permissions or try a different file.")
    except UnicodeDecodeError:
        print(f"❌ Error: Cannot decode the file '{filename}'.")
        print("💡 The file may be binary or use a different encoding.")
    except IsADirectoryError:
        print(f"❌ Error: '{filename}' is a directory, not a file.")
    except OSError as e:
        print(f"❌ Operating System Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def modify_content(content):
    """Modify the file content - customize this function as needed"""
    # Example modification: convert to uppercase and add line numbers
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
        modified_line = f"{i:3d}. {line.upper()}"
        modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def create_output_filename(original_filename):
    """Generate output filename by adding '_modified' before extension"""
    if '.' in original_filename:
        name, ext = original_filename.rsplit('.', 1)
        return f"{name}_modified.{ext}"
    else:
        return f"{original_filename}_modified"

def main():
    print("📁 File Processor with Error Handling")
    print("=" * 40)
    
    while True:
        process_file()
        
        # Ask if user wants to process another file
        try:
            another = input("\nProcess another file? (y/n): ").lower().strip()
            if another not in ['y', 'yes']:
                print("🎉 Thank you for using the File Processor!")
                break
            print()
        except KeyboardInterrupt:
            print("\n👋 Thank you for using the File Processor!")
            break
        except Exception:
            print("\n👋 Thank you for using the File Processor!")
            break

if __name__ == "__main__":
    main()
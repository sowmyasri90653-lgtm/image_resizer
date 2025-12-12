from PIL import Image
import os

def resize_image(input_path, output_path, width):
    try:
        img = Image.open(input_path)
        aspect_ratio = img.height / img.width
        new_height = int(width * aspect_ratio)

        resized_img = img.resize((width, new_height))
        resized_img.save(output_path)

        print(f"Image resized successfully!")
        print(f"Saved to: {output_path}")
    except FileNotFoundError:
        print("Error: Input file not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    print("=== Image Resizer ===")

    input_path = input("Enter input image path: ").strip()
    output_path = input("Enter output image path: ").strip()

    try:
        width = int(input("Enter new width (px): "))
    except ValueError:
        print("Width must be a number!")
        return

    resize_image(input_path, output_path, width)


if __name__ == "__main__":
    main()

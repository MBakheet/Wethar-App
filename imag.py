import os
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# 🔧 Create required folders
if not os.path.exists("images"):
    os.makedirs("images")

if not os.path.exists("data"):
    os.makedirs("data")

if not os.path.exists("data/images.txt"):
    open("data/images.txt", "w").close()


class ImageManager:
    def __init__(self, root):
        self.root = root
        self.root.title("📸 Image Manager")
        self.root.geometry("650x550")
        self.root.configure(bg="#eef7ff")

        self.current_index = 0  # current image index

        Label(self.root, text="Image Repository", font=("Arial", 18, "bold"), bg="#eef7ff", fg="#004d80").pack(pady=10)

        # Buttons
        Button(self.root, text="📤 Upload Image", font=("Arial", 12), command=self.upload_image).pack(pady=5)
        Button(self.root, text="❌ Delete Image", font=("Arial", 12), command=self.delete_image).pack(pady=5)

        # Image display area
        self.image_label = Label(self.root, bg="#eef7ff")
        self.image_label.pack(pady=15)

        self.image_name_label = Label(self.root, text="", bg="#eef7ff", font=("Arial", 11))
        self.image_name_label.pack()

        # Navigation buttons
        nav_frame = Frame(self.root, bg="#eef7ff")
        nav_frame.pack(pady=10)

        Button(nav_frame, text="⬅️ Previous", font=("Arial", 12), command=self.prev_image).grid(row=0, column=0, padx=10)
        Button(nav_frame, text="➡️ Next", font=("Arial", 12), command=self.next_image).grid(row=0, column=1, padx=10)

        # Load and show images if any exist
        self.load_images()
        if self.images:
            self.show_image(0)

    # Load image list
    def load_images(self):
        self.images = os.listdir("images")

    # Show image by index
    def show_image(self, index):
        if not self.images:
            self.image_label.config(image="")
            self.image_name_label.config(text="No images to display")
            return

        if index < 0 or index >= len(self.images):
            return

        img_path = os.path.join("images", self.images[index])
        img = Image.open(img_path)
        img = img.resize((300, 300))
        photo = ImageTk.PhotoImage(img)

        self.image_label.config(image=photo)
        self.image_label.image = photo
        self.image_name_label.config(text=f"Image {index+1} of {len(self.images)}: {self.images[index]}")

    # 📤 Upload new image
    def upload_image(self):
        file_path = filedialog.askopenfilename(title="Select an image", 
                                               filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.webp")])
        if file_path:
            file_name = os.path.basename(file_path)
            save_path = os.path.join("images", file_name)
            with open(file_path, "rb") as src, open(save_path, "wb") as dst:
                dst.write(src.read())

            with open("data/images.txt", "a", encoding="utf-8") as f:
                f.write(file_name + "\n")

            messagebox.showinfo("Success", "✅ Image uploaded successfully!")
            self.load_images()
            self.current_index = len(self.images) - 1
            self.show_image(self.current_index)

    # ❌ Delete current image
    def delete_image(self):
        if not self.images:
            messagebox.showinfo("Notice", "No images to delete.")
            return

        img_name = self.images[self.current_index]
        img_path = os.path.join("images", img_name)
        os.remove(img_path)

        # Update text file
        with open("data/images.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        with open("data/images.txt", "w", encoding="utf-8") as f:
            for line in lines:
                if line.strip() != img_name:
                    f.write(line)

        messagebox.showinfo("Deleted", f"🗑️ Deleted image: {img_name}")
        self.load_images()
        if self.images:
            self.current_index = max(0, self.current_index - 1)
            self.show_image(self.current_index)
        else:
            self.image_label.config(image="")
            self.image_name_label.config(text="")

    # ➡️ Next image
    def next_image(self):
        if not self.images:
            return
        self.current_index = (self.current_index + 1) % len(self.images)
        self.show_image(self.current_index)

    # ⬅️ Previous image
    def prev_image(self):
        if not self.images:
            return
        self.current_index = (self.current_index - 1) % len(self.images)
        self.show_image(self.current_index)


# Run the app
if __name__ == "__main__":
    root = Tk()
    app = ImageManager(root)
    root.mainloop()
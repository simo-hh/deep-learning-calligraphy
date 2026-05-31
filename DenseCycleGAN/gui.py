import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageFont

def generate_image_with_text(chinese_character):
    # 创建白色背景图片
    width, height = 96, 96  # 设置图片大小
    image = Image.new("RGB", (width, height), "white")

    # 选择楷体字体
    font_path = "/Users/kaixuanhu/Desktop/CMPT742/project/Kaiti.ttf"  # 请替换成楷体字体文件的路径
    font_size = 96
    font = ImageFont.truetype(font_path, font_size)

    # 创建绘图对象
    draw = ImageDraw.Draw(image)

    # 计算文字位置使其居中
    text_width, text_height = draw.textsize(chinese_character, font)
    x = (width - text_width) // 2
    y = (height - text_height) // 2

    # 在图片上绘制文字
    draw.text((x, y), chinese_character, font=font, fill="black")

    # 保存图片
    image.save("output_image.png")

def run_function():
    # Get the input from the entry widget
    user_input = entry.get()

    # Check if the input has only one character
    if len(user_input) == 1:
        # Perform your desired action here if only one character is entered
        print(f"Input: {user_input}")
        generate_image_with_text(user_input)
        exit(0)
    else:
        # Show an error message if more than one character is entered
        messagebox.showerror("Error", "Please enter only one character!")

# Create tkinter window
root = tk.Tk()
root.title("Input Validation Example")

# Create label and entry widgets
label = tk.Label(root, text="Enter a character:")
label.pack()

entry = tk.Entry(root)
entry.pack()

# Create "Run" button
run_button = tk.Button(root, text="Run", command=run_function)
run_button.pack()

# Run the tkinter main loop
root.mainloop()

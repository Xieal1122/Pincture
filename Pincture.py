from pic_gen import *
from pic_scan import *
import tkinter as tk
from tkinter import ttk, filedialog


class PictureCryptoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pincture")
        self.root.geometry("540x720")
        self.root.resizable(True, True)

        self.image_path1 = tk.StringVar(value="未选择图片文件")
        self.image_path2 = tk.StringVar(value="未选择图片2文件")
        self.save_path = tk.StringVar(value="未选择保存路径")

        main_frame = ttk.Frame(root, padding="30")
        main_frame.pack(fill=tk.BOTH, expand=True)

        main_frame.grid_columnconfigure(0, weight=0)
        main_frame.grid_columnconfigure(1, weight=1)
        for row in range(10):
            main_frame.grid_rowconfigure(row, weight=0)
        main_frame.grid_rowconfigure(5, weight=1)

        # 选择模式
        ttk.Label(main_frame, text="选择模式：", font=("微软雅黑", 14)).grid(
            row=0, column=0, columnspan=2, sticky="w", padx=0, pady=(0,8)
        )
        self.mode_var = tk.StringVar(value="加密")
        self.mode_combo = ttk.Combobox(
            main_frame, textvariable=self.mode_var,
            values=["加密", "解密"], state="readonly", font=("微软雅黑", 14)
        )
        self.mode_combo.grid(row=1, column=0, columnspan=2, sticky="w", padx=0, pady=(0,25))
        self.mode_combo.bind("<<ComboboxSelected>>", self.update_mode_ui)

        # 选择图片1
        btn_img1 = ttk.Button(main_frame, text="选择图片文件", command=self.select_image1)
        btn_img1.config(width=18)
        btn_img1.grid(row=2, column=0, sticky="w", padx=0, pady=(0,15))

        label_img1_path = ttk.Label(main_frame, textvariable=self.image_path1, font=("微软雅黑", 12), wraplength=450)
        label_img1_path.grid(row=2, column=1, sticky="w", padx=15, pady=(0,15))

        # 加密 / 解密 切换组件
        self.save_btn = ttk.Button(main_frame, text="选择生成文件路径", command=self.select_save_path)
        self.save_btn.config(width=18)
        self.save_path_label = ttk.Label(main_frame, textvariable=self.save_path, font=("微软雅黑", 12), wraplength=450)

        self.img2_btn = ttk.Button(main_frame, text="选择图片2", command=self.select_image2)
        self.img2_btn.config(width=18)
        self.img2_path_label = ttk.Label(main_frame, textvariable=self.image_path2, font=("微软雅黑", 12), wraplength=450)

        # 统一标签 + 文本框
        self.content_label = ttk.Label(main_frame, text="加密内容：", font=("微软雅黑",14))
        self.result_text = tk.Text(main_frame, font=("微软雅黑", 12))

        # 执行按钮
        self.run_btn = ttk.Button(main_frame, text="开始执行", command=self.run_action)
        self.run_btn.config(width=25)
        self.run_btn.grid(row=6, column=0, columnspan=2, sticky="w", padx=0, pady=20)

        self.update_mode_ui()

    def update_mode_ui(self, event=None):
        mode = self.mode_var.get()
        self.save_btn.grid_forget()
        self.save_path_label.grid_forget()
        self.img2_btn.grid_forget()
        self.img2_path_label.grid_forget()
        self.result_text.grid_forget()

        # 两个模式都显示
        self.content_label.grid(row=4, column=0, columnspan=2, sticky="w", padx=0, pady=(0,8))

        if mode == "加密":
            self.save_btn.grid(row=3, column=0, sticky="w", padx=0, pady=(0,15))
            self.save_path_label.grid(row=3, column=1, sticky="w", padx=15, pady=(0,15))
            self.result_text.grid(row=5, column=0, columnspan=2, sticky="nsew", padx=0, pady=(0,15))
            self.result_text.config(state=tk.NORMAL)
        else:
            self.img2_btn.grid(row=3, column=0, sticky="w", padx=0, pady=(0,15))
            self.img2_path_label.grid(row=3, column=1, sticky="w", padx=15, pady=(0,15))
            self.result_text.grid(row=5, column=0, columnspan=2, sticky="nsew", padx=0, pady=(0,15))
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)

    def select_image1(self):
        path = filedialog.askopenfilename(
            title="选择图片",
            filetypes=[("图片文件", "*.png *.jpg *.jpeg *.bmp *.gif"), ("所有文件", "*.*")]
        )
        if path:
            self.image_path1.set(path)

    def select_image2(self):
        path = filedialog.askopenfilename(
            title="选择图片2",
            filetypes=[("图片文件", "*.png *.jpg *.jpeg *.bmp *.gif"), ("所有文件", "*.*")]
        )
        if path:
            self.image_path2.set(path)

    def select_save_path(self):
        path = filedialog.asksaveasfilename(
            title="选择保存位置",
            defaultextension=".jpg",
            filetypes=[("JPG 图片", "*.jpg"), ("所有文件", "*.*")]
        )
        if path:
            self.save_path.set(path)

    def run_action(self):
        mode = self.mode_var.get()
        img1 = self.image_path1.get()

        if mode == "加密":
            # 加密模式：调用 PicGen
            save_p = self.save_path.get()
            data = self.result_text.get(1.0, tk.END).strip()

            if img1 == "未选择图片文件":
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, "❌ 请先选择图片！")
                return
            if save_p == "未选择保存路径":
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, "❌ 请选择生成文件路径！")
                return
            if not data:
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, "❌ 请输入加密内容！")
                return

            # 调用加密函数
            PicGen(img1, save_p, data)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, f"✅ 加密完成！\n文件已保存至：\n{save_p}")

        else:
            # ===================== 解密模式：调用 PicScan =====================
            img2 = self.image_path2.get()

            # 校验
            if img1 == "未选择图片文件":
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, "⚠️ 请先选择图片！")
                return
            if img2 == "未选择图片2文件":
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(tk.END, "⚠️ 请先选择图片2！")
                return

            # 创建解密实例
            scanner = PicScan(ori_img=img1, new_img=img2)
            # 获取解密文本
            result_text = scanner.txt()

            # 显示到文本框
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, result_text)

if __name__ == "__main__":
    window = tk.Tk()
    style = ttk.Style()
    style.configure("TButton", font=("微软雅黑",14), padding=8)
    app = PictureCryptoApp(window)
    window.mainloop()
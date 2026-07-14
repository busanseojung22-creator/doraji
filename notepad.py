import tkinter as tk
from tkinter import filedialog, messagebox

class Notepad:
    def __init__(self, root):
        self.root = root
        self.root.title("메모장")
        self.root.geometry("800x600")

        self.filename = None

        # 텍스트 영역
        self.text = tk.Text(root, undo=True, font=("맑은 고딕", 12))
        self.text.pack(fill="both", expand=True)

        # 메뉴 생성
        menubar = tk.Menu(root)

        # 파일 메뉴
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="새 파일", command=self.new_file)
        file_menu.add_command(label="열기", command=self.open_file)
        file_menu.add_command(label="저장", command=self.save_file)
        file_menu.add_command(label="다른 이름으로 저장", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="종료", command=root.quit)
        menubar.add_cascade(label="파일", menu=file_menu)

        # 편집 메뉴
        edit_menu = tk.Menu(menubar, tearoff=0)
        edit_menu.add_command(label="잘라내기", command=lambda: self.text.event_generate("<<Cut>>"))
        edit_menu.add_command(label="복사", command=lambda: self.text.event_generate("<<Copy>>"))
        edit_menu.add_command(label="붙여넣기", command=lambda: self.text.event_generate("<<Paste>>"))
        edit_menu.add_separator()
        edit_menu.add_command(label="전체 선택", command=self.select_all)

        # 추가된 기능
        edit_menu.add_separator()
        edit_menu.add_command(label="글자 수", command=self.count_text)

        menubar.add_cascade(label="편집", menu=edit_menu)

        root.config(menu=menubar)

    def new_file(self):
        self.text.delete("1.0", tk.END)
        self.filename = None
        self.root.title("메모장")

    def open_file(self):
        filename = filedialog.askopenfilename(
            filetypes=[
                ("텍스트 파일", "*.txt"),
                ("Python 파일", "*.py"),
                ("모든 파일", "*.*")
            ]
        )

        if filename:
            with open(filename, "r", encoding="utf-8") as f:
                self.text.delete("1.0", tk.END)
                self.text.insert(tk.END, f.read())

            self.filename = filename
            self.root.title(filename)

    def save_file(self):
        if self.filename:
            with open(self.filename, "w", encoding="utf-8") as f:
                f.write(self.text.get("1.0", tk.END))
        else:
            self.save_as()

    def save_as(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("텍스트 파일", "*.txt"),
                ("Python 파일", "*.py"),
                ("모든 파일", "*.*")
            ]
        )

        if filename:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(self.text.get("1.0", tk.END))

            self.filename = filename
            self.root.title(filename)

    def select_all(self):
        self.text.tag_add("sel", "1.0", tk.END)

    # 추가된 기능
    def count_text(self):
        content = self.text.get("1.0", "end-1c")
        char_count = len(content)
        line_count = len(content.splitlines())

        messagebox.showinfo(
            "글자 수",
            f"글자 수 : {char_count}\n줄 수 : {line_count}"
        )

# 실행
root = tk.Tk()
Notepad(root)
root.mainloop()
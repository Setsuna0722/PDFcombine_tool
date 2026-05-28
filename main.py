import os
from tkinter import (
    Tk, filedialog, messagebox, Toplevel, Label,
    StringVar, Button, Radiobutton, IntVar
)
from tkinter.ttk import Progressbar
from PyPDF2 import PdfMerger


# 模式 A：合併指定資料夾內的所有 PDF
def merge_pdfs_in_folder(folder_path, progress_callback, status_callback):
    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.pdf')]
    pdf_files.sort()

    total_files = len(pdf_files)
    if total_files == 0:
        messagebox.showwarning("警告", "該資料夾中沒有 PDF 檔案！")
        return

    merger = PdfMerger()
    for index, f in enumerate(pdf_files, start=1):
        full_path = os.path.join(folder_path, f)
        try:
            status_callback(f"正在合併：{f}")
            merger.append(full_path)
        except Exception as e:
            status_callback(f"❌ 合併失敗：{f}")

        progress_callback(index, total_files)

    folder_name = os.path.basename(folder_path.rstrip("\\/"))
    output_path = os.path.join(folder_path, f"{folder_name}.pdf")

    try:
        merger.write(output_path)
        merger.close()
        status_callback(f"✅ 儲存完成：{folder_name}.pdf")
        messagebox.showinfo("完成", f"PDF 已成功合併為：{folder_name}.pdf")
    except Exception as e:
        status_callback(f"❌ 儲存失敗：{folder_name}.pdf")
        messagebox.showerror("錯誤", f"無法儲存合併檔案：{e}")


# 模式 B：合併所有子資料夾各自的 PDF
def merge_pdfs_in_subfolders(parent_folder, progress_callback, status_callback):
    subfolders = [f for f in os.listdir(parent_folder) if os.path.isdir(os.path.join(parent_folder, f))]
    total_subfolders = len(subfolders)

    if total_subfolders == 0:
        messagebox.showwarning("警告", "該資料夾中沒有子資料夾！")
        return

    for index, subfolder in enumerate(subfolders, start=1):
        subfolder_path = os.path.join(parent_folder, subfolder)
        pdf_files = [f for f in os.listdir(subfolder_path) if f.lower().endswith('.pdf')]
        pdf_files.sort()

        if pdf_files:
            output_path = os.path.join(parent_folder, f"{subfolder}.pdf")
            merger = PdfMerger()

            for f in pdf_files:
                full_path = os.path.join(subfolder_path, f)
                try:
                    status_callback(f"正在合併：{subfolder}/{f}")
                    merger.append(full_path)
                except Exception as e:
                    status_callback(f"❌ 合併失敗：{f}")

            try:
                merger.write(output_path)
                merger.close()
                status_callback(f"✅ 儲存完成：{subfolder}.pdf")
            except Exception as e:
                status_callback(f"❌ 儲存失敗：{subfolder}.pdf")
        else:
            status_callback(f"⚠️ {subfolder} 無 PDF")

        progress_callback(index, total_subfolders)

    messagebox.showinfo("完成", "所有子資料夾的 PDF 已成功合併！")


# 模式 C：合併使用者選擇的多個 PDF
def merge_selected_pdfs(progress_callback, status_callback):
    root = Tk()
    root.withdraw()
    file_paths = filedialog.askopenfilenames(
        title="選擇要合併的 PDF 檔案",
        filetypes=[("PDF Files", "*.pdf")],
        multiple=True
    )
    file_paths = list(file_paths)

    if not file_paths:
        messagebox.showwarning("警告", "未選取任何 PDF 檔案！")
        return

    total_files = len(file_paths)
    merger = PdfMerger()

    for index, file_path in enumerate(file_paths, start=1):
        try:
            file_name = os.path.basename(file_path)
            status_callback(f"正在合併：{file_name}")
            merger.append(file_path)
        except Exception as e:
            status_callback(f"❌ 合併失敗：{file_name}")

        progress_callback(index, total_files)

    output_path = filedialog.asksaveasfilename(
        title="儲存合併後的 PDF",
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        initialfile="合併結果.pdf"
    )

    if not output_path:
        merger.close()
        return

    try:
        merger.write(output_path)
        merger.close()
        status_callback(f"✅ 儲存完成：{os.path.basename(output_path)}")
        messagebox.showinfo("完成", f"PDF 已成功合併並儲存為：\n{output_path}")
    except Exception as e:
        status_callback(f"❌ 儲存失敗")
        messagebox.showerror("錯誤", f"無法儲存合併檔案：{e}")


# 進度條視窗
def show_progress_window():
    progress_window = Toplevel()
    progress_window.title("處理進度")

    status_var = StringVar()
    status_var.set("準備中...")

    status_label = Label(progress_window, textvariable=status_var)
    status_label.pack(pady=10)

    progress_bar = Progressbar(progress_window, orient="horizontal", length=300, mode="determinate")
    progress_bar.pack(pady=20)

    return progress_window, progress_bar, status_var.set


# 更新進度條
def update_progress(index, total, progress_bar):
    progress_bar['value'] = (index / total) * 100
    progress_bar.update_idletasks()


# 模式選擇視窗
def choose_mode(callback):
    def submit():
        selected_mode = mode.get()
        select_window.destroy()
        callback(selected_mode)

    select_window = Tk()
    select_window.title("選擇合併模式")

    Label(select_window, text="請選擇合併方式：").pack(pady=10)
    mode = IntVar()
    mode.set(1)

    Radiobutton(select_window, text="模式 A：合併選取資料夾的 PDF", variable=mode, value=1).pack(anchor="w", padx=20)
    Radiobutton(select_window, text="模式 B：將每個子資料夾各自合併", variable=mode, value=2).pack(anchor="w", padx=20)
    Radiobutton(select_window, text="模式 C：手動選擇多個 PDF 檔案合併", variable=mode, value=3).pack(anchor="w", padx=20)

    Button(select_window, text="確定", command=submit).pack(pady=10)

    select_window.mainloop()


# 主程式入口
def main():
    def run_with_mode(selected_mode):
        root = Tk()
        root.withdraw()

        progress_window, progress_bar, set_status = show_progress_window()

        if selected_mode == 1:
            folder = filedialog.askdirectory(title="選擇要合併的資料夾")
            if folder:
                merge_pdfs_in_folder(folder, lambda i, t: update_progress(i, t, progress_bar), set_status)
        elif selected_mode == 2:
            folder = filedialog.askdirectory(title="選擇含子資料夾的主資料夾")
            if folder:
                merge_pdfs_in_subfolders(folder, lambda i, t: update_progress(i, t, progress_bar), set_status)
        elif selected_mode == 3:
            merge_selected_pdfs(lambda i, t: update_progress(i, t, progress_bar), set_status)

        progress_window.destroy()
        root.destroy()

    choose_mode(run_with_mode)


if __name__ == "__main__":
    main()

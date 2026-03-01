import customtkinter as ctk
from pathlib import Path
import shutil
import threading
from tkinter import filedialog
import os

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class FileFlowPro(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("FileFlow Pro | Smart Automation")
        self.geometry("800x700")
        self.grid_columnconfigure(0, weight=1)
        self.total_organized = 0  # Contador acumulativo
        self.last_folder = None

        # UI: HEADER
        self.lbl_title = ctk.CTkLabel(
            self,
            text="FILEFLOW PRO",
            font=ctk.CTkFont(family="Inter", size=32, weight="bold"),
            text_color="#3B8ED0",
        )
        self.lbl_title.grid(row=0, column=0, pady=(30, 10))

        # UI: CONTADOR DE IMPACTO (UX Premium)
        self.lbl_stats = ctk.CTkLabel(
            self,
            text=f"ARQUIVOS ORGANIZADOS HOJE: {self.total_organized}",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#555555",
        )
        self.lbl_stats.grid(row=1, column=0, pady=(0, 20))

        # UI: BOTÕES DE AÇÃO
        self.btn_select = ctk.CTkButton(
            self,
            text="SELECIONAR PASTA PARA ORGANIZAR",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            corner_radius=10,
            command=self.select_folder,
        )
        self.btn_select.grid(row=2, column=0, padx=50, pady=10, sticky="ew")

        self.btn_open = ctk.CTkButton(
            self,
            text="ABRIR PASTA ORGANIZADA",
            font=ctk.CTkFont(size=14, weight="normal"),
            fg_color="#2B2B2B",
            hover_color="#3D3D3D",
            height=40,
            corner_radius=10,
            state="disabled",
            command=self.open_folder,
        )
        self.btn_open.grid(row=3, column=0, padx=50, pady=5, sticky="ew")

        # UI: CONSOLE E BOTÃO DE LIMPAR
        self.log_box = ctk.CTkTextbox(
            self,
            height=250,
            fg_color="#0D0D0D",
            font=("Consolas", 12),
            text_color="#00FF00",
            border_color="#333333",
            border_width=1,
        )
        self.log_box.grid(row=4, column=0, padx=50, pady=(20, 10), sticky="nsew")

        self.btn_clear = ctk.CTkButton(
            self,
            text="LIMPAR LOGS",
            font=ctk.CTkFont(size=12),
            fg_color="transparent",
            text_color="#555555",
            hover_color="#1F1F1F",
            width=100,
            command=self.clear_logs,
        )
        self.btn_clear.grid(row=5, column=0, padx=50, pady=(0, 20), sticky="e")

        self.update_log("SISTEMA PRONTO: Aguardando seleção...")

    def update_log(self, message):
        self.log_box.insert("end", f">>> {message}\n")
        self.log_box.see("end")

    def clear_logs(self):
        self.log_box.delete("0.0", "end")
        self.update_log("Logs limpos. Sistema pronto.")

    def select_folder(self):
        path = filedialog.askdirectory()
        if path:
            self.last_folder = Path(path)
            self.btn_open.configure(state="disabled")
            threading.Thread(
                target=self.organize, args=(self.last_folder,), daemon=True
            ).start()

    def open_folder(self):
        if self.last_folder:
            os.startfile(self.last_folder)

    def organize(self, folder):
        map_ext = {
            "Imagens": [".jpg", ".png", ".jpeg", ".webp", ".svg", ".gif", ".bmp"],
            "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv", ".odt"],
            "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
            "Musicas": [".mp3", ".wav", ".flac", ".m4a"],
            "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
            "Executaveis": [".exe", ".msi", ".bat"],
        }

        self.update_log(f"ANALISANDO: {folder.name}")
        current_moved = 0
        try:
            for item in folder.iterdir():
                if item.is_file() and item.name != "main.py":
                    for category, extensions in map_ext.items():
                        if item.suffix.lower() in extensions:
                            dest = folder / category
                            dest.mkdir(exist_ok=True)
                            shutil.move(str(item), str(dest / item.name))
                            self.update_log(f"MOVIDO: {item.name}")
                            current_moved += 1

            self.total_organized += current_moved
            self.lbl_stats.configure(
                text=f"ARQUIVOS ORGANIZADOS HOJE: {self.total_organized}",
                text_color="#3B8ED0",
            )
            self.update_log(f"SUCESSO: {current_moved} arquivos movidos agora!")
            self.btn_open.configure(state="normal")
        except Exception as e:
            self.update_log(f"FALHA: {str(e)}")


if __name__ == "__main__":
    app = FileFlowPro()
    app.mainloop()

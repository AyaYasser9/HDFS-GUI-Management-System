import customtkinter as ctk
from core.hdfs_client import HDFSClient
from core.file_operations import FileOperations
from core.directory_operations import DirectoryOperations
from core.metadata import HDFSMetadata

import threading
import os
import posixpath

from datetime import datetime
from tkinter import ttk, filedialog, messagebox


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class HDFSDashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("HDFS Management System")
        self.geometry("1280x800")
        self.minsize(1000, 650)

        self.client = HDFSClient()
        self.file_ops = FileOperations()
        self.directory_ops = DirectoryOperations()
        self.metadata_ops = HDFSMetadata()

        self.current_hdfs_path = "/"
        self.file_paths = {}

        self.selected_operation = "Upload File"
        self.operation_buttons = {}

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()
        self.check_connection()

    # =====================================
    # SIDEBAR
    # =====================================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=230,
            corner_radius=0,
            fg_color="#292044"
        )

        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="HDFS",
            font=("Arial", 30, "bold"),
            text_color="white"
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="MANAGEMENT SYSTEM",
            font=("Arial", 11),
            text_color="#C8C1D9"
        ).pack(pady=(0, 35))

        menu_items = [
            "Dashboard",
            "File Explorer",
            "File Operations",
            "Directory Management",
            "File & Directory Information"
        ]

        for item in menu_items:

            button = ctk.CTkButton(
                self.sidebar,
                text=item,
                height=42,
                corner_radius=8,
                anchor="w",
                fg_color="transparent",
                hover_color="#493B6B",
                text_color="white",
                font=("Arial", 13),
                command=lambda name=item: self.show_page(name)
            )

            button.pack(fill="x", padx=15, pady=5)

        ctk.CTkLabel(
            self.sidebar,
            text="Hadoop Distributed\nFile System",
            font=("Arial", 10),
            text_color="#C8C1D9"
        ).pack(side="bottom", pady=25)

    # =====================================
    # MAIN AREA
    # =====================================

    def create_main_area(self):

        self.main_area = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#F4F5F8"
        )

        self.main_area.grid(row=0, column=1, sticky="nsew")

        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(1, weight=1)

        self.header = ctk.CTkFrame(
            self.main_area,
            height=75,
            corner_radius=0,
            fg_color="white"
        )

        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_propagate(False)

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Dashboard",
            font=("Arial", 23, "bold"),
            text_color="#292044"
        )

        self.page_title.pack(side="left", padx=30, pady=20)

        self.connection_label = ctk.CTkLabel(
            self.header,
            text="Checking connection...",
            font=("Arial", 12, "bold"),
            text_color="#D99020"
        )

        self.connection_label.pack(side="right", padx=30)

        self.content = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        self.content.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=30,
            pady=25
        )

        self.show_page("Dashboard")

    # =====================================
    # PAGE NAVIGATION
    # =====================================

    def show_page(self, page_name):

        self.page_title.configure(text=page_name)

        for widget in self.content.winfo_children():
            widget.destroy()

        if page_name == "Dashboard":
            self.show_dashboard()

        elif page_name == "File Explorer":
            self.show_file_explorer()

        elif page_name == "File Operations":
            self.show_file_operations()

        elif page_name == "Directory Management":
            self.show_directory_management()

        elif page_name == "File & Directory Information":
            self.show_file_directory_information()

        else:

            ctk.CTkLabel(
                self.content,
                text=f"{page_name}\n\nThis section will be added soon.",
                font=("Arial", 20),
                text_color="#292044"
            ).pack(expand=True)

    # =====================================
    # DASHBOARD
    # =====================================

    def show_dashboard(self):

        ctk.CTkLabel(
            self.content,
            text="Welcome to HDFS Management System",
            font=("Arial", 25, "bold"),
            text_color="#292044"
        ).pack(anchor="w", pady=(10, 5))

        ctk.CTkLabel(
            self.content,
            text="Manage your Hadoop Distributed File System easily.",
            font=("Arial", 14),
            text_color="#777777"
        ).pack(anchor="w", pady=(0, 30))

        cards_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        cards_frame.pack(fill="x")
        cards_frame.grid_columnconfigure((0, 1, 2), weight=1)

        card_data = [
            ("System", "HDFS"),
            ("NameNode", "localhost:9870"),
            ("Status", "Monitoring")
        ]

        for index, (title, value) in enumerate(card_data):

            card = ctk.CTkFrame(
                cards_frame,
                height=130,
                fg_color="white",
                corner_radius=12
            )

            card.grid(
                row=0,
                column=index,
                padx=10,
                sticky="nsew"
            )

            card.grid_propagate(False)

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 13),
                text_color="#777777"
            ).pack(anchor="w", padx=20, pady=(25, 8))

            ctk.CTkLabel(
                card,
                text=value,
                font=("Arial", 19, "bold"),
                text_color="#292044"
            ).pack(anchor="w", padx=20)

        info = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=12
        )

        info.pack(fill="x", padx=10, pady=30)

        ctk.CTkLabel(
            info,
            text="System Information",
            font=("Arial", 18, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=25, pady=(20, 15))

        ctk.CTkLabel(
            info,
            text="HDFS Web Interface: http://localhost:9870",
            font=("Arial", 13),
            text_color="#555555"
        ).pack(anchor="w", padx=25, pady=5)

        ctk.CTkLabel(
            info,
            text="Connection: WebHDFS REST API",
            font=("Arial", 13),
            text_color="#555555"
        ).pack(anchor="w", padx=25, pady=(5, 20))

    # =====================================
    # FILE EXPLORER
    # =====================================

    def show_file_explorer(self):

        self.current_hdfs_path = "/"
        self.file_paths = {}

        toolbar = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=10
        )

        toolbar.pack(fill="x", pady=(0, 15))

        self.path_label = ctk.CTkLabel(
            toolbar,
            text="Current Path: /",
            font=("Arial", 14, "bold"),
            text_color="#292044"
        )

        self.path_label.pack(side="left", padx=20, pady=15)

        ctk.CTkButton(
            toolbar,
            text="⬆ Up",
            width=80,
            command=self.go_up
        ).pack(side="right", padx=10, pady=10)

        ctk.CTkButton(
            toolbar,
            text="↻ Refresh",
            width=100,
            fg_color="#292044",
            hover_color="#493B6B",
            command=self.refresh_file_explorer
        ).pack(side="right", padx=5, pady=10)

        table_frame = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=10
        )

        table_frame.pack(fill="both", expand=True)

        columns = ("name", "type", "size", "modified")

        self.files_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.files_table.heading("name", text="Name", anchor="w")
        self.files_table.heading("type", text="Type", anchor="w")
        self.files_table.heading("size", text="Size (Bytes)", anchor="w")
        self.files_table.heading("modified", text="Last Modified", anchor="w")

        self.files_table.column("name", width=350, anchor="w")
        self.files_table.column("type", width=120, anchor="w")
        self.files_table.column("size", width=150, anchor="w")
        self.files_table.column("modified", width=200, anchor="w")

        self.files_table.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        self.files_table.bind(
            "<Double-1>",
            self.open_selected_item
        )

        self.explorer_status = ctk.CTkLabel(
            self.content,
            text="",
            font=("Arial", 12),
            text_color="#777777"
        )

        self.explorer_status.pack(anchor="w", pady=10)

        self.refresh_file_explorer()

    def refresh_file_explorer(self):

        result = self.client.list_files(
            self.current_hdfs_path
        )

        if not result["success"]:

            self.explorer_status.configure(
                text=f"Error: {result['message']}",
                text_color="#D64545"
            )

            return

        for item in self.files_table.get_children():
            self.files_table.delete(item)

        self.file_paths.clear()

        files = result["files"]

        for file_info in files:

            name = file_info["pathSuffix"]
            file_type = file_info["type"]
            size = file_info["length"]

            modified_ms = file_info["modificationTime"]

            modified = datetime.fromtimestamp(
                modified_ms / 1000
            ).strftime("%Y-%m-%d %H:%M:%S")

            size_text = "-" if file_type == "DIRECTORY" else str(size)

            full_path = posixpath.join(
                self.current_hdfs_path,
                name
            )

            if self.current_hdfs_path == "/":
                full_path = "/" + name

            item_id = self.files_table.insert(
                "",
                "end",
                values=(
                    name,
                    file_type,
                    size_text,
                    modified
                )
            )

            self.file_paths[item_id] = full_path

        self.path_label.configure(
            text=f"Current Path: {self.current_hdfs_path}"
        )

        self.explorer_status.configure(
            text=f"{len(files)} items found",
            text_color="#249B62"
        )

    def open_selected_item(self, event):

        selected_item = self.files_table.focus()

        if not selected_item:
            return

        values = self.files_table.item(
            selected_item,
            "values"
        )

        if values[1] == "DIRECTORY":

            self.current_hdfs_path = self.file_paths[
                selected_item
            ]

            self.refresh_file_explorer()

    def go_up(self):

        if self.current_hdfs_path == "/":
            return

        self.current_hdfs_path = posixpath.dirname(
            self.current_hdfs_path.rstrip("/")
        )

        if not self.current_hdfs_path:
            self.current_hdfs_path = "/"

        self.refresh_file_explorer()

    # =====================================
    # HDFS FILE / DIRECTORY PICKER
    # =====================================

    def open_hdfs_picker(self, select_type="FILE", initial_path="/"):

        selected = {"path": None}

        window = ctk.CTkToplevel(self)
        window.title("Select HDFS " + select_type.title())
        window.geometry("650x480")
        window.transient(self)
        window.grab_set()

        current_path = {"value": initial_path}

        header = ctk.CTkFrame(
            window,
            fg_color="white",
            corner_radius=8
        )

        header.pack(fill="x", padx=15, pady=15)

        path_label = ctk.CTkLabel(
            header,
            text=f"Current Path: {current_path['value']}",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        )

        path_label.pack(side="left", padx=12, pady=12)

        table_frame = ctk.CTkFrame(
            window,
            fg_color="white",
            corner_radius=8
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 10)
        )

        columns = ("name", "type", "size")

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        table.heading("name", text="Name", anchor="w")
        table.heading("type", text="Type", anchor="w")
        table.heading("size", text="Size (Bytes)", anchor="w")

        table.column("name", width=320, anchor="w")
        table.column("type", width=120, anchor="w")
        table.column("size", width=120, anchor="w")

        table.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        picker_paths = {}

        def load_directory():

            result = self.client.list_files(
                current_path["value"]
            )

            if not result["success"]:

                messagebox.showerror(
                    "HDFS Error",
                    result["message"],
                    parent=window
                )

                return

            for item in table.get_children():
                table.delete(item)

            picker_paths.clear()

            for info in result["files"]:

                name = info["pathSuffix"]
                file_type = info["type"]
                size = info["length"]

                size_text = "-" if file_type == "DIRECTORY" else str(size)

                full_path = posixpath.join(
                    current_path["value"],
                    name
                )

                if current_path["value"] == "/":
                    full_path = "/" + name

                item_id = table.insert(
                    "",
                    "end",
                    values=(name, file_type, size_text)
                )

                picker_paths[item_id] = full_path

            path_label.configure(
                text=f"Current Path: {current_path['value']}"
            )

        def go_back():

            if current_path["value"] == "/":
                return

            current_path["value"] = posixpath.dirname(
                current_path["value"].rstrip("/")
            ) or "/"

            load_directory()

        def open_item(event=None):

            item_id = table.focus()

            if not item_id:
                return

            values = table.item(item_id, "values")

            if values[1] == "DIRECTORY":

                current_path["value"] = picker_paths[item_id]

                load_directory()

        def choose_item():

            item_id = table.focus()

            if select_type == "DIRECTORY":

                selected["path"] = current_path["value"]

                window.destroy()
                return

            if not item_id:
                messagebox.showwarning(
                    "Select File",
                    "Please select a file first.",
                    parent=window
                )
                return

            values = table.item(item_id, "values")

            if values[1] == "DIRECTORY":

                messagebox.showwarning(
                    "Invalid Selection",
                    "Please select a file, not a directory.",
                    parent=window
                )

                return

            selected["path"] = picker_paths[item_id]
            window.destroy()

        table.bind("<Double-1>", open_item)

        controls = ctk.CTkFrame(
            window,
            fg_color="transparent"
        )

        controls.pack(fill="x", padx=15, pady=10)

        ctk.CTkButton(
            controls,
            text="⬆ Up",
            width=90,
            fg_color="#777777",
            hover_color="#555555",
            command=go_back
        ).pack(side="left")

        ctk.CTkButton(
            controls,
            text="Select Current Folder" if select_type == "DIRECTORY" else "Select File",
            width=150,
            fg_color="#292044",
            hover_color="#493B6B",
            command=choose_item
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            controls,
            text="Cancel",
            width=90,
            fg_color="#777777",
            hover_color="#555555",
            command=window.destroy
        ).pack(side="right", padx=5)

        load_directory()

        self.wait_window(window)

        return selected["path"]

    # =====================================
    # FILE OPERATIONS PAGE
    # =====================================

    def show_file_operations(self):

        self.operation_buttons = {}

        ctk.CTkLabel(
            self.content,
            text="Manage HDFS Files",
            font=("Arial", 22, "bold"),
            text_color="#292044"
        ).pack(anchor="w", pady=(0, 5))

        ctk.CTkLabel(
            self.content,
            text="Create, upload, download and manage your files.",
            font=("Arial", 13),
            text_color="#777777"
        ).pack(anchor="w", pady=(0, 20))

        main_frame = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=12
        )

        main_frame.pack(fill="both", expand=True)

        ctk.CTkLabel(
            main_frame,
            text="Selected HDFS Path",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=25, pady=(20, 5))

        path_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        path_frame.pack(fill="x", padx=25)

        self.operation_path = ctk.CTkEntry(
            path_frame,
            height=38,
            placeholder_text="Select an HDFS folder or file..."
        )

        self.operation_path.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ctk.CTkButton(
            path_frame,
            text="Browse HDFS",
            width=120,
            height=38,
            fg_color="#292044",
            hover_color="#493B6B",
            command=self.browse_hdfs_path
        ).pack(side="right")

        self.destination_section = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        ctk.CTkLabel(
            self.destination_section,
            text="Destination Folder",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", pady=(10, 5))

        destination_frame = ctk.CTkFrame(
            self.destination_section,
            fg_color="transparent"
        )

        destination_frame.pack(fill="x")

        self.destination_path = ctk.CTkEntry(
            destination_frame,
            height=38,
            placeholder_text="Select destination folder..."
        )

        self.destination_path.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ctk.CTkButton(
            destination_frame,
            text="Browse Folder",
            width=120,
            height=38,
            fg_color="#292044",
            hover_color="#493B6B",
            command=self.browse_destination_folder
        ).pack(side="right")

        self.filename_section = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        ctk.CTkLabel(
            self.filename_section,
            text="File Name",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", pady=(10, 5))

        self.filename_entry = ctk.CTkEntry(
            self.filename_section,
            height=38,
            placeholder_text="Enter file name, e.g. sample.txt"
        )

        self.filename_entry.pack(fill="x")

        self.content_section = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        ctk.CTkLabel(
            self.content_section,
            text="File Content",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", pady=(10, 5))

        self.operation_content = ctk.CTkTextbox(
            self.content_section,
            height=90
        )

        self.operation_content.pack(fill="x")

        buttons_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        buttons_frame.pack(
            fill="x",
            padx=20,
            pady=20
        )

        buttons_frame.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1
        )

        buttons = [
            "Create File",
            "Upload File",
            "Download File",
            "Read File",
            "Append Content",
            "Rename File",
            "Copy File",
            "Move File",
            "Truncate File",
            "Delete File"
        ]

        for index, operation in enumerate(buttons):

            button = ctk.CTkButton(
                buttons_frame,
                text=operation,
                height=42,
                corner_radius=9,
                fg_color="#292044",
                hover_color="#493B6B",
                text_color="white",
                font=("Arial", 13),
                command=lambda name=operation: self.select_operation(name)
            )

            button.grid(
                row=index // 4,
                column=index % 4,
                padx=5,
                pady=7,
                sticky="ew"
            )

            self.operation_buttons[operation] = button

        self.execute_button = ctk.CTkButton(
            main_frame,
            text="Execute Operation",
            height=45,
            corner_radius=9,
            fg_color="#59477D",
            hover_color="#493B6B",
            font=("Arial", 14, "bold"),
            command=self.execute_file_operation
        )

        self.execute_button.pack(
            fill="x",
            padx=25,
            pady=(0, 15)
        )

        ctk.CTkLabel(
            main_frame,
            text="Operation Result",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=25, pady=(5, 5))

        self.operation_result = ctk.CTkTextbox(
            main_frame,
            height=75
        )

        self.operation_result.pack(
            fill="x",
            padx=25,
            pady=(0, 20)
        )

        self.operation_result.insert(
            "1.0",
            "Ready to perform file operations..."
        )

        self.operation_result.configure(state="disabled")

        self.select_operation("Upload File")

    def select_operation(self, operation):

        self.selected_operation = operation

        for name, button in self.operation_buttons.items():

            if name == operation:

                button.configure(
                    fg_color="#59477D",
                    hover_color="#59477D"
                )

            else:

                button.configure(
                    fg_color="#292044",
                    hover_color="#493B6B"
                )

        self.destination_section.pack_forget()
        self.filename_section.pack_forget()
        self.content_section.pack_forget()

        if operation == "Upload File":

            self.operation_path.configure(
                placeholder_text="Select the destination HDFS folder..."
            )

        elif operation == "Create File":

            self.operation_path.configure(
                placeholder_text="Select the HDFS folder..."
            )

            self.filename_section.pack(
                fill="x",
                padx=25,
                before=self.execute_button
            )

            self.content_section.pack(
                fill="x",
                padx=25,
                before=self.execute_button
            )

        elif operation in ("Rename File", "Copy File", "Move File"):

            self.operation_path.configure(
                placeholder_text="Select the source file..."
            )

            self.destination_section.pack(
                fill="x",
                padx=25,
                before=self.execute_button
            )

            self.filename_section.pack(
                fill="x",
                padx=25,
                before=self.execute_button
            )

        elif operation == "Append Content":

            self.operation_path.configure(
                placeholder_text="Select the HDFS file..."
            )

            self.content_section.pack(
                fill="x",
                padx=25,
                before=self.execute_button
            )

        else:

            self.operation_path.configure(
                placeholder_text="Select an HDFS file..."
            )

    def browse_hdfs_path(self):

        operation = self.selected_operation

        if operation in ("Upload File", "Create File"):

            selected_path = self.open_hdfs_picker(
                select_type="DIRECTORY"
            )

        else:

            selected_path = self.open_hdfs_picker(
                select_type="FILE"
            )

        if selected_path:

            self.operation_path.delete(0, "end")
            self.operation_path.insert(0, selected_path)

    def browse_destination_folder(self):

        selected_path = self.open_hdfs_picker(
            select_type="DIRECTORY"
        )

        if selected_path:

            self.destination_path.delete(0, "end")
            self.destination_path.insert(0, selected_path)

    def get_operation_path(self):

        path = self.operation_path.get().strip()

        if not path:

            messagebox.showwarning(
                "Missing Path",
                "Please select an HDFS path."
            )

            return None

        if not path.startswith("/"):

            messagebox.showwarning(
                "Invalid Path",
                "HDFS path must start with /"
            )

            return None

        return path

    def get_destination_path(self):

        path = self.destination_path.get().strip()

        if not path:

            messagebox.showwarning(
                "Missing Destination",
                "Please select a destination folder."
            )

            return None

        if not path.startswith("/"):

            messagebox.showwarning(
                "Invalid Destination",
                "HDFS destination path must start with /"
            )

            return None

        return path

    def get_new_filename(self):

        filename = self.filename_entry.get().strip()

        if not filename:

            messagebox.showwarning(
                "Missing File Name",
                "Please enter a file name."
            )

            return None

        if "/" in filename or "\\" in filename:

            messagebox.showwarning(
                "Invalid File Name",
                "Please enter a file name only, without folder paths."
            )

            return None

        return filename

    def show_operation_result(self, result):

        self.operation_result.configure(state="normal")
        self.operation_result.delete("1.0", "end")

        if result["success"]:

            self.operation_result.insert(
                "1.0",
                f"SUCCESS: {result['message']}"
            )

        else:

            self.operation_result.insert(
                "1.0",
                f"ERROR: {result['message']}"
            )

        self.operation_result.configure(state="disabled")

    def execute_file_operation(self):

        operation = self.selected_operation

        source_path = self.get_operation_path()

        if not source_path:
            return

        if operation == "Create File":

            filename = self.get_new_filename()

            if not filename:
                return

            content = self.operation_content.get(
                "1.0",
                "end-1c"
            )

            destination = posixpath.join(
                source_path,
                filename
            )

            # Run the HDFS request in a background thread so the GUI
            # remains responsive while the file is being created.
            self.execute_button.configure(
                state="disabled",
                text="Creating File..."
            )

            def run_create():
                try:
                    result = self.file_ops.create_file(
                        destination,
                        content
                    )
                except Exception as error:
                    result = {
                        "success": False,
                        "message": str(error)
                    }

                self.after(
                    0,
                    lambda: self.finish_create_file(result)
                )

            threading.Thread(
                target=run_create,
                daemon=True
            ).start()

            return

        elif operation == "Upload File":

            local_path = filedialog.askopenfilename(
                title="Select a file to upload"
            )

            if not local_path:
                return

            filename = os.path.basename(local_path)

            destination = posixpath.join(
                source_path,
                filename
            )

            result = self.file_ops.upload_file(
                local_path,
                destination
            )

        elif operation == "Download File":

            filename = posixpath.basename(source_path)

            local_path = filedialog.asksaveasfilename(
                title="Save downloaded file",
                initialfile=filename
            )

            if not local_path:
                return

            result = self.file_ops.download_file(
                source_path,
                local_path
            )

        elif operation == "Read File":

            result = self.file_ops.read_file(source_path)

            if result["success"]:

                self.operation_result.configure(state="normal")
                self.operation_result.delete("1.0", "end")

                self.operation_result.insert(
                    "1.0",
                    result["content"]
                )

                self.operation_result.configure(state="disabled")

                return

        elif operation == "Append Content":

            content = self.operation_content.get(
                "1.0",
                "end-1c"
            )

            if not content:

                messagebox.showwarning(
                    "Missing Content",
                    "Please enter content to append."
                )

                return

            result = self.file_ops.append_to_file(
                source_path,
                content
            )

        elif operation in ("Rename File", "Copy File", "Move File"):

            destination_folder = self.get_destination_path()

            if not destination_folder:
                return

            filename = self.get_new_filename()

            if not filename:
                return

            destination = posixpath.join(
                destination_folder,
                filename
            )

            if operation == "Rename File":

                result = self.file_ops.rename_file(
                    source_path,
                    destination
                )

            elif operation == "Copy File":

                result = self.file_ops.copy_file(
                    source_path,
                    destination
                )

            else:

                result = self.file_ops.move_file(
                    source_path,
                    destination
                )

        elif operation == "Truncate File":

            confirm = messagebox.askyesno(
                "Confirm Truncate",
                f"Are you sure you want to truncate this file?\n{source_path}"
            )

            if not confirm:
                return

            result = self.file_ops.truncate_file(source_path)

        elif operation == "Delete File":

            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete this file?\n{source_path}"
            )

            if not confirm:
                return

            result = self.file_ops.delete_file(source_path)

        else:
            return

        self.show_operation_result(result)

    def finish_create_file(self, result):
        """Display the result of the background Create File operation."""
        self.show_operation_result(result)

        self.execute_button.configure(
            state="normal",
            text="Execute Operation"
        )

    # =====================================
    # DIRECTORY MANAGEMENT
    # =====================================

    def show_directory_management(self):

        ctk.CTkLabel(
            self.content,
            text="Manage HDFS Directories",
            font=("Arial", 22, "bold"),
            text_color="#292044"
        ).pack(anchor="w", pady=(0, 5))

        ctk.CTkLabel(
            self.content,
            text="Create, delete, rename and analyze HDFS directories.",
            font=("Arial", 13),
            text_color="#777777"
        ).pack(anchor="w", pady=(0, 15))

        main_frame = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=12
        )

        main_frame.pack(fill="both", expand=True)

        # Directory path

        ctk.CTkLabel(
            main_frame,
            text="Directory Path",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        path_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        path_frame.pack(fill="x", padx=20)

        self.directory_path_entry = ctk.CTkEntry(
            path_frame,
            height=36,
            placeholder_text="Select an HDFS directory..."
        )

        self.directory_path_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ctk.CTkButton(
            path_frame,
            text="Browse HDFS",
            width=120,
            height=36,
            fg_color="#292044",
            hover_color="#493B6B",
            command=self.browse_directory
        ).pack(side="right")

        
        # New directory name

        self.directory_name_label = ctk.CTkLabel(
          main_frame,
          text="New Directory Name",
          font=("Arial", 13, "bold"),
         text_color="#292044"
        )

        self.directory_name_label.pack(
         anchor="w",
         padx=20,
         pady=(12, 5)
        )

        self.directory_name_entry = ctk.CTkEntry(
          main_frame,
          height=36,
         placeholder_text="Enter directory name"
        )

        self.directory_name_entry.pack(
         fill="x",
         padx=20
        )

      # Hide initially
        self.directory_name_label.pack_forget()
        self.directory_name_entry.pack_forget()

        # Recursive deletion option

        self.recursive_var = ctk.BooleanVar(value=False)

        self.recursive_checkbox = ctk.CTkCheckBox(
            main_frame,
            text="Delete directory recursively (including its contents)",
            variable=self.recursive_var,
            font=("Arial", 12),
            text_color="#555555",
            fg_color="#292044",
            hover_color="#493B6B"
        )

        self.recursive_checkbox.pack(
            anchor="w",
            padx=20,
            pady=12
        )
        self.recursive_checkbox.pack_forget()

        # Action buttons

        actions_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        actions_frame.pack(
            fill="x",
            padx=15,
            pady=10
        )

        actions_frame.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        actions = [
            ("Create Directory", self.create_hdfs_directory),
            ("Delete Directory", self.delete_hdfs_directory),
            ("Rename Directory", self.rename_hdfs_directory),
            ("List Contents", self.list_hdfs_directory),
            ("Check Directory", self.check_hdfs_directory),
            ("Directory Size", self.show_directory_size),
            ("Directory Summary", self.show_directory_summary),
            ("Recursive Listing", self.show_recursive_listing)
        ]

        for index, (label, command) in enumerate(actions):

            ctk.CTkButton(
                actions_frame,
                text=label,
                height=40,
                fg_color="#292044",
                hover_color="#493B6B",
                font=("Arial", 12),
                command=command
            ).grid(
                row=index // 3,
                column=index % 3,
                padx=5,
                pady=5,
                sticky="ew"
            )

        # Results table

        ctk.CTkLabel(
            main_frame,
            text="Directory Contents / Results",
            font=("Arial", 14, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=20, pady=(12, 5))

        table_frame = ctk.CTkFrame(
            main_frame,
            fg_color="white"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 10)
        )

        columns = ("name", "type", "size", "path")

        self.directory_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.directory_table.heading("name", text="Name", anchor="w")
        self.directory_table.heading("type", text="Type", anchor="w")
        self.directory_table.heading("size", text="Size (Bytes)", anchor="w")
        self.directory_table.heading("path", text="Full Path", anchor="w")

        self.directory_table.column("name", width=180, anchor="w")
        self.directory_table.column("type", width=110, anchor="w")
        self.directory_table.column("size", width=120, anchor="w")
        self.directory_table.column("path", width=350, anchor="w")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.directory_table.yview
        )

        self.directory_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.directory_table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(5, 0),
            pady=5
        )

        scrollbar.pack(
            side="right",
            fill="y",
            pady=5,
            padx=(0, 5)
        )

        # Result message

        self.directory_result = ctk.CTkLabel(
            main_frame,
            text="Ready to manage directories.",
            font=("Arial", 12),
            text_color="#777777"
        )

        self.directory_result.pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

    # =====================================
    # DIRECTORY HELPERS
    # =====================================

    def get_directory_path(self):

        path = self.directory_path_entry.get().strip()

        if not path:

            messagebox.showwarning(
                "Missing Directory",
                "Please select an HDFS directory."
            )

            return None

        if not path.startswith("/"):

            messagebox.showwarning(
                "Invalid Path",
                "HDFS path must start with /"
            )

            return None

        return path

    def browse_directory(self):

        selected_path = self.open_hdfs_picker(
            select_type="DIRECTORY"
        )

        if selected_path:

            self.directory_path_entry.delete(0, "end")

            self.directory_path_entry.insert(
                0,
                selected_path
            )

    def get_directory_new_name(self):

        name = self.directory_name_entry.get().strip()

        if not name:

            messagebox.showwarning(
                "Missing Name",
                "Please enter a directory name."
            )

            return None

        if "/" in name or "\\" in name:

            messagebox.showwarning(
                "Invalid Name",
                "Enter the directory name only, without a path."
            )

            return None

        return name

    def set_directory_result(self, message, success=True):

        self.directory_result.configure(
            text=message,
            text_color="#249B62" if success else "#D64545"
        )

    def clear_directory_table(self):

        for item in self.directory_table.get_children():
            self.directory_table.delete(item)

    def set_directory_action_ui(self, action):
        """Show only the input controls required by the selected directory action."""
        self.directory_name_label.pack_forget()
        self.directory_name_entry.pack_forget()
        self.recursive_checkbox.pack_forget()

        if action in ("create", "rename"):
            self.directory_name_label.configure(
                text="New Directory Name" if action == "create" else "New Directory Name"
            )
            self.directory_name_entry.configure(
                placeholder_text="Enter new directory name"
            )
            self.directory_name_label.pack(
                anchor="w", padx=20, pady=(12, 5)
            )
            self.directory_name_entry.pack(fill="x", padx=20)

        elif action == "delete":
            self.recursive_var.set(False)
            self.recursive_checkbox.pack(
                anchor="w", padx=20, pady=12
            )

    # =====================================
    # CREATE DIRECTORY
    # =====================================

    def create_hdfs_directory(self):
        self.set_directory_action_ui("create")

        parent_path = self.get_directory_path()

        if not parent_path:
            return

        name = self.get_directory_new_name()

        if not name:
            return

        new_path = posixpath.join(
            parent_path,
            name
        )

        result = self.directory_ops.create_directory(
            new_path
        )

        self.set_directory_result(
            result["message"],
            result["success"]
        )

        if result["success"]:
            self.list_hdfs_directory()

    # =====================================
    # DELETE DIRECTORY
    # =====================================

    def delete_hdfs_directory(self):
     self.set_directory_action_ui("delete")

     path = self.get_directory_path()
     if not path:
        return

     if path == "/":
        messagebox.showerror(
            "Operation Not Allowed",
            "Deleting the HDFS root directory is not allowed."
        )
        return

    # Check directory contents
     contents = self.directory_ops.list_directory(path)

     if not contents["success"]:
        self.set_directory_result(contents["message"], False)
        return

     is_not_empty = len(contents["entries"]) > 0

     warning = f"Are you sure you want to delete:\n{path}?"

     if is_not_empty:
        warning += (
            "\n\nWARNING: This directory is not empty.\n"
            "All files and subdirectories inside it "
            "will also be permanently deleted."
        )

     confirm = messagebox.askyesno(
        "Confirm Directory Deletion",
        warning
    )

     if not confirm:
        return

    # Automatically enable recursive deletion when needed
     result = self.directory_ops.delete_directory(
        path,
        recursive=is_not_empty
    )

     if not result["success"]:
        self.set_directory_result(result["message"], False)
        return

    # Verify deletion
     verification = self.directory_ops.directory_exists(path)

     if not verification["success"]:
        self.set_directory_result(
            "Deletion verification failed: " + verification["message"],
            False
        )
        return

     if verification["exists"]:
        self.set_directory_result(
            f"Directory still exists: {path}",
            False
        )
        return

     self.set_directory_result(
        f"Directory deleted successfully: {path}",
        True
    )

    # Navigate to parent directory
     parent_path = posixpath.dirname(path.rstrip("/")) or "/"

     self.directory_path_entry.delete(0, "end")
     self.directory_path_entry.insert(0, parent_path)

     self.list_hdfs_directory()

    # =====================================
    # RENAME DIRECTORY
    # =====================================

    def rename_hdfs_directory(self):

        self.set_directory_action_ui("rename")
        source_path = self.get_directory_path()

        if not source_path:
            return

        if source_path == "/":

            messagebox.showerror(
                "Operation Not Allowed",
                "The HDFS root directory cannot be renamed."
            )

            return

        new_name = self.get_directory_new_name()

        if not new_name:
            return

        parent_path = posixpath.dirname(
            source_path.rstrip("/")
        )

        destination_path = posixpath.join(
            parent_path,
            new_name
        )

        confirm = messagebox.askyesno(
            "Confirm Rename",
            f"Rename:\n{source_path}\n\nTo:\n{destination_path}?"
        )

        if not confirm:
            return

        result = self.directory_ops.rename_directory(
            source_path,
            destination_path
        )

        self.set_directory_result(
            result["message"],
            result["success"]
        )

        if result["success"]:

            self.directory_path_entry.delete(0, "end")

            self.directory_path_entry.insert(
                0,
                destination_path
            )

            self.list_hdfs_directory()

    # =====================================
    # LIST DIRECTORY CONTENTS
    # =====================================

    def list_hdfs_directory(self):
        self.set_directory_action_ui("none")


        path = self.get_directory_path()

        if not path:
            return

        result = self.directory_ops.list_directory(path)

        if not result["success"]:

            self.set_directory_result(
                result["message"],
                False
            )

            return

        self.clear_directory_table()

        for entry in result["entries"]:

            name = entry["pathSuffix"]
            file_type = entry["type"]
            size = entry["length"]

            full_path = posixpath.join(
                path,
                name
            )

            if path == "/":
                full_path = "/" + name

            size_text = "-" if file_type == "DIRECTORY" else str(size)

            self.directory_table.insert(
                "",
                "end",
                values=(
                    name,
                    file_type,
                    size_text,
                    full_path
                )
            )

        self.set_directory_result(
            f"{len(result['entries'])} items found in {path}",
            True
        )

    # =====================================
    # CHECK DIRECTORY
    # =====================================

    def check_hdfs_directory(self):
        self.set_directory_action_ui("none")


        path = self.get_directory_path()

        if not path:
            return

        result = self.directory_ops.directory_exists(path)

        if not result["success"]:

            self.set_directory_result(
                result["message"],
                False
            )

            return

        if not result["exists"]:

            self.set_directory_result(
                f"Directory does not exist: {path}",
                False
            )

            return

        if result["is_directory"]:

            self.set_directory_result(
                f"Directory exists: {path}",
                True
            )

        else:

            self.set_directory_result(
                f"The selected path exists, but it is not a directory: {path}",
                False
            )

    # =====================================
    # DIRECTORY SIZE
    # =====================================

    def show_directory_size(self):
        self.set_directory_action_ui("none")

        self.directory_name_label.pack(
    anchor="w",
    padx=20,
    pady=(12, 5)
    )
        self.directory_name_entry.pack(fill="x", padx=20)
        
        path = self.get_directory_path()

        if not path:
            return

        result = self.directory_ops.get_directory_size(path)

        if not result["success"]:

            self.set_directory_result(
                result["message"],
                False
            )

            return

        size_bytes = result["size_bytes"]
        space_consumed = result["space_consumed"]

        size_mb = size_bytes / (1024 ** 2)
        size_gb = size_bytes / (1024 ** 3)

        message = (
            f"Logical Size: {size_bytes:,} Bytes | "
            f"{size_mb:.2f} MB | {size_gb:.3f} GB. "
            f"HDFS Space Consumed: {space_consumed:,} Bytes."
        )

        self.set_directory_result(
            message,
            True
        )

    # =====================================
    # DIRECTORY SUMMARY
    # =====================================

    def show_directory_summary(self):
        self.set_directory_action_ui("none")


        path = self.get_directory_path()

        if not path:
            return

        result = self.directory_ops.get_directory_summary(path)

        if not result["success"]:

            self.set_directory_result(
                result["message"],
                False
            )

            return

        message = (
            f"Files: {result['file_count']} | "
            f"Directories: {result['directory_count']} | "
            f"Logical Size: {result['length']:,} Bytes | "
            f"Space Consumed: {result['space_consumed']:,} Bytes"
        )

        self.set_directory_result(
            message,
            True
        )

    # =====================================
    # RECURSIVE DIRECTORY LISTING
    # =====================================

    def show_recursive_listing(self):
        self.set_directory_action_ui("none")


        path = self.get_directory_path()

        if not path:
            return

        result = self.directory_ops.recursive_list(path)

        if not result["success"]:

            self.set_directory_result(
                result["message"],
                False
            )

            return

        self.clear_directory_table()

        for entry in result["entries"]:

            name = entry["name"]
            file_type = entry["type"]
            size = entry["length"]

            size_text = "-" if file_type == "DIRECTORY" else str(size)

            self.directory_table.insert(
                "",
                "end",
                values=(
                    name,
                    file_type,
                    size_text,
                    entry["path"]
                )
            )

        self.set_directory_result(
            f"Recursive listing completed. {len(result['entries'])} items found.",
            True
        )

    # =====================================
    # FILE & DIRECTORY INFORMATION
    # =====================================

    def show_file_directory_information(self):

        ctk.CTkLabel(
            self.content,
            text="File & Directory Information",
            font=("Arial", 22, "bold"),
            text_color="#292044"
        ).pack(anchor="w", pady=(0, 5))

        ctk.CTkLabel(
            self.content,
            text="View detailed metadata and storage information for HDFS files and directories.",
            font=("Arial", 13),
            text_color="#777777"
        ).pack(anchor="w", pady=(0, 15))

        main_frame = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=12
        )
        main_frame.pack(fill="both", expand=True)

        ctk.CTkLabel(
            main_frame,
            text="Select Item Type",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=20, pady=(18, 6))

        self.metadata_item_type = ctk.CTkSegmentedButton(
            main_frame,
            values=["File", "Directory"],
            selected_color="#292044",
            selected_hover_color="#493B6B",
            text_color="#292044"
        )
        self.metadata_item_type.set("File")
        self.metadata_item_type.pack(anchor="w", padx=20, pady=(0, 12))

        ctk.CTkLabel(
            main_frame,
            text="HDFS Path",
            font=("Arial", 13, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=20, pady=(3, 5))

        path_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        path_frame.pack(fill="x", padx=20)

        self.metadata_path_entry = ctk.CTkEntry(
            path_frame,
            height=38,
            placeholder_text="Enter or browse an HDFS path..."
        )
        self.metadata_path_entry.pack(
            side="left", fill="x", expand=True, padx=(0, 10)
        )

        ctk.CTkButton(
            path_frame,
            text="Browse HDFS",
            width=125,
            height=38,
            fg_color="#292044",
            hover_color="#493B6B",
            command=self.browse_metadata_path
        ).pack(side="right")

        ctk.CTkButton(
            main_frame,
            text="Get Information",
            height=42,
            fg_color="#59477D",
            hover_color="#493B6B",
            font=("Arial", 13, "bold"),
            command=self.load_metadata_information
        ).pack(fill="x", padx=20, pady=15)

        ctk.CTkLabel(
            main_frame,
            text="Information Details",
            font=("Arial", 14, "bold"),
            text_color="#292044"
        ).pack(anchor="w", padx=20, pady=(0, 7))

        table_frame = ctk.CTkFrame(main_frame, fg_color="white")
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.metadata_table = ttk.Treeview(
            table_frame,
            columns=("property", "value"),
            show="headings",
            height=13
        )
        self.metadata_table.heading("property", text="Property", anchor="w")
        self.metadata_table.heading("value", text="Value", anchor="w")
        self.metadata_table.column("property", width=230, anchor="w")
        self.metadata_table.column("value", width=650, anchor="w")

        metadata_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.metadata_table.yview
        )
        self.metadata_table.configure(yscrollcommand=metadata_scroll.set)
        self.metadata_table.pack(side="left", fill="both", expand=True)
        metadata_scroll.pack(side="right", fill="y")

        self.metadata_status = ctk.CTkLabel(
            main_frame,
            text="Select a file or directory to view its information.",
            font=("Arial", 12),
            text_color="#777777"
        )
        self.metadata_status.pack(anchor="w", padx=20, pady=(0, 15))

    def browse_metadata_path(self):
        selected_type = self.metadata_item_type.get()
        picker_type = "FILE" if selected_type == "File" else "DIRECTORY"
        selected_path = self.open_hdfs_picker(select_type=picker_type)

        if selected_path:
            self.metadata_path_entry.delete(0, "end")
            self.metadata_path_entry.insert(0, selected_path)

    @staticmethod
    def _format_bytes(size):
        try:
            size = int(size)
        except (TypeError, ValueError):
            return str(size)

        units = ["Bytes", "KB", "MB", "GB", "TB", "PB"]
        value = float(size)
        for unit in units:
            if value < 1024 or unit == units[-1]:
                if unit == "Bytes":
                    return f"{size:,} Bytes"
                return f"{value:,.2f} {unit}"
            value /= 1024

    @staticmethod
    def _format_hdfs_timestamp(value):
        try:
            return datetime.fromtimestamp(
                int(value) / 1000
            ).strftime("%Y-%m-%d %H:%M:%S")
        except (TypeError, ValueError, OSError, OverflowError):
            return str(value)

    def load_metadata_information(self):
        path = self.metadata_path_entry.get().strip()
        selected_type = self.metadata_item_type.get()

        if not path:
            messagebox.showwarning(
                "Missing Path", "Please enter or select an HDFS path."
            )
            return

        if not path.startswith("/"):
            messagebox.showwarning(
                "Invalid Path", "HDFS path must start with /"
            )
            return

        result = self.metadata_ops.get_metadata(path)
        if not result["success"]:
            self.metadata_status.configure(
                text=f"Error: {result['message']}", text_color="#D64545"
            )
            return

        metadata = result["metadata"]
        actual_type = metadata.get("type", "UNKNOWN")
        expected_type = "FILE" if selected_type == "File" else "DIRECTORY"

        if actual_type != expected_type:
            messagebox.showwarning(
                "Item Type Mismatch",
                f"You selected {selected_type}, but the HDFS path is a {actual_type.lower()}."
            )
            return

        for item in self.metadata_table.get_children():
            self.metadata_table.delete(item)

        name = path.rstrip("/").split("/")[-1] or "/"
        rows = [
            ("Name", name),
            ("Path", path),
            ("Type", actual_type.title()),
            ("Owner", metadata.get("owner", "N/A")),
            ("Group", metadata.get("group", "N/A")),
            ("Permission", metadata.get("permission", "N/A")),
            ("Last Modified", self._format_hdfs_timestamp(metadata.get("modificationTime"))),
            ("Access Time", self._format_hdfs_timestamp(metadata.get("accessTime")))
        ]

        if actual_type == "FILE":
            size = metadata.get("length", 0)
            block_size = metadata.get("blockSize", "N/A")
            rows.extend([
                ("Size (Bytes)", f"{size:,}" if isinstance(size, (int, float)) else size),
                ("Readable Size", self._format_bytes(size)),
                ("Replication", metadata.get("replication", "N/A")),
                ("Block Size (Bytes)", f"{block_size:,}" if isinstance(block_size, (int, float)) else block_size),
                ("Readable Block Size", self._format_bytes(block_size) if block_size != "N/A" else "N/A")
            ])
        else:
            summary_result = self.metadata_ops.get_content_summary(path)
            if not summary_result["success"]:
                self.metadata_status.configure(
                    text=f"Metadata loaded, but content summary failed: {summary_result['message']}",
                    text_color="#D99020"
                )
            else:
                summary = summary_result["summary"]
                logical_size = summary.get("length", 0)
                space_consumed = summary.get("spaceConsumed", 0)
                rows.extend([
                    ("File Count", summary.get("fileCount", "N/A")),
                    ("Directory Count", summary.get("directoryCount", "N/A")),
                    ("Logical Size (Bytes)", f"{logical_size:,}" if isinstance(logical_size, (int, float)) else logical_size),
                    ("Logical Size (Readable)", self._format_bytes(logical_size)),
                    ("Space Consumed (Bytes)", f"{space_consumed:,}" if isinstance(space_consumed, (int, float)) else space_consumed),
                    ("Space Consumed (Readable)", self._format_bytes(space_consumed))
                ])
                for key, label in (("quota", "Namespace Quota"), ("spaceQuota", "Space Quota")):
                    if key in summary:
                        rows.append((label, summary[key]))

        for property_name, value in rows:
            self.metadata_table.insert("", "end", values=(property_name, value))

        self.metadata_status.configure(
            text=f"Information loaded successfully for: {path}",
            text_color="#249B62"
        )

    # =====================================
    # CONNECTION CHECK
    # =====================================

    def check_connection(self):

        def run_check():

            result = self.client.test_connection()

            self.after(
                0,
                lambda: self.update_connection_status(result)
            )

        threading.Thread(
            target=run_check,
            daemon=True
        ).start()

    def update_connection_status(self, result):

        if result["connected"]:

            self.connection_label.configure(
                text="● Connected to HDFS",
                text_color="#249B62"
            )

        else:

            self.connection_label.configure(
                text="● HDFS Disconnected",
                text_color="#D64545"
            )


if __name__ == "__main__":

    app = HDFSDashboard()
    app.mainloop()
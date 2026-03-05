import tkinter as tk
from tkinter import ttk, messagebox
from database import NamesDatabase
from sorting import bubble_sort, insertion_sort, selection_sort, merge_sort, bogo_sort
from searching import linear_search, binary_search

class NameProcessorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Name Processor")
        self.db = NamesDatabase()
        self.current_names = self.db.get_all_names()
        self.frames = {}
        self.create_frames()
        self.show_frame("view1")

    def create_frames(self):
        self.frames["view1"] = self.create_view1()
        self.frames["view2"] = self.create_view2()
        self.frames["view3"] = self.create_view3()
        self.frames["view4"] = self.create_view4()
        self.frames["view5"] = self.create_view5()

    def create_view1(self):
        frame = tk.Frame(self.root)
        tk.Label(frame, text="Enter name:").pack()
        self.name_entry = tk.Entry(frame)
        self.name_entry.pack()
        tk.Button(frame, text="Submit", command=self.submit_name).pack()
        tk.Label(frame, text="Name List:").pack()
        self.name_list_text = tk.Text(frame, height=10, width=50, state=tk.DISABLED)
        self.name_list_text.pack()
        tk.Button(frame, text="Finished", command=lambda: self.show_frame("view3")).pack()
        return frame

    def create_view2(self):
        # View2 is similar to view1, but with names
        frame = tk.Frame(self.root)
        tk.Label(frame, text="Enter name:").pack()
        self.name_entry2 = tk.Entry(frame)
        self.name_entry2.pack()
        tk.Button(frame, text="Submit", command=self.submit_name2).pack()
        tk.Label(frame, text="Name List:").pack()
        self.name_list_text2 = tk.Text(frame, height=10, width=50, state=tk.DISABLED)
        self.name_list_text2.pack()
        tk.Button(frame, text="Finished", command=lambda: self.show_frame("view3")).pack()
        return frame

    def create_view3(self):
        frame = tk.Frame(self.root)
        tk.Button(frame, text="Search", command=self.search_name).pack()
        tk.Label(frame, text="Enter name:").pack()
        self.search_entry = tk.Entry(frame)
        self.search_entry.pack()
        tk.Label(frame, text="Select search algorithm:").pack()
        self.search_algo = ttk.Combobox(frame, values=["linear", "binary"])
        self.search_algo.pack()
        tk.Button(frame, text="Sort", command=self.sort_names).pack()
        tk.Label(frame, text="Select sorting algorithm:").pack()
        self.sort_algo = ttk.Combobox(frame, values=["bubble", "insertion", "selection", "merge", "bogo"])
        self.sort_algo.pack()
        tk.Button(frame, text="Enter more names", command=lambda: self.show_frame("view2")).pack()
        tk.Label(frame, text="Name List:").pack()
        self.name_list_text3 = tk.Text(frame, height=10, width=50, state=tk.DISABLED)
        self.name_list_text3.pack()
        return frame

    def create_view4(self):
        frame = tk.Frame(self.root)
        self.sort_result_label = tk.Label(frame, text="")
        self.sort_result_label.pack()
        self.sorted_list_text = tk.Text(frame, height=10, width=50, state=tk.DISABLED)
        self.sorted_list_text.pack()
        self.time_label = tk.Label(frame, text="")
        self.time_label.pack()
        tk.Button(frame, text="Back to View 3", command=lambda: self.show_frame("view3")).pack()
        return frame

    def create_view5(self):
        frame = tk.Frame(self.root)
        self.search_result_label = tk.Label(frame, text="")
        self.search_result_label.pack()
        self.search_time_label = tk.Label(frame, text="")
        self.search_time_label.pack()
        tk.Button(frame, text="Back to View 3", command=lambda: self.show_frame("view3")).pack()
        return frame

    def show_frame(self, frame_name):
        for frame in self.frames.values():
            frame.pack_forget()
        self.frames[frame_name].pack()
        if frame_name in ["view1", "view2", "view3"]:
            self.update_name_list(frame_name)

    def update_name_list(self, frame_name):
        self.current_names = self.db.get_all_names()
        text_widget = getattr(self, f"name_list_text{frame_name[-1] if frame_name != 'view1' else ''}")
        text_widget.config(state=tk.NORMAL)
        text_widget.delete(1.0, tk.END)
        for name in self.current_names:
            text_widget.insert(tk.END, name + "\n")
        text_widget.config(state=tk.DISABLED)

    def submit_name(self):
        name = self.name_entry.get().strip()
        if name:
            self.db.add_name(name)
            self.name_entry.delete(0, tk.END)
            self.show_frame("view2")

    def submit_name2(self):
        name = self.name_entry2.get().strip()
        if name:
            self.db.add_name(name)
            self.name_entry2.delete(0, tk.END)
            self.update_name_list("view2")

    def sort_names(self):
        algo = self.sort_algo.get()
        if not algo:
            return
        if not self.current_names:
            messagebox.showerror("Error", "No names to sort")
            return
        if algo == "bubble":
            sorted_names, elapsed = bubble_sort(self.current_names)
        elif algo == "insertion":
            sorted_names, elapsed = insertion_sort(self.current_names)
        elif algo == "selection":
            sorted_names, elapsed = selection_sort(self.current_names)
        elif algo == "merge":
            sorted_names, elapsed = merge_sort(self.current_names)
        elif algo == "bogo":
            sorted_names, elapsed = bogo_sort(self.current_names)
        self.sorted_names = sorted_names
        self.sort_elapsed = elapsed
        self.selected_sort_algo = algo
        self.show_view4()

    def show_view4(self):
        self.sort_result_label.config(text=f"Sorted using {self.selected_sort_algo}")
        self.sorted_list_text.config(state=tk.NORMAL)
        self.sorted_list_text.delete(1.0, tk.END)
        for name in self.sorted_names:
            self.sorted_list_text.insert(tk.END, name + "\n")
        self.sorted_list_text.config(state=tk.DISABLED)
        self.time_label.config(text=f"Time elapsed: {self.sort_elapsed:.6f} seconds")
        self.show_frame("view4")

    def search_name(self):
        name = self.search_entry.get().strip()
        algo = self.search_algo.get()
        if not name or not algo:
            return
        if algo == "linear":
            found, elapsed = linear_search(self.current_names, name)
        elif algo == "binary":
            found, elapsed = binary_search(self.current_names, name)
        self.search_found = found
        self.search_elapsed = elapsed
        self.selected_search_algo = algo
        self.searched_name = name
        self.show_view5()

    def show_view5(self):
        result = f"Name '{self.searched_name}' found" if self.search_found else f"Name '{self.searched_name}' not found"
        self.search_result_label.config(text=f"Searched using {self.selected_search_algo}: {result}")
        self.search_time_label.config(text=f"Time elapsed: {self.search_elapsed:.6f} seconds")
        self.show_frame("view5")

if __name__ == "__main__":
    root = tk.Tk()
    app = NameProcessorGUI(root)
    root.mainloop()
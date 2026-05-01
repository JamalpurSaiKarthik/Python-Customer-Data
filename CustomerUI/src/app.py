import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.customer_ui import CustomerUI
import tkinter as tk


def main():
    root = tk.Tk()
    CustomerUI(root)   # UI logic lives elsewhere
    root.mainloop()


if __name__ == "__main__":
    main()
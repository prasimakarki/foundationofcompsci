import tkinter as tk
from tkinter import scrolledtext


class CompactBase64Visualizer:

    def __init__(self, root):
        self.root = root
        self.root.title("Base64 Encoder Visualizer")
        self.root.geometry("820x620")  # Reduced height to ensure it fits screens easily
        self.root.configure(bg="#f0f0f0")

        self.b64_chars = (
            "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
        )

        # --- Top Control Bar ---
        top_frame = tk.Frame(root, bg="#e0e0e0", bd=1, relief=tk.RAISED)
        top_frame.pack(fill=tk.X, side=tk.TOP)

        tk.Label(
            top_frame,
            text="Enter String:",
            font=("Arial", 10, "bold"),
            bg="#e0e0e0",
        ).pack(side=tk.LEFT, padx=8, pady=6)

        self.input_entry = tk.Entry(top_frame, font=("Arial", 10), width=25)
        self.input_entry.insert(0, "19")
        self.input_entry.pack(side=tk.LEFT, padx=5, pady=6)

        visualize_btn = tk.Button(
            top_frame,
            text="Visualize Conversion",
            font=("Arial", 9, "bold"),
            bg="#4CAF50",
            fg="white",
            command=self.visualize_conversion,
        )
        visualize_btn.pack(side=tk.LEFT, padx=8, pady=6)

        # --- Content Area ---
        # Added spacing=0 and reduced margins to compress lines tightly
        self.output_area = scrolledtext.ScrolledText(
            root,
            font=("Courier New", 8),  # Reduced font size from 10 to 8
            bg="white",
            fg="#333333",
            relief=tk.FLAT,
            spacing1=0,  # No extra spacing before lines
            spacing2=0,  # No extra spacing between wrapped lines
            spacing3=0,  # No extra spacing after lines
        )
        self.output_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Configured tags with tighter, smaller fonts
        self.output_area.tag_config("step_header", font=("Courier New", 9, "bold"), foreground="#0056b3")
        self.output_area.tag_config("sub_header", font=("Courier New", 8, "bold"), foreground="#333333")
        self.output_area.tag_config("warning", font=("Courier New", 9, "bold"), foreground="#cc0000")
        self.output_area.tag_config("highlight_row", background="#ffffcc")
        self.output_area.tag_config("result", font=("Courier New", 10, "bold"), foreground="#cc0000")

        self.visualize_conversion()

    def visualize_conversion(self):
        self.output_area.config(state=tk.NORMAL)
        self.output_area.delete("1.0", tk.END)

        input_str = self.input_entry.get()
        if not input_str:
            self.output_area.insert(tk.END, "Please enter a valid string.")
            self.output_area.config(state=tk.DISABLED)
            return

        # --- STEP 1 ---
        self.output_area.insert(tk.END, "STEP 1: ANALYZE INPUT\n", "step_header")
        self.output_area.insert(tk.END, f'Given String S = "{input_str}"\n')
        self.output_area.insert(tk.END, "-" * 85 + "\n")

        # --- STEP 2 ---
        self.output_area.insert(tk.END, "STEP 2: ASCII/UTF-8 REPRESENTATION (Base 256)\n", "step_header")
        self.output_area.insert(tk.END, "We convert each character C to its integer ordinal value.\n")
        self.output_area.insert(tk.END, f"{'Char':<6} | {'Ord (Dec)':<10} | {'Binary (8-bit)':<15}\n", "sub_header")
        self.output_area.insert(tk.END, f"{'-'*6}-+-{'-'*10}-+-{'-'*15}\n")

        binary_blocks = []
        for char in input_str:
            ordinal = ord(char)
            binary = f"{ordinal:08b}"
            binary_blocks.append(binary)
            self.output_area.insert(tk.END, f"{char!r:<6} | {ordinal:<10} | {binary:<15}\n")
        
        self.output_area.insert(tk.END, "-" * 85 + "\n")

        # --- STEP 3 ---
        self.output_area.insert(tk.END, "STEP 3: THE BIT STREAM\n", "step_header")
        self.output_area.insert(tk.END, "Concatenate all 8-bit blocks into a single stream.\n")
        full_stream = "".join(binary_blocks)
        original_bit_count = len(full_stream)
        self.output_area.insert(tk.END, f"Stream: {full_stream}\n")
        self.output_area.insert(tk.END, f"Total Bits: {original_bit_count}\n")
        self.output_area.insert(tk.END, "-" * 85 + "\n")

        # --- STEP 4 ---
        self.output_area.insert(tk.END, "STEP 4: RE-SEGMENTATION (Base 64)\n", "step_header")
        self.output_area.insert(tk.END, "We divide the stream into groups of 6 bits (2^6 = 64).\n")

        remainder_bits = original_bit_count % 6
        padded_stream = full_stream 
        if remainder_bits != 0:
            bits_to_add = 6 - remainder_bits
            self.output_area.insert(tk.END, f"(!) NOTE: Stream length {original_bit_count} is not divisible by 6.\n", "warning")
            self.output_area.insert(tk.END, f"Adding {bits_to_add} zero(s) to the end of the stream.\n")
            padded_stream += "0" * bits_to_add

        chunks = [padded_stream[i:i+6] for i in range(0, len(padded_stream), 6)]
        self.output_area.insert(tk.END, f"Total 6-bit segments: {len(chunks)}\n")
        self.output_area.insert(tk.END, f"{'Segment':<8} | {'Dec (0-63)':<11} | {'Base64 Char':<12}\n", "sub_header")
        self.output_area.insert(tk.END, f"{'-'*8}-+-{'-'*11}-+-{'-'*12}\n")

        mapped_chars = ""
        for chunk in chunks:
            decimal_val = int(chunk, 2)
            b64_char = self.b64_chars[decimal_val]
            mapped_chars += b64_char
            
            row_start = self.output_area.index(tk.INSERT)
            self.output_area.insert(tk.END, f"{chunk:<8} | {decimal_val:<11} | '{b64_char}'\n")
            row_end = self.output_area.index(tk.INSERT)
            self.output_area.tag_add("highlight_row", row_start, f"{row_end}-1c")

        self.output_area.insert(tk.END, "-" * 85 + "\n")

        # --- STEP 5 ---
        self.output_area.insert(tk.END, "STEP 5: PADDING ALIGNMENT RULES\n", "step_header")
        self.output_area.insert(tk.END, "Base64 strings must always be a multiple of 4 characters in length.\n")
        
        input_len = len(input_str)
        rem = input_len % 3
        padding_count = 0
        
        if rem == 1:
            padding_count = 2
            self.output_area.insert(tk.END, f"Input len {input_len} (mod 3 = 1): Adding two '=' padding characters.\n")
        elif rem == 2:
            padding_count = 1
            self.output_area.insert(tk.END, f"Input len {input_len} (mod 3 = 2): Adding one '=' padding character.\n")
        else:
            self.output_area.insert(tk.END, f"Input len {input_len} (mod 3 = 0): No padding needed.\n")

        padding_str = "=" * padding_count
        self.output_area.insert(tk.END, "-" * 85 + "\n")

        # --- STEP 6 ---
        self.output_area.insert(tk.END, "STEP 6: FINAL CONCATENATION\n", "step_header")
        final_result = mapped_chars + padding_str
        self.output_area.insert(tk.END, f"RELT:   {final_result}\n", "result")

        self.output_area.config(state=tk.DISABLED)


if __name__ == "__main__":
    root = tk.Tk()
    app = CompactBase64Visualizer(root)
    root.mainloop()
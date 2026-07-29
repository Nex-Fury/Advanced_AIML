from fractions import Fraction
import tkinter as tk
from tkinter import messagebox

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def parse_set(text_input):
    """Parses comma-separated text into a set of cleaned strings or integers."""
    if not text_input.strip():
        return set()
    elements = [x.strip() for x in text_input.split(",") if x.strip()]
    # Convert to integers if all elements are numeric, otherwise keep as strings
    try:
        return {int(x) for x in elements}
    except ValueError:
        return set(elements)


class AdvancedProbabilityApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Probability & Set Analytics Suite")
        self.root.geometry("1050x700")
        self.root.configure(bg="#f5f7fa")

        # Layout Split: Left for Inputs/Text, Right for Graphics
        self.left_frame = tk.Frame(root, bg="#f5f7fa", padx=15, pady=15)
        self.left_frame.pack(side="left", fill="both", expand=True)

        self.right_frame = tk.Frame(root, bg="#ffffff", bd=1, relief="solid")
        self.right_frame.pack(side="right", fill="both", expand=True, padx=15, pady=15)

        self.create_input_ui()
        self.create_output_ui()
        self.init_plot()

        # Run initial calculation with default values
        self.calculate_analytics()

    def create_input_ui(self):
        # Header Card
        header = tk.Label(
            self.left_frame,
            text="Probability Notation & Analytics",
            font=("Helvetica", 16, "bold"),
            bg="#f5f7fa",
            fg="#1e293b",
        )
        header.pack(anchor="w", pady=(0, 5))

        subheader = tk.Label(
            self.left_frame,
            text="Supports numbers or strings (e.g., heads, tails)",
            font=("Helvetica", 10, "italic"),
            bg="#f5f7fa",
            fg="#64748b",
        )
        subheader.pack(anchor="w", pady=(0, 15))

        # Inputs Form Card
        form_frame = tk.LabelFrame(
            self.left_frame,
            text=" Input Configuration ",
            font=("Helvetica", 11, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            padx=10,
            pady=10,
        )
        form_frame.pack(fill="x", pady=(0, 15))

        # Config Rows
        fields = [
            ("Sample Space (S):", "1, 2, 3, 4, 5, 6", "entry_s"),
            ("Event A:", "2, 4, 6", "entry_a"),
            ("Event B:", "5, 6", "entry_b"),
        ]

        for idx, (label_text, default, var_name) in enumerate(fields):
            tk.Label(
                form_frame,
                text=label_text,
                font=("Helvetica", 10, "bold"),
                bg="#ffffff",
                fg="#334155",
            ).grid(row=idx, column=0, sticky="w", pady=6, padx=5)
            entry = tk.Entry(
                form_frame,
                font=("Courier New", 11),
                bg="#f8fafc",
                bd=1,
                relief="solid",
            )
            entry.insert(0, default)
            entry.grid(row=idx, column=1, sticky="ew", pady=6, padx=5)
            setattr(self, var_name, entry)

        form_frame.columnconfigure(1, weight=1)

        # Action Action Button
        btn_calc = tk.Button(
            self.left_frame,
            text="Compute & Visualize Analytics",
            font=("Helvetica", 11, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            bd=0,
            pady=8,
            command=self.calculate_analytics,
        )
        btn_calc.pack(fill="x", pady=(0, 15))

    def create_output_ui(self):
        # Notebook style results container
        res_frame = tk.LabelFrame(
            self.left_frame,
            text=" Statistical & Set Reports ",
            font=("Helvetica", 11, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            padx=10,
            pady=10,
        )
        res_frame.pack(fill="both", expand=True)

        self.text_output = tk.Text(
            res_frame,
            font=("Courier New", 10),
            bg="#fafafa",
            bd=0,
            state="disabled",
            wrap="word",
        )
        self.text_output.pack(fill="both", expand=True)

    def init_plot(self):
        # Matplotlib Figure Integration
        self.fig, self.ax = plt.subplots(figsize=(5, 5), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.right_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

    def calculate_analytics(self):
        try:
            # 1. Parse Data Engine
            S = parse_set(self.entry_s.get())
            A = parse_set(self.entry_a.get())
            B = parse_set(self.entry_b.get())

            if not S:
                raise ValueError("Sample Space (S) cannot be completely empty.")
            if not A.issubset(S) or not B.issubset(S):
                raise ValueError("Events A and B must strictly be subsets of S.")

            total = len(S)

            # 2. Probability Operations
            p_A = Fraction(len(A), total)
            p_B = Fraction(len(B), total)

            comp_A = S - A
            p_comp_A = 1 - p_A

            intersection = A.intersection(B)
            p_inter = Fraction(len(intersection), total)

            union = A.union(B)
            p_union = Fraction(len(union), total)

            # Conditional Operations
            p_A_given_B = p_inter / p_B if p_B > 0 else None
            p_B_given_A = p_inter / p_A if p_A > 0 else None

            # 3. Structural Relations Tests
            is_mutually_exclusive = len(intersection) == 0
            is_independent = float(p_inter) == float(p_A * p_B)

            # 4. Generate Text Summary
                       # 4. Generate Text Summary
            report = (
                f"📊 METRICS REPORT\n"
                f"{'='*48}\n"
                f"|S| = {total:<5} Cardinality of Sample Space\n"
                f"|A| = {len(A):<5} |B| = {len(B):<5}\n\n"
                f"🎲 BASE PROBABILITIES\n"
                f"{'-'*48}\n"
                f"P(A)  = {str(p_A):<10} (~ {float(p_A):.4f})\n"
                f"P(B)  = {str(p_B):<10} (~ {float(p_B):.4f})\n"
                f"P(A') = {str(p_comp_A):<10} (~ {float(p_comp_A):.4f}) [Complement]\n\n"
                f"🧮 COMPOUND THEOREMS\n"
                f"{'-'*48}\n"
                f"Intersection P(A ∩ B) = {str(p_inter):<8} (~ {float(p_inter):.4f})\n"
                f"Union        P(A ∪ B) = {str(p_union):<8} (~ {float(p_union):.4f})\n"
                f"  └─ Addition Rule Check: P(A)+P(B)-P(A∩B) = {str(p_A + p_b - p_inter) if 'p_b' in locals() else str(p_A + p_B - p_inter)}\n\n"
                f"🧠 CONDITIONAL ENTROPY\n"
                f"{'-'*48}\n"
                f"P(A | B) = {f'{p_A_given_B} (~ {float(p_A_given_B):.4f})' if p_A_given_B is not None else 'Undefined (P(B)=0)'}\n"
                f"P(B | A) = {f'{p_B_given_A} (~ {float(p_B_given_A):.4f})' if p_B_given_A is not None else 'Undefined (P(A)=0)'}\n\n"
                f"🔍 PROPERTY ANALYSIS\n"
                f"{'-'*48}\n"
                f"• Mutually Exclusive? : {is_mutually_exclusive}\n"
                f"• Statistically Independent?: {is_independent}\n"
                f"  └─ P(A) * P(B) = {float(p_A * p_B):.4f} vs P(A ∩ B) = {float(p_inter):.4f}"
            )


            # Update Text View Container
            self.text_output.config(state="normal")
            self.text_output.delete("1.0", tk.END)
            self.text_output.insert(tk.END, report)
            self.text_output.config(state="disabled")

            # Update Graphic Elements
            self.update_venn_diagram(S, A, B)

        except ValueError as err:
            messagebox.showerror("Validation Failure", str(err))

    def update_venn_diagram(self, S, A, B):
        self.ax.clear()
        self.ax.set_title("Set Relationship Architecture", fontsize=12, pad=10)

        # Segment intersections
        only_A = A - B
        only_B = B - A
        inter = A.intersection(B)
        neither = S - (A.union(B))

        # Basic Circle Patches for geometric illustration
        circle_A = plt.Circle((3.5, 5), 2.2, color="#3b82f6", alpha=0.4, label="Event A")
        circle_B = plt.Circle((5.5, 5), 2.2, color="#ef4444", alpha=0.4, label="Event B")

        self.ax.add_patch(circle_A)
        self.ax.add_patch(circle_B)

        # Plot Boundary Universe Box
        rect = plt.Rectangle(
            (0.5, 1.5), 8, 7, fill=False, edgecolor="#64748b", lw=2, ls="--"
        )
        self.ax.add_patch(rect)

        # Label injection configurations
        self.ax.text(
            2.5,
            5,
            f"A Only\n{list(only_A) if only_A else '∅'}",
            ha="center",
            va="center",
            fontweight="bold",
        )
        self.ax.text(
            6.5,
            5,
            f"B Only\n{list(only_B) if only_B else '∅'}",
            ha="center",
            va="center",
            fontweight="bold",
        )
        self.ax.text(
            4.5,
            5,
            f"A ∩ B\n{list(inter) if inter else '∅'}",
            ha="center",
            va="center",
            fontweight="bold",
        )
        self.ax.text(
            1.2,
            2.0,
            f"Outside (A ∪ B)'\n{list(neither) if neither else '∅'}",
            ha="left",
            va="center",
            color="#64748b",
        )
        self.ax.text(0.7, 8.1, "Universe (S)", fontsize=10, weight="bold", color="#475569")

        # Cleanup display properties
        self.ax.set_xlim(0, 9)
        self.ax.set_ylim(1, 9)
        self.ax.axis("off")

        # Refresh canvas frame
        self.fig.tight_layout()
        self.canvas.draw()


if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedProbabilityApp(root)
    root.mainloop()

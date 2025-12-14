import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

class UserInterfaceGUI:
   
    def __init__(self, artist_music, similarity_module, loader):
        self.artist_music = artist_music
        self.similarity_module = similarity_module
        self.loader = loader  # Need this to get artist/track lists
        
        # Create main window
        self.root = tk.Tk()
        self.root.title("Music Recommendation System")
        self.root.geometry("900x750")
        
        # Get lists for dropdowns
        self.artist_list = self.loader.get_artist_names()
        
        # Setup UI components
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="Music Recommendation Engine",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)
        
        # Comparison type selection
        type_frame = tk.LabelFrame(self.root, text="Comparison Type", padx=10, pady=10)
        type_frame.pack(padx=10, pady=5, fill="x")
        
        self.comparison_type = tk.StringVar(value="artist")
        tk.Radiobutton(
            type_frame, 
            text="Compare Artists", 
            variable=self.comparison_type, 
            value="artist",
            command=self.update_input_labels
        ).pack(side="left", padx=5)
        tk.Radiobutton(
            type_frame, 
            text="Compare Tracks", 
            variable=self.comparison_type, 
            value="track",
            command=self.update_input_labels
        ).pack(side="left", padx=5)
        
        # Metric selection
        metric_frame = tk.LabelFrame(self.root, text="Similarity Metric", padx=10, pady=10)
        metric_frame.pack(padx=10, pady=5, fill="x")
        
        tk.Label(metric_frame, text="Select Metric:").pack(side="left", padx=5)
        self.metric_variable = tk.StringVar(value="cosine")
        metrics = ["euclidean", "cosine", "manhattan", "pearson"]
        metric_dropdown = ttk.Combobox(
            metric_frame, 
            textvariable=self.metric_variable,
            values=metrics,
            state="readonly",
            width=15
        )
        metric_dropdown.pack(side="left", padx=5)
        
        # Input fields frame
        input_frame = tk.LabelFrame(self.root, text="Selection", padx=10, pady=10)
        input_frame.pack(padx=10, pady=5, fill="x")
        
        # First artist dropdown
        self.label1 = tk.Label(input_frame, text="First Artist:")
        self.label1.grid(row=0, column=0, sticky="w", pady=5, padx=5)
        self.artist1_variable = tk.StringVar()
        self.artist1_dropdown = ttk.Combobox(
            input_frame,
            textvariable=self.artist1_variable,
            values=self.artist_list,
            state="readonly",
            width=40
        )
        self.artist1_dropdown.grid(row=0, column=1, pady=5, padx=5)
        self.artist1_dropdown.bind("<<ComboboxSelected>>", self.update_track1_list)
        
        # First track dropdown (initially hidden)
        self.label2 = tk.Label(input_frame, text="First Track:")
        self.label2.grid(row=1, column=0, sticky="w", pady=5, padx=5)
        self.track1_variable = tk.StringVar()
        self.track1_dropdown = ttk.Combobox(
            input_frame,
            textvariable=self.track1_variable,
            state="readonly",
            width=40
        )
        self.track1_dropdown.grid(row=1, column=1, pady=5, padx=5)
        self.label2.grid_remove()
        self.track1_dropdown.grid_remove()
        
        # Second artist dropdown
        self.label3 = tk.Label(input_frame, text="Second Artist:")
        self.label3.grid(row=2, column=0, sticky="w", pady=5, padx=5)
        self.artist2_variable = tk.StringVar()
        self.artist2_dropdown = ttk.Combobox(
            input_frame,
            textvariable=self.artist2_variable,
            values=self.artist_list,
            state="readonly",
            width=40
        )
        self.artist2_dropdown.grid(row=2, column=1, pady=5, padx=5)
        self.artist2_dropdown.bind("<<ComboboxSelected>>", self.update_track2_list)
        
        # Second track dropdown (initially hidden)
        self.label4 = tk.Label(input_frame, text="Second Track:")
        self.label4.grid(row=3, column=0, sticky="w", pady=5, padx=5)
        self.track2_variable = tk.StringVar()
        self.track2_dropdown = ttk.Combobox(
            input_frame,
            textvariable=self.track2_variable,
            state="readonly",
            width=40
        )
        self.track2_dropdown.grid(row=3, column=1, pady=5, padx=5)
        self.label4.grid_remove()
        self.track2_dropdown.grid_remove()
        
        # Buttons frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        compare_btn = tk.Button(
            button_frame,
            text="Compare",
            command=self.perform_comparison,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5
        )
        compare_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_results,
            bg="#2196F3",
            fg="white",
            font=("Arial", 10),
            padx=20,
            pady=5
        )
        clear_btn.pack(side="left", padx=5)
        
        quit_btn = tk.Button(
            button_frame,
            text="Quit",
            command=self.root.quit,
            bg="#f44336",
            fg="white",
            font=("Arial", 10),
            padx=20,
            pady=5
        )
        quit_btn.pack(side="left", padx=5)
        
        # Results frame
        results_frame = tk.LabelFrame(self.root, text="Results", padx=10, pady=10)
        results_frame.pack(padx=10, pady=5, fill="both", expand=True)
        
        self.results_text = scrolledtext.ScrolledText(
            results_frame,
            wrap=tk.WORD,
            width=90,
            height=20,
            font=("Courier", 9)
        )
        self.results_text.pack(fill="both", expand=True)
    
    def update_track1_list(self, event=None):
        artist = self.artist1_variable.get()
        if artist:
            tracks = self.loader.get_tracks_for_artist(artist)
            self.track1_dropdown['values'] = tracks
            self.track1_variable.set('')  # Clear previous selection
    
    def update_track2_list(self, event=None):
        artist = self.artist2_variable.get()
        if artist:
            tracks = self.loader.get_tracks_for_artist(artist)
            self.track2_dropdown['values'] = tracks
            self.track2_variable.set('')  # Clear previous selection
    
    def update_input_labels(self):
        if self.comparison_type.get() == "artist":
            self.label1.config(text="First Artist:")
            self.label3.config(text="Second Artist:")
            self.label2.grid_remove()
            self.track1_dropdown.grid_remove()
            self.label4.grid_remove()
            self.track2_dropdown.grid_remove()
        else:  # track
            self.label1.config(text="First Artist:")
            self.label2.config(text="First Track:")
            self.label3.config(text="Second Artist:")
            self.label4.config(text="Second Track:")
            self.label2.grid()
            self.track1_dropdown.grid()
            self.label4.grid()
            self.track2_dropdown.grid()
    
    def perform_comparison(self):
        try:
            metric = self.metric_variable.get()
            comparison_type = self.comparison_type.get()
            
            if comparison_type == "artist":
                self.compare_artists(metric)
            else:
                self.compare_tracks(metric)
                
        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def compare_artists(self, metric):
        artist1 = self.artist1_variable.get()
        artist2 = self.artist2_variable.get()
        
        if not artist1 or not artist2:
            raise ValueError("Please select both artists")
        
        if artist1 == artist2:
            messagebox.showwarning("Same Artist", "Please select two different artists")
            return
        
        # Calculate similarity
        similarity = self.similarity_module.compare_artists(artist1, artist2, metric)
        
        # Get top 5 similar artists for each
        top5_artist1 = self.similarity_module.get_top_similar_artists(artist1, metric, 5)
        top5_artist2 = self.similarity_module.get_top_similar_artists(artist2, metric, 5)
        
        # Display results
        self.results_text.delete(1.0, tk.END)
        result = f"{'='*80}\n"
        result += f"ARTIST COMPARISON RESULTS\n"
        result += f"{'='*80}\n\n"
        result += f"Metric Used: {metric.upper()}\n\n"
        result += f"Similarity between '{artist1}' and '{artist2}': {similarity:.4f}\n\n"
        result += f"{'-'*80}\n"
        result += f"Top 5 Similar Artists to '{artist1}':\n"
        result += f"{'-'*80}\n"
        for i, (artist, score) in enumerate(top5_artist1, 1):
            result += f"{i}. {artist}: {score:.4f}\n"
        
        result += f"\n{'-'*80}\n"
        result += f"Top 5 Similar Artists to '{artist2}':\n"
        result += f"{'-'*80}\n"
        for i, (artist, score) in enumerate(top5_artist2, 1):
            result += f"{i}. {artist}: {score:.4f}\n"
        
        self.results_text.insert(1.0, result)
    
    def compare_tracks(self, metric):
        artist1 = self.artist1_variable.get()
        track1 = self.track1_variable.get()
        artist2 = self.artist2_variable.get()
        track2 = self.track2_variable.get()
        
        if not all([artist1, track1, artist2, track2]):
            raise ValueError("Please select all artists and tracks")
        
        if artist1 == artist2 and track1 == track2:
            messagebox.showwarning("Same Track", "Please select two different tracks")
            return
        
        # Calculate similarity
        similarity = self.similarity_module.compare_tracks(
            artist1, track1, artist2, track2, metric
        )
        
        # Get top 5 similar tracks for each
        top5_track1 = self.similarity_module.get_top_similar_tracks(artist1, track1, metric, 5)
        top5_track2 = self.similarity_module.get_top_similar_tracks(artist2, track2, metric, 5)
        
        # Display results
        self.results_text.delete(1.0, tk.END)
        result = f"{'='*80}\n"
        result += f"TRACK COMPARISON RESULTS\n"
        result += f"{'='*80}\n\n"
        result += f"Metric Used: {metric.upper()}\n\n"
        result += f"Similarity between:\n"
        result += f"  '{track1}' by {artist1}\n"
        result += f"  '{track2}' by {artist2}\n"
        result += f"Score: {similarity:.4f}\n\n"
        
        result += f"{'-'*80}\n"
        result += f"Top 5 Similar Tracks to '{track1}' by {artist1}:\n"
        result += f"{'-'*80}\n"
        for i, ((artist, track), score) in enumerate(top5_track1, 1):
            result += f"{i}. '{track}' by {artist}: {score:.4f}\n"
        
        result += f"\n{'-'*80}\n"
        result += f"Top 5 Similar Tracks to '{track2}' by {artist2}:\n"
        result += f"{'-'*80}\n"
        for i, ((artist, track), score) in enumerate(top5_track2, 1):
            result += f"{i}. '{track}' by {artist}: {score:.4f}\n"
        
        self.results_text.insert(1.0, result)
    
    def clear_results(self):
        self.artist1_variable.set('')
        self.track1_variable.set('')
        self.artist2_variable.set('')
        self.track2_variable.set('')
        self.results_text.delete(1.0, tk.END)
    
    def run(self):
        self.root.mainloop()
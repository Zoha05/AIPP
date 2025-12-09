import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox

def select_and_analyze_csv():
    """
    Opens a file dialog to select a CSV file and analyzes its contents.
    """
    # Create a root window and hide it
    root = tk.Tk()
    root.withdraw()

    # Open file dialog to select CSV file
    file_path = filedialog.askopenfilename(
        title="Select CSV File",
        filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
    )

    if file_path:  # If a file was selected
        try:
            # Read the CSV file
            df = pd.read_csv(file_path)
            
            # Get only numeric columns
            numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
            
            if len(numeric_cols) == 0:
                messagebox.showerror("Error", "No numeric columns found in the CSV file!")
                return
            
            # Calculate and display statistics
            print("\nStatistics for each numeric column:")
            print("-" * 50)
            
            for col in numeric_cols:
                stats = {
                    'mean': df[col].mean(),
                    'min': df[col].min(),
                    'max': df[col].max()
                }
                print(f"\n{col}:")
                print(f"  Mean: {stats['mean']:.2f}")
                print(f"  Min:  {stats['min']:.2f}")
                print(f"  Max:  {stats['max']:.2f}")
                
        except pd.errors.EmptyDataError:
            messagebox.showerror("Error", "The selected file is empty!")
        except pd.errors.ParserError:
            messagebox.showerror("Error", "Error parsing the CSV file. Please check the file format!")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    else:
        print("No file selected.")

if __name__ == "__main__":
    print("Please select your CSV file in the file dialog that opens...")
    select_and_analyze_csv()
    
    # Keep the console window open until user presses Enter
    input("\nPress Enter to exit...")
import tkinter as tk
from tkinter import filedialog, messagebox
from pytube import YouTube
# Function to open file manager and set save path
def open_file_manager():
    path = filedialog.askdirectory()
    if path:
        save_path.delete(0, tk.END)  # Clear any existing text
        save_path.insert(0, path)  # Insert the selected path
# Function to download the YouTube video
def download_video():
    try:
        # Get the entered video URL
        video_url = url_entry.get()
        # Create a YouTube object
        yt = YouTube(video_url)
        # Get the highest resolution stream
        stream = yt.streams.get_highest_resolution()
        # Download the video
        stream.download(output_path=save_path.get())
        messagebox.showinfo("Success", "Video downloaded successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Error downloading video: {str(e)}")

# Create the main window
window = tk.Tk()
window.title("YouTube Video Downloader")
# Increase window size
window.geometry("600x300")  # Width x Height
# Set background color
window.configure(bg="#ffcccc")  # Light red background
# Heading label with Times New Roman font
heading_label = tk.Label(window, text="YouTube Downloader", font=("Times New Roman", 20, "bold"), bg="#ffcccc")
heading_label.pack(pady=10)
# Label and Entry for video URL with Times New Roman font
url_label = tk.Label(window, text="Enter YouTube URL:", font=("Times New Roman", 12), bg="#ffcccc")
url_label.pack(pady=(0, 5))  # Add padding only below the label
url_entry = tk.Entry(window, width=50)
url_entry.pack(pady=(0, 10))  # Add padding only below the entry field
# Label and Entry for save path with Times New Roman font
save_label = tk.Label(window, text="Enter save path:", font=("Times New Roman", 12), bg="#ffcccc")
save_label.pack(pady=(0, 5))  # Add padding only below the label
save_path = tk.Entry(window, width=50)
save_path.pack(pady=(0, 15))  # Add padding only below the entry field
# Bind the function to open file manager to the save path entry
 
save_path.bind("<Button-1>", lambda event: open_file_manager())
# Download button with red color combination
download_btn = tk.Button(window, text="Download Video", command=download_video, bg="#ff3333", fg="white",font=("Times New Roman", 14, "bold"))
download_btn.pack(pady=10)
# Run the GUI

window.mainloop() 


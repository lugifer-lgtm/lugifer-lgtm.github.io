import yt_dlp

def show_menu():
    """
    Displays an interactive terminal menu for download options.
    """
    print("\n=================================")
    print("    YOUTUBE DOWNLOADER MENU      ")
    print("=================================")
    print("1. Download Video (Highest Quality MP4 - Fast)")
    print("2. Download Audio Only (MP3 Format)")
    print("3. Download Entire Playlist (Video)")
    print("4. Exit")
    print("=================================")
    return input("Select an option (1-4): ")

def download_media(url: str, mode: str):
    """
    Downloads YouTube media with maximum speed optimizations.
    
    :param url: Target YouTube link
    :param mode: 'video', 'audio', or 'playlist'
    """
    # Performance tuning parameters
    speed_options = {
        # Fetch up to 8 fragments in parallel simultaneously
        'concurrent_fragment_downloads': 8,
        
        # Enable external multi-connection downloader (aria2c)
        'external_downloader': 'aria2c',
        'external_downloader_args': {
            'aria2c': ['-s16', '-x16', '-k1M']
        },
        
        # Increase buffer sizes for faster throughput
        'buffersize': 1024 * 1024,
    }

    if mode == 'audio':
        options = {
            **speed_options,
            'format': 'bestaudio/best',
            'outtmpl': '%(title)s.%(ext)s',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }
    elif mode == 'playlist':
        options = {
            **speed_options,
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',
            'outtmpl': '%(playlist_title)s/%(playlist_index)s - %(title)s.%(ext)s',
        }
    else:  # High-quality single video
        options = {
            **speed_options,
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',
            'outtmpl': '%(title)s.%(ext)s',
        }

    print("\nStarting high-speed download...")
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])
    print("\nDownload finished successfully!")

def main():
    while True:
        choice = show_menu()
        
        if choice == '1':
            url = input("\nPaste YouTube Video URL: ")
            download_media(url, mode='video')
        elif choice == '2':
            url = input("\nPaste YouTube Video URL: ")
            download_media(url, mode='audio')
        elif choice == '3':
            url = input("\nPaste YouTube Playlist URL: ")
            download_media(url, mode='playlist')
        elif choice == '4':
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please pick 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
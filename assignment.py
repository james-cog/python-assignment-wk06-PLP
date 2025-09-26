#!/usr/bin/env python3
"""
Image Downloader Script
Downloads images from URLs and organizes them in Fetched_Images directory
Follows Ubuntu principles: Community, Respect, Sharing, Practicality
"""

import requests
import os
from urllib.parse import urlparse, unquote
from pathlib import Path
import sys


def get_filename_from_url(url):
    """
    Extract filename from URL or generate one if not available
    """
    try:
        parsed_url = urlparse(url)
        filename = os.path.basename(unquote(parsed_url.path))
        
        # If no filename found or extension, generate one
        if not filename or '.' not in filename:
            # Try to get filename from Content-Disposition header if available
            return None
        
        return filename
        
    except Exception:
        return None


def generate_filename(url, content_type=None):
    """
    Generate a filename when we can't extract one from URL
    """
    try:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Determine extension from content type
        extension = ".jpg"  # default
        if content_type:
            if "png" in content_type:
                extension = ".png"
            elif "gif" in content_type:
                extension = ".gif"
            elif "webp" in content_type:
                extension = ".webp"
        
        return f"image_{timestamp}{extension}"
    except Exception:
        return "downloaded_image.jpg"


def download_image(url, save_directory):
    """
    Download image from URL and save to specified directory
    """
    try:
        print(f"Fetching image from: {url}")
        
        # Make request with timeout and proper headers
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=30)
        
        # Check for HTTP errors
        response.raise_for_status()
        
        # Get content type and decide file extension
        content_type = response.headers.get('content-type', '')
        
        # Extract filename from URL
        filename = get_filename_from_url(url)
        
        # If no filename found, generate one
        if not filename:
            filename = generate_filename(url, content_type)
        
        # Create full file path
        file_path = os.path.join(save_directory, filename)
        
        # Ensure unique filename if file already exists
        counter = 1
        original_path = file_path
        while os.path.exists(file_path):
            name, ext = os.path.splitext(original_path)
            file_path = f"{name}_{counter}{ext}"
            counter += 1
        
        # Save the image in binary mode
        with open(file_path, 'wb') as file:
            file.write(response.content)
        
        file_size = len(response.content)
        file_size_mb = file_size / (1024 * 1024)
        
        print(f"✓ Successfully downloaded: {os.path.basename(file_path)}")
        print(f"  Size: {file_size_mb:.2f} MB")
        print(f"  Saved to: {file_path}")
        
        return True
        
    except requests.exceptions.Timeout:
        print("✗ Error: Request timed out. The server took too long to respond.")
        return False
        
    except requests.exceptions.ConnectionError:
        print("✗ Error: Could not connect to the server. Check your internet connection.")
        return False
        
    except requests.exceptions.HTTPError as e:
        print(f"✗ Error: HTTP error occurred - {e}")
        return False
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Error: Request failed - {e}")
        return False
        
    except IOError as e:
        print(f"✗ Error: Could not write file - {e}")
        return False
        
    except Exception as e:
        print(f"✗ Error: An unexpected error occurred - {e}")
        return False


def main():
    """
    Main function to handle user input and orchestrate the download process
    """
    print("=" * 60)
    print("        🖼️  IMAGE DOWNLOADER      ")
    print("   Fetching images from URLs with love 🤖  ")
    print("=" * 60)
    
    # Create Fetched_Images directory if it doesn't exist
    save_directory = "Fetched_Images"
    try:
        os.makedirs(save_directory, exist_ok=True)
        print(f"📁 Created/Checked directory: {os.path.abspath(save_directory)}")
        print()
    except Exception as e:
        print(f"✗ Error creating directory: {e}")
        return
    
    try:
        # Prompt user for URL
        while True:
            print("Please enter the image URL (or 'quit' to exit):")
            url = input("🔗 URL: ").strip()
            
            if url.lower() in ['quit', 'exit', 'q']:
                print("👋 Thanks for using Image Downloader!")
                break
            
            if not url:
                print("⚠️  Please provide a valid URL.")
                continue
            
            # Validate URL format
            if not (url.startswith('http://') or url.startswith('https://')):
                print("⚠️  Please provide a valid URL starting with http:// or https://")
                continue
            
            print("-" * 40)
            
            # Attempt to download the image
            success = download_image(url, save_directory)
            
            if success:
                print("✅ Download completed successfully!")
            else:
                print("❌ Download failed. Please try a different URL.")
            
            print("-" * 40)
            print()
    
    except KeyboardInterrupt:
        print("\n👋 Goodbye! Thanks for using Image Downloader!")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

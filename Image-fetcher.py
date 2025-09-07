import requests
import os
from urllib.parse import urlparse
import hashlib

def create_directory(directory="Fetched_Images"):
    """Create directory if it doesn't exist."""
    os.makedirs(directory, exist_ok=True)
    return directory

def generate_filename(url, content):
    """Extract filename from URL or generate a unique one using hash if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename or '.' not in filename:
        # Generate a hash-based filename if URL doesn't provide one
        hash_name = hashlib.md5(content).hexdigest()
        filename = f"image_{hash_name}.jpg"
    
    return filename

def fetch_image(url, directory):
    """Fetch an image from a URL and save it to the directory."""
    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "UbuntuFetcher/1.0"})
        response.raise_for_status()  # Check for HTTP errors

        # Check if content is an image
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith("image"):
            print(f"✗ Skipping URL (not an image): {url}")
            return

        filename = generate_filename(url, response.content)
        filepath = os.path.join(directory, filename)

        # Prevent duplicate downloads
        if os.path.exists(filepath):
            print(f"✓ Image already exists: {filename}")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Ask user for one or more URLs separated by commas
    urls = input("Please enter image URLs (separate multiple URLs with commas): ").split(',')

    directory = create_directory()

    for url in urls:
        url = url.strip()
        if url:  # skip empty entries
            fetch_image(url, directory)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()

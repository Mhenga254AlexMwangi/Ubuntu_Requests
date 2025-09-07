import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for collecting resources from the web\n")

    # Ask the user for one or more URLs
    urls = input("Please enter one or more URLs (separated by commas): ").split(",")

    # Create a folder to keep everything organized
    os.makedirs("Fetched_Images", exist_ok=True)

    # Keep track of what we’ve already downloaded (to avoid duplicates)
    downloaded = set()

    for url in [u.strip() for u in urls]:
        try:
            # --- 1. Fetch content from the web ---
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Handle bad responses (404, 500, etc.)

            # --- 2. Create a safe filename ---
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            # If no filename found in the URL, make a default one
            if not filename:
                filename = "downloaded_file.bin"

            filepath = os.path.join("Fetched_Images", filename)

            # --- 3. Prevent duplicates ---
            if filename in downloaded or os.path.exists(filepath):
                print(f"⚠ Skipped duplicate: {filename}")
                continue

            # --- 4. Save in binary mode ---
            with open(filepath, "wb") as f:
                f.write(response.content)

            downloaded.add(filename)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ File saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error with {url}: {e}")
        except Exception as e:
            print(f"✗ An unexpected error occurred with {url}: {e}")

    print("\nConnection strengthened. Community enriched.")
   

if __name__ == "__main__":
    main()

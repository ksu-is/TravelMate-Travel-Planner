import os
import time
import requests
from io import BytesIO
from PIL import Image

PHOTO_FOLDER = os.path.join("assets", "destinations")
os.makedirs(PHOTO_FOLDER, exist_ok=True)

destinations = {
    "new-york-city": "Statue of Liberty Manhattan skyline",
    "las-vegas": "Las Vegas Strip Nevada",
    "los-angeles": "Hollywood Sign Los Angeles",
    "orlando": "Lake Eola Orlando Florida",
    "chicago": "Chicago River skyline",
    "washington,-dc": "United States Capitol Washington DC",
    "miami": "South Beach Miami Florida",
    "san-francisco": "Golden Gate Bridge San Francisco",
    "boston": "Boston Harbor skyline",
    "seattle": "Space Needle Seattle",
    "atlanta": "Atlanta Georgia skyline",
    "san-diego": "San Diego waterfront California",
    "nashville": "Broadway Nashville Tennessee",
    "new-orleans": "French Quarter New Orleans",
    "denver": "Denver skyline Rocky Mountains",
    "phoenix": "Phoenix Arizona desert mountains",
    "dallas": "Dallas Texas skyline",
    "houston": "Houston Texas skyline",
    "philadelphia": "Philadelphia skyline Pennsylvania",
    "honolulu": "Waikiki Beach Diamond Head Hawaii"
}

HEADERS = {
    "User-Agent": "TravelMateStudentProject/1.0 (educational use)"
}



def find_photo(search_term):
    api_url = "https://commons.wikimedia.org/w/api.php"

    # First, search Wikimedia Commons for image files.
    search_params = {
        "action": "query",
        "list": "search",
        "srsearch": search_term,
        "srnamespace": 6,
        "srlimit": 20,
        "format": "json"
    }

    response = requests.get(
        api_url,
        params=search_params,
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()

    results = response.json().get("query", {}).get("search", [])

    if not results:
        print("No search results found.")
        return None

    # Get image information for the search results.
    page_ids = "|".join(str(item["pageid"]) for item in results)

    image_params = {
        "action": "query",
        "pageids": page_ids,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
        "iiurlwidth": 800,
        "format": "json"
    }

    response = requests.get(
        api_url,
        params=image_params,
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()

    pages = response.json().get("query", {}).get("pages", {})

    for page in pages.values():
        info = page.get("imageinfo", [{}])[0]
        image_url = info.get("thumburl") or info.get("url")

        if not image_url:
            continue

        try:
            image_response = requests.get(
                image_url,
                headers=HEADERS,
                timeout=30
            )
            image_response.raise_for_status()

            photo = Image.open(
                BytesIO(image_response.content)
            ).convert("RGB")

            if photo.width >= 400 and photo.height >= 250:
                metadata = info.get("extmetadata", {})

                artist = metadata.get(
                    "Artist", {}
                ).get("value", "Unknown")

                license_name = metadata.get(
                    "LicenseShortName", {}
                ).get("value", "Check original file page")

                return (
                    photo,
                    page.get("title", ""),
                    artist,
                    license_name
                )

        except Exception as error:
            print("Skipping an image:", error)

    return None

credits = []

for city, search_term in destinations.items():
    filename = city + ".jpg"
    save_path = os.path.join(PHOTO_FOLDER, filename)

    if os.path.exists(save_path):
        print(f"Already exists: {filename}")
        continue

    print(f"Finding photo for {city.replace('-', ' ').title()}...")

    try:
        result = find_photo(search_term)

        if result:
            photo, title, artist, license_name = result
            photo.save(save_path, "JPEG", quality=90)

            credits.append(
                f"{filename}\n"
                f"Source: https://commons.wikimedia.org/wiki/{title.replace(' ', '_')}\n"
                f"Creator: {artist}\n"
                f"License: {license_name}\n"
            )

            print(f"Saved: {filename}")
        else:
            print(f"No suitable photo found for {city}")

    except Exception as error:
        print(f"Error downloading {city}: {error}")

    time.sleep(1)

with open("photo_credits.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(credits))

print("\nFinished downloading destination photos!")
print("Check the assets/destinations folder.")
print("Photo credits saved in photo_credits.txt.")

import webbrowser
import urllib.parse

class YouTubeSearcher:
    def __init__(self):
        # Nothing to set up anymore — no browser driver needed
        pass

    def play(self, query):
        """Opens the default browser to YouTube search results for the query."""
        try:
            encoded_query = urllib.parse.quote(query)
            url = f"https://www.youtube.com/results?search_query={encoded_query}"
            webbrowser.open(url)
            return f"Opened YouTube search results for {query}."
        except Exception as e:
            return f"System failed to open YouTube. Details: {e}"

# Execution Lock
if __name__ == "__main__":
    print("Testing YouTube Module (Fast Mode)...")
    assist = YouTubeSearcher()
    result = assist.play("One Piece Skypiea Arc summary")
    print(result)
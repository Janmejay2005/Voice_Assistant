import wikipedia

class WikipediaSearcher:
    def __init__(self):
        # No browser setup needed anymore — pure API calls, instant init
        pass

    def get_info(self, query):
        """Searches Wikipedia and returns a clean 2-3 sentence summary."""
        try:
            # auto_suggest helps catch typos / close matches
            summary = wikipedia.summary(query, sentences=3, auto_suggest=True)
            return summary

        except wikipedia.exceptions.DisambiguationError as e:
            # If the query is ambiguous (e.g. "Mercury"), pick the first real option
            try:
                first_option = e.options[0]
                return wikipedia.summary(first_option, sentences=3, auto_suggest=False)
            except Exception:
                return f"That topic is ambiguous. Did you mean: {', '.join(e.options[:3])}?"

        except wikipedia.exceptions.PageError:
            return f"I couldn't find a Wikipedia page for {query}."

        except Exception as e:
            return f"An error occurred while searching Wikipedia: {e}"

# Execution Lock
if __name__ == "__main__":
    print("Testing Wikipedia Module (Fast Mode)...")
    assist = WikipediaSearcher()
    result_text = assist.get_info("Neutron Stars")
    print("\n--- EXTRACTED SUMMARY FOR MR GRIP TO SPEAK ---")
    print(result_text)
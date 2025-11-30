import wikipedia

def search_wiki():
    title = input("Enter page title: ").strip()
    if title == "":
        print("Thank you.")
        return

    try:
        page = wikipedia.page(title, auto_suggest=False)
        print("\nTitle:", page.title)
        print("\nSummary:", page.summary)
        print("\nURL:", page.url)
        print("-" * 50)

    except wikipedia.DisambiguationError as e:
        print("We need a more specific title. Try one of the following:")
        print(e.options)
        print("-" * 50)

    except wikipedia.PageError:
        print(f'Page id "{title}" does not match any pages. Try another id!')
        print("-" * 50)

    search_wiki()

if __name__ == "__main__":
    search_wiki()

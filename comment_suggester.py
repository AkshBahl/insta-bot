import utils.session
def suggest_comments(post_description):
    """
    Suggests comments based on keywords found in the post description.
    """
    description_lower = post_description.lower()

    suggestions_map = {
        "food": ["Looks delicious!", "What's the recipe?", "Yummy!"],
        "travel": ["Amazing view!", "Where is this?", "I want to go there!"],
        "pet": ["So cute!", "What a lovely friend!", "Adorable!"],
        "dog": ["What a good boy/girl!", "Love this pup!", "Paw-some!"], # More specific than pet
        "cat": ["Beautiful cat!", "Purrfect!", "Lovely feline friend!"], # More specific than pet
        "selfie": ["Looking great!", "Nice shot!", "Love this!"],
        "art": ["This is beautiful!", "So creative!", "Love your style!"],
        "music": ["Great song!", "Love the vibe!", "What track is this?"],
        "book": ["Great read?", "Adding this to my list!", "What's it about?"],
        "nature": ["Beautiful scenery!", "So peaceful!", "Love the outdoors!"],
        "fitness": ["Great workout!", "Keep it up!", "Feeling strong!"]
    }

    suggested_comments = []
    keywords_matched = False

    for keyword, comments in suggestions_map.items():
        if keyword in description_lower:
            suggested_comments.extend(comments)
            keywords_matched = True

    if not keywords_matched: # Or if not suggested_comments, if we didn't ensure keywords_matched logic
        suggested_comments.extend([
            "Nice post!",
            "Cool!",
            "Thanks for sharing!",
            "👍",
            "Interesting!",
            "Great share!"
        ])

    return list(set(suggested_comments)) # Return unique suggestions

if __name__ == "__main__":
    user_input = input("Describe the post or enter some keywords (e.g., 'food photo', 'travel picture', 'new art'): ")

    comment_ideas = suggest_comments(user_input)

    if comment_ideas:
        print("\nHere are some comment ideas:")
        for idea in comment_ideas:
            print(f"- {idea}")
    else:
        # This case should ideally not be reached if generic suggestions are always added.
        # However, it's good practice for robustness.
        print("\nSorry, couldn't generate any comment suggestions at this time.")

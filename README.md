# Instagram Helper Tools

This repository contains tools to help manage and analyze your Instagram presence.

## Non-Follower Detector (`non_follower_detector.py`)

This script helps you identify users you follow on Instagram who do not follow you back.

### Prerequisites

-   Python 3.x installed on your system.
-   You need two plain text files:
    1.  A file containing your list of followers (e.g., `followers.txt`).
    2.  A file containing the list of users you are following (e.g., `following.txt`).

### Preparing Your Input Files

1.  **Obtain your data:**
    *   You might be able to download your information from Instagram (check your account settings for data download options). This data often comes in JSON format, and you might need to extract the follower/following lists into plain text.
    *   Alternatively, some third-party browser extensions or tools *might* help in exporting these lists. **Use such tools with extreme caution and be aware of the risks to your account security and privacy.** This script does not endorse or recommend any specific third-party tool.
2.  **Format:**
    *   Each file should contain one username per line.
    *   Ensure there are no extra spaces or characters on each line, just the username.

    Example `followers.txt` or `following.txt`:
    ```text
    username1
    another_user
    user_the_third
    ```

### How to Run

1.  Open your terminal or command prompt.
2.  Navigate to the directory where you've saved `non_follower_detector.py` and your input files.
3.  Run the script using the following command structure:

    ```bash
    python non_follower_detector.py <path_to_followers_file> <path_to_following_file>
    ```

    **Example:**
    ```bash
    python non_follower_detector.py followers.txt following.txt
    ```

4.  The script will output a list of users who do not follow you back, or a message if everyone you follow also follows you.

### Error Handling
The script will notify you if it cannot find one or both of the specified input files.

---

## AI Comment Suggester (`comment_suggester.py`)

This script provides generic comment suggestions based on keywords you provide about an Instagram post. It's a basic tool to help spark ideas for engagement.

**Note:** This tool uses a predefined list of keywords and suggestions. It does not use a sophisticated AI model for generating comments from scratch based on image or deep text analysis.

### How to Run

1.  Open your terminal or command prompt.
2.  Navigate to the directory where you've saved `comment_suggester.py`.
3.  Run the script using the following command:

    ```bash
    python comment_suggester.py
    ```

4.  The script will then prompt you to enter a description of the post or some keywords.

    ```
    Describe the post or enter some keywords (e.g., 'food photo', 'travel picture', 'new art'):
    ```

5.  Type your description and press Enter.

### Example Usage

**Input:**
```
Describe the post or enter some keywords (e.g., 'food photo', 'travel picture', 'new art'): my new food photo
```

**Example Output (will vary based on keywords):**
```
Here are some comment ideas:
- Looks delicious!
- What's the recipe?
- Yummy!
```

**If no specific keywords are matched, you'll get more generic suggestions:**

**Input:**
```
Describe the post or enter some keywords (e.g., 'food photo', 'travel picture', 'new art'): just a random thought
```

**Example Output:**
```
Here are some comment ideas:
- Nice post!
- Cool!
- Thanks for sharing!
- 👍
```

---

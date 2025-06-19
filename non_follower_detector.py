import argparse

def read_usernames_from_file(filepath):
    """Reads usernames from a file, strips whitespace, and returns a set."""
    try:
        with open(filepath, 'r') as f:
            return {line.strip() for line in f if line.strip()}
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None

def find_non_followers(followers_file, following_file):
    """
    Identifies users who are in the following_file but not in the followers_file.

    Args:
        followers_file (str): Path to the file containing followers.
        following_file (str): Path to the file containing users being followed.

    Returns:
        list: A list of usernames that do not follow back, or None if a file error occurs.
    """
    followers_set = read_usernames_from_file(followers_file)
    if followers_set is None:
        return None

    # Read following list - using a similar helper could be good, but for now direct
    try:
        with open(following_file, 'r') as f:
            following_list = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File not found at {following_file}")
        return None

    non_followers = []
    for user in following_list:
        if user not in followers_set:
            non_followers.append(user)

    return non_followers

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Detect users who don't follow you back on a platform.")
    parser.add_argument("followers_file", help="Path to the file containing your followers list")
    parser.add_argument("following_file", help="Path to the file containing the list of users you follow")

    args = parser.parse_args()

    # It's better to handle FileNotFoundError within the functions that open files,
    # but we can also have a top-level check or rely on the functions returning None.
    # For this implementation, find_non_followers will print the error and return None.

    non_followers_list = find_non_followers(args.followers_file, args.following_file)

    if non_followers_list is not None: # Proceed only if files were processed successfully
        if non_followers_list:
            print("Users who do not follow you back:")
            for user in non_followers_list:
                print(user)
        else:
            print("Everyone you follow also follows you back!")
    # If non_followers_list is None, error messages were already printed by helper functions.

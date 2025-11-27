from collections import deque


def is_palindrome(text):
    normalized = [ch.lower() for ch in text if not ch.isspace()]
    chars = deque(normalized)
    while len(chars) > 1:
        if chars.popleft() != chars.pop():
            return False
    return True


def main():
    user_input = input("Enter a string to check: ")
    if is_palindrome(user_input):
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")


if __name__ == "__main__":
    main()

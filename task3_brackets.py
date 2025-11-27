PAIRS = {
    ')': '(',
    ']': '[',
    '}': '{',
}
OPENERS = set(PAIRS.values())


def check_brackets(sequence):
    stack = []
    for index, ch in enumerate(sequence, start=1):
        if ch in OPENERS:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack[-1] != PAIRS[ch]:
                return False, index, ch
            stack.pop()
    if stack:
        return False, None, None
    return True, None, None


def main():
    text = input("Enter bracket sequence: ")
    ok, pos, ch = check_brackets(text)
    if ok:
        print("Symmetric")
    else:
        if pos is None:
            print("Not symmetric: some opening brackets are not closed.")
        else:
            print(f"Not symmetric at position {pos} with character '{ch}'.")


if __name__ == "__main__":
    main()

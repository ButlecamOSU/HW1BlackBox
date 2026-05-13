ALLOWEDSYMBOLS = set("~`!@#$%^&*()_+-=")

def is_ascii_lower(c: str) -> bool:
    return 'a' <= c <= 'z'

def is_ascii_upper(c: str) -> bool:
    return 'A' <= c <= 'Z'

def check_pwd(s: str) -> bool:
    if any(c.isspace() for c in s):
        return False

    if any(ord(c) > 127 for c in s):
        return False

    if not (8 <= len(s) <= 20):
        return False

    if not any(is_ascii_lower(c) for c in s):
        return False

    if not any(is_ascii_upper(c) for c in s):
        return False

    if not any(c.isdigit() for c in s):
        return False

    if not any(c in ALLOWEDSYMBOLS for c in s):
        return False

    return True


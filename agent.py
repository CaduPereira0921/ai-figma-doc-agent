
SYSTEM_PROMPT = """
Generate concise technical documentation from Figma screens.
"""

def generate_documentation(screen_description):
    return f"{SYSTEM_PROMPT}\n\nAnalyzing: {screen_description}"


if __name__ == "__main__":
    screen = "Login screen with email and password fields"
    print(generate_documentation(screen))
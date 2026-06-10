def get_browser_type(playwright, browser_name):
    """Interprets the string from config and returns the appropriate browser type."""
    name = browser_name.lower()

    if name in ["chrome", "chromium"]:
        return playwright.chromium
    elif name == "firefox":
        return playwright.firefox
    elif name == "webkit":
        return playwright.webkit
    else:
        # Default fallback for resilience
        return playwright.chromium
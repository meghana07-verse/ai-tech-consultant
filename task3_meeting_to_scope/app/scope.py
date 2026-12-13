
def extract_requests(transcript):
    """
    Extract client requirements from a meeting transcript.
    """
    requests = []

    keywords = [
        "need", "want", "require", "add",
        "improve", "create", "build", "develop"
    ]

    for line in transcript.splitlines():
        line = line.strip()

        if any(word in line.lower() for word in keywords):
            requests.append(line)

    return requests


def estimate(request):
    """
    Give a simple estimated number of development hours.
    """
    request = request.lower()

    if "search" in request:
        return 8
    elif "payment" in request:
        return 12
    elif "login" in request:
        return 6
    else:
        return 4


def compare_scopes(old_scope, new_scope):
    """
    Compare the original scope with the updated scope.
    """
    old_items = set(old_scope)
    new_items = set(new_scope)

    return {
        "new": list(new_items - old_items),
        "removed": list(old_items - new_items),
        "unchanged": list(old_items & new_items)
    }

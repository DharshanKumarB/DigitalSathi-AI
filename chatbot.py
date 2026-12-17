def answer_question(question, language_content):
    """Return a prepared answer using simple language-aware keyword matching."""
    query = question.casefold().strip()
    if not query:
        return language_content["fallback"]

    # Match the most specific topic by counting keyword occurrences.
    best_topic = None
    best_score = 0
    for topic in language_content["topics"]:
        score = sum(1 for keyword in topic["keywords"] if keyword.casefold() in query)
        if score > best_score:
            best_score = score
            best_topic = topic

    if best_topic is None:
        return language_content["fallback"]

    return (
        f"### {best_topic['title']}\n\n"
        f"**{best_topic['summary']}**\n\n"
        f"{best_topic['details']}\n\n"
        f"**Safety tip:** {best_topic['safety']}"
    )

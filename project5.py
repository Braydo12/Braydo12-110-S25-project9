""""
Project 5 Source Information

Title: J. Cole – The Fall Off Review
Author: Benny Sun
Source: https://www.theguardian.com/music/2026/feb/10/j-cole-the-fall-off-review-rap-legend-final-album-hip-hop-interscope
Approximate Word Count: 1429 words
"""


import hashlib
import operator
import re
from pathlib import Path
from html.parser import HTMLParser

import requests
import spacy

nlp = spacy.load("en_core_web_sm")



class SimpleHTMLStripper(HTMLParser):
    """A simple HTML parser that strips tags and keeps text."""
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        if data:
            self.parts.append(data)

    def get_text(self):
        return " ".join(self.parts)


def html_to_text(html):
    """
    Convert HTML content into plain text.

    Parameters
    ----------
    html : str
        Raw HTML content.

    Returns
    -------
    str
        Plain text extracted from the HTML.
    """
    # remove script/style blocks to reduce junk text
    html = re.sub(r"<script.*?>.*?</script>", " ", html, flags=re.DOTALL | re.IGNORECASE)
    html = re.sub(r"<style.*?>.*?</style>", " ", html, flags=re.DOTALL | re.IGNORECASE)

    stripper = SimpleHTMLStripper()
    stripper.feed(html)
    text = stripper.get_text()

    # shrink repeated whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _url_to_filename(url):
    """
    Convert a URL into a deterministic cache file path.

    Parameters
    ----------
    url : str
        The URL string to convert.

    Returns
    -------
    Path
        The cache file path generated from the URL.
    """
    CACHE_DIR = Path("cs_110_content/text_cache")
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    url_hash = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    return CACHE_DIR / f"{url_hash}.html"


def fetch_webpage(url):
    """
    Fetch a webpage as HTML (and cache it).

    Parameters
    ----------
    url : str
        Webpage URL to download.

    Returns
    -------
    str
        Raw HTML content of the webpage (or cached copy). Returns "" on failure.
    """
    cache_path = _url_to_filename(url)

    try:
        if not cache_path.exists():
            resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            resp.raise_for_status()
            cache_path.write_text(resp.text, encoding="utf-8")

        print("✅ Webpage fetched.")
        return cache_path.read_text(encoding="utf-8")

    except Exception as e:
        print("❌ Failed to fetch webpage.")
        print(f"Error: {e}")
        return ""


def print_text_stats(text):
    """
    Print basic statistics about a text string.

    Parameters
    ----------
    text : str
        Text to analyze.

    Returns
    -------
    None
        Prints character count, line count, and word count.
    """
    num_chars = len(text)

    # lines (might be 1 line if your HTML->text removes newlines, that's okay)
    lines = text.splitlines()
    num_lines = len(lines)

    # words
    words = text.split()
    num_words = len(words)

    print(f"Number of characters: {num_chars}")
    print(f"Number of lines: {num_lines}")
    print(f"Number of words: {num_words}")


def word_tokenization_normalization(text):
    """
    Tokenize and normalize text using spaCy (remove stop words, punctuation, lemmatize).

    Parameters
    ----------
    text : str
        The text to preprocess.

    Returns
    -------
    list
        List of cleaned, normalized word tokens.
    """
    doc = nlp(text.lower())
    cleaned = []

    for token in doc:
        if token.is_stop:
            continue
        if token.is_punct:
            continue
        if not token.is_alpha:
            continue
        if len(token.text) < 2:
            continue

        cleaned.append(token.lemma_.lower())

    return cleaned


def word_count(word_list):
    """
    Count frequency of words in a list.

    Parameters
    ----------
    word_list : list
        List of word tokens.

    Returns
    -------
    dict
        Dictionary mapping word -> count.
    """
    counts = {}
    for w in word_list:
        counts[w] = counts.get(w, 0) + 1
    return counts


def print_top_15_frequent_words(word_counts):
    """
    Print the 15 most frequent words from a word count dictionary.

    Parameters
    ----------
    word_counts : dict
        Dictionary mapping word -> frequency.

    Returns
    -------
    None
        Prints the top 15 words and counts.
    """
    sorted_words = sorted(word_counts.items(), key=operator.itemgetter(1), reverse=True)

    print("\nTop 15 Words (cleaned):")
    for word, count in sorted_words[:15]:
        print(f"{word}: {count}")


def print_top_10_verbs(text):
    """
    Print the 10 most frequent verbs using spaCy POS tagging (extended analysis).

    Parameters
    ----------
    text : str
        Original plain text to analyze.

    Returns
    -------
    None
        Prints the top 10 verbs and their counts.
    """
    doc = nlp(text.lower())
    verbs = []

    for token in doc:
        if token.pos_ == "VERB" and token.is_alpha and not token.is_stop:
            verbs.append(token.lemma_.lower())

    verb_counts = word_count(verbs)
    sorted_verbs = sorted(verb_counts.items(), key=operator.itemgetter(1), reverse=True)

    print("\nTop 10 Verbs:")
    for verb, count in sorted_verbs[:10]:
        print(f"{verb}: {count}")


ARTICLE_URL = "https://pitchfork.com/reviews/albums/j-cole-the-fall-off/"

html = fetch_webpage(ARTICLE_URL)
text = html_to_text(html)

print_text_stats(text)

clean_words = word_tokenization_normalization(text)
counts = word_count(clean_words)
print_top_15_frequent_words(counts)

print_top_10_verbs(text)


"""
Word Frequency Analysis:
This article had about 1,429 words. The top 15 cleaned words were: cole :26, fall :15,
album :10, like :9, pitchfork :7, score :7, story :7, review :6, music :6,
record :6, reader :5, rap :5, minute :5, strong :5, and menu :4.

I would say the list matches what the article is about. Since it’s mainly a review of an artist's
album “The Fall Off” and it talks a lot about the album itself, the score, and rap/music
in general. Seeing “pitchfork” and “review” show up also makes sense since the article is
coming from that site. At the same time, words like “menu” and “reader” stand out because
they’re not really about the album. So that's probably from the webpage layout, so they
slightly distract from the actual content.

In conclusion, the main result is still clear. The article focuses on J. Cole, the album,
and how it’s being seen and received. The frequency list helps show what gets repeated the
most, which usually lines up with the main topic.
"""

"""
Extended Analysis Interpretation:
For the extended analysis, I looked at the top 10 verbs to understand the actions the text
focuses on. The most frequent verbs were: feel: 4, score: 3, save: 3, delete: 3,
run: 3, menu: 2, add: 2, review: 2, conquer: 2, and crumple: 2.
A few of these verbs make sense for a review, like “feel” and “review,” because the author
is describing opinions and reactions to the album. But verbs like “save,” “delete,” and
“run” seem more like website or UI words, not album content. This shows how verbs can give
show you the gist, but only if the text is cleaned enough to remove the random words on the page site.
"""

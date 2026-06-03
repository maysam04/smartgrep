import os
import re
from rapidfuzz import fuzz
from concurrent.futures import ThreadPoolExecutor

from ignored_dirs import IGNORE_DIRS
from semantic_search import expand_query

SUPPORTED_EXTENSIONS = {
    ".py",
    ".js",
    ".cpp",
    ".c",
    ".java",
    ".txt",
    ".json",
    ".html",
    ".css",
}


def calculate_score(query, line):
    exact_score = 0

    fuzzy_score = fuzz.partial_ratio(
        query.lower(),
        line.lower()
    )

    if query.lower() in line.lower():
        exact_score = 100

    return max(exact_score, fuzzy_score)


def detect_match_type(query, line):
    if query.lower() in line.lower():
        return "EXACT"

    fuzzy_score = fuzz.partial_ratio(
        query.lower(),
        line.lower()
    )

    if fuzzy_score > 80:
        return "FUZZY"

    return "SEMANTIC"


def process_file(filepath, query_words, regex_mode=False):
    results = []

    try:
        with open(
            filepath,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            for line_num, line in enumerate(file, start=1):
                clean_line = line.strip()

                for query in query_words:
                    matched = False

                    if regex_mode:
                        try:
                            if re.search(query, clean_line, re.IGNORECASE):
                                matched = True
                        except re.error:
                            matched = False
                    else:
                        # --- DÜZELTİLEN KISIM: Normal/Anlamsal Arama Kontrolü ---
                        score = calculate_score(query, clean_line)
                        # Eğer kelime satırda tam geçiyorsa veya fuzzy skoru 75'ten büyükse eşleşti sayıyoruz
                        if score >= 75:  
                            matched = True

                    if matched:
                        if regex_mode:
                            match_type = "REGEX"
                            score = 100.0
                        else:
                            match_type = detect_match_type(query, clean_line)
                            score = calculate_score(query, clean_line)

                        results.append({
                            "file": filepath,
                            "line_num": line_num,
                            "line": clean_line,
                            "score": score,
                            "type": match_type
                        })

                        break

    except:
        pass

    return results


def scan_directory(root_path, query, regex_mode=False):
    if regex_mode:
        query_words = [query]
    else:
        query_words = expand_query(query)  

    tasks = []
    all_results = []

    with ThreadPoolExecutor() as executor:

        for dirpath, dirnames, filenames in os.walk(root_path):

            dirnames[:] = [
                d for d in dirnames
                if d not in IGNORE_DIRS
            ]

            for filename in filenames:
                ext = os.path.splitext(filename)[1]

                if ext not in SUPPORTED_EXTENSIONS:
                    continue

                filepath = os.path.join(
                    dirpath,
                    filename
                )

                tasks.append(
                    executor.submit(
                        process_file,
                        filepath,
                        query_words,
                        regex_mode
                    )
                )

        for task in tasks:
            all_results.extend(task.result())

    all_results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return all_results
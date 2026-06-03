import argparse
import time
import json

from search_engine import scan_directory
from formatter import print_results
from semantic_search import expand_query


def print_logo():
    print("""
SMARTGREP v2
Advanced Search Tool
""")


def filter_by_type(results, file_type):
    if not file_type:
        return results

    ext_map = {
        "py": ".py",
        "js": ".js",
        "cpp": ".cpp",
        "c": ".c",
        "java": ".java",
        "json": ".json",
        "txt": ".txt"
    }

    ext = ext_map.get(file_type.lower())
    if not ext:
        return results

    return [
        r for r in results
        if r["file"].replace("\\", "/").endswith(ext)
    ]


def to_json(results):
    return [
        {
            "file": r["file"],
            "line": r["line_num"],
            "text": r["line"],
            "score": r["score"],
            "type": r["type"]
        }
        for r in results
    ]


def main():

    parser = argparse.ArgumentParser(
        description="SmartGrep Advanced Search Tool"
    )

    parser.add_argument("query")
    parser.add_argument("--path", default=".")
    parser.add_argument("--regex", action="store_true")
    parser.add_argument("--type", help="file type filter")
    parser.add_argument("--json", action="store_true")

    args = parser.parse_args()
    

    print_logo()
    

    start = time.time()
    
    results = scan_directory(
        args.path,
        args.query,
        args.regex
    )
    
    results = filter_by_type(results, args.type)

    end = time.time()

    if args.json:
        print(json.dumps(to_json(results), indent=2))
    else:
        print_results(results, args.query)

    print("\n----------------------")
    print(f"Total results: {len(results)}")
    print(f"Time: {end - start:.4f}s")
    print("----------------------")


if __name__ == "__main__":
    main()
from rich.console import Console 
from rich.text import Text 
console = Console() 
def print_results(results, query): 
    if not results: 
        console.print("[bold red]No results found.[/bold red]") 
        return 
    for result in results: 
        filepath = result["file"] 
        line_num = result["line_num"] 
        line = result["line"] 
        score = result["score"] 
        match_type = result["type"] 
        text = Text() 
        text.append( f"[{filepath}:{line_num}] ", 
                    style="bold blue" 
                ) 
        lower_line = line.lower() 
        lower_query = query.lower() 
        if lower_query in lower_line: 
            start = lower_line.find(lower_query) 
            end = start + len(query) 
            text.append(line[:start]) 
            text.append( 
                        line[start:end], 
                        style="bold red" 
                        ) 
            text.append(line[end:]) 
        else: 
            text.append(line) 
            text.append( 
                        f" [{match_type}] score={score}", 
                        style="green" 
                        ) 
            console.print(text)
SEMANTIC_MAP = { 
    "database": [ 
        "mysql", 
        "postgres", 
        "sqlite", 
        "mongodb", 
        "db" 
    ], 
    "login": [ 
        "signin", 
        "auth", 
        "authentication"
    ], 
    "password": [ 
        "passwd", 
        "pwd", 
        "secret" 
    ], 
    "connection": [ 
        "connect", 
        "socket", 
        "session" 
    ] 
} 
def expand_query(query): 
    words = query.lower().split()
    expanded = set(words)
    
    for word in words:
        # 1. Senaryo: Kelime direkt bir KEY ise (Örn: "login")
        if word in SEMANTIC_MAP: 
            expanded.update(SEMANTIC_MAP[word]) 
        
        # 2. Senaryo: Kelime VALUE listesindeyse (Örn: "auth")
        for key, values in SEMANTIC_MAP.items():
            if word in values:
                expanded.add(key)      # Anahtar kelimeyi ekle ("login")
                expanded.update(values) # Diğer kardeşleri ekle ("signin" vb.)
                
    return list(expanded)
import re


def interpret_query(q):
    """
    Converts free-text queries into filter params.
    Very basic rules:
    - "under 1000", "below 2000" -> price_max
    - color words -> color
    - tag words -> tag
    - "rating 4" -> rating
    """
    ql = q.lower()
    params = {}
    
    # price
    m = re.search(r'under\s+(\d+)', ql) or re.search(r'below\s+(\d+)', ql)
    if m:
        params['price_max'] = m.group(1)
    
    # rating
    m = re.search(r'rating\s*(?:of)?\s*([0-9]\.?\d?)', ql)
    if m:
        params['rating'] = m.group(1)
    
    # color simple scan
    colors = ['red', 'blue', 'black', 'white', 'green', 'yellow', 'pink']
    for c in colors:
        if c in ql:
            params['color'] = c
            break
    
    # tag
    words = re.findall(r'\w+', ql)
    stop = set(['find', 'show', 'me', 'items', 'products', 'for', 'under', 'below', 'rating', 'in', 'the', 'a', 'an'])
    tags = [w for w in words if w not in stop and w.isalpha()]
    if tags:
        params['tag'] = tags[-1]
    
    return params

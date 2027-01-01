import requests

def search_crossref(query, rows=15, year_from=None, year_to=None):
    url = "https://api.crossref.org/works"
    params = {
        "query": query, "rows": rows,
        "select": "title,author,published-print,published-online,container-title,DOI,URL"
    }
    if year_from and year_to:
        params["filter"] = f"from-pub-date:{year_from},until-pub-date:{year_to}"
    headers = {"User-Agent": "ResearchRadarStudentProject/1.0 (mailto:research-radar@example.com)"}
    try:
        response = requests.get(url, params=params, headers=headers, timeout=25)
        if response.status_code == 429:
            return [], "Crossref rate limit reached (HTTP 429). Wait a little and retry; cached searches are reused."
        response.raise_for_status()
        items = response.json().get("message", {}).get("items", [])
        output = []
        for p in items:
            titles = p.get("title") or []
            authors = p.get("author") or []
            names = [(" ".join([a.get("given",""), a.get("family","")])).strip() for a in authors[:6]]
            date = p.get("published-print") or p.get("published-online") or {}
            parts = date.get("date-parts") or []
            year = parts[0][0] if parts and parts[0] else None
            journals = p.get("container-title") or []
            output.append({
                "title": titles[0] if titles else "Untitled paper",
                "authors": ", ".join(x for x in names if x),
                "journal": journals[0] if journals else "",
                "year": year, "doi": p.get("DOI",""), "url": p.get("URL","")
            })
        return output, None
    except requests.RequestException as exc:
        return [], f"Crossref search failed: {exc}"

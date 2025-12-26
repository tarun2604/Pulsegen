
def extract_structure(soup):
    modules = []
    current_module = None

    for tag in soup.find_all(["h1", "h2", "h3", "p"]):
        if tag.name in ["h1", "h2"]:
            if current_module:
                modules.append(current_module)
            current_module = {
                "module": tag.get_text(strip=True),
                "Description": "",
                "Submodules": {}
            }
        elif tag.name == "h3" and current_module:
            current_module["Submodules"][tag.get_text(strip=True)] = ""
        elif tag.name == "p" and current_module:
            if not current_module["Description"]:
                current_module["Description"] = tag.get_text(strip=True)
            else:
                # attach paragraph to last submodule if exists
                if current_module["Submodules"]:
                    last = list(current_module["Submodules"].keys())[-1]
                    if not current_module["Submodules"][last]:
                        current_module["Submodules"][last] = tag.get_text(strip=True)

    if current_module:
        modules.append(current_module)

    return modules

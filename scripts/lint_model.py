#!/usr/bin/env python3
"""Check selected architecture graph invariants; not a schema/layout validator."""
import argparse
import json
from collections import Counter
from pathlib import Path


def lint(model):
    issues = []
    def add(code, item, message):
        issues.append(dict(code=code, item=str(item), message=message))

    collections = {}
    for key in ("elements", "relationships", "views"):
        value = model.get(key)
        if not isinstance(value, list) or any(not isinstance(item, dict) for item in value):
            add("collection", key, "Expected an array of objects.")
            return issues
        collections[key] = value
        counts = Counter(item.get("id") for item in value if isinstance(item.get("id"), str))
        for identity, count in counts.items():
            if count > 1:
                add("duplicate-id", identity, "Identifier is duplicated in " + key + ".")
        for item in value:
            if not isinstance(item.get("id"), str) or not item["id"].strip():
                add("missing-id", key, "Object needs a non-empty identifier.")

    elements = {item["id"]: item for item in collections["elements"] if isinstance(item.get("id"), str)}
    relationships = {item["id"]: item for item in collections["relationships"] if isinstance(item.get("id"), str)}
    parent_types = {"container": "system", "component": "container", "deployment-node": "deployment-node"}
    for identity, element in elements.items():
        parent = element.get("parent")
        if parent is not None:
            if not isinstance(parent, str) or parent not in elements:
                add("missing-parent", identity, "Parent does not reference an element.")
            elif parent_types.get(element.get("kind")) != elements[parent].get("kind"):
                add("parent-kind", identity, "Containment kind is inconsistent with this model convention.")
        elif element.get("kind") in ("container", "component"):
            add("missing-parent", identity, "Container/component needs an owning parent.")
        if element.get("status") == "verified" and not element.get("evidence"):
            add("verified-without-evidence", identity, "Verified assertions need a source locator.")
        seen, current = set(), identity
        while current in elements:
            if current in seen:
                add("containment-cycle", identity, "Containment is cyclic.")
                break
            seen.add(current)
            current = elements[current].get("parent")
            if not isinstance(current, str):
                break

    for identity, relationship in relationships.items():
        for endpoint in ("from", "to"):
            value = relationship.get(endpoint)
            if not isinstance(value, str) or value not in elements:
                add("missing-endpoint", identity, "Relationship endpoint does not exist.")
        if not isinstance(relationship.get("intent"), str) or not relationship["intent"].strip():
            add("missing-intent", identity, "Relationship needs an explicit intent.")
        if relationship.get("status") == "verified" and not relationship.get("evidence"):
            add("verified-without-evidence", identity, "Verified relationship needs a source locator.")

    for view in collections["views"]:
        identity = view.get("id", "view")
        selected = view.get("elements", [])
        selected_edges = view.get("relationships", [])
        if not isinstance(selected, list) or any(not isinstance(item, str) for item in selected):
            add("view-elements", identity, "Expected element identifiers.")
            continue
        if not isinstance(selected_edges, list) or any(not isinstance(item, str) for item in selected_edges):
            add("view-relationships", identity, "Expected relationship identifiers.")
            continue
        selected = set(selected)
        for element_id in selected:
            if element_id not in elements:
                add("missing-view-element", identity, "Selected element does not exist.")
        for edge_id in selected_edges:
            if edge_id not in relationships:
                add("missing-view-relationship", identity, "Selected relationship does not exist.")
            elif relationships[edge_id].get("from") not in selected or relationships[edge_id].get("to") not in selected:
                add("hidden-endpoint", identity, "Selected relationship has an endpoint outside the view.")
        allowed = {"context": {"person", "system"}, "container": {"person", "system", "container"},
                   "component": {"person", "system", "container", "component"}}
        if view.get("kind") in allowed:
            for element_id in selected & elements.keys():
                if elements[element_id].get("kind") not in allowed[view["kind"]]:
                    add("view-level", identity, "Element does not fit the declared view convention.")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model")
    args = parser.parse_args()
    try:
        model = json.loads(Path(args.model).read_text(encoding="utf-8"))
        if not isinstance(model, dict):
            raise ValueError("Expected an object")
        issues = lint(model)
    except (OSError, UnicodeError, ValueError, TypeError):
        print(json.dumps({"scope": "graph-invariants", "error": "Unreadable or invalid model."}))
        return 2
    print(json.dumps({"scope": "graph-invariants", "issues": issues}, indent=2))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())

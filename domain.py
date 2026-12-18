"""Agents for reviewing archived industrial inspection evidence."""
from evidence import verify
from fixtures import surface, difference, changed_pixels

TITLE = "AeroEvidence"


def record():
    return {"asset": "roof-panel-07", "inspection": "INSP-104",
            "before": surface(), "after": surface(True)}


def collect(data, tools, scenario):
    r = tools.call("get_archived_inspection", record)
    data["asset"] = r["asset"]
    data["inspection"] = r["inspection"]
    data["before"], data["after"] = r["before"], r["after"]
    data["evidence"] = {"IMG-104": {"type": "archived image", "asset": r["asset"]},
                        "IMG-103": {"type": "baseline image", "asset": r["asset"]}}
    if scenario == "missing":
        del data["evidence"]["IMG-103"]


def analyze(data, tools, scenario):
    delta = tools.call("compare_archived_images", difference, data.pop("before"), data.pop("after"))
    pixels = tools.call("measure_changed_pixels", changed_pixels, delta)
    data["preview"] = delta
    data["findings"] = []
    if pixels:
        data["findings"].append({"description": "Surface change candidate",
                                 "changed_pixels": len(pixels),
                                 "evidence_ids": ["IMG-104", "IMG-103"]})


def document(data, tools, scenario):
    data["notes"] = tools.call("get_review_guidance", lambda: [
        "Compare the archived images and independently confirm the cause of any change."])


STEPS = [("evidence_collector", collect), ("image_analyst", analyze),
         ("documentation_agent", document), ("report_verifier", verify)]


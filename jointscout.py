"""Offline structural checks for expanded URDF robot descriptions."""
import argparse
import html
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET


def inspect_robot(raw):
    robot = ET.fromstring(raw)
    if robot.tag != "robot":
        raise ValueError("Expected a robot root element")
    issues, edges, parents = [], [], {}

    def report(code, item, message):
        issues.append(dict(code=code, item=item, message=message))

    def names(kind):
        seen = set()
        for node in robot.findall(kind):
            name = node.get("name", "")
            if not name.strip() or name in seen:
                report("NAME", name or kind, f"Give each {kind} a unique nonempty name")
            seen.add(name)
        return seen

    links = names("link")
    names("joint")
    for link in robot.findall("link"):
        mass = link.find("inertial/mass")
        if mass is not None:
            try:
                m = float(mass.get("value", ""))
                if not math.isfinite(m) or m <= 0:
                    raise ValueError
            except ValueError:
                report("MASS", link.get("name", ""), "Review mass in kg. Expected a finite positive value")
    for joint in robot.findall("joint"):
        name, kind = joint.get("name", "?"), joint.get("type", "")
        pair = [joint.find(s).get("link", "") if joint.find(s) is not None else ""
                for s in ("parent", "child")]
        p, c = pair
        edges.append(dict(parent=p, joint=name, type=kind, child=c))
        if any(x not in links or not x for x in pair):
            report("LINK", name, f"Check both link names in {p} → {c}")
        elif c in parents:
            report("PARENT", name, f"{c} already has an incoming joint")
        else:
            parents[c] = p
        if kind not in ("fixed", "floating", "planar", "prismatic", "continuous", "revolute"):
            report("TYPE", name, "Choose a supported URDF joint type")
        axis = joint.find("axis")
        if axis is not None and kind not in ("fixed", "floating"):
            try:
                xyz = list(map(float, axis.get("xyz", "").split()))
                if len(xyz) != 3 or not math.isclose(math.hypot(*xyz), 1, abs_tol=1e-4):
                    raise ValueError
            except ValueError:
                report("AXIS", name, "Use three finite components with unit length")
        if kind in ("prismatic", "revolute"):
            limit = joint.find("limit")
            try:
                if limit is None:
                    raise ValueError
                lo, hi = (float(limit.get(k, "")) for k in ("lower", "upper"))
                if not (math.isfinite(lo) and math.isfinite(hi) and lo <= hi):
                    raise ValueError
            except ValueError:
                report("RANGE", name, "Set explicit finite lower ≤ upper bounds in metres or radians")
    roots = sorted(links - parents.keys())
    if len(roots) != 1:
        report("ROOT", "robot", f"Expected one root link, found {len(roots)}")
    done = set()
    for node in sorted(links):
        path = set()
        while node in parents and node not in done:
            if node in path:
                report("CYCLE", node, "Break the loop in the parent chain")
                break
            path.add(node)
            node = parents[node]
        done.update(path)
    return dict(robot=robot.get("name", "?"), links=sorted(links), roots=roots,
                joints=edges, issues=issues)


def webpage(data):
    esc = html.escape

    def table(rows, keys):
        head = "".join(f"<th>{k.title()}</th>" for k in keys)
        body = "".join("<tr>" + "".join(f"<td>{esc(row[k])}</td>" for k in keys)
                       + "</tr>" for row in rows)
        return f"<table><tr>{head}</tr>{body}</table>" if rows else "<p>None</p>"

    n = len(data["issues"])
    return f"""<!doctype html><meta charset="utf-8"><title>JointScout report</title>
<style>body{{margin:5% auto;width:90%;max-width:960px;color:#152946;font:17px system-ui}}
header{{background:#122642;color:white;padding:28px;border-radius:12px}}
b{{color:#70e3cf;letter-spacing:3px}}table{{width:100%;border-collapse:collapse}}
th,td{{text-align:left;padding:12px;border-bottom:1px solid #ccd9df;overflow-wrap:anywhere}}
th{{background:#edf5f6}}h2{{margin-top:36px}}</style>
<header><b>JOINTSCOUT / URDF</b><h1>{esc(data['robot'])}</h1>
{len(data['links'])} links · {len(data['joints'])} joints · Root candidates {esc(', '.join(data['roots']) or '—')}</header>
<h2>{n} findings</h2>{table(data['issues'], ['code','item','message'])}
<h2>Connections</h2>{table(data['joints'], ['parent','joint','type','child'])}
<p>Structural checks only. Verify motion and physical parameters separately.</p>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--html", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        data = inspect_robot(args.model.read_bytes())
        if args.html:
            if args.html.resolve() == args.model.resolve():
                parser.error("Choose a different report path")
            with args.html.open("x", encoding="utf-8") as out:
                out.write(webpage(data))
    except (ValueError, ET.ParseError, OSError, LookupError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print(data["robot"], "-", len(data["issues"]), "findings")
        for issue in data["issues"]:
            print("{code} [{item}] {message}".format(**issue))
    return int(bool(data["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())

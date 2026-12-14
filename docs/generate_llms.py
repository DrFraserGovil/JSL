#!/usr/bin/env python3
"""
Regenerates the API index in docs/llms.md from the headers, via Doxygen XML.

Everything in llms.md above the GENERATED marker is hand-written and preserved;
everything below it is replaced. Run from anywhere:

    python3 docs/generate_llms.py

Requires doxygen on the PATH. Doxygen output goes to a temporary directory, so
docs/dox is left untouched.
"""
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

DOCS = Path(__file__).resolve().parent
ROOT = DOCS.parent
INCLUDE = ROOT / "include"
OUT = DOCS / "llms.md"
MARKER = "<!-- GENERATED API INDEX: everything below this line is overwritten by docs/generate_llms.py -->"

# Modules in the order they appear in the index; anything else is appended after.
MODULE_ORDER = ["Strings", "Vectors", "IO", "Log", "Display", "Interface", "Time", "Async", "Concepts"]


def run_doxygen(outdir: Path) -> Path:
	config = (DOCS / "doxy.config").read_text()
	overrides = f"""
OUTPUT_DIRECTORY = {outdir}
INPUT            = {INCLUDE}
EXCLUDE          =
GENERATE_HTML    = NO
GENERATE_LATEX   = NO
GENERATE_XML     = YES
XML_OUTPUT       = xml
EXTRACT_PRIVATE  = NO
QUIET            = YES
WARNINGS         = NO
WARN_IF_UNDOCUMENTED = NO
"""
	subprocess.run(["doxygen", "-"], input=config + overrides, text=True, cwd=DOCS,
				   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
	return outdir / "xml"


def flat(el) -> str:
	"""All text inside an element, whitespace-collapsed."""
	if el is None:
		return ""
	return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def first_sentence(text: str) -> str:
	text = text.strip()
	m = re.match(r"(.+?[.!?])(\s|$)", text)
	return (m.group(1) if m else text)[:220]


def summary(el) -> str:
	"""Brief description, falling back to the first plain sentence of the detailed one."""
	brief = flat(el.find("briefdescription"))
	if brief:
		return first_sentence(brief)
	det = el.find("detaileddescription")
	if det is None:
		return ""
	for para in det.iter("para"):
		# Only the para's own text, not nested params/returns/warnings
		parts = [para.text or ""]
		for child in para:
			if child.tag in ("parameterlist", "simplesect", "xrefsect", "programlisting"):
				parts.append(child.tail or "")
			else:
				parts.append(flat(child) + (child.tail or ""))
		text = re.sub(r"\s+", " ", "".join(parts)).strip()
		if text:
			return first_sentence(text)
	return ""


def template_prefix(el) -> str:
	tpl = el.find("templateparamlist")
	if tpl is None:
		return ""
	params = []
	for p in tpl.findall("param"):
		s = flat(p.find("type"))
		name = flat(p.find("declname"))
		if name and not s.endswith(name):
			s += " " + name
		default = flat(p.find("defval"))
		if default:
			s += " = " + default
		params.append(s)
	req = flat(el.find("requiresclause"))
	return "template<" + ", ".join(params) + "> " + (f"requires {req} " if req else "")


def split_qual(qualname: str) -> list[str]:
	"""Split A::B<std::x>::C on '::' outside template brackets."""
	parts, depth, cur, i = [], 0, "", 0
	while i < len(qualname):
		ch = qualname[i]
		if ch == "<":
			depth += 1
		elif ch == ">":
			depth -= 1
		if depth == 0 and qualname.startswith("::", i):
			parts.append(cur)
			cur, i = "", i + 2
			continue
		cur += ch
		i += 1
	parts.append(cur)
	return [x.strip() for x in parts]


def is_internal(qualname: str) -> bool:
	return "internal" in split_qual(qualname) or qualname.startswith("std")


def header_of(el) -> str | None:
	loc = el.find("location")
	if loc is None:
		return None
	f = loc.get("declfile") or loc.get("file") or ""
	try:
		rel = Path(f).resolve().relative_to(INCLUDE)
	except ValueError:
		return None
	if "internal" in rel.parts:
		return None
	return str(rel)


def function_sig(m, owner: str = "") -> str:
	ret = flat(m.find("type"))
	name = flat(m.find("name"))
	args = flat(m.find("argsstring"))
	# Strip pure-specifier/override noise but keep const/noexcept
	args = re.sub(r"\s*(override|final)\b", "", args)
	static = "static " if m.get("static") == "yes" else ""
	sig = template_prefix(m) + static + (ret + " " if ret else "") + name + args
	return re.sub(r"\s+", " ", sig).replace("< ", "<").replace(" >", ">").strip()


def member_line(m) -> str | None:
	kind = m.get("kind")
	name = flat(m.find("name"))
	desc = summary(m)
	tail = f" — {desc}" if desc else ""
	if kind == "function":
		return f"- `{function_sig(m)}`{tail}"
	if kind == "define":
		params = [flat(p.find("defname")) for p in m.findall("param")]
		ps = f"({', '.join(params)})" if m.find("param") is not None else ""
		return f"- macro `{name}{ps}`{tail}"
	if kind == "enum":
		vals = [flat(v.find("name")) for v in m.findall("enumvalue")]
		strong = "enum class" if m.get("strong") == "yes" else "enum"
		return f"- {strong} `{name}` {{{', '.join(vals)}}}{tail}"
	if kind == "typedef":
		return f"- `{flat(m.find('definition'))}`{tail}"
	if kind == "variable":
		return f"- `{flat(m.find('definition'))}`{tail}"
	return None


def compound_block(c, qualname: str) -> list[str]:
	kind = c.get("kind")
	desc = summary(c)
	tail = f" — {desc}" if desc else ""
	lines = []
	if kind == "concept":
		lines.append(f"- concept `{template_prefix(c)}{qualname}`{tail}")
		return lines
	lines.append(f"- {kind} `{template_prefix(c)}{qualname}`{tail}")
	seen = set()
	for sec in c.findall("sectiondef"):
		skind = sec.get("kind", "")
		if not skind.startswith("public"):
			continue
		for m in sec.findall("memberdef"):
			if m.get("prot") != "public":
				continue
			mk = m.get("kind")
			name = flat(m.find("name"))
			owner = flat(m.find("qualifiedname"))
			if owner and not owner.startswith(qualname + "::"):
				continue  # inherited / pulled in by using-declaration
			if mk == "variable":
				static = "static " if m.get("static") == "yes" else ""
				line = f"`{static}{flat(m.find('type'))} {name}{flat(m.find('argsstring'))}`"
				d = summary(m)
				lines.append(f"    - {line}" + (f" — {d}" if d else ""))
				continue
			if mk == "function":
				if name.startswith("~") or name == "operator=":
					continue
				line = function_sig(m)
			elif mk in ("enum", "typedef"):
				line = member_line(m)
				if line:
					line = line[2:]
			else:
				continue
			if line in seen:
				continue
			seen.add(line)
			d = summary(m) if mk == "function" else ""
			lines.append(f"    - `{line}`" + (f" — {d}" if d else "") if mk == "function" else f"    - {line}")
	return lines


def collect(xmldir: Path):
	# header -> list of (sort key, lines); header -> set of namespaces
	entries = defaultdict(list)
	namespaces = defaultdict(set)
	index = ET.parse(xmldir / "index.xml").getroot()
	for comp in index.findall("compound"):
		kind = comp.get("kind")
		path = xmldir / f"{comp.get('refid')}.xml"
		if kind in ("namespace", "file"):
			root = ET.parse(path).getroot().find("compounddef")
			cname = flat(root.find("compoundname"))
			if kind == "namespace" and is_internal(cname):
				continue
			for sec in root.findall("sectiondef"):
				for m in sec.findall("memberdef"):
					if m.get("prot", "public") != "public":
						continue
					mk = m.get("kind")
					# file compounds: only macros and enums (namespace members are covered above;
					# duplicates are removed at render time)
					if kind == "file" and mk not in ("define", "enum"):
						continue
					h = header_of(m)
					if h is None:
						continue
					line = member_line(m)
					if line:
						if kind == "namespace":
							namespaces[h].add(cname)
						ln = int(m.find("location").get("declline") or m.find("location").get("line") or 0)
						entries[h].append((ln, [line]))
		elif kind in ("class", "struct", "concept", "union"):
			root = ET.parse(path).getroot().find("compounddef")
			if root.get("prot", "public") != "public":
				continue
			qual = flat(root.find("compoundname"))
			if is_internal(qual):
				continue
			h = header_of(root)
			if h is None:
				continue
			ns = "::".join(split_qual(qual)[:-1])
			if ns:
				namespaces[h].add(ns)
			ln = int(root.find("location").get("line") or 0)
			entries[h].append((ln, compound_block(root, qual)))
	return entries, namespaces


def render(entries, namespaces) -> str:
	by_module = defaultdict(list)
	all_headers = sorted(str(p.relative_to(INCLUDE)) for p in INCLUDE.rglob("*.h"))
	for h in all_headers:
		parts = Path(h).parts
		module = parts[1] if len(parts) > 2 else "(top level)"
		by_module[module].append(h)

	modules = [m for m in MODULE_ORDER if m in by_module] + sorted(m for m in by_module if m not in MODULE_ORDER)
	modules = [m for m in modules if any(entries.get(h) for h in by_module[m])]
	out = ["", "## Module map", ""]
	for mod in modules:
		hs = [h for h in by_module[mod] if entries.get(h)]
		ns = sorted({n for h in by_module[mod] for n in namespaces.get(h, ())})
		umbrella = f"JSL/{mod}.h" if (INCLUDE / "JSL" / f"{mod}.h").exists() else ""
		out.append(f"- **{mod}** — namespace {', '.join(f'`{n}`' for n in ns) or '—'}"
				   + (f"; umbrella `#include \"{umbrella}\"`" if umbrella else "")
				   + f"; {len(hs)} headers with API")
	out.append("")
	out.append("## API by header")
	out.append("")
	out.append("Paths are relative to `include/`. Each header has full doc comments (params, returns, warnings): read it for details.")
	for mod in modules:
		out += ["", f"### {mod}"]
		for h in by_module[mod]:
			items = entries.get(h)
			if not items:
				continue
			out += ["", f"#### `{h}`"]
			ns = sorted(namespaces.get(h, ()))
			if ns:
				out.append(f"Namespace: {', '.join(f'`{n}`' for n in ns)}")
			out.append("")
			seen = set()
			for _, lines in sorted(items, key=lambda x: x[0]):
				key = "\n".join(lines)
				if key in seen:
					continue
				seen.add(key)
				out += lines
	return "\n".join(out) + "\n"


def main():
	if not OUT.exists() or MARKER not in OUT.read_text():
		sys.exit(f"{OUT} must exist and contain the marker line:\n{MARKER}")
	preamble = OUT.read_text().split(MARKER)[0]
	with tempfile.TemporaryDirectory() as tmp:
		xmldir = run_doxygen(Path(tmp))
		entries, namespaces = collect(xmldir)
	OUT.write_text(preamble + MARKER + "\n" + render(entries, namespaces))
	print(f"Wrote {OUT} ({sum(len(v) for v in entries.values())} entries)")


if __name__ == "__main__":
	main()
